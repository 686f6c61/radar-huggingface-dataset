# abacusai/Qwen4-35B-A3B-Faithful-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-GGUF es la versión cuantizada en formato GGUF de Smaug-Qwen4-35B-A3B-Faithful, un modelo de tipo imagen-texto-a-texto derivado de Qwen/Qwen4-35B-A3B al que Abacus.AI ha fusionado en sus pesos un DIAL (Dynamic Inference-Time Activation Levels), un pequeño fichero de niveles de activación que modifica el comportamiento del modelo sin necesidad de un ajuste fino, un adaptador o un prompt de sistema. Lo distribuye abacusai y está pensado para su uso en llama.cpp, Ollama y LM Studio.

La propuesta de valor principal es la reducción de la tasa de alucinación medida con HHEM sobre el conjunto público de Vectara, que pasa del 5,49 % al 0,60 % con el modo de razonamiento desactivado (etiquetas think desactivadas). El repositorio incluye, además de los pesos cuantizados, una matriz de importancia (imatrix), un proyector multimodal para imágenes y dos cabezales de predicción multi-token (MTP) para decodificación especulativa.

Por arquitectura de nombres, el modelo sigue el patrón de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos, y el repositorio declara 55,5 mil millones de parámetros en los metadatos del Hub, una cifra que conviene contrastar antes de planificar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) segun la denominacion Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | ~35B segun nombre del modelo; 55.518.065.792 en metadatos del Hub (dato no coincidente, ver advertencias) |
| Parametros activos | ~3B segun nombre del modelo (MoE); no confirmado en informacion disponible |
| Longitud de contexto | 32.768 tokens en los ejemplos y mediciones de memoria de la model card; contexto nativo maximo no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; tambien ficheros F16 para proyector y MTP en Q4_K_M y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B ni sus datos de entrenamiento (tokens, composición del dataset, RLHF, DPO, etc.). La información disponible indica que Smaug-Qwen4-35B-A3B-Faithful se obtiene fusionando un DIAL en los pesos de Qwen/Qwen4-35B-A3B, sin ajuste fino ni adaptadores.

La innovación destacada, DIAL (Dynamic Inference-Time Activation Levels), consiste en un fichero reducido de niveles de activación que altera el comportamiento del modelo en tiempo de inferencia. Los GGUF se construyeron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, usando una matriz de importancia (imatrix.gguf incluida). El repositorio incorpora además un proyector multimodal (`mmproj`, F16, 0,90 GB) y cabezales de predicción multi-token (`mtp-`, 1,29 GB en Q4_K_M y 2,02 GB en Q8_0) que actúan como modelos borrador para decodificación especulativa con la opción `-md`. El modo de razonamiento (etiquetas think) desactivado es el ajuste con el que se obtuvieron las cifras principales.

## Capacidades

- Generación de texto conversacional y de tipo instructivo (etiqueta `conversational`).
- Entrada multimodal de imagen y texto a texto (pipeline `image-text-to-text`), mediante el proyector `mmproj` en F16.
- Modo de razonamiento activable o desactivable: se recomienda desactivar las etiquetas think (`enable_thinking: false`) para obtener la tasa de alucinación publicada.
- Inferencia con decodificación especulativa mediante los cabezales MTP incluidos.
- Compatible con endpoints (`endpoints_compatible`) y con plantilla de chat Jinja (`--jinja`).
- Soporte de llamadas a herramientas (tool calling): la model card indica que los ficheros fueron probados con una llamada a herramienta en llama-server.
- Capacidades multilingües: no disponibles (los idiomas no se detallan).

## Casos de uso

- Atención al cliente automatizada: el modelo admite conversaciones multi-turno con plantilla de chat Jinja y una ventana de hasta 32.768 tokens, lo que permite mantener historial de conversación y documentación de soporte en contexto.
- Generación de respuestas verificables con baja alucinación: su atractivo principal es la reducción de la tasa de alucinación HHEM del 5,49 % al 0,60 %, adecuado para resúmenes o QA sobre documentos donde la fidelidad factual es crítica.
- Análisis de imágenes y documentos escaneados: al cargar el proyector `--mmproj`, el modelo acepta imagen y texto, útil para extracción de información de capturas, recibos o formularios.
- Asistentes locales en equipos de sobremesa: la variante IQ4_XS ocupa 19,5 GiB de memoria de GPU a 32K de contexto, lo que permite ejecutarlo en una RTX 4090 de 24 GB con llama.cpp, Ollama o LM Studio.
- Pipelines de agentes con tool calling: el soporte verificado de llamadas a herramientas y la decodificación especulativa con MTP permiten integrarlo en flujos de agentes con latencia reducida.
- Comparación A/B de comportamiento sin reentrenamiento: el repositorio base sin DIAL (abacusai/Qwen4-35B-A3B-GGUF) permite evaluar el efecto de los niveles de activación manteniendo la misma cuantización.

## Benchmarks y rendimiento

| Benchmark | Smaug-Qwen4-35B-A3B-Faithful | Qwen4-35B-A3B (base) |
|---|---|---|
| HHEM hallucination rate (Vectara, conjunto público) | 0,60 % | 5,49 % |

Las cifras proceden de ejecuciones propias de Abacus.AI sobre los pesos bf16 del repositorio principal, no sobre los GGUF; la model card advierte de que los ficheros cuantizados pueden comportarse de forma ligeramente distinta. No se han publicado en la información disponible resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Memoria de GPU según cuantización, a 32.768 tokens de contexto, una ranura y todas las capas en GPU, sin proyector: IQ4_XS 19,5 GiB (31,02 GB de fichero), Q4_K_M 21,8 GiB (36,01 GB), Q5_K_M 25,0 GiB (40,84 GB), Q6_K 28,5 GiB (51,01 GB), Q8_0 36,2 GiB (59,40 GB).
- GPU recomendadas: una RTX 4090 de 24 GB puede ejecutar IQ4_XS y Q4_K_M a 32K de contexto; Q5_K_M, Q6_K y Q8_0 requieren GPU con 32 GB o más (por ejemplo, A100 40/80 GB, H100 o RTX A6000 en el rango inferior). Para Q8_0 en una sola tarjeta hacen falta al menos 40 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio, con plantilla Jinja y, opcionalmente, proyector multimodal y borrador MTP.
- Latencia y throughput: no disponibles; la model card solo indica que los cabezales MTP aceleran la decodificación con `-md`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-GGUF | ~35B (MoE ~3B activos, según nombre); 55,5B en metadatos | 32K (en ejemplos/mediciones) | HHEM 0,60 % | Apache 2.0 | GGUF en HF |
| abacusai/Qwen4-35B-A3B-GGUF (base sin DIAL) | Idénticos al anterior | Idéntico | HHEM 5,49 % (versión sin DIAL) | Apache 2.0 | GGUF en HF |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa documentada en la información proporcionada es la versión base sin DIAL, que sirve precisamente como referencia de comparación. No se dispone de datos de otros modelos de la misma categoría o tamaño.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque se reduce al 0,60 % en HHEM con el razonamiento desactivado, no es nulo; las cifras se midieron en bf16 y los GGUF pueden diferir.
- Discrepancia de parámetros: el nombre sugiere 35B totales y 3B activos, pero los metadatos del Hub declaran 55,5B; verificar antes de dimensionar hardware.
- Idiomas: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto: 32.768 tokens es la cifra usada en ejemplos y mediciones, pero no se especifica si es el máximo nativo.
- Licencia Apache 2.0, permisiva para uso comercial; consultar `LICENSE` y `NOTICE` del repositorio principal para avisos adicionales.
- El DIAL modifica el comportamiento del modelo; los resultados pueden variar según plantilla de chat y parámetros de muestreo (`--temp 0` y `enable_thinking: false` son los recomendados por el autor para las cifras publicadas).
- Los ficheros MTP son borradores para decodificación especulativa y no son modelos autónomos.

## Enlaces

- Modelo GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful-GGUF
- Modelo base (bf16): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Versión base sin DIAL: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Entrada de blog DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Colección DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abacus.AI: https://abacus.ai/
