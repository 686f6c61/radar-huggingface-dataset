# k3dani/Qwen4-35B-A3B-hu-NVFP4

## Resumen

Qwen4-35B-A3B-hu-NVFP4 es una cuantizacion NVFP4 de un fine-tune húngaro (v2) del modelo base Qwen/Qwen4-35B-A3B, publicada por el equipo independiente k3dani. No es un lanzamiento oficial de Qwen ni de NVIDIA: se trata de un artefacto de investigacion que reduce a 4 bits los 30.720 expertos enrutados del modelo (40 capas x 256 expertos x gate/up/down) mediante NVIDIA Model Optimizer, manteniendo el resto de componentes (atencion, Gated DeltaNet, expertos compartidos, normas, embeddings y lm_head) en BF16 byte a byte identicos a la version FP8 de referencia.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original (35B parametros totales, 3B activos) y anade una cabeza MTP (multi-token prediction) para decodificacion especulativa. Su proposito es ofrecer una version mas ligera y rapida del fine-tune húngaro para despliegue en hardware modesto como una DGX Spark (GB10), con una perdida de calidad muy pequena respecto al modelo FP8 de referencia (0,37% en bits por caracter en hungaro).

Es relevante ahora porque demuestra que la cuantizacion NVFP4 selectiva de expertos MoE, calibrada con datos especificos de dominio, permite reducir el peso en disco de 60 GB a 46,9 GB y la memoria cargada en vLLM de 36,5 GiB a 24,8 GiB, con aceleraciones del 15-18% en una peticion y del 44-46% en ocho peticiones paralelas sobre GB10, manteniendo la calidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet y modulo MTP (multi-token prediction) |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 en grupos de 16 con escala FP8 E4M3 y escala FP32 por tensor) solo en expertos enrutados; BF16 en atencion, Gated DeltaNet, expertos compartidos, normas, embeddings y lm_head; FP8 en tabla de embeddings n-gram |
| Idiomas soportados | hungaro (hu), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de exportacion de NVIDIA Model Optimizer, `quant_method: modelopt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos por capa (30.720 expertos enrutados en total), complementado con bloques Gated DeltaNet. Sobre esa base, el equipo k3dani aplico un fine-tune en hungaro (LoRA fusionado) y una correccion de `lm_head` (LPFchan), dando lugar a la version v2 en FP8. Esta version NVFP4 cuantiza unicamente los expertos enrutados a 4 bits mediante NVIDIA Model Optimizer 0.49.0 con la receta `general/ptq/nvfp4_experts_only_mse-kv_fp8_cast` y el algoritmo `local_hessian` (con `fp8_scale_sweep: true`), que elige la escala FP8 que minimiza el error de salida ponderado por las activaciones de calibracion (H = ΣXᵀX) en lugar del error de pesos.

La calibracion uso 193 secuencias y 266.781 tokens (maximo 2.048 tokens por secuencia) con una mezcla de: Wikipedia en hungaro (19,8%), Wikipedia en ingles (20,0%), EUR-Lex en hungaro (15,0%), TED en hungaro (14,9%), legislacion hungara de dominio publico (15,4%) y conversaciones hungaras de tool-calling (15,0%). La calibracion tardo 59 minutos en una GB10. Los articulos de los conjuntos de prueba de bits por caracter se excluyeron por page id y por una sonda de texto de 80 caracteres. Los expertos compartidos y la cache KV no se cuantizaron; la cabeza MTP se tomo del Qwen4-35B-A3B-FP8 original con sus expertos dequantizados a BF16, y la tabla de embeddings n-gram (FP8, 20,6 GB) proviene de RadixArk/Qwen4-35B-A3B-NVFP4. El layout de ficheros, `config.json` y `hf_quant_config.json` siguen el checkpoint NVFP4 de RadixArk como plantilla.

## Capacidades

- Generacion de texto en hungaro e ingles con calidad comparable al modelo FP8 de referencia.
- Razonamiento con modo thinking activable (evaluado con thinking on y off en las pruebas del autor).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), segun la etiqueta del modelo.
- Tool calling y conversaciones multi-turno (la calibracion incluye un 15% de conversaciones de tool-calling en hungaro).
- Decodificacion especulativa mediante el modulo MTP incluido (un token especulativo en las evaluaciones).
- Capacidades de extraccion estructurada (evaluado en extraccion de facturas con temperatura 0).
- Capacidades RAG: el modelo rechaza responder cuando la respuesta no esta en las fuentes proporcionadas (95,2-98,2% de rechazo segun modo thinking).
- Capacidades multilingues limitadas a hungaro e ingles.

## Casos de uso

- Atencion al cliente en hungaro: el modelo puede gestionar conversaciones multi-turno en hungaro con tool calling, aprovechando el fine-tune especifico y la calibracion con conversaciones de tool-calling; su menor huella de memoria (24,8 GiB en vLLM) permite desplegarlo en una sola GPU de gama profesional o en una DGX Spark.
- Generacion de codigo y asistencia tecnica en hungaro: aunque el foco es el hungaro, conserva las capacidades del Qwen4 base en ingles y codigo; puede integrarse en pipelines de CI/CD con tool calling para tareas de revision o generacion de parches.
- Extraccion de datos de facturas y documentos legales: el autor evaluo extraccion de facturas a temperatura 0; el modelo es adecuado para pipelines de extraccion estructurada en hungaro, con la ventaja de que la calibracion incluye un 15,4% de legislacion hungara.
- Sistemas RAG en hungaro: con un 95,2-98,2% de rechazo cuando la respuesta no esta en las fuentes, el modelo es apto para asistentes documentales que deben abstenerse ante informacion ausente, reduciendo alucinaciones en contextos legales o administrativos.
- Procesamiento de documentos con imagen: al soportar image-text-to-text, puede usarse para extraer informacion de documentos escaneados o formularios en hungaro.
- Despliegue en hardware de borde o estaciones de trabajo: con 24,8 GiB de pesos cargados en vLLM y aceleraciones del 44-46% en ocho peticiones paralelas frente al FP8, es adecuado para servidores de inferencia con una sola GPU GB10 o GPUs consumer de gama alta con suficiente VRAM.
- Evaluacion de modelos y artefactos de investigacion: el modelo se publica como research-artifact, util para estudiar el impacto de la cuantizacion NVFP4 selectiva de expertos en modelos MoE.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la perdida en bits por caracter (menor es mejor) frente al modelo FP8 de referencia, medidos en vLLM sobre una NVIDIA GB10 con `--moe-backend marlin` y MTP con un token especulativo:

| Modelo | Wikipedia hungara | Negocios y legal hungaro | Wikipedia inglesa |
|---|---:|---:|---:|
| v2 FP8 (referencia) | 0,8484 | 0,6801 | 0,6627 |
| Este modelo (NVFP4) | 0,8515 (+0,37%) | 0,6826 (+0,36%) | 0,6644 (+0,26%) |
| Mismo pipeline, escalas weight-MSE sin datos | +0,41% | +0,54% | +0,26% |
| Mismo pipeline, calibracion solo hungara (40% legislacion) | +0,37% | +0,34% | +0,31% |
| Expertos NVFP4 de RadixArk injertados sobre v2 | +0,29% | +0,46% | +0,25% |
| Build solo hungaro, kernel W4A4 nativo (FlashInfer) en vez de Marlin | +0,98% | no disponible | no disponible |

Calidad y velocidad:

| Metrica | v2 FP8 | Este modelo |
|---|---:|---:|
| 300 tareas de escritura en hungaro, juez LLM ciego, 1-5 | 3,230 | 3,183 |
| Respuestas con error de contenido | 54 | 54 |
| `hu-knowledge-hallucination`, leyes de control, closed book, incorrectas: thinking off / on | 54,7% / 24,0% | 54,0% / 18,0% |
| Mismo test con seccion relevante suministrada: incorrectas, thinking off / on (180 leyes) | 0,4% / 1,1% | 0,2% / 0,9% |
| RAG, respuesta no presente en las cinco fuentes: rechaza, thinking off / on | 96,4% / 98,8% | 95,2% / 98,2% |

Ademas, el autor reporta que en una DGX Spark el modelo es un 15-18% mas rapido que el v2 FP8 en una peticion en hungaro y un 44-46% mas rapido con ocho peticiones paralelas, con aproximadamente 12 GB menos de memoria ocupada. Dos muestreos de calibracion con la misma receta difirieron como maximo 0,015 puntos porcentuales, por lo que las diferencias superiores a 0,05 puntos no son ruido de muestreo.

## Requisitos de hardware

- Memoria en disco: 46,9 GB (frente a 60 GB del v2 FP8).
- Memoria cargada en vLLM: 24,8 GiB de pesos (frente a 36,5 GiB del v2 FP8).
- GPU recomendadas: NVIDIA GB10 (DGX Spark), donde el autor realizo todas las evaluaciones; por la arquitectura NVFP4 y el backend Marlin, se recomiendan GPUs NVIDIA con soporte para kernels FP4/Marlin (Blackwell y similares).
- Cabe en GPU consumer: no disponible como dato explicito; con 24,8 GiB de pesos, una GPU consumer con 24 GB o mas de VRAM podria ser justa, pero no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM con `--moe-backend marlin` (recomendado por el autor); el formato de cuantizacion `modelopt` es especifico de NVIDIA Model Optimizer y no se mencionan otras opciones como llama.cpp u Ollama.
- Latencia y throughput: no se publican valores absolutos, solo mejoras relativas del 15-18% (una peticion) y 44-46% (ocho peticiones paralelas) frente al v2 FP8 en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-NVFP4 (este) | 35B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 | Hugging Face (k3dani) | Cuantizacion NVFP4 de expertos enrutados; fine-tune hungaro |
| k3dani/Qwen4-35B-A3B-hu-FP8 (v2) | 35B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 | Hugging Face (k3dani) | Version FP8 de referencia; 60 GB en disco, 36,5 GiB en vLLM |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 | Hugging Face (RadixArk) | Checkpoint NVFP4 sin fine-tune hungaro; plantilla de layout usada por este modelo |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 (segun el ecosistema Qwen; no confirmado en la informacion) | Hugging Face (Qwen) | Modelo base oficial sin fine-tune hungaro |

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento de Qwen ni de NVIDIA y no cuenta con su respaldo; el autor lo declara explicitamente.
- Solo hungaro e ingles: no hay soporte declarado para otros idiomas.
- La cuantizacion introduce una perdida pequena pero medible (0,26-0,37% en bits por caracter frente al FP8); en el kernel W4A4 nativo de FlashInfer la perdida sube al 0,98%, por lo que se recomienda usar Marlin.
- La calibracion incluye legislacion hungara, por lo que parte de la mejora en el conjunto de negocios y legal puede deberse a coincidencia de dominio; no se debe extrapolar a otros dominios.
- Riesgo de alucinacion: en closed book sobre leyes de control, el modelo acierta solo el 54,0% (thinking off) y el 18,0% (thinking on) de las respuestas incorrectas; sin fuentes suministradas, el riesgo de alucinacion es alto.
- El contexto maximo no esta publicado, lo que dificulta planificar despliegues con ventanas largas.
- El formato de cuantizacion `modelopt` y el requisito de vLLM con `--moe-backend marlin` limitan las opciones de despliegue a ecosistemas compatibles con NVIDIA.
- El modelo se publica como artefacto de investigacion, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero al ser un modelo derivado de Qwen4 conviene verificar las condiciones del modelo base.
- La tabla de embeddings n-gram (20,6 GB) proviene de un tercero (RadixArk) y su licencia Apache-2.0 se cita en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-NVFP4
- Modelo base (v2 FP8): https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Evaluacion hu-knowledge-hallucination: https://github.com/k3net/docai-evals/tree/master/evals/hu-knowledge-hallucination
