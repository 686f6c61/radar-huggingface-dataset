# AutomatosX/AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A4 es una cuantizacion NVFP4 (W4A4) del modelo DeepSeek-OCR-2 de DeepSeek, publicada por AutomatosX bajo el toolkit AXQuant. El modelo base es un transformer de vision-lenguaje especializado en reconocimiento optico de caracteres (OCR) y conversion de imagenes de documentos a texto estructurado, con 3.389.119.360 parametros totales en su checkpoint original BF16.

La cuantizacion convierte las proyecciones de texto seleccionadas a FP4 E2M1 en pesos y activaciones, con escalas de bloque E4M3FN cada 16 valores y escalas globales FP32, manteniendo en BF16 las partes protegidas (vision, proyector, routers, embeddings, normas y LM head). El resultado son 2.602.844.160 parametros en NVFP4 distribuidos en 2.196 tensores, con 511 tensores protegidos verificados por dtype e igualdad de valor.

Es relevante porque demuestra la ejecucion nativa de FP4 en vLLM 0.25.1 sobre GPUs consumer de ultima generacion (RTX 5090) y sobre plataformas ARM (Thor), reduciendo el peso del checkpoint a 3.037.806.416 bytes. No obstante, el propio autor lo etiqueta como development preview y advierte de que no constituye una certificacion de calidad ni una evaluacion OCR en held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (transformer vision-lenguaje para OCR) |
| Parametros totales | 3.389.119.360 (checkpoint original BF16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1 pesos/activaciones, escalas de bloque E4M3FN cada 16 valores, escalas globales FP32); capas protegidas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm, custom_code |

## Arquitectura y entrenamiento

El modelo base DeepSeek-OCR-2 emplea la arquitectura deepseek_vl_v2, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje para tareas de image-text-to-text orientadas a OCR. La cuantizacion AXQuant aplica RTN (round-to-nearest) con calibracion de rangos ligada a la fuente: se capturan las entradas BF16 de las capas Linear y se reproducen todos los expertos de origen sobre los estados ocultos observados, incluidos los no enrutados, para medir rangos de down-projection. El plan registra recuentos de muestras, maximos y un margen de 1,25 sobre el rango de activacion.

Las escalas globales de pesos y activaciones se comparten entre proyecciones fusionadas y tablas de expertos completas. No se emplea AWQ ni se mide sensibilidad de pesos; es una conversion RTN con calibracion de rango ligada a la fuente, no una certificacion amplia de calidad. La conversion se realizo con el codificador de pesos explicito `numpy-reference` y se valido en dos GPUs NVIDIA distintas. El autor advierte de que este build de desarrollo no esta publicado en las wheels antiguas de AXQuant y que el mismo incluye un adaptador OCR.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos (image-text-to-text).
- Conversion de documentos escaneados a texto estructurado (lineas de factura, totales, identificadores).
- Ejecucion nativa de kernels FP4 en vLLM (`CutlassNvFp4LinearKernel` y `FLASHINFER_CUTLASS` / `VLLM_CUTLASS`).
- Soporte de chunked prefill en el runtime probado.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Vision: si (pipeline image-text-to-text).

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo puede extraer lineas de texto como identificadores y totales (en el smoke test reconoce "Invoice 12345" y "Total USD 42.50"), lo que lo hace adecuado para pipelines de contabilidad automatizada.
- Procesamiento OCR en GPUs consumer: al ejecutarse de forma nativa en FP4 sobre una RTX 5090, permite montar estaciones de digitalizacion locales sin depender de GPUs de centro de datos.
- Despliegue en plataformas ARM de bajo consumo: el smoke test sobre Thor con `--memory-fraction 0.055` demuestra viabilidad en entornos embebidos o de borde para captura de documentos.
- Extraccion de texto en flujos de gestion documental: la ventana de contexto no esta documentada, pero el pipeline image-text-to-text permite alimentar paginas escaneadas y obtener texto para indexacion posterior.
- Prototipado de OCR especializado: util para equipos que quieran evaluar la viabilidad de FP4 en tareas de vision-lenguaje antes de comprometerse con una version certificada.
- Integracion en servicios vLLM existentes: al usar `trust_remote_code=False` y la libreria vllm, se puede incorporar en infraestructura ya basada en vLLM 0.25.1 sin instalar AXQuant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el smoke test no es una evaluacion OCR en held-out y que no se reclama ninguna cifra de velocidad ni certificacion de calidad. Los unicos datos de runtime son las comprobaciones de kernel nativo:

| GPU | Kernel Linear / MoE | Comprobaciones de pagina |
|---|---|---|
| GeForce RTX 5090 | CutlassNvFp4LinearKernel / FLASHINFER_CUTLASS | Superadas |
| Thor | CutlassNvFp4LinearKernel / VLLM_CUTLASS | Superadas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 3.037.806.416 bytes, por lo que la huella en memoria es del orden de 3 GB para los pesos, mas overhead de runtime.
- GPU probadas: GeForce RTX 5090 (consumer, arquitectura Blackwell) y Thor (ARM).
- Cabe en GPU consumer: si, al menos en RTX 5090; no se confirma en otras.
- Opciones de despliegue: vLLM 0.25.1 con PyTorch 2.11.0+cu130 y CUDA 13.0; script `examples/ocr_smoke.py` incluido. No compatible con Marlin ni emulacion (falla si no se exige FP4 nativo).
- Ajuste de memoria: `--memory-fraction 0.30` en el ejemplo general y `0.055` en la receta probada para Thor.
- Latencia y throughput: no disponibles; el autor advierte de que los warnings de eager-mode/JIT/autotune pueden afectar a la latencia y no emite ninguna afirmacion de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A4 | 3.389.119.360 (BF16 original); 2.602.844.160 en NVFP4 | no disponible | NVFP4 W4A4 + BF16 protegido | apache-2.0 | Hugging Face, development preview |
| deepseek-ai/DeepSeek-OCR-2 | 3.389.119.360 | no disponible | BF16 | apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la unica comparacion posible es con el checkpoint original BF16 del que deriva.

## Limitaciones y advertencias

- Build de desarrollo: el autor lo etiqueta como development preview y anuncia una reconstruccion con el toolkit AXQuant mejorado; los archivos actuales quedaran en el historial y conviene fijar un commit.
- Sin certificacion de calidad: los campos del manifiesto permanecen en `runtime_verified=false` y `quality_certified=false`; no se reclama Tier 1/2 ni release GA.
- Evaluacion OCR no valida: la misma pagina autogenerada se uso para calibracion y validacion; no es una evaluacion en held-out y solo comprueba tres lineas de texto y prefijos de linea repetida.
- Cobertura limitada del smoke test: no cualifica markup, bounding boxes, precision OCR general, concurrencia ni velocidad.
- Divergencia potencial respecto a BF16: los tokens de layout y prefijo pueden diferir del modelo original.
- Requisito estricto de FP4 nativo: Marlin o emulacion fallan; el script exige `--require-native-fp4`.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado de desarrollo preview desaconseja produccion sin validacion propia.
- Sesgos y alucinaciones: no documentados en la informacion proporcionada; dado que es un modelo OCR, persiste el riesgo de transcripcion erronea en documentos de baja calidad.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-DeepSeek-OCR-2-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2/tree/aaa02f3811945a91062062994c5c4a3f4c0af2b0
- Artefactos incluidos en el repo: `axquant_cuda_plan.json`, `axquant_cuda_manifest.json`, `activation_calibration.json`, `calibration/`, `provenance.json`, `development_runtime_smoke.json`, `runtime_audit.json`, `SHA256SUMS.txt`, `examples/ocr_smoke.py`, `LICENSE.txt`.
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
