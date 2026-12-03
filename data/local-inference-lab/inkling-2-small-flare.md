# local-inference-lab/Inkling-2-Small-FLARE

## Resumen

Inkling 2 Small FLARE es un paquete de inferencia precompilado y firmado del modelo multimodal Inkling 2 Small, publicado por local-inference-lab para el runtime Flare de NVIDIA. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada de `thinkingmachines/Inkling-2-Small-MXFP8` con pesos preparados, kernels compilados, grafos de ejecucion capturados y metadatos firmados, lista para ejecutarse sin Python ni compilacion en tiempo de ejecucion sobre hardware Blackwell de NVIDIA.

El modelo subyacente es un transformer multimodal de tipo image-text-to-text con una torre de vision BF16 de 23 capas, capaz de procesar hasta 4 imagenes concurrentes y de aceptar peticiones de hasta 1.048.576 tokens (1M) de contexto. Incorpora decodificacion especulativa DSpark con hasta 7 tokens de borrador y exporta una API compatible con OpenAI en `/v1`, lo que facilita su integracion en stacks existentes.

Su relevancia actual reside en que demuestra un flujo de despliegue de extremo a extremo para modelos grandes en hardware de escritorio y de centro de datos de NVIDIA: desde un DGX Spark cuádruple (GB10, SM121) hasta un unico GB300 (SM103). El repositorio ocupa 889 GB e incluye dos revisiones de plataforma (`gb300` y `gb10`) con cuantizaciones NVFP4 y MXFP8, escalas de expertos CSF de 1 bit y paralelismo tensorial TP4 sobre RoCEv2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision BF16 de 23 capas; decodificacion especulativa DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) por peticion |
| Tipos de cuantizacion | NVFP4, MXFP8; escalas de expertos CSF de 1 bit en linea (variante gb10); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Paquete propietario Flare (pesos preparados, kernels compilados, grafos capturados y metadatos firmados); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

La ficha tecnica disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal: un transformer con torre de vision BF16 de 23 capas y soporte para hasta 4 imagenes concurrentes por peticion. El contexto maximo es de 1.048.576 tokens, y el runtime incorpora decodificacion especulativa DSpark con hasta 7 tokens de borrador, lo que sugiere un modelo con cabeza de prediccion multi-token o un mecanismo equivalente de draft integrado.

No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card indica explicitamente que no se ha ejecutado una evaluacion exhaustiva de precision sobre estos nucleos preparados. La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: pesos cuantizados a NVFP4/MXFP8 con escalas CSF de 1 bit, kernels precompilados para SM103 y SM121, grafos de ejecucion capturados, verificacion de firma del publicador antes de cargar y un mover de expertos persistente de 8 SM (`sm103_expert_mover`) con una tasa de acierto en HBM del 96,60 %.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Procesamiento de hasta 4 imagenes concurrentes mediante torre de vision BF16 de 23 capas.
- Contexto de hasta 1M tokens por peticion, adecuado para documentos largos, bases de codigo extensas o conversaciones multi-turno prolongadas.
- Decodificacion especulativa DSpark con hasta 7 tokens de borrador (`--mtp-draft-tokens 7`), que acelera la generacion en cargas de codificacion y texto largo.
- Servidor con API compatible con OpenAI en `/v1`, lo que permite sustituir backends existentes sin cambiar el cliente.
- Capacidades de codificacion sostenida: la model card reporta pruebas de generacion de HTML5 Tetris y codigo de larga duracion con parada natural.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada; las pruebas de rendimiento mencionan `0 CJK` como criterio de calidad en una de las mediciones, pero no se documenta cobertura idiomatica.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo del cliente y documentacion de producto sin truncar. La API compatible con OpenAI simplifica la integracion en plataformas de soporte existentes.
- Analisis de documentos extensos con imagenes: informes anuales, contratos o expedientes que combinan texto e imagenes escaneadas pueden procesarse en una sola peticion, aprovechando la torre de vision y el contexto de 1M tokens para extraer resumenes y responder preguntas concretas.
- Generacion de codigo en produccion: el modelo alcanza 318,3 tok/s de mediana en flujo unico sobre GB300 en tareas de codificacion, lo que lo hace adecuado para asistentes de IDE o pipelines de generacion de tests. La decodificacion especulativa DSpark con 7 tokens de borrador reduce la latencia en secuencias largas.
- Despliegue en estaciones de trabajo locales con DGX Spark: la revision `gb10` permite servir el modelo en 4x DGX Spark con TP4 sobre RoCEv2, util para equipos que necesitan inferencia privada sin depender de la nube. El rendimiento medido es de 54,9 tok/s en flujo unico y 107,0 tok/s agregados con concurrencia 8.
- Procesamiento por lotes de alto rendimiento en centro de datos: sobre un unico GB300, el modelo sostiene 1.710,1 tok/s agregados con concurrencia 16 a contexto cero, y 1.096,6 tok/s a 64K, adecuado para tareas de enriquecimiento masivo de datos, clasificacion o generacion de resumenes a escala.
- Evaluacion de modelos multimodales en entornos aislados: al ser un paquete firmado con verificacion de firma antes de cargar y sin dependencia de Python, encaja en entornos con requisitos estrictos de cadena de suministro y reproducibilidad, como laboratorios de investigacion o auditorias de modelos.
- Prototipado de agentes visuales: la combinacion de entrada de imagenes, contexto de 1M tokens y API compatible con OpenAI permite construir prototipos de agentes que razonan sobre capturas de pantalla o diagramas sin necesidad de adaptar el backend.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) y afirma explicitamente que no se ha ejecutado una evaluacion exhaustiva de precision sobre estos nucleos. Los datos disponibles son mediciones de rendimiento del runtime.

Rendimiento medido en un unico GB300 (SM103, TP1, 252 GiB HBM3e, 2.031.616 tokens de KV en FP8, T=1,0):

| Metrica | Valor |
|---|---|
| Decodificacion sostenida, C=1, contexto 0K | 206,1 tok/s |
| Decodificacion sostenida, C=2, contexto 0K | 421,2 tok/s |
| Decodificacion sostenida, C=4, contexto 0K | 507,6 tok/s |
| Decodificacion sostenida, C=8, contexto 0K | 923,6 tok/s |
| Decodificacion sostenida, C=16, contexto 0K | 1.710,1 tok/s |
| Decodificacion sostenida, C=16, contexto 32K | 1.229,8 tok/s |
| Decodificacion sostenida, C=16, contexto 64K | 1.096,6 tok/s |
| Pico de codificacion en flujo unico (mediana de 5/5 ejecuciones) | 318,3 tok/s (maximo 348,5 tok/s) |
| HTML Tetris de 32K sin limite | 358,4 tok/s (31.874 tokens, 4,87 de media por ronda) |
| Prefill en frio, chunks de 24.576 tokens, 32K | 37,6K tok/s |
| Prefill en frio, chunks de 24.576 tokens, 64K | 35,3K tok/s |
| Prefill en frio, chunks de 24.576 tokens, 128K | 32,0K tok/s |
| Tasa de acierto en HBM del mover de expertos persistente (8 SM) | 96,60 % (0 errores) |

Rendimiento medido en 4x DGX Spark (SM121/GB10, TP4, RoCEv2 de doble rail a 200 Gb/s, reserva de 8G, 4.628.480 tokens de KV en FP8, T=1,0, top_p=1,0, top_k=-1, 7 tokens de borrador):

| Metrica | Valor |
|---|---|
| Decodificacion en flujo unico (c=1, 512 tokens) | 54,9 tok/s (TTFT 252,2 ms) |
| Decodificacion concurrente c=4 (256 tokens/flujo) | 83,3 tok/s (25,9 por flujo) |
| Decodificacion concurrente c=8 (256 tokens/flujo) | 107,0 tok/s (16,5 por flujo) |
| Prefill en frio (8.707 tokens, chunks de 8.192) | 3.433 tok/s (TTFT 2,54 s) |
| Ejecucion larga de codificacion HTML5 Tetris (15.864 tokens) | 88,65 tok/s de decodificacion (89,76 en fase de respuesta) |
| Tokens medios por paso en esa ejecucion | 5,60 global / 5,74 en respuesta |
| Tasa de aceptacion especulativa | 70,9 % global / 71,4 % en respuesta |
| Pico de 1 segundo | 124,07 tok/s |

## Requisitos de hardware

- GB300: 1x NVIDIA GB300 (SM103) con 252-256 GB de HBM3e y memoria de host Grace coherente via NVLink-C2C; el paquete ocupa aproximadamente 523 GiB en 102 archivos con fragmentos de hasta 40 GB. Sistema operativo Linux ARM64 (aarch64).
- GB10: 4x NVIDIA DGX Spark (SM121/GB10) con 121 GiB de memoria unificada por nodo, TP4 sobre RoCEv2 de doble rail; el paquete ocupa 304,96 GiB en 213 archivos con fragmento maximo de 4,57 GiB. Requiere `reserve = "8G"` en la configuracion de memoria y emparejamiento mediante Orbit.
- VRAM estimada para inferencia: no disponible como cifra unica; depende de la revision (523 GiB en disco para gb300, 304,96 GiB para gb10) y del contexto concurrente, ya que la KV cache en FP8 escala con la concurrencia (2.031.616 tokens con C=16 en gb300; 4.628.480 con C=32 en gb10).
- GPU de consumo: el modelo no cabe en ninguna GPU de consumo convencional (RTX 4090, etc.) segun los requisitos de memoria documentados.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare-inference`, instalable desde `https://ppa.local-inference-lab.ai`), con `flare run` en gb300 y `flare orbit run` en gb10. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Throughput y latencia: ver la seccion de benchmarks; en gb300 se alcanzan 1.710,1 tok/s agregados con C=16 y contexto cero, y 54,9 tok/s en flujo unico sobre gb10 con TTFT de 252,2 ms.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto o rendimiento del modelo base mas alla de lo indicado, y la model card no ofrece comparaciones con alternativas. Se indica "no disponible" para los modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Inkling 2 Small FLARE (este) | no disponible | 1.048.576 tokens | lil-license-1.0 | Paquete Flare propietario |
| thinkingmachines/Inkling-2-Small-MXFP8 (base) | no disponible | no disponible | no disponible | MXFP8 (formato original) |
| local-inference-lab/Inkling-2-Small-NVFP4-CSF | no disponible | no disponible | no disponible | NVFP4 con escalas CSF |

## Limitaciones y advertencias

- La model card declara que no se ha ejecutado una evaluacion exhaustiva de precision sobre estos nucleos preparados; no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento cualitativo del modelo no esta verificado de forma independiente.
- El formato de pesos es propietario de Flare: no se puede cargar con Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y obliga a usar el runtime de NVIDIA y el repositorio APT de local-inference-lab.
- El despliegue esta restringido a hardware NVIDIA Blackwell concreto (GB300 SM103 o 4x DGX Spark GB10 SM121) y a Linux ARM64; no hay soporte documentado para x86, GPUs Hopper o Ampere, ni para GPUs de consumo.
- La licencia `lil-license-1.0` esta etiquetada como `other` en Hugging Face y no se detalla en la informacion proporcionada; es imprescindible revisar el archivo `LICENSE` antes de cualquier uso comercial.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base; la ausencia de datos multilingues impide garantizar calidad fuera del ingles.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible; al tratarse de un modelo de lenguaje generativo, persiste el riesgo habitual en tareas de recuperacion de hechos.
- El contexto de 1M tokens y la KV cache en FP8 consumen memoria proporcional a la concurrencia; configuraciones con C alto pueden agotar la HBM disponible y requieren ajustar `reserve` y el scheduler.
- El repositorio ocupa 889 GB en total; la descarga de una sola revision supone entre 305 y 523 GiB, con requisitos de almacenamiento y ancho de banda considerables.
- Las mediciones de rendimiento proceden del propio publicador y no han sido replicadas de forma independiente; deben tratarse como orientativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/Inkling-2-Small-FLARE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Variante NVFP4 con escalas CSF: https://huggingface.co/local-inference-lab/Inkling-2-Small-NVFP4-CSF
- Runtime Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Configuracion gb300: https://huggingface.co/local-inference-lab/Inkling-2-Small-FLARE/blob/gb300/README.md
- Configuracion gb10: https://huggingface.co/local-inference-lab/Inkling-2-Small-FLARE/blob/gb10/README.md
- Repositorio APT de flare-inference: https://ppa.local-inference-lab.ai
