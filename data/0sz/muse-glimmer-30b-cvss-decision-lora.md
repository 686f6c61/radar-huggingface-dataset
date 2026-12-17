# 0sz/muse-glimmer-30b-cvss-decision-lora

## Resumen

Muse Glimmer 30B CVSS Decision LoRA es un adaptador LoRA (rango 64, alpha 128) desarrollado por el usuario 0sz sobre el modelo base meta-models/Muse-Glimmer-30B (revision 1297fd7). Su propósito es convertir ese modelo de 30.000 millones de parámetros en un clasificador de decisión especializado en ciberseguridad: dada la descripción de una vulnerabilidad CVE, genera directamente el vector base CVSS v3.1 completo sin texto de razonamiento intermedio, en aproximadamente 25 tokens, y expone las probabilidades de cada uno de los ocho métricos CVSS a partir de los logprobs de los tokens de valor.

El adaptador se entrenó con SFT sobre 48.012 filas, de las cuales 32.000 corresponden a descripciones de CVE emparejadas con el vector oficial de NIST (publicadas entre el 31 de agosto de 2024 y el 9 de diciembre de 2026) y 16.012 son filas de replay con respuestas correctas y razonadas del modelo base a preguntas generales (GSM8K, ARC, UltraChat) y a una instrucción de explicación de vulnerabilidades. El objetivo declarado es mantener las capacidades generales del modelo base mientras se especializa en triaje de vulnerabilidades.

Es relevante porque demuestra que un adaptador LoRA de bajo rango puede superar a modelos fronterizos de propósito general (Claude Haiku 5.5, Claude Sonnet 5.5, DeepSeek V4.1 Flash, GLM-5.4) en una tarea vertical concreta, reduciendo además el coste de inferencia al eliminar el razonamiento explícito y permitiendo un enrutado selectivo basado en confianza: en la mitad de CVE con mayor confianza, la precisión por métrico asciende al 96,4 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, alpha 128) sobre transformer decoder-only (modelo base Muse-Glimmer-30B) |
| Parametros totales | No disponible para el adaptador; modelo base de 30.000 millones de parametros |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 2,3 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre el modelo base Muse-Glimmer-30B, un transformer de tipo decoder-only del que no se detallan más características arquitectónicas en la información disponible. El entrenamiento se realizó mediante SFT con el recetario Halo, con tasa de aprendizaje 1e-4 con decaimiento coseno, una época, tamaño de lote 32 y una sola GPU B200.

El conjunto de datos combina 32.000 filas de CVE (descripción como entrada, vector de NIST como salida, sin razonamiento) y 16.012 filas de replay con respuestas correctas y razonadas del modelo base a preguntas de GSM8K, ARC y UltraChat, además de una instrucción de "explicar esta vulnerabilidad". Se excluyeron del entrenamiento 2.000 CVE de evaluación, un holdout de 1.000 CVE y sus casi duplicados. La versión publicada es la ejecución 8, que sustituyó a la primera enviada (ejecución 6r, entrenada con CVE hasta septiembre de 2025) tras obtener 0,891 frente a 0,886 de precisión por métrico en el holdout de 2026. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación directa del vector base CVSS v3.1 completo (AV, AC, PR, UI, S, C, I, A) sin texto de razonamiento, en aproximadamente 25 tokens.
- Estimación de confianza por métrico a partir de los logprobs de los tokens de valor, lo que permite enrutar casos inciertos a revisión humana.
- Clasificación y triaje de vulnerabilidades a partir únicamente de la descripción textual del CVE.
- Modo de razonamiento del modelo base accesible cuando no se aplica el prompt de sistema CVSS; en ese caso el modelo se comporta como el base, con razonamiento incluido.
- Capacidades generales preservadas dentro del margen pre-registrado: GSM8K y MMLU-Pro con 0,886 frente a 0,887 del modelo base en esfuerzo alto.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Triaje automatizado de CVE en un SOC o equipo de gestión de vulnerabilidades: el adaptador recibe la descripción del CVE y devuelve el vector CVSS v3.1 en unos 25 tokens, lo que permite procesar lotes grandes de vulnerabilidades con latencia y coste muy bajos frente a modelos con razonamiento explícito.
- Enrutado selectivo por confianza: usando el producto de las probabilidades por métrico, se puede enviar a revisión humana la mitad menos confiable de los casos y automatizar el resto, donde la precisión por métrico alcanza el 96,4 %.
- Priorización de parches en pipelines de CI/CD o gestión de activos: la puntuación CVSS generada alimenta reglas de severidad para decidir qué actualizaciones son urgentes antes de desplegar.
- Análisis de boletines y avisos de seguridad: el modelo puede procesar descripciones de vulnerabilidades recién publicadas (posteriores al corte de conocimiento del modelo base, 4 de enero de 2026) y asignarles una puntuación coherente con las convenciones de NIST.
- Generación de informes de cumplimiento: el vector CVSS estructurado sirve como entrada para informes de auditoría o cumplimiento normativo que requieren una puntuación reproducible por vulnerabilidad.
- Comparación con reglas y modelos base: el adaptador puede usarse como referencia de calidad frente a una regresión logística de n-gramas (0,426 de vector exacto) o frente al modelo base sin adaptador (0,328), lo que resulta útil para calibrar sistemas existentes de puntuación.
- Explicación de vulnerabilidades: si se omite el prompt de sistema CVSS, el modelo base con el adaptador mantiene la capacidad de explicar vulnerabilidades en lenguaje natural, útil para documentación técnica.

## Benchmarks y rendimiento

Evaluación sobre 2.000 CVE publicados después del corte de conocimiento del modelo base (4 de enero de 2026), con casi duplicados de entrenamiento eliminados y el vector de NIST como referencia. Precisión media por métrico y precisión de vector exacto:

| Modelo | Por métrico | Vector exacto |
|---|---|---|
| Muse Glimmer 30B + este LoRA, sin razonamiento | 0,902 | 0,563 |
| Regresión logística de n-gramas sobre los mismos datos NVD | 0,867 | 0,426 |
| DeepSeek V4.1 Flash | 0,864 | 0,420 |
| Claude Haiku 5.5 | 0,861 | 0,402 |
| Claude Sonnet 5.5 | 0,853 | 0,400 |
| GLM-5.4 | 0,845 | 0,339 |
| Muse Glimmer 30B base, sin razonamiento | 0,840 | 0,328 |
| Muse Glimmer 30B base, esfuerzo de razonamiento alto | 0,826 | 0,277 |

Además, en la mitad de CVE con mayor confianza (producto de las probabilidades por métrico), la precisión por métrico alcanza el 96,4 % en una ejecución con vLLM del mismo adaptador. En capacidades generales, GSM8K y MMLU-Pro registran 0,886 frente a 0,887 del modelo base en esfuerzo alto, dentro del margen pre-registrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 2,3 GB en disco y se suma a la memoria del modelo base de 30.000 millones de parámetros, que en precisión completa requiere del orden de 60 GB y en cuantizaciones de 4 bits del orden de 15-20 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una B200.
- Cabe en GPU de consumo: no disponible; con cuantización agresiva del modelo base podría ser viable en GPUs de 24 GB, pero no se confirma en la información.
- Opciones de despliegue: vLLM con `--enable-lora` o PEFT; se menciona una ejecución con vLLM para la medición de confianza selectiva.
- Latencia y throughput estimados: no disponible; se indica que la generación sin razonamiento es de aproximadamente 25 tokens por CVE.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión por métrico | Vector exacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B + este LoRA | Adaptador LoRA sobre 30B | 0,902 | 0,563 | Apache 2.0 | Hugging Face (19 descargas) |
| DeepSeek V4.1 Flash | Modelo fronterizo propietario | 0,864 | 0,420 | No disponible | API |
| Claude Haiku 5.5 | Modelo fronterizo propietario | 0,861 | 0,402 | No disponible | API |
| Claude Sonnet 5.5 | Modelo fronterizo propietario | 0,853 | 0,400 | No disponible | API |
| GLM-5.4 | Modelo fronterizo | 0,845 | 0,339 | No disponible | No disponible |
| Regresión logística de n-gramas | Modelo clásico sobre NVD | 0,867 | 0,426 | No disponible | Reproducible |

Comparado con los modelos fronterizos de la tabla, el adaptador mejora entre 0,038 y 0,057 puntos de precisión por métrico y entre 0,143 y 0,224 puntos de vector exacto, con la ventaja adicional de ser desplegable en infraestructura propia bajo licencia Apache 2.0 y de no requerir razonamiento explícito.

## Limitaciones y advertencias

- Las etiquetas provienen del registro de un único analista por CVE, y el propio NVD puntúa descripciones casi idénticas de forma distinta aproximadamente el 11 % de las veces, lo que establece un techo de ruido en la tarea.
- El modelo solo ve la descripción del CVE, no los avisos de seguridad ni el código, por lo que puede perder contexto relevante para la puntuación.
- Desde el 15 de abril de 2026 NIST solo puntúa CVE priorizados, de modo que las etiquetas recientes están sesgadas hacia ese subconjunto.
- Riesgo de alucinación en métricos individuales cuando la confianza es baja; se recomienda usar las probabilidades para derivar los casos inciertos a una persona.
- El adaptador está entrenado solo en inglés y su dominio es exclusivamente CVSS v3.1; fuera de ese prompt de sistema el comportamiento revierte al del modelo base.
- La evaluación de 2026 comparte meses con datos de entrenamiento (la ejecución 8 se entrenó con otros CVE de 2026), por lo que las cifras de benchmark podrían estar ligeramente optimistas.
- Licencia Apache 2.0 para el adaptador; el uso comercial está permitido, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- El producto utiliza la API del NVD sin respaldo ni certificación del NVD; el contenido CVE es propiedad de The MITRE Corporation.

## Enlaces

- Hugging Face: https://huggingface.co/0sz/muse-glimmer-30b-cvss-decision-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/0sz/cvss-decision-nvd
- Repositorio Halo (plantillas de razonamiento y recetario SFT): no disponible como URL en la información proporcionada
- Paper, blog o demo: no disponible
