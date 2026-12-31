# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Q2 es una cuantizacion comunitaria del modelo Mistral 5 Nano Preview en su version Native, publicada por el usuario HCHs. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, que el autor redistribuye en un formato propietario denominado DT (doit) con cuantizacion de 2 bits efectivos por peso principal enrutado. El modelo base es un checkpoint de Mistral, y esta version solo recuantiza las matrices W1 y W2 de las 14.336 FFN enrutadas principales, sin ningun ajuste fino posterior.

La relevancia de esta ficha reside en que reduce el peso completo del modelo a 41,879 GB, lo que permite ejecutar un MoE de 95B en hardware con VRAM muy limitada, a costa de depender de un motor de inferencia especifico (doit) y de un entorno ROCm con HIP RTC. La cuantizacion emplea un selector de vectores de magnitud de cuatro elementos, con IDs de 7 bits para W1 y 3 bits para W2, y comprime los escalados E8M0 originales de forma sin perdida a un flujo de codigos de 2 bits con excepciones.

El modelo incluye un encoder de vision nativo cargado bajo demanda, expertos draft MXFP4 para decodificacion especulativa (MTP) y soporte de cache KV configurable en BF16, FP8 E4M3FN y FP4 E2M1. No se han publicado datos de idiomas soportados ni resultados de benchmarks para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con encoder de vision y cabezas MTP para decodificacion especulativa |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (2,347 bits por peso principal enrutado incluyendo escalados); expertos draft en MXFP4; caches KV en BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | archivos `.dt` propietarios del motor doit (`nano-core.dt`, `nano-experts.dt`, `nano-vision.dt`); no son safetensors ni GGUF |

Otros datos tecnicos: el repositorio ocupa 41,9 GB; la cuantizacion afecta a 14.336 FFN enrutadas principales (W1 con IDs de vector de 7 bits, W2 con IDs de 3 bits); los 512 expertos MTP conservan sus bytes MXFP4 originales; el nucleo (expertos compartidos, atencion, enrutamiento, pesos MTP comunes y tokenizador) y la vision son identicos byte a byte a la version Native.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 95B de parametros totales y 7B activos por token, lo que lo situa en la categoria de modelos dispersos de gran capacidad. Incluye expertos compartidos, atencion, enrutamiento y un modulo MTP (multi-token prediction) con 512 expertos draft propios que habilitan decodificacion especulativa. El encoder de vision es nativo y se carga bajo demanda desde `nano-vision.dt`, lo que permite prescindir de el en despliegues solo de texto.

El entrenamiento subyacente corresponde al checkpoint original de Mistral (Mistral 5 Nano Preview); no hay informacion disponible sobre volumen de tokens, composicion del dataset, ni si se empleo RLHF o DPO. La cuantizacion DT Q2 no realiza ningun entrenamiento ni ajuste fino: aplica un esquema guiado por sensibilidad que almacena un bit de signo por peso y un selector de vectores de magnitud de cuatro elementos, con IDs de 7 bits para W1 y de 3 bits para W2, y comprime sin perdida los escalados E8M0 originales a un flujo de 2 bits con excepciones. El resultado son 2,347 bits efectivos por peso principal enrutado, incluyendo escalados.

En el plano de ejecucion, el runtime doit incorpora varias optimizaciones descritas por el autor: tiles WMMA de prefill para RDNA 3, FlashAttention con particion BF16 en dos terminos y FlashDecoding con Split-K, reduccion fusionada del indice BF16, actualizaciones GDP multicanal y reducciones vectorizadas de 16 bytes. Revisiones posteriores anaden una ruta de prefill HIP agrupada que reutiliza cada carga de activacion entre cuatro filas de salida y cada peso entre hasta ocho rutas, priming de MTP reducido a la KV e indice del draft, y presupuestos de memoria compartidos entre instantaneas de prefijo principal y MTP.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 95B parametros totales y 7B activos.
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, sin datos especificos de benchmarks en la informacion disponible.
- Vision por imagen mediante encoder nativo cargado bajo demanda (`nano-vision.dt`), que puede desactivarse por completo en uso solo texto.
- Decodificacion especulativa mediante 512 expertos draft MXFP4 y pesos MTP comunes, orientada a reducir la latencia por token.
- Soporte de cache KV configurable por separado para el modelo principal y para MTP, en BF16, FP8 E4M3FN o FP4 E2M1, con BF16 por defecto.
- Reutilizacion de prefijos y snapshots compartidos entre el modelo principal y MTP con presupuesto de memoria adaptativo, util en cargas con prompts repetidos.
- Tool calling y comportamiento de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking): no se menciona en la model card.

## Casos de uso

- Despliegue de un MoE de 95B en GPU de consumo o estaciones de trabajo con ROCm: la cuantizacion Q2 reduce el conjunto a 41,879 GB, de modo que el modelo puede residir en GPUs AMD con 48-64 GB de VRAM sin recurrir a offloading masivo, algo inviable con los pesos BF16 originales.
- Servicio de chat interactivo via API local: el motor doit expone un endpoint en el puerto 8080 con ID de modelo `doit-nano-q2` y una interfaz de chat y monitorizacion, adecuado para prototipos y entornos de desarrollo con un solo equipo AMD.
- Procesamiento de documentos largos con reutilizacion de prefijo: en la medicion de referencia con pesos Native una primera pregunta sobre un documento de 4.044 tokens tardo 13,02 s en el primer token, mientras que una segunda pregunta que compartia 4.029 tokens resolvio en 0,789 s y requirio 2,16 GB de memoria. Este patron encaja en casos de preguntas multiples sobre el mismo corpus.
- Asistentes con entrada de imagen: el encoder de vision nativo permite analizar imagenes bajo demanda sin cargar pesos adicionales, lo que resulta util en tareas de descripcion, extraccion de informacion y clasificacion visual.
- Inferencia de baja latencia por token en entornos con VRAM muy limitada: los expertos draft MXFP4 y la cache KV en FP4 E2M1 permiten reducir la huella de memoria del estado de atencion, lo que ayuda en despliegues con contexto extenso y presupuesto de VRAM restringido.
- Desarrollo y evaluacion de tecnicas de cuantizacion extrema: el repositorio incluye scripts de verificacion (`verify_quant.py`) y los archivos DT son estables entre revisiones del motor, lo que lo convierte en una referencia practica para medir el efecto de Q2 guiado por sensibilidad en un MoE real de 95B.
- Investigacion sobre decodificacion especulativa con MTP: los 512 expertos draft y los datos de rendimiento publicados permiten comparar politicas de cache KV y estrategias de gateado de confianza en un modelo de gran envergadura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica mediciones de rendimiento del motor de inferencia, que no evaluan calidad del modelo sino velocidad de prefill y latencia:

| Medicion | Valor | Contexto |
|---|---|---|
| Prefill Nano Q1 (PP tok/s) | 727,59 | Comparativa controlada con kernels WMMA |
| Tiempo hasta primer token, Nano Q1 | 5,567 s | Comparativa controlada con kernels WMMA |
| Prefill Nano Q3 (PP tok/s) | 681,43 | Comparativa controlada con kernels WMMA |
| Tiempo hasta primer token, Nano Q3 | 5,943 s | Comparativa controlada con kernels WMMA |
| Prefill Nano Native (PP tok/s) | 311,14 | Documento inicial de 4.044 tokens, presupuesto fijo |
| Tiempo hasta primer token, Nano Native | 13,02 s | Documento inicial de 4.044 tokens |
| Segunda pregunta con prefijo compartido | 0,789 s, 2,16 GB | Comparte 4.029 de 4.044 tokens |

Nota: las cifras de Q1 y Q3 corresponden a otras cuantizaciones del mismo linaje; Q2 usa los mismos kernels de prefill WMMA, atencion fusionada, indice y reduccion vectorizada, y supero las cuatro comprobaciones de generacion de Nano, incluidas las cache KV BF16, FP8 y FP4.

## Requisitos de hardware

- VRAM estimada: alrededor de 42 GB solo para pesos (el conjunto DT ocupa 41,879 GB), mas cache KV y buffers de activacion; el presupuesto real dependera de la longitud de contexto y de la precision de cache elegida (BF16, FP8 E4M3FN o FP4 E2M1).
- Entorno obligatorio: ROCm con HIP RTC, segun la model card; el autor no documenta ejecucion en CUDA en la informacion disponible. Las optimizaciones mencionadas (tiles WMMA de prefill) apuntan a RDNA 3, y se cita gfx12 con rutas escalares de respaldo.
- GPUs recomendadas: por volumen de pesos, tarjetas AMD con 48 GB o 64 GB de VRAM son las candidatas naturales; no hay recomendaciones de modelo concreto publicadas por el autor. En el caso de las NVIDIA, un A100 de 80 GB o un H100 de 80 GB cubririan los pesos, pero la ruta de ejecucion documentada no las contempla.
- GPU de consumo: con cerca de 42 GB de pesos, no cabe completo en una GPU de 24 GB (RTX 4090) ni en tarjetas de 16 GB; seria necesario repartir peso entre GPU y host o usar mayor capacidad de memoria unificada, opciones que el autor no detalla.
- Opciones de despliegue: motor doit (clonar el repositorio, descargar con `hf download`, ejecutar `verify_quant.py --bits 2` y `server.py --model-dir ... --model doit-nano-q2`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos estan en formato `.dt` propietario.
- Latencia y throughput estimados: prefill de 681-728 tok/s en Nano Q3 y Q1 con kernels WMMA, y 311,14 tok/s en Native con presupuesto fijo; tiempo hasta primer token entre 0,789 s (prefijo reutilizado) y 13,02 s (documento de 4.044 tokens sin cache). No se publican cifras de generacion por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DT-Q2 | 95B totales / 7B activos | no disponible | Q2 DT, 41,879 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, motor doit |
| NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales / 7B activos | no disponible | nativa, sin recuantizar | mistral-5-ecosystem-open-weight-license | Hugging Face, motor doit |
| NemoChonk-Nano Q1 | 95B totales / 7B activos | no disponible | Q1 DT | no disponible | motor doit, citado en el informe del autor |
| NemoChonk-Nano Q3 | 95B totales / 7B activos | no disponible | Q3 DT | no disponible | motor doit, citado en el informe del autor |

Las diferencias verificables entre cuantizaciones se limitan al rendimiento del motor: Q1 alcanza 727,59 tok/s de prefill y Q3 681,43 tok/s en la comparativa controlada. No hay datos publicados de calidad diferencial entre Q1, Q2, Q3 y Native.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo base de Mistral sin ajuste posterior en esta version, los sesgos heredados del modelo original no estan mitigados por este repositorio.
- Riesgo de alucinacion: no cuantificado; el diferencial de calidad respecto a los pesos Native o a los originales de Mistral no se ha medido con benchmarks, y una cuantizacion de 2,347 bits por peso es una compresion agresiva que puede degradar capacidades en tareas sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto no esta indicada y los idiomas soportados tampoco; la cache KV es configurable en precision, por lo que la ventana practica dependera de la VRAM disponible.
- Restricciones de licencia: la licencia es `mistral-5-ecosystem-open-weight-license` (etiqueta `other`), con el archivo `LICENSE.md` en el repositorio; no es una licencia permisiva estandar y deben revisarse sus condiciones antes de cualquier uso comercial.
- Dependencia de un runtime especifico y poco comun: los pesos estan en formato `.dt` y requieren el motor doit con ROCm e HIP RTC; no hay conversion documentada a GGUF, safetensors ni integracion con vLLM, llama.cpp u Ollama, lo que complica el despliegue en infraestructura CUDA existente.
- El perfil de 41,879 GB exige hardware de 48-64 GB de VRAM para residir completo; en tarjetas de consumo de 24 GB o inferiores no cabe en una sola GPU.
- Los archivos de vision se cargan bajo demanda; entornos sin soporte de vision o sin memoria adicional deben prescindir de `nano-vision.dt`.
- El proyecto es un preprint de comunidad (denominacion "Preview" y version "v2" con un solo like y cero descargas en el momento de la consulta), lo que implica un ecosistema de usuarios muy limitado y poca validacion independiente.
- Las mediciones de rendimiento publicadas corresponden al motor y a otras cuantizaciones del linaje (Q1, Q3, Native); no hay cifras de rendimiento especificas de Q2 en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2
- Modelo base (quantized desde): https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Motor doit: https://github.com/hanchangha1127/doit
- Guia de configuracion: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion de sensibilidad y formato de cuantizacion: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Archivos del repositorio: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2/tree/main
- Informe de comparacion de prefill WMMA: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-comparison.json
- Informe de humo de Q2: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-nano-q2-smoke.json
- Mediciones de Native: https://github.com/hanchangha1127/doit/blob/main/reports/pp-runtime-native.json
- Comprobaciones de generacion: https://github.com/hanchangha1127/doit/blob/main/reports/pp-runtime-checks.json
- Mediciones de prefill y reutilizacion de prefijo: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#prefill-and-prefix-reuse
- Mediciones y verificacion de WMMA: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#wmma-prefill-and-vectorized-kernels
- Revision del motor 985795f: https://github.com/hanchangha1127/doit/tree/985795f7a2388fc8b613c02faaa734b3bf23f1fc
- Revision del motor 0327379: https://github.com/hanchangha1127/doit/tree/0327379edbec85b297fbbe35eb9e3fc15ba3dfc1
- Revision del motor c92d2b7: https://github.com/hanchangha1127/doit/tree/c92d2b7c53faf69b461082299b8769c327fb4670
