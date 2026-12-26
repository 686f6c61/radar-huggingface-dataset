# GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged

## Resumen

NemoChonk-Nano-95B-A7B-Preview-4bit-paged es una distribucion cuantizada a 4 bits y con paginacion de expertos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano, Preview), publicada por GreenBitAI. Se trata de un modelo de mezcla de expertos (MoE) multimodal con entrada de imagen y texto, orientado a inferencia local en Apple silicon y en NVIDIA DGX Spark mediante el runtime gbx_lm.

Su particularidad es que los expertos enrutados conservan los pesos MXFP4 originales de Mistral sin recuantizar, mientras que las proyecciones FP8 del modelo base se mantienen tal cual, las demas proyecciones, el embedding y la cabeza de salida se almacenan en 8 bits y la torre de vision permanece en BF16. Los expertos viven en un contenedor aparte (experts.bin) que el runtime pagina desde SSD bajo demanda, de modo que el modelo puede ejecutarse en maquinas con entre 24 y 64 GB de memoria a costa de velocidad, no de calidad.

Es relevante porque demuestra una via practica para desplegar un modelo MoE de gran tamano (repo de 58,4 GB) en hardware de consumo y estaciones de trabajo compactas, con un servidor compatible con la API de OpenAI incluido en el propio binario y paging automatico decidido por el runtime segun la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), segun tags mistral_large5 y mixture-of-experts; detalles internos no disponibles |
| Parametros totales | No disponible (el ID sugiere 95B y 7B activos, pero no se ha verificado) |
| Parametros activos | No disponible (el ID sugiere A7B, sin verificar) |
| Longitud de contexto | 128.000 tokens citados en la model card para el calculo de estado (no se declara un limite maximo oficial) |
| Tipos de cuantizacion | 4 bits MXFP4 en expertos enrutados (originales de Mistral), 8 bits en otras proyecciones, embedding y cabeza de salida, FP8 en atencion dispersa y feed-forward denso/compartido, BF16 en torre de vision |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | safetensors (model-*.safetensors, mtp.safetensors, mtp_shortlist.safetensors, visual.safetensors) y experts.bin; requerido runtime gbx_lm v0.8.13 o superior, no compatible con mlx-lm |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE con 40 capas y 512 expertos por capa, de los cuales un token activa 10. Los expertos enrutados se conservan en los pesos MXFP4 originales de Mistral, sin recuantizacion; las proyecciones que Mistral sirve en FP8 (atencion dispersa y feed-forward denso y compartido) se copian exactamente; el resto de proyecciones, el embedding y la cabeza de salida van en 8 bits; y la torre de vision permanece en BF16. El modelo incluye una cabeza de borrador (draft head) de Mistral para decodificacion especulativa, acompanada de un fichero mtp_shortlist.safetensors de 10 MB que acelera el borrador sin alterar las respuestas.

En cuanto a la gestion de memoria, 32 de las 40 capas mantienen un estado de tamano fijo y las 8 restantes, junto con la cabeza de borrador, consumen 1,2 KB por token, de modo que 128.000 tokens ocupan 1,3 GB. El runtime gbx_lm mantiene en memoria los expertos en uso y lee el resto desde SSD durante la ejecucion en GPU, con un coste de aproximadamente un milisegundo por lectura. La distribucion de datos de entrenamiento, el numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada; el modelo siempre razona antes de responder, con niveles de esfuerzo low, high (por defecto) y max.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento obligatorio (etiquetas think), regulable mediante reasoning_effort (low, high o max).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Decodificacion especulativa mediante la cabeza de borrador de Mistral y la lista corta propia de GreenBitAI.
- Conversaciones multi-turno con contexto largo: 128.000 tokens ocupan 1,3 GB de estado.
- Servidor compatible con la API de OpenAI integrado en el binario gbx_lm (puerto 11688 por defecto).
- Ejecucion en Apple silicon (macOS 15.0 o superior, arm64) y en NVIDIA DGX Spark (GB10, arm64, CUDA 13).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con gbx_lm en un Mac de 48 o 64 GB permite un asistente conversacional privado con 62-120 tokens por segundo de escritura y lectura de prompts a 1.660-1.770 tokens por segundo, sin dependencia de la nube.
- Analisis de documentos e imagenes en estacion de trabajo: el pipeline image-text-to-text y el contexto de 128.000 tokens permiten procesar capturas, diagramas o paginas escaneadas junto a texto largo en un DGX Spark o un Mac de 96 GB.
- Prototipado de aplicaciones con API compatible con OpenAI: el servidor en el puerto 11688 acepta peticiones /v1/chat/completions, por lo que se puede integrar con clientes existentes sin adaptar codigo.
- Razonamiento con presupuesto de computo ajustable: los niveles low, high y max permiten equilibrar latencia y profundidad de razonamiento segun la tarea, por ejemplo preguntas simples en low y analisis complejos en max.
- Despliegue en hardware de memoria limitada: en maquinas de 24-36 GB el paging de expertos desde SSD mantiene la calidad de respuesta a costa de velocidad (12-33 tokens por segundo), util para entornos de desarrollo o demostraciones.
- Evaluacion e investigacion de tecnicas de paging de expertos: el contenedor separado experts.bin y el runtime gbx_lm sirven como banco de pruebas reproducible para estudiar el compromiso entre memoria y rendimiento en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las mediciones del autor en un Mac Studio M3 Ultra (819 GB/s de memoria, 6,7 GB/s de SSD), con expertos en frio y mediana de nueve preguntas cortas en effort low:

| Memoria del Mac | Memoria maxima usada | Escritura (tokens/s) | Lectura de prompt de 8.000 tokens (tokens/s) | Primer token tras prompt de 1.000 tokens |
|---|---|---|---|---|
| 24 GB | 15 GB | 12 | 1.110 | 4,5 s |
| 32 GB | 20 GB | 20 | 1.190 | 4,2 s |
| 36 GB | 25 GB | 33 | 1.450 | 2,9 s |
| 48 GB | 34 GB | 62 | 1.660 | 1,6 s |
| 64 GB | 44 GB | 120 | 1.770 | 0,8 s |
| 96 GB o mas (todo en memoria) | 59 GB | 168 | 1.810 | 0,6 s |

El autor advierte que un chip Max rinde entre la mitad y tres cuartas partes y un Pro entre una quinta y una tercera parte de estas cifras por su menor ancho de banda de memoria.

## Requisitos de hardware

- Repo de 58,4 GB; el autor indica 59 GB para tener el modelo completo en memoria (Mac de 96 GB o mas).
- Mac: macOS 15.0 o superior, Apple silicon (arm64), sin Python (el binario es autocontenido). En 24-64 GB los expertos se leen desde SSD; el build se optimizo para 64 GB; en 16 GB funciona pero lentamente.
- Linux: exclusivamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), driver con soporte CUDA 13, sin necesidad de toolkit CUDA. Otras maquinas Linux no estan soportadas.
- No se menciona soporte para GPUs consumer NVIDIA (RTX 4090 y similares) ni para A100/H100.
- Despliegue: unicamente mediante gbx_lm v0.8.13 o superior (binario firmado, sin pip install); el formato no lo lee mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla del autor (ver seccion de benchmarks); cada lectura de experto desde SSD cuesta aproximadamente 1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged | No verificado (ID sugiere 95B totales, 7B activos) | 128.000 tokens citados | 12-168 tokens/s segun memoria (M3 Ultra, effort low) | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime gbx_lm |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de datos sobre otras alternativas comparables de la misma categoria, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Licencia: quien ofrezca el modelo como servicio a terceros (por ejemplo, una API alojada) o tenga ingresos, junto con sus afiliadas, superiores a 1.000 millones de dolares en doce meses necesita una licencia adicional de Mistral. El aviso "2026 - Mistral" y el texto de la licencia deben acompanar a cada copia. La licencia de gbx_lm es distinta de la de los pesos.
- El modelo siempre piensa antes de responder: no existe modo desactivado y una peticion que lo desactive recibe effort low. Hay que reservar tokens para el razonamiento (varios cientos en low para una pregunta simple).
- Compatibilidad restringida: solo funciona con gbx_lm v0.8.13 o superior; los contenedores no los lee mlx-lm ni otros runtimes habituales.
- Plataformas soportadas muy limitadas: Apple silicon y NVIDIA DGX Spark; no hay soporte documentado para GPUs NVIDIA de datacenter o consumer.
- En configuraciones de 24-36 GB la velocidad de escritura cae a 12-33 tokens/s por el paging desde SSD, lo que puede ser insuficiente para aplicaciones interactivas.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Modelo en estado Preview y con 0 descargas y 0 likes en el momento de la consulta; conviene validar calidad y estabilidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Releases de gbx_lm: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz (y gbx_lm-linux-arm64.tar.gz para DGX Spark)
- Repositorio gbx-lm: https://github.com/GreenBitAI/gbx-lm
