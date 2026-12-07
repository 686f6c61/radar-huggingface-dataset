# Kalarislabs/Bujji-26B-A4B-BF16

## Resumen

Bujji-26B-A4B-BF16 es un modelo de decisión de pesos abiertos desarrollado por Kalaris Labs, construido como un ajuste fino del modelo base google/gemma-4-26B-A4B-it. Su funcionamiento es distinto al de un modelo conversacional al uso: recibe un contexto, una pregunta y una lista de opciones, y devuelve en un único forward pass la opción elegida junto con una probabilidad calibrada para cada alternativa, sin generar texto libre. Está concebido como un "modelo System 1", es decir, una capa rápida y estructurada que se coloca delante de una aplicación para enrutar, filtrar o clasificar antes de invocar un modelo mayor.

La arquitectura es un transformer decoder-only con mezcla de expertos (MoE), con 25.805.936.206 parámetros totales según los pesos en safetensors y aproximadamente 3.800 millones de parámetros activos por token. Esta relación entre parámetros totales y activos permite una huella de memoria moderada para su tamaño (52 GB en BF16, 29 GB en FP8 y 18 GB en NVFP4) y una latencia de decenas de milisegundos por petición.

Su relevancia actual radica en que las probabilidades están calibradas mediante temperature scaling sobre datos reservados (T* = 0.981511), lo que permite fijar umbrales de confianza y derivar los casos dudosos a un modelo mayor o a una persona. El checkpoint de este repositorio es la referencia en precisión completa (BF16), pensada para uso de referencia y para ajuste fino posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 25.805.936.206 (26B) |
| Parametros activos | Aproximadamente 3.8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repositorio), MXFP8 y NVFP4 en repositorios hermanos |
| Idiomas soportados | Ingles (unico idioma evaluado) |
| Licencia | Gemma terms of use |
| Formato de pesos | safetensors (BF16, 11 shards, 48.10 GiB en disco) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Salida | Probabilidad sobre las opciones listadas a partir de los logits del siguiente token |
| Calibracion | Temperature scaling, T* = 0.981511 (temperature_calibration.json) |
| Repositorio | 51.6 GB, 322 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer decoder-only con mezcla de expertos, y se ajusta mediante supervisión sobre tres conjuntos de datos propios: Kalarislabs/Bujji-Stage1-SFT, Kalarislabs/Bujji-Stage1_5-Calibration y Kalarislabs/Bujji-LiveEval-2026. El entrenamiento se organiza en al menos dos etapas: una primera de ajuste supervisado (SFT) orientada a la tarea de decisión y una segunda de calibración, que fija la temperatura T* = 0.981511 aplicada sobre datos reservados para producir probabilidades fiables.

La innovación principal no está en la arquitectura sino en la interfaz y en la calibración: el modelo no genera texto, sino que lee los logits del siguiente token correspondientes a las opciones presentadas y los normaliza para obtener una distribución de probabilidad sobre ellas. La calibración se mide con el error de calibración esperado (ECE), con valores de 0.0827 para la versión FP8 y 0.0867 para esta versión BF16. El autor publica además una métrica de flip-rate (cambio de respuesta ante ordenaciones invertidas de las opciones), de 5.83% en BF16 frente a 3.33% en FP8, sobre 120 pares. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta de los datasets.

## Capacidades

- Toma de decisiones estructurada: dada una pregunta y una lista de opciones, devuelve la opción elegida y una probabilidad calibrada por opción.
- Clasificación de contenido contra políticas, con salida probabilística apta para umbrales.
- Enrutamiento de peticiones (routing) entre herramientas, modelos o flujos de trabajo.
- Detección de inyección de prompt (prompt injection), evaluada sobre deepset/prompt-injections.
- Abstención en el uso de herramientas (tool-use abstention): decide si un agente debe actuar o abstenerse, evaluado sobre When2Call.
- Juicio de preferencias (preference judgement), evaluado sobre RewardBench.
- Uso como juez LLM (llm-as-jev según las etiquetas del autor) con puntuaciones calibradas.
- Inferencia en un solo forward pass, sin generación de texto, con latencia baja.
- Compatibilidad con vLLM y con transformers; etiquetas de endpoints_compatible.
- Capacidad multilingüe: no disponible; solo se ha evaluado en inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de colas o equipos posibles y devuelve la asignación con probabilidad; si la confianza queda por debajo del umbral, el ticket se deriva a revisión humana. Es adecuado por su latencia de decenas de milisegundos y su ECE bajo.
- Guardarraíl frente a inyección de prompt: se coloca delante de un agente y clasifica cada entrada como legítima o sospechosa; con un 96.55% de accuracy declarada en deepset/prompt-injections, sirve como primera barrera antes de invocar el modelo principal.
- Selección de herramienta o modelo en pipelines de agentes: dada la consulta y el catálogo de herramientas disponibles, el modelo decide si procede llamar a una herramienta y cuál; la evaluación When2Call (76% de accuracy) orienta sobre su fiabilidad en la abstención.
- Clasificación de contenido contra políticas: moderación de textos, etiquetado de categorías y decisiones de cumplimiento con salida probabilística que permite fijar umbrales por categoría.
- Juez automático en evaluación de respuestas: comparar dos candidatos de un modelo generativo y emitir una preferencia calibrada, apoyándose en el 92% declarado en RewardBench.
- Filtro previo a un modelo mayor: usar Bujji como capa System 1 que resuelve los casos claros y deriva los inciertos a un modelo de razonamiento, reduciendo coste y latencia global del sistema.
- Ajuste fino específico de dominio: al ser el checkpoint de referencia en BF16, sirve como punto de partida para reentrenar sobre decisiones propias de un negocio.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Toma de decisiones | DecideBench (258 items) | Item accuracy | 86.82 |
| Toma de decisiones | OpenDecisions | Accuracy | 97.5 |
| Abstención en uso de herramientas | When2Call (mcq) | Accuracy | 76.0 |
| Detección de inyección de prompt | deepset/prompt-injections | Accuracy | 96.55 |
| Juicio de preferencias | RewardBench | Accuracy | 92.0 |

Comparativa interna de las tres precisiones publicadas por el autor (suite de 12 conjuntos, 2.260 items):

| Version | Formato | Pesos | Accuracy 12 suites | Flip-rate | ECE |
|---|---|---:|---:|---:|---:|
| Bujji-FP8 | MXFP8 | 29 GB | 81.59% | 3.33% | 0.0827 |
| Bujji-26B-A4B-BF16 | BF16 | 52 GB | 81.42% | 5.83% | 0.0867 |
| Bujji-NVFP4 | NVFP4 | 18 GB | 80.58% | 5.00% | 0.0909 |

Latencia declarada por el autor en una RTX PRO 6000: 22.25 ms de mediana por petición con vLLM en FP8 y 33.48 ms en BF16.

## Requisitos de hardware

- VRAM estimada: 52 GB para BF16, 29 GB para MXFP8 y 18 GB para NVFP4.
- GPU profesionales recomendadas: RTX PRO 6000 (referencia de latencia del autor), A100 80 GB, H100 80 GB; también válidas A100 40 GB y A6000 para las variantes cuantizadas.
- GPU de consumo: la variante NVFP4 de 18 GB puede caber en tarjetas de 24 GB (RTX 4090, RTX 3090); BF16 no cabe en GPU de consumo de 24 GB.
- Despliegue: vLLM (con FP8 online), transformers; el autor no menciona llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: 22.25 ms de mediana con vLLM FP8 y 33.48 ms con BF16 en una RTX PRO 6000.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bujji-26B-A4B-BF16 | 26B totales, ~3.8B activos | no disponible | Modelo de decisión calibrado (MoE) | Gemma terms of use | Pesos abiertos en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales, ~3.8B activos | no disponible | Modelo conversacional generalista | Gemma terms of use | Pesos abiertos en Hugging Face |
| Bujji-FP8 | 26B totales, ~3.8B activos | no disponible | Misma tarea, cuantización MXFP8 | Gemma terms of use | Pesos abiertos en Hugging Face |
| Bujji-NVFP4 | 26B totales, ~3.8B activos | no disponible | Misma tarea, cuantización NVFP4 | Gemma terms of use | Pesos abiertos en Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de decisión de otros desarrolladores.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones estructuradas sobre opciones listadas; el autor indica explícitamente que no está pensado para juicios abiertos que requieran razonamiento.
- Solo se ha evaluado en inglés; el rendimiento en otros idiomas no está documentado.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- La calibración se ha medido sobre datos reservados y con la temperatura T* = 0.981511; un cambio de dominio puede degradar la fiabilidad de las probabilidades y requerir recalibración.
- El flip-rate del 5.83% en BF16 implica que una de cada diecisiete decisiones cambia al invertir el orden de las opciones presentadas; conviene fijar un orden canónico en producción.
- Riesgo de sesgo heredado del modelo base Gemma; no se documentan evaluaciones de sesgo específicas.
- Licencia Gemma terms of use: es necesario revisar sus restricciones antes de un uso comercial.
- El contexto máximo no está documentado en la información disponible, lo que limita la planificación de despliegues con entradas largas.
- Al no generar texto, la integración requiere adaptar los pipelines que esperen salidas en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Repositorio principal (hub): https://huggingface.co/Kalarislabs/Bujji
- Variante FP8: https://huggingface.co/Kalarislabs/Bujji-FP8
- Variante NVFP4: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Web de Kalaris Labs: https://kalarislabs.com
- GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Dataset SFT: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1-SFT
- Dataset de calibración: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1_5-Calibration
- Dataset de evaluación: https://huggingface.co/datasets/Kalarislabs/Bujji-LiveEval-2026
- DecideBench: https://huggingface.co/datasets/choyiny/decidebench
- OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
- RewardBench: https://huggingface.co/datasets/allenai/reward-bench
