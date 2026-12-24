# HLDKNotFound/qwen3-vl-4b-medvqa-grpo

## Resumen

`HLDKNotFound/qwen3-vl-4b-medvqa-grpo` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct`, orientado a respuesta visual a preguntas (VQA) en el dominio médico. Lo publica el usuario HLDKNotFound y se distribuye bajo licencia Apache 2.0. El repositorio contiene únicamente los pesos del adaptador y los ficheros de procesador (0,1 GB), no un modelo fusionado autónomo.

El adaptador se ha entrenado sobre los splits de entrenamiento en inglés de SLAKE, PathVQA y VQA-RAD, tres conjuntos de referencia de VQA médica, y según la model card se ha optimizado con GRPO (Group Relative Policy Optimization), una técnica de ajuste por refuerzo. El procedimiento de uso indicado por el autor requiere cargar primero el adaptador SFT `HLDKNotFound/qwen3-vl-4b-medvqa-sft` en el commit `f0342ef1071a3a7fb6c8858aef4e188f0f251cab`, fusionarlo en el modelo base y aplicar después este adaptador GRPO.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026, y el propio autor lo describe explícitamente como un artefacto de investigación y no como un sistema de decisión clínica. Resulta interesante como ejemplo reproducible de un pipeline SFT + GRPO sobre un VLM de 4B parámetros para tareas médicas, pero no como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base de visión-lenguaje Qwen3-VL-4B-Instruct; la arquitectura interna del base no se detalla en la información disponible |
| Parámetros totales | No disponible (el adaptador ocupa 0,1 GB en el repositorio; el modelo base Qwen3-VL-4B-Instruct tiene 4B según su nombre) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (el entrenamiento se realizó sobre datasets en inglés: SLAKE, PathVQA y VQA-RAD) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `Qwen/Qwen3-VL-4B-Instruct`, un modelo de visión-lenguaje de 4B parámetros. La model card no describe la arquitectura interna del base (tipo de atención, número de capas, mecanismo de visión), por lo que esos detalles quedan como no disponibles. El repositorio incluye además los ficheros de procesador necesarios para la inferencia.

El entrenamiento se realizó sobre los splits de entrenamiento en inglés de SLAKE, PathVQA y VQA-RAD, tres benchmarks de VQA médica que cubren modalidades como radiología y patología. El autor indica que el adaptador se ha optimizado con GRPO y que el tamaño de batch efectivo fue de 48. El flujo de aplicación es en dos etapas: primero se carga el adaptador SFT `HLDKNotFound/qwen3-vl-4b-medvqa-sft` en el commit `f0342ef1071a3a7fb6c8858aef4e188f0f251cab`, se fusiona en el modelo base y después se aplica este adaptador GRPO. No se especifican hiperparámetros de LoRA (rango, alpha, módulos objetivo), número de pasos, composición exacta del dataset ni detalles del bucle de recompensa de GRPO.

## Capacidades

- Respuesta visual a preguntas (VQA) en imágenes médicas: el pipeline declarado es `visual-question-answering`.
- Procesamiento de preguntas y respuestas en inglés, dado que los datasets de entrenamiento son en inglés (SLAKE, PathVQA, VQA-RAD).
- Razonamiento multimodal heredado del modelo base Qwen3-VL-4B-Instruct, aunque la model card no documenta capacidades específicas más allá de la tarea VQA.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.
- No se documenta soporte multilingüe más allá del inglés de los datos de entrenamiento.

## Casos de uso

- Evaluación reproducible de pipelines SFT + GRPO en VQA médica: el adaptador permite reproducir el flujo de dos etapas (SFT fusionado y luego GRPO) sobre Qwen3-VL-4B-Instruct para comparar métricas frente a otros métodos de ajuste.
- Investigación académica en VQA médica: sirve como punto de partida para experimentos sobre SLAKE, PathVQA y VQA-RAD, con predicciones y métricas publicadas en el dataset de evaluación del autor.
- Prototipado de asistentes de lectura de imágenes médicas en entornos de laboratorio: el modelo puede responder preguntas sobre radiografías o imágenes de patología en inglés, siempre con supervisión humana y sin uso clínico.
- Generación de líneas base para comparativas: al ser un adaptador pequeño (0,1 GB) sobre un base de 4B, es útil como baseline de bajo coste en estudios comparativos de VQA médica.
- Estudio de técnicas de refuerzo (GRPO) aplicadas a modelos de visión-lenguaje: el repositorio documenta el batch efectivo (48) y el enlace a las métricas de evaluación, lo que facilita analizar el efecto del ajuste por refuerzo sobre el adaptador SFT.
- Docencia y formación en ajuste fino de VLMs: el flujo de carga en dos etapas (SFT + GRPO) constituye un ejemplo práctico de aplicación de adaptadores LoRA encadenados sobre un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un dataset de evaluación externo (`HLDKNotFound/qwen3-vl-4b-medvqa-grpo-evaluation`) con predicciones y métricas públicas, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el adaptador LoRA ocupa 0,1 GB y el modelo base tiene 4B parámetros, pero no se han publicado requisitos de memoria ni cuantizaciones soportadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card. El repositorio usa la librería `peft` y safetensors, por lo que el flujo natural es cargar el base con la librería `transformers` y aplicar el adaptador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador ni de especificaciones detalladas de sus alternativas en la información proporcionada, por lo que la comparativa cuantitativa queda como no disponible. A nivel estructural, el artefacto se relaciona con los siguientes elementos:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HLDKNotFound/qwen3-vl-4b-medvqa-grpo | Adaptador LoRA (GRPO) sobre Qwen3-VL-4B-Instruct | Base 4B; adaptador 0,1 GB | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| HLDKNotFound/qwen3-vl-4b-medvqa-sft | Adaptador LoRA (SFT) sobre Qwen3-VL-4B-Instruct | Base 4B | No disponible | No disponible | Hugging Face (citado en la model card) |
| Qwen/Qwen3-VL-4B-Instruct | Modelo base VLM | 4B | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un artefacto de investigación y no un sistema de decisión clínica; no debe usarse para diagnóstico ni para decisiones médicas reales.
- No es un modelo autónomo: requiere cargar y fusionar antes el adaptador SFT `HLDKNotFound/qwen3-vl-4b-medvqa-sft` en el commit `f0342ef1071a3a7fb6c8858aef4e188f0f251cab` sobre Qwen3-VL-4B-Instruct y aplicar después este adaptador GRPO.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de error; en un dominio médico el riesgo de respuestas incorrectas es crítico.
- Idiomas: el entrenamiento se limita a datasets en inglés; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero deben verificarse las licencias del modelo base y de los datasets de entrenamiento (SLAKE, PathVQA, VQA-RAD), no detalladas en la información proporcionada.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por terceros.
- No se documentan hiperparámetros de LoRA, cuantizaciones soportadas ni requisitos de hardware, lo que dificulta su despliegue en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-medvqa-grpo
- Dataset de evaluación: https://huggingface.co/datasets/HLDKNotFound/qwen3-vl-4b-medvqa-grpo-evaluation
- Adaptador SFT previo (referenciado en la model card): https://huggingface.co/HLDKNotFound/qwen3-vl-4b-medvqa-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
