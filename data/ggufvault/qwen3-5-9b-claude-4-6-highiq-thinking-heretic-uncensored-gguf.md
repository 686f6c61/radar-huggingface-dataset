# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF

## Resumen

`ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF` es una redistribucion en formato GGUF de un ajuste fino de la familia Qwen3.5 de 9B, orientado a escritura creativa y generacion de ficcion, con capacidad multimodal de imagen-a-texto. El modelo original lo publica DavidAU sobre el linaje `trohrbaugh/Qwen3.5-9B-heretic-v2`; ggufvault se limita a cuantizarlo con llama.cpp en cuatro niveles estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal `mmproj`.

El peso total declarado en los metadatos del Hub es de 8.953.803.264 parametros (unos 8,95B), aunque la model card indica 9,41B; el repositorio ocupa 32,0 GB porque agrupa todas las variantes de cuantizacion y el proyector de vision. La arquitectura declarada es `Qwen3_5ForConditionalGeneration` y el pipeline es `image-text-to-text`, con plantilla de chat ChatML compatible con modo thinking y con llamadas a herramientas.

Su relevancia practica es que permite ejecutar un modelo de ~9B con vision y razonamiento en hardware de consumo mediante Ollama, llama.cpp o LM Studio, con licencia Apache 2.0. El ajuste fino incorpora modificaciones de "descensurado" (heretic/uncensored) que eliminan parte de las restricciones de contenido del modelo base, algo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision `mmproj`) |
| Parametros totales | 8,95B segun metadatos del Hub; la model card declara 9,41B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estatico: Q8_0, Q6_K, Q5_K_M, Q4_K_M; variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M y otras) en repositorio separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors en el modelo base; incluye `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal de la familia Qwen3.5, empaquetado bajo `Qwen3_5ForConditionalGeneration`. Incorpora un codificador de vision y un proyector (`mmproj`) que inserta tokens de imagen y video en la secuencia mediante los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`, tal como refleja la plantilla Jinja2 incluida en el GGUF. La plantilla es ChatML con soporte de modo thinking (etiquetas think) y de llamadas a herramientas mediante bloques `<tool_call>` con nombre y argumentos en JSON.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset del ajuste fino original ni sobre el uso de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: ggufvault usa un corpus de calibracion propio llamado `bartowski_v6` (mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento) que combina `calibration_datav5.txt` de bartowski con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 fragmentos de 512 tokens (~20.480 tokens de calibracion). Las variantes iMatrix ponderadas se publican por separado en el repositorio `-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think) y cadenas de pensamiento, heredado del ajuste "HighIQ-THINKING".
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas y relatos, segun las etiquetas del repositorio.
- Comprension de imagen y video (pipeline `image-text-to-text`) mediante el proyector `mmproj`.
- Soporte de tool calling / function calling con JSON estructurado en bloques `<tool_call>`.
- Capacidad bilingue en ingles y chino.
- Ajuste fino con sesgo "uncensored/heretic": menor rechazo de contenidos que el modelo base.

## Casos de uso

- Escritura de ficcion asistida: continuacion de escenas y generacion de subtramas coherentes en novelas o guiones, aprovechando el ajuste especifico en `scene continue`, `plot generation` y `story generation`.
- Chat conversacional local: despliegue en Ollama o LM Studio para asistentes personales sin envio de datos a la nube, con soporte de multi-turno y modo thinking para respuestas razonadas.
- Agentes con herramientas: integracion en flujos que requieren function calling en JSON, por ejemplo orquestacion de consultas a APIs o ejecucion de tareas encadenadas.
- Analisis de imagenes en local: descripcion, extraccion de texto o interpretacion de capturas y fotografias usando `mmproj` en llama.cpp, sin depender de servicios externos.
- Generacion y revision de codigo en entornos privados: el modelo soporta plantilla de chat con herramientas y fue calibrado con datos de codigo Python, lo que permite usarlo en editores locales o pipelines de asistencia.
- Prototipado de chatbots bilingues en ingles y chino: aplicaciones de atencion al cliente o soporte tecnico para mercados angloparlantes y sinofonos con un unico modelo.
- Investigacion sobre ajustes "heretic/uncensored": estudio de hasta que punto se pueden reducir rechazos manteniendo calidad de razonamiento, comparando cuantizaciones Q4_K_M frente a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparativas con otros modelos. Tampoco se documentan mediciones de perplexity de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada: con cuantizacion Q4_K_M un modelo de ~9B ocupa en torno a 5-6 GB de memoria para los pesos; Q5_K_M ronda 6-7 GB, Q6_K unos 7-8 GB y Q8_0 cerca de 9-10 GB. A esta cifra hay que sumar el proyector `mmproj` y la cache KV, cuyo tamano depende del contexto no documentado.
- GPU recomendadas: RTX 4090 (24 GB) permite Q8_0 con margen sobrado; RTX 3080/4070 (10-12 GB) soportan Q5_K_M o Q6_K; GPUs de 8 GB pueden usar Q4_K_M con contexto corto.
- Cabe en GPU de consumo: si, desde Q4_K_M en tarjetas de 8 GB en adelante.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la propia model card. Las variantes iQuant requieren versiones recientes de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF de Qwen3.5-9B heretic) | ~8,95B (metadatos) / 9,41B (card) | No disponible | en, zh | Apache 2.0 | Multimodal, uncensored, thinking, tool calling |
| Modelo base Qwen3.5-9B original | Familia Qwen3.5 de 9B | No disponible | en, zh | Apache 2.0 | Sin ajuste heretic; disponibilidad no verificada en esta ficha |
| `trohrbaugh/Qwen3.5-9B-heretic-v2` | 9B | No disponible | en, zh | No disponible | Linaje intermedio sin el ajuste HighIQ de DavidAU |
| `DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED` | 9B | No disponible | en, zh | Apache 2.0 | Modelo base en safetensors del que procede esta cuantizacion |

No se dispone de datos de rendimiento que permitan comparar numericamente con alternativas como Gemma o Llama de tamano equivalente.

## Limitaciones y advertencias

- El ajuste "uncensored/heretic" reduce los mecanismos de rechazo del modelo base; en produccion puede generar contenido sensible, conflictivo o legalmente arriesgado, por lo que conviene anadir filtros propios.
- Riesgo de alucinacion estandar en modelos de ~9B; el modo thinking no elimina esta posibilidad.
- Solo se declaran soporte para ingles y chino; no hay garantia de calidad en castellano.
- La longitud de contexto no esta documentada, lo que limita planificar despliegues con ventanas amplias.
- Existe una discrepancia en el numero de parametros (8,95B en metadatos frente a 9,41B en la model card); conviene verificar al planificar memoria.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de calidad respecto a Q8_0; no hay mediciones publicadas de esa perdida.
- El nombre comercial ("Claude-4.6") no implica relacion alguna con Anthropic: es una etiqueta del autor del ajuste.
- La licencia Apache 2.0 del repositorio GGUF cubre la redistribucion, pero conviene revisar las condiciones del modelo base y del ajuste original antes de uso comercial.
- La model card esta truncada en la informacion disponible, por lo que faltan detalles de uso y limitaciones declaradas por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
