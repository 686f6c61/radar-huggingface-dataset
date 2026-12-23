# nbKPS/gpt-oss-20b-Loomed-GGUF

## Resumen

gpt-oss-20b-Loomed-GGUF es una derivacion independiente del modelo abierto openai/gpt-oss-20b, publicada por nbKPS (Kith Precision Services) bajo licencia Apache 2.0. Se distribuye en formato GGUF en dos variantes: una version completa en MXFP4 (11,536 GiB) y una version compacta con cuantizacion mixta IQ2_XS/IQ3_XXS (8,724 GiB, un 24,4 % mas pequena). El modelo conserva intactos los 144 tensores de expertos enrutados, el cabezal de salida, los embeddings, los routers y las normas del modelo original; las modificaciones se concentran en adaptadores de salida de atencion horneados en F32 en las capas 16 a 23 y en un sidecar de bucle (loop sidecar) de 45,18 MiB que repite las capas 10 a 13 dos o tres veces de forma condicionada.

La propuesta tecnica es un transformer con arquitectura de mezcla de expertos (MoE) heredada de gpt-oss-20b, con 21.976.440.384 parametros totales segun los metadatos del Hub, y un mecanismo de "loop transformer" que incrementa el computo por token sin aumentar el numero de parametros almacenados. El modelo esta orientado a codigo en ingles, ingenieria de software, matematicas y razonamiento, y a flujos de tool calling y agentes. Su relevancia actual radica en que permite ejecutar un modelo de 20B en GPU de consumo y en hardware variado (Metal, CUDA, Vulkan, ROCm, CPU) gracias a las cuantizaciones de 2 y 3 bits, a costa de requerir un parche especifico de llama.cpp para cargar los expertos con relleno de ceros.

Es importante senalar que se trata de un finetune no oficial: no esta hecho ni respaldado por OpenAI, y el modelo mantiene la identidad base de ChatGPT salvo que se sobrescriba mediante `model_identity` en el template de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con loop transformer (repeticion condicionada de capas 10-13) y adaptadores de atencion en capas 16-23 |
| Parametros totales | 21.976.440.384 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en la arquitectura base; probado hasta 32.768 tokens por el autor |
| Tipos de cuantizacion | MXFP4 (completa) e IQ2_XS/IQ3_XXS con atencion y embeddings en Q8_0 y adaptadores en F32 (compacta) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con sidecar `loop-gated-10-14.gguf` y template `chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer con mezcla de expertos enrutados. Sobre esa base, el autor horneo dos adaptadores de salida de atencion a precision F32 completa (escala 1.0): un adaptador general de codigo y razonamiento en `blk.20-23.attn_output` y un adaptador de alineacion de registros en `blk.16-19.attn_output`. Posteriormente entreno un sidecar de bucle condicionado de 45,18 MiB que contiene las capas 10 a 13 y las ejecuta dos o tres veces en total, de modo que el modelo "piensa" algo mas por token. Los 144 tensores de expertos enrutados (pesos y sesgos en las 24 capas), el cabezal de salida, los embeddings, los routers, las normas y el vocabulario son identicos byte a byte al modelo original.

La variante compacta se construyo desde la MXFP4 mediante una matriz de importancia de dos caras (turnos Harmony multinivel generados por el modelo mezclados con texto general, sin expertos muertos). Las cuatro capas recurrentes del bucle (10-13) mantienen sus expertos enrutados en MXFP4 para que el sidecar se aplique sin reentrenamiento; las otras 20 capas comprimen los expertos a IQ2_XS (gate/up) e IQ3_XXS (down) con relleno de ceros en las filas de entrada de 2880 a 3072. La atencion, los embeddings y los pesos de salida permanecen en Q8_0. No se realizo ablacion de rechazos ni "uncensoring": el comportamiento de seguridad original se mantiene (5/5 rechazos ante prompts de dano grave, 3/3 respuestas limpias ante prompts benignos). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con enfasis en codigo y ingenieria de software.
- Razonamiento matematico y resolucion de problemas multi-paso.
- Tool calling y function calling con esquemas JSON estandar, gracias al template Harmony incluido.
- Flujos agenticos y razonamiento multi-paso, reforzados por el mecanismo de bucle condicionado.
- Modo de pensamiento extendido por repeticion de capas (2 o 3 pasadas configurables con `--passes`).
- Soporte de mensajes `system` y `developer` diferenciados, con preservacion de instrucciones intermedias.
- Renderizado de salidas de herramientas en cadena sin doble escapado de comillas JSON.
- Capacidad multilingue limitada al ingles segun la model card.
- No soporta vision, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en ingles con calidad de 20B en cuantizacion de 2-3 bits, adecuado para entornos sin acceso a API y con GPU de consumo.
- Integracion en pipelines de CI/CD: el soporte de tool calling con esquemas JSON permite invocar linters, ejecutar tests o consultar APIs desde un agente controlado por el modelo.
- Agentes autonomos de varios pasos: el sidecar de bucle condicionado incrementa el razonamiento por token, util en tareas que requieren planificacion intermedia como refactorizaciones o depuracion guiada.
- Atencion al cliente tecnica en ingles: el template Harmony preserva instrucciones `system` y `developer` a lo largo de la conversacion, lo que facilita mantener politicas y contexto en dialogos multi-turno.
- Analisis y resolucion de problemas matematicos: el modelo base esta orientado a razonamiento y matematicas, y la repeticion de capas mejora la profundidad de la cadena de razonamiento.
- Despliegue en hardware heterogeneo: la variante compacta de 8,724 GiB permite servir el modelo en equipos con 12-16 GB de VRAM o en CPU mediante llama.cpp parcheado, con soporte para Metal, CUDA, Vulkan y ROCm.
- Evaluacion de tecnicas de loop transformer: util para investigadores que quieran estudiar el efecto de repetir capas intermedias sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GiB para la variante MXFP4 completa y 8,7 GiB para la compacta IQ2_XS/IQ3_XXS, mas el sidecar de 45,18 MiB y la cache KV.
- Cache KV: el autor recomienda FP16 para modelos de 20B; la cuantizacion a 4 bits degrada la calidad de codigo. En llama.cpp se sugiere Q8_0 o FP16.
- GPU recomendadas: el autor menciona ejecucion nativa en AMD Strix Halo (kernel `catalyst_hearth_gfx1151.hsaco`) mediante Annul v6; el parche de llama.cpp soporta Metal, CUDA, Vulkan, ROCm y CPU.
- GPU de consumo: la variante compacta cabe en GPUs con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080); la MXFP4 requiere 16 GB o mas (RTX 4080 16 GB, RTX 4090) para dejar margen a la cache KV.
- Opciones de despliegue: Annul v6 (servidor del autor, Apache 2.0, con soporte nativo de `--loop-sidecar`), llama.cpp con el parche `patches/gpt-oss-pad-loop-b13042.patch` sobre el tag `b13042` (multipasada) o llama.cpp estandar (una sola pasada, solo para la variante MXFP4).
- Latencia y throughput: no disponibles; el autor indica que `--passes 2` prioriza rendimiento frente a `--passes 3`, que es el modo de calidad recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gpt-oss-20b-Loomed (este) | 21,98B | 131K (probado 32K) | Apache 2.0 | GGUF (MXFP4 / IQ2_XS-IQ3_XXS) | Loop sidecar y adaptadores de atencion; requiere parche de llama.cpp para la variante compacta |
| openai/gpt-oss-20b | 21B aprox. | 131K | Apache 2.0 | safetensors, GGUF | Modelo base oficial; sin loop sidecar ni adaptadores |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Menor tamano, contexto similar, licencia con restricciones comerciales |
| Qwen2.5-Coder 14B | 14B | 32K | Apache 2.0 | safetensors, GGUF | Especializado en codigo, sin mecanismo de bucle |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision, audio ni otras modalidades.
- Idioma: el modelo esta etiquetado unicamente como ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la arquitectura soporta 131K tokens, pero el autor solo ha probado hasta 32K.
- Cuantizacion de cache KV: la cuantizacion a 4 bits degrada la calidad de codigo en modelos de 20B; usar FP16 o Q8_0.
- Compatibilidad: la variante compacta IQ2_XS/IQ3_XXS no carga en llama.cpp estandar por el relleno de ceros de 3072 columnas; requiere el parche incluido sobre el tag `b13042`.
- Identidad: el modelo se presenta como ChatGPT salvo que se sobrescriba `model_identity`; puede generar confusion en produccion si no se configura.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no cuenta con respaldo de OpenAI y es un derivado independiente.
- Seguridad: no se realizo ablacion de rechazos; el comportamiento de seguridad del modelo base se mantiene, pero no hay evaluaciones exhaustivas publicadas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; se aplican las limitaciones tipicas de modelos de 20B en cuantizaciones de baja precision.
- Sidecar de bucle: el modo de calidad (`--passes 3`) aumenta la latencia frente a `--passes 2`; no hay datos de throughput publicados.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/gpt-oss-20b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Servidor Annul (Kith Precision Services): https://github.com/Kith-Precision-Services/annul
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
