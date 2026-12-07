# carlclausewitz/strands-decider-clinical-use

## Resumen

Strands Decider Clinical Use es un modelo de clasificación de texto especializado en notas clínicas ambulatorias en coreano, desarrollado por William Park (cuenta carlclausewitz) a partir de la familia Strands Decider. No es un modelo generativo: combina un torso Qwen3.5-2B con una cabeza de tipo pointer que puntúa un conjunto de opciones suministradas por el usuario y devuelve una probabilidad calibrada para cada una. Su función es convertir una línea de plan médica (por ejemplo, una derivación o un seguimiento a dos semanas) junto con el resumen del paciente y las notas de hábitos del facultativo en decisiones estructuradas: si es derivación, si es seguimiento, cuántas semanas, qué hoja informativa o qué plan pasado encaja con el paciente.

El modelo parte de StrandsAgents/strands-decider-2B-qwen3.5-v1-2610, que a su vez se apoya en Qwen/Qwen3.5-2B-Base. La versión publicada aplica un ajuste LoRA (rango 48, alpha 96) sobre las proyecciones de atención, MLP y Gated DeltaNet, fusiona el adaptador, poda 4 de las 24 capas y cuantiza los pesos a int4 con grupo de 128. El resultado ocupa 0,9 GB en disco frente a los 3,8 GB previos, con un rendimiento en pipeline prácticamente idéntico (127 de 144 casos antes y después de comprimir).

Es relevante ahora porque demuestra que un modelo de 1,65B parámetros puede alcanzar precisión de decisión útil en un dominio muy específico y con requisitos de calibración estrictos, manteniendo un coste de despliegue mínimo (77 ms por petición con 9-11 preguntas en una RTX PRO 6000). La advertencia del autor es explícita: se trata de un modelo de investigación entrenado solo con datos sintéticos, no de un dispositivo médico, y no debe usarse para atención real de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Strands Decider: torso Qwen3.5 (20 capas decoder, Gated DeltaNet + atención completa) con cabeza pointer que puntúa opciones |
| Parametros totales | 1,65B según model card; 836.360.384 en safetensors (el widget cuenta bytes int4 empaquetados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 con group size 128; pesos empaquetados que se descomprimen a bf16 para servir |
| Idiomas soportados | coreano e inglés (shorthand clínico mixto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (int4 empaquetado, 0,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo sigue el diseño Strands Decider: un torso transformer Qwen3.5 de 20 capas que alterna capas de atención lineal Gated DeltaNet con capas de atención completa, sobre el que se monta una cabeza pointer que asigna una puntuación a cada opción candidata proporcionada en la petición. El modelo nunca genera texto libre; cada respuesta es una de las opciones suministradas, con una probabilidad asociada. La variante publicada incorpora un ajuste LoRA de rango 48 y alpha 96 con dropout 0,05 aplicado a las proyecciones de atención, MLP y Gated DeltaNet, con 53,6M parámetros entrenables sobre 1,94B (2,77%). El entrenamiento usó 2 épocas, 3.544 pasos, batch de 32, learning rate de 1e-4 para LoRA y 3e-4 para la cabeza, warmup del 3% y weight decay de 0,01, con regularización KL hacia el decider base congelado (peso 0,3) y barajado de opciones. La pérdida de validación bajó de 0,213 en el paso 800 a 0,151 y se mantuvo plana. La calibración se realizó mediante temperature scaling, reduciendo el ECE de 0,182 a 0,015.

Los datos de entrenamiento son sintéticos: líneas de plan escritas por cinco generadores LLM que solo vieron una especificación de etiquetas, con estilos coreano, inglés dominante, pares mínimos, líneas sin palabras clave y plantillas de notas. Se generaron 56.725 filas de entrenamiento y 9.871 de validación, con 160 médicos virtuales para entrenamiento y 30 médicos separados para validación, además de pacientes virtuales con diagnósticos, eGFR, anticoagulantes, alergia a AINE y banderas rojas. La compresión final fusionó el LoRA, podó las capas 9, 13, 18 y 20 (la capa de atención lineal menos importante de cada bloque, medida por precisión de skip de una sola capa) y cuantizó a int4; la destilación de curación se probó y no se conservó.

## Capacidades

- Clasificación de intención clínica sobre opciones cerradas: derivación, seguimiento, condicional, rechazado, diferido o ya realizado.
- Extracción de slots desde notas de hábitos: frecuencia, duración, hoja informativa, intervalo de seguimiento y derivación por condición a departamento.
- Selección de plan pasado que mejor encaja con un paciente concreto (mejora de 21,8% a 85,2% en la evaluación del autor).
- Lectura de negación y contexto condicional en líneas de plan.
- Salida de probabilidades calibradas por opción, aptas para umbrales de confianza (ECE 0,022; cuando dice ≥ 0,9 acierta el 97,2% de las veces).
- Soporte bilingüe coreano-inglés en el formato de nota ambulatoria sintética.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; no es un modelo conversacional.

## Casos de uso

- Investigación sobre calibración en clasificación clínica: el modelo sirve como banco de pruebas para estudiar temperature scaling y umbrales de confianza en dominios de alto riesgo, gracias a su ECE de 0,022 y a la receta completa publicada.
- Detección de intención en líneas de plan ambulatorio: integrar el modelo en un pipeline de autocompletado que reciba la línea del médico y devuelva si es derivación, seguimiento o condicional, con probabilidad asociada para decidir si se actúa o se pide confirmación.
- Extracción de slots desde notas de hábitos: dado un texto de plan y las notas de hábitos del facultativo, recuperar frecuencia, duración e intervalo de seguimiento como opciones puntuadas, útil para prototipos de historia clínica estructurada.
- Selección de hoja informativa o material educativo: el modelo puntúa qué handout del catálogo encaja con el plan y el perfil del paciente, un caso de recuperación sobre opciones cerradas.
- Selección de plan pasado paciente-específico: en un sistema de sugerencias, recuperar el plan histórico que mejor se ajusta al paciente actual considerando diagnósticos, función renal y alergias.
- Evaluación de robustez ante negación: usar el modelo para medir hasta qué punto un clasificador pequeño maneja casos de "considerado", "otro hospital" o "ya realizado", que el autor reporta como el caso más difícil (62-76% en porciones pequeñas).
- Despliegue en hardware modesto: servir el modelo en una GPU consumer o en Apple Silicon con 16 GB o más para experimentación, dado su tamaño de 0,9 GB y la receta de carga incluida en el repositorio.

## Benchmarks y rendimiento

| Metrica | Antes | Despues | Notas |
|---|---|---|---|
| Precision en lineas y medicos held-out | 70,1% | 97,6% | Tras fine-tuning LoRA |
| Precision con modelo comprimido | 97,6% | 96,1% | Tras poda y cuantizacion int4 |
| Pipeline de autocompletado (144 casos) | 79,2% | 88,2% | +9 puntos; sugerencias erroneas de 20 a 11 |
| Seleccion de plan pasado | 21,8% | 85,2% | Mejora en selección paciente-específica |
| ECE (calibracion) | 0,182 | 0,015 (0,022 en release) | Temperature scaling |
| Acierto cuando confianza ≥ 0,9 | no disponible | 97,2% | Sobre validación sintética |
| Latencia por peticion (9-11 preguntas) | no disponible | 77 ms | RTX PRO 6000, 2× más rápido que LoRA sin fusionar |
| Casos correctos en pipeline (144) | 127 | 127 | Antes y después de comprimir |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB en int4 empaquetado; al descomprimir a bf16 para servir, el modelo de 1,65B requiere del orden de 3,5-4 GB de memoria, más overhead del servidor.
- GPU recomendadas: RTX PRO 6000 para el rendimiento reportado (77 ms por petición); cualquier GPU con 8 GB o más debería bastar para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, etc.).
- Apple Silicon: el autor recomienda una máquina con 16 GB o más de memoria.
- Opciones de despliegue: servidor propio strands-decider (`strands-decider serve`), con dependencias torch 2.7.1, transformers 5.17.0, peft 0.21.0 y safetensors; el script `load_tabchart.py` del repositorio descomprime los pesos int4 a bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 77 ms por petición con 9-11 preguntas en una RTX PRO 6000, el doble de rápido que servir el LoRA sin fusionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strands Decider Clinical Use | 1,65B (836M en safetensors int4) | no disponible | Clasificación clínica por opciones, coreano/inglés | Apache 2.0 | Hugging Face, 55 descargas |
| StrandsAgents/strands-decider-2B-qwen3.5-v1-2610 | ~2B | no disponible | Decider base sin fine-tuning clínico | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B-Base | ~2B | no disponible | Modelo base generativo | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; el lenguaje real de las historias clínicas, las abreviaturas y los casos límite diferirán.
- Sesgo del generador: la precisión sobre filas held-out del mismo generador de entrenamiento es muy superior a la obtenida en texto escrito de forma independiente.
- El alcance de la negación sigue siendo el caso más difícil: "considerado", "otro hospital" y "ya realizado" quedan en 62-76% sobre porciones pequeñas de 19-42 filas.
- Las probabilidades están calibradas sobre validación sintética; es necesario recalibrar antes de fijar un umbral de confianza en datos distintos.
- No es un dispositivo médico: el autor prohíbe explícitamente su uso en atención real a pacientes.
- No genera texto libre; solo puntúa opciones suministradas, por lo que no sirve para resúmenes, diálogo ni razonamiento abierto.
- Fuera de alcance: formatos de historia clínica y lenguajes distintos del formato ambulatorio coreano sintético con el que fue entrenado.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad clínica limitan de facto su aplicación a investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carlclausewitz/strands-decider-clinical-use
- Modelo base decider: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio del servidor: https://github.com/strands-labs/strands-decider
