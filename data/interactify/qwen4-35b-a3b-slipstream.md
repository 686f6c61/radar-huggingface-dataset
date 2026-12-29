# Interactify/Qwen4-35B-A3B-Slipstream

## Resumen

Qwen4-35B-A3B-Slipstream es un empaquetado de pesos derivado de Qwen/Qwen4-35B-A3B, publicado por Interactify para su motor de inferencia Slipstream (CUDA/C++). Se trata de un modelo Mixture of Experts (MoE) de 35 000 millones de parametros totales y unos 3 000 millones activos (segun la nomenclatura A3B del modelo base), orientado a generar texto con soporte multimodal por vision. Frente al checkpoint original en safetensors, esta version redistribuye el modelo en ficheros `weights.vbin` con cuantizacion NVFP4 calibrada por error cuadratico medio (MSE), expertos enrutados en W4A4, prefill denso en MXFP8 y tablas PLE en NVFP4 ejecutadas en dispositivo.

Su relevancia esta en que permite servir un modelo MoE de esta escala en hardware de escritorio con memoria unificada: NVIDIA DGX Spark (GB10, sm_121a, 128 GB). El repositorio proporciona configuraciones TP1 (un Spark) y TP2 (dos Sparks) con huellas de pesos de 34,7 GB y 24,2 GB por rango, respectivamente, ademas de la torre de vision (0,90 GB), tokenizador, plantilla de chat y un vector de direccionamiento opcional en tiempo de ejecucion.

Segun las mediciones del autor, el modelo alcanza 175 tok/s en TP2 y 119 tok/s en TP1 con borradores MTP, con una ventana de contexto de hasta 262 144 tokens. La licencia es Apache 2.0, igual que el modelo base. El repo no incluye el codigo del motor ni los datos de entrenamiento: es un artefacto de despliegue, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); arquitectura exacta no disponible en la informacion proporcionada |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B; valor no desglosado en la model card) |
| Longitud de contexto | Hasta 262 144 tokens |
| Tipos de cuantizacion | NVFP4-MSE prequant, expertos enrutados W4A4 (600K tokens de calibracion, 99,88 % cobertura de expertos), MXFP8 en prefill denso, NVFP4 para tablas PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.vbin` + `index.json` (formato propio de Slipstream; no safetensors) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Motor de inferencia | Slipstream (CUDA/C++) |
| Modos de despliegue | TP1 (1x DGX Spark) y TP2 (2x DGX Spark) |
| Torre de vision | 0,90 GB |
| Huella de pesos | 34,7 GB (TP1) / 24,2 GB por rango (TP2) |
| Vector de direccionamiento | Opcional, `qwen4_35b_steer.vsteer`, 0 ms |
| Adaptador LoopUS | Opcional, profundidad recurrente K=3 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un Transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos, con capacidad de vision. La model card de este repositorio es un paquete para el motor Slipstream: no describe el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

Como innovaciones tecnicas de este empaquetado destacan tres. Primero, una cuantizacion NVFP4 calibrada por MSE sobre los expertos enrutados, con 600K tokens de calibracion y 99,88 % de cobertura de expertos, combinada con prefill denso en MXFP8 y tablas PLE en NVFP4 ejecutadas en dispositivo; esto reduce la huella a 34,7 GB en TP1 y 24,2 GB por rango en TP2. Segundo, la integracion de decodificacion especulativa nativa con MTP (2,3-2,5 tokens por paso) que soporta las tasas de 175 tok/s en TP2 y 119 tok/s en TP1. Tercero, un adaptador LoopUS de profundidad recurrente (K=3) que, con MTP nativo, mantiene la salida identica bit a bit entre TP1 y TP2 a 98 tok/s (TP2) y 72 tok/s (TP1). Tambien se incluye un vector de direccionamiento (`vsteer`) para steering en tiempo de ejecucion con coste nominal de 0 ms.

## Capacidades

- Generacion de texto autoregresiva en libre eleccion de longitud hasta 262 144 tokens de contexto.
- Capacidades de vision mediante torre dedicada (0,90 GB) integrada en el repositorio.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no desglosadas en esta model card.
- Soporte de plantilla de chat incluida en `qwen4_35b_pq/` para conversaciones multi-turno.
- Decodificacion especulativa con borradores MTP (2,3-2,5 tokens por paso) para incrementar throughput.
- Modo de profundidad recurrente opcional LoopUS (K=3) con salida identica bit a bit entre configuraciones TP1 y TP2.
- Vector de steering en tiempo de ejecucion opcional (`vsteer`) para modular el comportamiento sin recarga.
- Soporte multimodal en el sentido de entrada de imagenes por la torre de vision; salidas en texto.
- Idiomas concretos: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262 144 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentos de referencia sin truncar, y desplegarse en dos Sparks para mayor throughput.
- Procesamiento de documentos con imagenes: la torre de vision de 0,90 GB permite extraer informacion de capturas, formularios o documentos escaneados junto con razonamiento sobre el texto asociado, todo en el mismo modelo.
- Asistentes de codigo on-premise: un MoE de 3B activos en NVFP4 corre en hardware de escritorio con memoria unificada, adecuado para entornos donde no se puede enviar codigo a la nube.
- Generacion de codigo con bucle de herramientas: la plantilla de chat y el soporte de conversacion permiten integrar el modelo en pipelines de desarrollo y agentes locales en un endpoint OpenAI o Anthropic mediante el router de Slipstream, que escucha en el puerto 8080.
- Analisis de documentos regulatorios o contractuales: la combinacion de ventana de 262K tokens y vision permite resumir expedientes completos con anexos escaneados en una sola pasada.
- Inferencia en el borde o en entornos aislados: al ejecutarse en DGX Spark (GB10) con un solo nodo o dos, sirve para despliegues de empresa sin dependencia de centros de datos y con pesos autocontenidos.
- Investigacion sobre cuantizacion de bajo rango: el repositorio publica configuraciones NVFP4/MXFP8 y un vector de steering, util para estudiar el efecto de W4A4 calibrado en calidad y latencia.
- Evaluacion comparativa de motores: el soporte TP1/TP2 con salida bit-identica permite medir escalado y reproducibilidad de motores CUDA/C++ de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de despliegue y rendimiento:

| Metrica | TP1 (1x Spark) | TP2 (2x Spark) |
|---|---|---|
| Decodificacion (MTP, 2,3-2,5 tok/step) | 119 tok/s | 175 tok/s |
| LoopUS K=3 + MTP nativo | 72 tok/s | 98 tok/s |
| Huella de pesos | 34,7 GB | 24,2 GB por rango |
| Torre de vision | 0,90 GB | 0,90 GB |
| Contexto maximo | 262 144 tokens | 262 144 tokens |

El autor indica que la salida es identica bit a bit entre TP1 y TP2 en la configuracion con LoopUS. No se proporcionan datos de calidad frente al modelo base ni frente a otras alternativas.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada). El repositorio esta empaquetado especificamente para esta arquitectura.
- Memoria: 34,7 GB de pesos en TP1 (mas 0,90 GB de torre de vision y el overhead de KV cache y runtime) o 24,2 GB por rango en TP2.
- VRAM estimada: no disponible mas alla de las cifras de pesos publicadas; la KV cache para 262K tokens no se cuantifica en la model card.
- Configuraciones soportadas: TP1 (1x Spark), TP2 (2x Spark). No se mencionan otras GPU (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU de consumo: no consta; el empaquetado esta orientado a DGX Spark, no a GPUs de consumo convencionales.
- Opciones de despliegue: motor Slipstream (CUDA/C++) con CLI `python3 server/slipstream.py serve qwen4-35b-a3b --profile balanced`, o router multimodelo con `bash server/router-ctl.sh start` que expone endpoints OpenAI y Anthropic en el puerto 8080. No se soporta vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.
- Latencia y throughput: 119 tok/s (TP1) y 175 tok/s (TP2) en decodificacion con MTP; 72 tok/s (TP1) y 98 tok/s (TP2) con LoopUS K=3. La latencia de prefill y TTFT no esta publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Interactify Qwen4-35B-A3B-Slipstream | 35B totales / 3B activos | 262 144 | 175 tok/s (TP2), 119 tok/s (TP1) | Apache 2.0 | `weights.vbin` para Slipstream en DGX Spark |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en esta ficha | No disponible | Apache 2.0 | safetensors en Hugging Face |
| Otras alternativas MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

Unicamente se dispone de datos concretos del modelo base y de este empaquetado. No hay en la informacion proporcionada resultados de calidad comparados que permitan ordenar ambas variantes; la diferencia observable es de formato y despliegue: el original en safetensors requiere cuantizacion en runtime para hardware de baja memoria, mientras que esta version va preempaquetada para Slipstream en DGX Spark con cuantizacion NVFP4/MXFP8 y metricas de throughput publicadas.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos `weights.vbin` solo cargan en el motor Slipstream y estan compilados para sm_121a (GB10). No son utilizables en A100, H100, RTX ni en otros motores sin reconversion no documentada.
- Formato no estandar: no son safetensors; herramientas habituales de Hugging Face (transformers, vLLM, llama.cpp) no podran cargarlos directamente.
- Sin datos de calidad: no hay benchmarks ni evaluaciones de alucinacion, sesgo o fidelidad frente al modelo base; la cuantizacion W4A4 puede degradar la calidad y no se cuantifica el impacto.
- Idiomas: no se especifica la lista de idiomas soportados; no se puede garantizar calidad multilingue.
- Contexto largo: aunque se declara una ventana de 262 144 tokens, no se publican metricas de recuperacion de informacion en contextos extensos.
- Entrenamiento no documentado: el repositorio no describe datos de entrenamiento ni alineacion (RLHF/DPO) del modelo base; hay que consultar la model card de Qwen/Qwen4-35B-A3B para esas garantias.
- Licencia: Apache 2.0 en este repositorio, heredada del base; debe verificarse que las condiciones del uso de la torre de vision y del vector de steering no anadan restricciones propias.
- Repositorio recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa ni soporte comunitario demostrado.
- Requisitos de memoria: el despliegue en TP1 consume 34,7 GB de pesos mas 0,90 GB de vision y el overhead de runtime/KV cache sobre 128 GB unificados; con contextos cercanos a 262K la memoria disponible para KV cache puede ser limitante.
- Vector de steering opcional: su efecto sobre el comportamiento no esta cuantificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Interactify/Qwen4-35B-A3B-Slipstream
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Slipstream (repositorio): https://github.com/Interactify/slipstream
