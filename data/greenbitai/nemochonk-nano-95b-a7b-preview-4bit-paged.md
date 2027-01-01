# GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged

## Resumen

NemoChonk-Nano-95B-A7B-Preview-4bit-paged es una distribucion cuantizada a 4 bits y con paginacion de expertos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano, version Preview), publicada por GreenBitAI el 24 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) de 95B parametros con 7B activos, disenado para ejecutarse en Apple silicon y en el NVIDIA DGX Spark mediante el runtime gbx_lm, que no requiere instalar dependencias con pip.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en memoria limitada: los expertos enrutados permanecen en Mistral MXFP4 sin recuantizar, el resto del tronco se almacena en 8 bits y la torre de vision en BF16. La paginacion de expertos permita que incluso una maquina con 24 GB ejecute el modelo completo sacrificando velocidad, no calidad.

Es relevante porque demuestra un enfoque de cuantizacion y empaquetado alternativo a GGUF y a las cuantizaciones estandar de llama.cpp, orientado especificamente a arquitecturas MoE con decodificacion especulativa (cabeza MTP) y a hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Mistral Large 5 / Mistral 5 Nano, con 40 capas, atencion dispersa y torre de vision |
| Parametros totales | 95B (95.000 millones, segun la nomenclatura del modelo) |
| Parametros activos | 7B (7.000 millones, segun la nomenclatura del modelo) |
| Longitud de contexto | Hasta 128.000 tokens (estado de 1,3 GB segun la model card) |
| Tipos de cuantizacion | 4 bits (MXFP4) en expertos enrutados; 8 bits en proyecciones, embeddings y salida; BF16 en torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (modificada de MIT) |
| Formato de pesos | Safetensors (model-*.safetensors, mtp.safetensors, mtp_shortlist.safetensors, visual.safetensors) y contenedor binario propietario experts.bin |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) con 40 capas, de las cuales 32 mantienen un estado de tamano fijo y 8, junto con la cabeza de borrador MTP, consumen 1,2 KB por token (128.000 tokens ocupan 1,3 GB). Los expertos enrutados utilizan los pesos MXFP4 originales de Mistral sin recuantizar, mientras que el tronco combina pesos en FP8 y 8 bits y la torre de vision opera en BF16.

La distribucion incorpora la cabeza de borrador MTP de Mistral (mtp.safetensors, 1,79 GB) para decodificacion especulativa, acompanada de un fichero mtp_shortlist.safetensors (10 MB) generado por GreenBitAI que acelera la cabeza de borrador sin alterar las respuestas. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, del cual esta version es una cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento obligatorio (etiquetas think internas), regulable mediante reasoning_effort en tres niveles: low, high (por defecto) y max; no es posible desactivarlo.
- Generacion de codigo y tareas matematicas, con espacio reservado para razonamiento de miles de tokens en tareas de programacion.
- Capacidades de vision: pipeline image-text-to-text con torre de vision en BF16 (visual.safetensors, 3,34 GB).
- Conversacion multiturno con contexto largo de hasta 128.000 tokens.
- Servidor compatible con la API de OpenAI, expuesto por defecto en el puerto 11688.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).

## Casos de uso

- Inferencia local en Apple silicon: el modelo se ejecuta en Mac con 24 a 96 GB de RAM mediante gbx_lm, generando hasta 168 tokens por segundo en un M3 Ultra con 96 GB o mas, lo que resulta adecuado para entornos de desarrollo sin GPU dedicada.
- Asistentes de programacion con razonamiento: el modo de pensamiento obligatorio y el contexto de 128.000 tokens permiten analizar repositorios completos y tareas de codigo complejas, dejando espacio para miles de tokens de razonamiento.
- Analisis de documentos e imagenes: las capacidades image-text-to-text permiten procesar capturas, diagramas o documentos escaneados junto con texto en el mismo flujo de conversacion.
- Prototipado de aplicaciones conversacionales: el servidor compatible con la API de OpenAI en el puerto 11688 permite integrar el modelo en clientes existentes sin adaptadores.
- Despliegue en NVIDIA DGX Spark: el runtime gbx_lm soporta GB10 con CUDA 13, ofreciendo una alternativa a los despliegues tradicionales en servidor para equipos de investigacion.
- Exploracion de decodificacion especulativa en MoE: la cabeza MTP y el fichero shortlist permiten evaluar tecnicas de aceleracion de borrador en modelos de mezcla de expertos cuantizados.
- Evaluacion de cuantizacion MXFP4 en produccion: servir el modelo con presupuesto de memoria variable (de 15 a 59 GB) permite medir el impacto del paginado de expertos en latencia y throughput antes de adoptar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si incluye mediciones de rendimiento relativo al hardware (Mac Studio M3 Ultra, 819 GB/s de ancho de banda, gbx_lm v0.8.14): en los distintos tamanos de memoria, el modelo consume entre 15 GB y 59 GB, genera entre 13 y 168 tokens por segundo, lee prompts de 8.000 tokens a entre 1.040 y 1.780 tokens por segundo y produce el primer token tras un prompt de 1.000 tokens en entre 4,7 y 0,6 segundos.

## Requisitos de hardware

- VRAM/RAM estimada: entre 15 GB (en Mac de 24 GB) y 59 GB (modelo completo en memoria en equipos de 96 GB o mas); el repo completo ocupa 58,4 GB.
- GPU recomendadas: Apple silicon (arm64) con chip M3 Ultra para el rendimiento de referencia; NVIDIA DGX Spark (GB10) como unica plataforma Linux soportada.
- Cabe en consumer GPU: en Mac de 24, 32, 36, 48 y 64 GB se ejecuta de forma parcial mediante paginacion; en Mac de 16 GB funciona pero con rendimiento muy bajo.
- Opciones de despliegue: exclusivamente gbx_lm v0.8.13 o superior (binario firmado, sin instalacion mediante pip). Los contenedores no son compatibles con mlx-lm; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13 tokens/s en Mac de 24 GB, 62 tokens/s en 48 GB, 118 tokens/s en 64 GB y 168 tokens/s con el modelo completo en memoria en 96 GB o mas; primer token entre 4,7 s y 0,6 s segun memoria y longitud del prompt.
- Requisitos de sistema: macOS 15.0 o superior; en Linux, arm64 con glibc 2.39, DGX OS/Ubuntu 24.04 y driver NVIDIA con soporte CUDA 13 (sin toolkit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged (este modelo) | 95B totales, 7B activos | Hasta 128.000 tokens | 4 bits MXFP4 en expertos, 8 bits en tronco, BF16 en vision | Mistral 5 Ecosystem Open-Weight License | gbx_lm (Apple silicon y DGX Spark) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | No disponible | No disponible (modelo base) | Mistral 5 Ecosystem Open-Weight License | No disponible |
| Otros modelos MoE de tamano y contexto comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmark para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo siempre razona antes de responder: no existe modo sin pensamiento, y una solicitud que intente desactivarlo recibe el nivel low. Las preguntas simples consumen cientos de tokens de razonamiento y las tareas de codigo, miles, lo que impacta en coste y latencia.
- Restricciones de licencia: quien ofrezca el modelo como servicio (por ejemplo, API alojada) o cuya facturacion con sus afiliadas supere 1.000 millones de dolares en doce meses necesita una licencia separada de Mistral. El aviso "2026 - Mistral" y el texto de la licencia deben acompanar a cada copia.
- El runtime gbx_lm tiene su propia licencia, distinta de la del modelo.
- Compatibilidad muy restringida: los contenedores no son legibles por mlx-lm y las plataformas soportadas se limitan a Apple silicon y NVIDIA DGX Spark; otras maquinas Linux no estan soportadas todavia.
- En Mac de 16 GB el modelo funciona pero lentamente, y con 24 GB el rendimiento cae a 13 tokens/s, insuficiente para muchos flujos interactivos.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni benchmarks que permitan cuantificar el riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados no documentados; no se recomienda asumir buen rendimiento multilingue sin evaluacion previa.
- El recuento de parametros de la model card es sin verificar, y la cuantizacion mixta (MXFP4, 8 bits, BF16) implica que el comportamiento puede diferir ligeramente del modelo base.
- La version es Preview y el numero de descargas (70) indica una adopcion temprana; debe tratarse como no lista para produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Releases de gbx_lm: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia (LICENSE.md en el repo): https://huggingface.co/GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged/blob/main/LICENSE.md
