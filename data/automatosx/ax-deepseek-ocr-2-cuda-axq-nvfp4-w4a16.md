# AutomatosX/AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A16

## Resumen

AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A16 es una cuantizacion del checkpoint DeepSeek-OCR-2 de DeepSeek, convertida por AutomatosX mediante su toolkit AXQuant con empaquetado NVFP4 de tipo round-to-nearest (RTN). El modelo base es un sistema de OCR y comprension de documentos de 3.389.119.360 parametros que combina un encoder visual (SAM mas Qwen2 visual) con un decoder de lenguaje basado en la arquitectura DeepSeek-VL-v2. Esta version reduce el checkpoint a unos 3,04 GB en disco al aplicar FP4 a determinadas proyecciones de atencion, MLP y expertos, manteniendo activaciones en BF16.

La relevancia de este pack es practica: permite ejecutar un modelo OCR multimodal de 3.400 millones de parametros en GPU de consumo (RTX 5090) y en dispositivos como NVIDIA Thor, gracias a los kernels Marlin NVFP4 integrados en vLLM 0.25.1. El autor lo etiqueta explicitamente como "development preview", sin certificacion de calidad ni de velocidad, y anuncia una reconstruccion futura con una version mejorada del toolkit. Existe tambien un sucesor W4A4 calibrado que verifica computo FP4 nativo con CUTLASS.

El pack esta pensado para desarrolladores que necesitan desplegar OCR sobre documentos con vLLM en entornos CUDA 13.0 y PyTorch 2.11, y que aceptan las advertencias del autor sobre ausencia de validacion exhaustiva de precision. No es un modelo nuevo: es una distribucion cuantizada del DeepSeek-OCR-2 oficial, con licencia Apache-2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (encoder visual SAM + Qwen2 visual, decoder de lenguaje DeepSeek) |
| Parametros totales | 3.389.119.360 (checkpoint original); 2.602.844.160 parametros en NVFP4 sobre 2.196 tensores |
| Parametros activos | no disponible (no es MoE declarado en la informacion; el autor menciona "expert projections" sin detallar configuracion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos E2M1 FP4, escalas de bloque E4M3FN cada 16 valores, escala global FP32 inversa); 511 tensores protegidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (interfaz compressed-tensors NVFP4A16), custom_code |

## Arquitectura y entrenamiento

El modelo base DeepSeek-OCR-2 sigue la arquitectura deepseek_vl_v2: un pipeline multimodal en el que un encoder visual (SAM combinado con un encoder Qwen2 visual) procesa la imagen y un proyector la alinea con el espacio del decoder de lenguaje. Este pack no reentrena ni ajusta el modelo: parte de la revision inmutable `aaa02f3811945a91062062994c5c4a3f4c0af2b0` del repositorio oficial, verifica el SHA-256 de los pesos originales contra el objeto LFS del Hub y aplica cuantizacion RTN NVFP4 mediante el encoder `numpy-reference` de AXQuant.

La innovacion tecnica reside en el esquema de cuantizacion: solo se cuantizan proyecciones seleccionadas de atencion, MLP y expertos individuales, mientras que SAM, el encoder visual Qwen2, el proyector, separadores, routers, embeddings, normas y LM head conservan BF16. Las proyecciones paralelas Q/K/V y gate/up comparten escalas globales para permitir la fusion en tiempo de ejecucion. El resultado son 4,5 bits por valor en los pesos seleccionados, mas una escala FP32 por matriz. No se emplea AWQ en ninguna fase. En vLLM, los kernels utilizados son `MarlinNvFp4LinearKernel` para capas lineales y `MARLIN` para MoE, con atencion visual en Torch SDPA y atencion de texto en Triton.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, con salida de texto plano.
- Comprension de documentos multimodal: el pipeline image-text-to-text acepta imagen y prompt de texto.
- Generacion de texto derivada del decoder de lenguaje del modelo base.
- Procesamiento de paginas con multiples lineas de texto; el smoke test del autor verifica tres lineas (`AXQuant NVFP4`, `Invoice 12345`, `Total USD 42.50`).
- Integracion con vLLM mediante procesadores OCR nativos y chunked prefill.
- Soporte de decodificacion determinista configurable en los ejemplos incluidos.
- Tool calling, agentes, vision general, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo puede extraer lineas de texto e importes de imagenes de documentos, como demuestra el smoke test con la pagina de ejemplo que contiene "Invoice 12345" y "Total USD 42.50". Adecuado por su naturaleza OCR y su bajo peso en disco (3,04 GB).
- Despliegue en estaciones de trabajo con GPU de consumo: al ejecutarse en RTX 5090 con vLLM y ocupar unos 3 GB de pesos, permite montar un servicio OCR local sin infraestructura de centro de datos.
- Procesamiento en el borde con NVIDIA Thor: el autor verifico carga y generacion en Thor con `--memory-fraction 0.035`, lo que habilita OCR en dispositivos embebidos con acelerador NVIDIA.
- Pipeline de ingesta documental por lotes: la integracion con vLLM y el chunked prefill permiten procesar varias paginas en un servidor con concurrencia, aunque el autor advierte que el dimensionado de memoria y la validacion con documentos reales corren a cargo del usuario.
- Prototipado rapido de aplicaciones OCR: el repositorio incluye `examples/ocr_smoke.py` con argumentos de modelo, imagen y salida, lo que facilita integrar el modelo en un script de validacion antes de comprometerse con una version en produccion.
- Evaluacion comparativa de cuantizaciones: al existir un sucesor W4A4 calibrado del mismo autor, este pack W4A16 sirve para medir el impacto de la compresion weight-only frente al computo FP4 nativo en tareas OCR concretas.
- Investigacion sobre cuantizacion NVFP4: los ficheros `runtime_audit.json`, `development_runtime_smoke.json` y `axquant_cuda_plan.json` documentan el binding de origen, los digests y las comprobaciones de paridad, utiles para reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones de humo cualitativas:

| Prueba | RTX 5090 | Thor |
|---|---|---|
| Carga NVFP4 y generacion | Correcta | Correcta |
| Las tres lineas esperadas de la pagina | Presentes | Presentes |
| Control BF16 original (solo RTX 5090) | Reconoce las tres lineas | No aplica |

El propio autor indica que se trata de una sola pagina generada, sin certificacion de precision OCR general ni de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 3.037.542.952 bytes (unos 2,83 GiB); con activaciones BF16 y cache KV el consumo real sera mayor, y el autor recomienda dimensionar la memoria con documentos y concurrencia reales.
- GPU verificadas por el autor: GeForce RTX 5090 y NVIDIA Thor, ambas con vLLM 0.25.1, PyTorch 2.11.0+cu130 y CUDA 13.0.
- El smoke test usa `--memory-fraction 0.30` en RTX 5090 y `--memory-fraction 0.035` en Thor.
- Cabe en GPU de consumo: si, al menos en RTX 5090 segun la verificacion del autor; no hay datos para otras GPU consumer.
- Opciones de despliegue: vLLM (libreria declarada, con kernels Marlin NVFP4); llama.cpp, Ollama y TGI no estan mencionados en la informacion.
- Latencia y throughput: no disponibles. El autor advierte que las advertencias de modo eager, JIT en la primera peticion y ausencia de cache de autotune afectan a la latencia y no constituyen evidencia de velocidad.
- En Thor, el autor senala que la ruta Marlin usa compresion FP4 weight-only en lugar de computo FP4 nativo, por lo que el rendimiento en cargas intensivas de computo no esta cualificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A16 (este) | 3.389.119.360 (2.602.844.160 en NVFP4) | no disponible | NVFP4 W4A16 | Apache-2.0 | Hugging Face, 73 descargas |
| AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A4 | no disponible en la informacion | no disponible | NVFP4 W4A4 calibrado | no disponible en la informacion | Hugging Face (sucesor recomendado por el autor) |
| deepseek-ai/DeepSeek-OCR-2 (original BF16) | 3.389.119.360 | no disponible | BF16 | Apache-2.0 | Hugging Face |

El autor posiciona el W4A4 como sucesor para computo FP4 nativo verificado con CUTLASS Linear y kernel MoE cuantizado nativo en ambas GPU. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias

- Estado "development preview": el autor anuncia una reconstruccion con el toolkit AXQuant mejorado y recomienda fijar un commit si se depende de los ficheros actuales. No es un certificado de calidad.
- Precision OCR no validada: la unica prueba es una pagina generada con tres lineas; no se establece calidad OCR general ni correccion del marcado de layout.
- El ejemplo de smoke test rechaza lineas de salida repetidas no en blanco, lo que puede alterar la salida en documentos con contenido duplicado legitimo.
- Advertencia de Thor: la ruta Marlin emplea compresion FP4 weight-only en lugar de computo FP4 nativo; el rendimiento en cargas intensivas no esta cualificado.
- Advertencias de entorno: modo eager, JIT en la primera peticion y falta de cache de autotune pueden incrementar la latencia; no son evidencia de velocidad.
- Variables de entorno de build (`VLLM_BUILD_COMMIT`, `VLLM_BUILD_PIPELINE`, `VLLM_BUILD_URL`, `VLLM_IMAGE_TAG`) pueden generar avisos de variable desconocida; no son parametros de inferencia.
- Idiomas soportados no declarados; sesgos conocidos y riesgo de alucinacion no documentados en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; el autor no anade restricciones adicionales, pero tampoco ofrece garantias.
- La validacion con documentos reales y el dimensionado de memoria para concurrencia son responsabilidad del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Sucesor W4A4 recomendado por el autor: https://huggingface.co/AutomatosX/AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A4
- Auditoria de runtime incluida en el repo: `runtime_audit.json`
- Evidencia de smoke test: `development_runtime_smoke.json`
- Plan de conversion: `axquant_cuda_plan.json`
- Ejemplo de inferencia: `model-nvfp4/examples/ocr_smoke.py`
