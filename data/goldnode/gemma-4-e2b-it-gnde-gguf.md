# goldnode/gemma-4-E2B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-E2B-it-gnde-GGUF` es un repositorio de cuantizaciones GGUF del modelo `google/gemma-4-E2B-it` (familia Gemma 4, variante instruida E2B), publicado por el usuario goldnode el 18 de diciembre de 2026 y actualizado el 23 de diciembre de 2026. Se dirige a entornos con GPU de gama baja (3-4 GB de VRAM) o a inferencia solo en CPU, ofreciendo ficheros mas pequenos que las cuantizaciones estándar equivalentes y, segun las mediciones del autor, con mayor fidelidad al modelo original.

A diferencia de una conversión estándar, estas cuantizaciones usan una matriz de importancia (`imatrix`) propia generada a partir de los primeros 600 KB de WikiText, y seleccionan los formatos de cada fichero por medición sobre 120 conversaciones del modelo, no mediante reglas fijas. El resultado son tres variantes publicadas: `Q3_K_M`, `Q4_K_S` y `Q4_K_M`.

El repositorio tiene un tamaño total de 8,7 GB y el modelo base cuenta con 4.647.450.147 parámetros segun los metadatos del Hub. La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-E2B-it`; no se especifica el tipo de tronco en la información disponible) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub para el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE; la referencia a MoE en la model card aplica a `gemma-4-26B-A4B`) |
| Longitud de contexto | no disponible para el modelo base; los ficheros se miden con contexto de 8k tokens en los ejemplos de la tabla del autor |
| Tipos de cuantizacion | `Q3_K_M` (2,84 GB), `Q4_K_S` (2,45 GB), `Q4_K_M` (3,35 GB), con imatrix específica |
| Idiomas soportados | no disponible en los metadatos del Hub; la model card menciona preguntas "general knowledge in Spanish" en su evaluación, pero no declara lista de idiomas |
| Licencia | Apache 2.0 (con enlace a los términos de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF |
| Libreria | gguf |
| Pipeline | text-generation |
| Tamaño del repo | 8,7 GB |
| Conversacional | si (tag `conversational`, versión instruct `-it`) |
| Endpoints compatibles | si (tag `endpoints_compatible`) |
| Descargas | 1.918 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/gemma-4-E2B-it` (tipo de tronco, número de capas, dimensiones, mecanismo de atención ni datos de entrenamiento). Lo único documentado en el repositorio es que se trata de un modelo de la familia Gemma 4, que el modelo tiene 4.647.450.147 parámetros segun los metadatos del Hub y que el proceso de cuantización se ha realizado con una matriz de importancia derivada de los primeros 600 KB de WikiText.

El trabajo técnico destacado de este repositorio es de cuantización: cada fichero GGUF se construye eligiendo los formatos internos mediante medición de divergencia KL contra el modelo en BF16, usando 120 conversaciones generadas por el propio modelo (no vistas durante la selección de formatos) con ventanas de 512 tokens. La model card proporciona las cifras de fidelidad: `Q4_K_S` gnde (0,0556 de KL media, 93,4% de siguiente token igual) frente a `Q4_K_S` estándar (0,095, 91,3%); `Q3_K_M` gnde (0,0187, 96,1%) frente a `Q3_K_M` estándar (0,347, 83,2%); y `Q4_K_M` gnde (0,0088, 97,5%) frente a `Q4_K_M` estándar (0,084, 91,8%).

## Capacidades

- Generación de texto conversacional en modo instruct, con plantilla diálogo (tag `conversational`).
- Razonamiento de tipo "thinking": la model card menciona un modo de pensamiento configurable ("with thinking off" en su evaluación), lo que implica que el modelo puede activar o desactivar razonamiento extendido.
- Resolución de preguntas con respuesta verificable de aritmética y conocimiento general, evaluadas en 1.600 preguntas por el autor.
- Manejo de instrucciones: la evaluación incluye una categoría específica de "following instructions".
- Capacidad en español evaluada de forma parcial (categoría "general knowledge in Spanish" en el conjunto de 1.600 preguntas).
- No se documenta soporte explícito de tool calling, agentes multi-paso, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistente conversacional local en equipos de escritorio sin GPU: con `Q4_K_S` (2,45 GB y ~19 tokens/s en un i7-10700K de 8 hilos) el modelo puede mantener conversaciones multi-turno en CPU sin depender de servicios en la nube.
- Chat en tarjetas gráficas de gama de entrada (3-4 GB): el fichero `Q4_K_S` cabe en una GPU de 3 GB usando 1,6 GB de VRAM a 8k de contexto, y `Q4_K_M` en una GPU de 4 GB usando 2,2 GB de VRAM, lo que permite despliegues en portátiles y mini-PC con GPU dedicada.
- Evaluación de cuantizaciones y ablaciones de fidelidad: el repositorio publica divergencia KL y tasa de coincidencia de siguiente token frente a BF16 en formato tabular reproducible, útil para investigaciones sobre métodos de cuantización con imatrix.
- Clasificación o generación de respuestas cortas verificables (aritmética, preguntas factuales, seguimiento de instrucciones) en entornos de bajo presupuesto, donde la model card reporta un 75,8-76,1% de acierto en su conjunto de 1.600 preguntas.
- Integración embebida mediante llama.cpp o Ollama (`ollama run hf.co/goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), para prototipado rápido de aplicaciones de texto en local.
- Generación de texto en español a escala moderada: la model card declara una evaluación parcial en español, aunque no hay datos de calidad específicos publicados.
- Uso en pipelines que ya consumen GGUF con `endpoints_compatible`, permitiendo intercambiar cuantizaciones del mismo modelo sin cambiar el código de inferencia.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Publica, en cambio, dos evaluaciones propias de la cuantización:

Tasa de coincidencia de siguiente token y divergencia KL frente al modelo BF16, sobre 120 conversaciones propias con ventanas de 512 tokens:

| Fichero | Tamaño | KL media | Mismo siguiente token | Fichero estándar equivalente | Tamaño estándar | KL estándar | Coincidencia estándar |
|---|---|---|---|---|---|---|---|
| gnde `Q4_K_S` | 2,45 GB | 0,0556 | 93,4% | `Q4_K_S` | 3,37 GB | 0,095 | 91,3% |
| gnde `Q3_K_M` | 2,84 GB | 0,0187 | 96,1% | `Q3_K_M` | 3,20 GB | 0,347 | 83,2% |
| gnde `Q4_K_M` | 3,35 GB | 0,0088 | 97,5% | `Q4_K_M` | 3,43 GB | 0,084 | 91,8% |

Precisión en 1.600 preguntas con respuesta verificable (400 de aritmética, 400 de conocimiento general, 400 de conocimiento general en español y 400 de seguimiento de instrucciones), con el modo think desactivado:

| Fichero | Tamaño | Correctas |
|---|---|---|
| Original (BF16) | 9,31 GB | 75,8% |
| gnde `Q4_K_S` | 2,45 GB | 76,1% |
| gnde `Q3_K_M` | 2,84 GB | 76,0% |
| gnde `Q4_K_M` | 3,35 GB | 76,1% |

El autor advierte que diferencias menores de unos 2 puntos pueden deberse al azar y que las preguntas son cortas, por lo que no informan sobre conversaciones largas ni sobre calidad de redacción.

Rendimiento medido por el autor (generación de respuesta en llama.cpp, contexto 8k):

| Fichero | Tokens/s sin GPU (i7-10700K, 8 hilos) | Tokens/s con GPU (RTX 5060 Ti) | Memoria GPU a 8k de contexto |
|---|---|---|---|
| `Q3_K_M` | 16 | no disponible | no disponible |
| `Q4_K_S` | 19 | 203 | 1,6 GB (2,5 GB en tensrun) |
| `Q4_K_M` | 14 | 155 | 2,2 GB (2,5 GB en tensrun) |

## Requisitos de hardware

- VRAM estimada a 8k de contexto: 1,6 GB (`Q4_K_S`) y 2,2 GB (`Q4_K_M`) en llama.cpp, segun mediciones del autor. No se dan datos del fichero `Q3_K_M`.
- GPU mínima recomendada: 3 GB para `Q4_K_S`; 4 GB o más para `Q4_K_M`.
- Compatible con GPU de consumo de 3-4 GB (el autor cita mediciones sobre RTX 5060 Ti y recomienda hasta 16 GB para la familia Gemma 4 gnde completa).
- Inferencia en CPU: 14-19 tokens/s en un Intel i7-10700K con 8 hilos, sin GPU.
- Con GPU, el autor reporta 155 tokens/s (`Q4_K_M`) y 203 tokens/s (`Q4_K_S`) en RTX 5060 Ti.
- Opciones de despliegue: llama.cpp (`llama-server -hf goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`), LM Studio; el autor también publica su propio motor `tensrun` (https://github.com/goldnode/tensrun).
- Selección automática de fichero: los programas toman `Q4_K_M` por defecto; para `Q4_K_S` es necesario solicitarlo explicitamente con la etiqueta `:Q4_K_S`.
- El autor señala que en estos ficheros una parte importante (>1 GB) es una tabla de la que solo se lee una porción en cada token, por lo que el tamaño del fichero no predice la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad respecto al original | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 E2B it gnde `Q4_K_M` (esta ficha) | 4,65.000.000.000 aprox. (segun Hub) | no disponible; medido a 8k | GGUF | Apache 2.0 | 97,5% de siguiente token igual; 0,0088 KL | 1.918 descargas |
| Gemma 4 E2B it gnde `Q4_K_S` | mismo base | no disponible; medido a 8k | GGUF | Apache 2.0 | 93,4% de siguiente token igual; 0,0556 KL | publicado, 2,45 GB |
| Gemma 4 E2B it gnde `Q3_K_M` | mismo base | no disponible; medido a 8k | GGUF | Apache 2.0 | 96,1% de siguiente token igual; 0,0187 KL | publicado, 2,84 GB |
| Cuantizaciones GGUF estándar del mismo modelo base (`Q4_K_M`, `Q4_K_S`, `Q3_K_M`) | mismo base | mismo | GGUF | Apache 2.0 | 91,8% (`Q4_K_M`), 91,3% (`Q4_K_S`), 83,2% (`Q3_K_M`) | no publicadas en este repo; el autor indica que hay otros publicadores |
| Gemma 4 E4B it gnde (`Q4_K_M` / `IQ3_XXS`) | mayor que E2B (no disponible exacto) | no disponible | GGUF | Apache 2.0 | no disponible para E4B en esta fuente | repositorio hermano del mismo autor |
| Gemma 4 12B it gnde (`Q3_K_M` / `Q4_K_M`) | mayor que E2B (no disponible exacto) | no disponible | GGUF | Apache 2.0 | no disponible para 12B en esta fuente | repositorio hermano del mismo autor |
| Gemma 4 26B-A4B it gnde (MoE) | no disponible | no disponible | GGUF | Apache 2.0 | no disponible para 26B-A4B en esta fuente | repositorio hermano del mismo autor |

## Limitaciones y advertencias

- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni de calidad multilingüe publicados en la información disponible.
- La evaluación de cuantización del autor se limita a 120 conversaciones y 1.600 preguntas cortas; el propio autor indica que no dice nada sobre conversaciones largas ni calidad de redacción.
- La lista de idiomas soportados no está disponible en los metadatos del Hub; la única evidencia de cobertura en español es la categoría parcialmente evaluada en el conjunto del autor.
- No se documenta soporte de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad.
- Riesgo de alucinación inherente a modelos generativos; para preguntas factuales se recomienda validación externa. La precisión reportada es de ~76% en preguntas cortas verificables.
- Los ficheros están optimizados para GPU de 3-4 GB; en GPU superiores, el modelo base E2B puede ser menos capaz que E4B, 12B o 26B-A4B, del mismo autor, sin que se haya comparado aquí su calidad relativa.
- Licencia Apache 2.0 con enlace a los términos de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license). Antes de un uso comercial productivo conviene revisar el documento de licencia de Gemma 4 y no solo el campo `apache-2.0` del Hub.
- El repositorio tiene 0 likes y 1.918 descargas en la fecha de la última actualización; es un artefacto reciente con poca validación de la comunidad.
- El fichero `Q3_K_M` se publicó antes que `Q4_K_S` y el autor lo mantiene únicamente por compatibilidad.
- El repositorio no incluye el modelo original en BF16; la verificación de fidelidad depende de los números publicados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Motor tensrun (repositorio del autor): https://github.com/goldnode/tensrun
- Repositorio hermano E4B: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Repositorio hermano 12B: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Repositorio hermano 26B-A4B: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
