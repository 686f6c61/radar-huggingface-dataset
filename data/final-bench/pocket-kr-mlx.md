# FINAL-Bench/POCKET-KR-MLX

## Resumen

POCKET-KR-MLX es una compilación cuantizada a 2 bits del modelo Darwin-36B-Opus de FINAL-Bench, empaquetada en formato MLX para su ejecución nativa en dispositivos Apple (iPhone, iPad y Mac con Apple Silicon). El objetivo declarado es permitir que un modelo de aproximadamente 35.000 millones de parámetros funcione íntegramente en un teléfono, sin GPU dedicada y sin conexión a la nube, ocupando alrededor de 5,1 GB en disco. La variante está especializada en coreano y forma parte de la familia POCKET, que agrupa distintas compilaciones del mismo modelo base orientadas a hardware y idiomas concretos.

El modelo base se describe como una arquitectura de mezcla de expertos (MoE) con etiqueta `qwen3_5_moe`, aunque los pesos publicados suman 14.514.842.368 parámetros reales en safetensors, un dato que no coincide con el "35B" que aparece en la model card y que conviene tratar con cautela. La ficha del autor menciona además la familia Darwin y un modelo "Darwin-35B-ZTC-ColdWeight" como referencia, lo que sugiere una línea de trabajo más amplia en torno a compresión agresiva y despliegue en el borde.

La relevancia de esta publicación reside en su enfoque: cuantización uniforme a 2 bits sobre MLX para preservar calidad en coreano, cuando el autor sostiene que el inglés requiere su propio esquema de cuantización no uniforme solo disponible en GGUF. Con licencia Apache 2.0 y 119 descargas en el momento de la consulta, es un artefacto de nicho pero ilustrativo de las técnicas actuales de compresión para LLM en dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta `qwen3_5_moe`; detalles de capas y atención no disponibles |
| Parametros totales | 14.514.842.368 (safetensors); la model card indica "35B" para el modelo base, discrepancia no aclarada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (MLX, cuantización uniforme) |
| Idiomas soportados | Coreano (especializado); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); existe una build GGUF equivalente en otro repositorio |
| Tamano del repositorio | 5,5 GB |
| Modelo base | FINAL-Bench/Darwin-36B-Opus |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de una arquitectura de mezcla de expertos, según la etiqueta `qwen3_5_moe` y el tag `mixture-of-experts`. No se detallan el número de expertos, el mecanismo de enrutamiento, el tipo de atención ni la composición del dataset de entrenamiento. Tampoco hay datos sobre número de tokens de preentrenamiento, uso de RLHF o DPO, ni sobre innovaciones como decodificación especulativa o atención lineal.

Lo que sí documenta el autor es el proceso de compresión: una cuantización uniforme a 2 bits en MLX, elegida explícitamente porque el coreano "sobrevive" a este esquema mientras que el inglés requiere una cuantización propietaria no uniforme que solo está implementada en GGUF. Esta decisión de ingeniería, junto con la mención de un pipeline "vidraft" en los tags, es el principal elemento técnico diferencial descrito. Cualquier detalle adicional sobre el entrenamiento del modelo base debe consultarse en la ficha de Darwin-36B-Opus.

## Capacidades

- Generación de texto conversacional en coreano, con calidad preservada tras la cuantización a 2 bits según la perplejidad reportada por el autor.
- Ejecución nativa en Apple Silicon mediante MLX y MLX Swift, sin necesidad de GPU dedicada.
- Despliegue en iPhone, iPad y Mac, orientado a inferencia local y offline.
- Conversación multi-turno (tag `conversational`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente conversacional coreano en iPhone: el modelo se integra mediante MLX Swift en una aplicación iOS y responde sin conexión, con un peso de 5,1 GB que cabe en el almacenamiento de un teléfono moderno y sin consumir batería en llamadas de red.
- Traducción y redacción en coreano en el dispositivo: útil para usuarios que manejan documentos sensibles y prefieren no enviarlos a servicios en la nube, aprovechando que la cuantización está optimizada para preservar la perplejidad en ese idioma.
- Procesamiento de texto en Mac con Apple Silicon: al ejecutarse sobre MLX, puede usarse en scripts locales de resumen, clasificación o extracción de información sin GPU dedicada.
- Aplicaciones de privacidad por diseño: al no requerir red, encaja en escenarios regulados (sanidad, legal, finanzas) donde el dato no puede salir del dispositivo.
- Prototipado de funciones de IA en apps iOS/iPadOS: permite validar experiencias conversacionales en coreano antes de invertir en infraestructura de servidor.
- Evaluación de técnicas de cuantización extrema: investigadores pueden comparar la perplejidad en coreano de esta build MLX a 2 bits (7,95) frente a las builds GGUF del mismo modelo base para estudiar el impacto del esquema de cuantización.
- Distribución de asistentes en entornos con conectividad intermitente: adecuado para dispositivos de campo o kioscos sin acceso estable a internet.

## Benchmarks y rendimiento

El autor publica únicamente perplejidad sobre un corpus de Wikipedia en coreano (menor es mejor), comparando las distintas builds de la familia POCKET:

| Build | Formato | Tamano | Perplejidad coreano |
|---|---|---|---|
| POCKET-35B-GGUF Q4_K_M | GGUF | 21 GB | 5,79 (referencia) |
| POCKET-35B-GGUF Q2_K | GGUF | 13 GB | 6,49 |
| POCKET-KR-GGUF IQ2_M | GGUF | 5,1 GB | 7,95 |
| POCKET-KR-MLX 2-bit | MLX | 5,1 GB | 7,95 |
| POCKET-35B-GGUF IQ1_M | GGUF | 8,2 GB | 9,69 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GPQA u otros) para esta build en la información disponible. La cifra de GPQA Diamond 88,89 que aparece en la model card corresponde a Darwin-35B-ZTC-ColdWeight, un modelo distinto, y no debe atribuirse a POCKET-KR-MLX.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo está pensado para memoria unificada de Apple Silicon. El peso en disco es de 5,1 GB y el repositorio completo ocupa 5,5 GB, por lo que se necesita al menos esa cantidad de memoria disponible más el overhead del runtime.
- GPU recomendadas: ninguna GPU discreta; el hardware objetivo son chips Apple M-series (Mac) y A-series/M-series en iPhone e iPad.
- Compatibilidad con GPU de consumo: no está diseñado para GPUs NVIDIA o AMD; para esas plataformas existen las builds GGUF del mismo modelo base (Q4_K_M, Q2_K, IQ1_M, IQ2_M).
- Opciones de despliegue: MLX y MLX Swift (repositorio ml-explore/mlx-swift-examples); para las variantes GGUF, llama.cpp y PocketPal en iOS.
- Latencia y throughput: no disponibles para esta build. El autor reporta 4,17 tok/s para un modelo distinto (POCKET-Qwen3.8-Flash-Next, 180B) en un portátil con 8 GB de VRAM y 32 GB de RAM, dato no extrapolable a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| POCKET-KR-MLX (este) | 14,5B en safetensors (etiquetado 35B) | no disponible | MLX 2-bit, 5,1 GB | Apache 2.0 | Coreano, Apple Silicon |
| POCKET-KR-GGUF | mismo modelo base | no disponible | GGUF IQ2_M, 5,1 GB | Apache 2.0 | Coreano, Android 8 GB+ |
| POCKET-35B-GGUF Q2_K | mismo modelo base | no disponible | GGUF, 13 GB | Apache 2.0 | Uso diario en mini-PC sin GPU |
| POCKET-EN-GGUF iPhone-mix | mismo modelo base | no disponible | GGUF, 5,3 GB | Apache 2.0 | Inglés, iPhone con PocketPal |

Las alternativas comparables pertenecen a la misma familia y comparten modelo base, por lo que la comparación relevante es de formato, idioma y hardware objetivo más que de capacidad intrínseca. No se dispone de datos para comparar con modelos de otros desarrolladores en la misma franja de tamaño y despliegue móvil.

## Limitaciones y advertencias

- La cuantización a 2 bits es extremadamente agresiva: la perplejidad en coreano sube de 5,79 (Q4_K_M) a 7,95, una degradación apreciable que puede manifestarse en respuestas menos precisas o mayor tasa de alucinación.
- Existe una discrepancia no resuelta entre el "35B" de la model card y los 14.514.842.368 parámetros reales en safetensors; conviene verificar el modelo base antes de usarlo en producción.
- La especialización es en coreano; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No hay información publicada sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El modelo está atado al ecosistema Apple MLX; no se ejecuta en GPUs NVIDIA ni en Android sin recurrir a la build GGUF equivalente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks estándar y de documentación sobre el modelo base hace recomendable una evaluación propia antes de desplegarlo.
- La fecha de creación del repositorio (2026-07-23) y la de actualización (2026-12-10) son posteriores a la fecha habitual de referencia; verificar la vigencia de los artefactos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Build GGUF para coreano: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- Build GGUF de 35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Build GGUF para inglés: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET-Qwen3.8-Flash-Next (180B en portátil): https://huggingface.co/FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF
- POCKET-Zimage-CPU: https://huggingface.co/FINAL-Bench/POCKET-Zimage-CPU
- Demo POCKET-35B en CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Demo POCKET-26B en CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-26B-CPU
- Colección POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family-699987b1f652864af0122193
- Ejemplos de MLX Swift: https://github.com/ml-explore/mlx-swift-examples
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PocketPal (cliente iOS para GGUF): https://github.com/a-ghorbani/pocketpal
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
