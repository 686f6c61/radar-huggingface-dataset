# AutomatosX/AX-Qwen3-VL-8B-Instruct-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Qwen3-VL-8B-Instruct-CUDA-AXQ-NVFP4-W4A4 es una cuantizacion de desarrollo del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por AutomatosX mediante su toolkit propietario AXQuant. El modelo base es un transformer denso de 8.767 millones de parametros (8,77 mil millones) que procesa imagen y texto para generar respuestas conversacionales. Esta variante reduce las proyecciones lineales del modelo de lenguaje a formato NVFP4 (E2M1 de 4 bits para pesos y activaciones, escalas E4M3FN por bloques de 16 valores y escalas globales FP32), mientras conserva en BF16 original la torre de vision completa, los mergers DeepStack, los embeddings, las normas y la cabeza LM.

La relevancia de esta ficha es acotada y conviene subrayarla: se trata de una *development preview* explicitamente no certificada, pensada para validar el pipeline de inferencia nativo NVFP4 en vLLM sobre GPUs Blackwell. El autor indica que el pack sera reconstruido con una version mejorada del toolkit y sustituido por una nueva revision en el mismo repositorio. El modelo no incorpora cabeza MTP (multi-token prediction) porque el checkpoint oficial de Qwen3-VL no la entrena, y la cuantizacion no la anade.

Con 34 descargas y 0 likes en el momento de la consulta, el artefacto debe tratarse como evidencia tecnica de conversion, no como un modelo listo para produccion. Su interes real esta en el formato: W4A4 NVFP4 con kernels Cutlass nativos, verificado sobre RTX 5090 y Jetson Thor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3-VL), sin MoE |
| Parametros totales | 8.767.123.696 (modelo base); 6.945.767.424 en NVFP4 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A4: pesos e inputs E2M1 FP4, escalas E4M3FN por 16 valores, escalas globales FP32; torre de vision y capas protegidas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 7,5 GB de repo; 7.549.895.744 bytes de pesos exportados |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso con torre de vision y mecanismo DeepStack para fusionar representaciones visuales en varias profundidades del decodificador. Esta variante no reentrena ni aplica RLHF/DPO adicional: parte del checkpoint oficial en la revision inmutable `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b` y aplica cuantizacion RTN (round-to-nearest) mediante el codificador de pesos `numpy-reference` de AXQuant, sin AWQ. Se seleccionan 252 tensores del modelo de lenguaje y se protegen 498 tensores (torre de vision, mergers, embeddings, normas y LM head), que se verifican por igualdad contra los valores BF16 originales.

La calibracion observa las entradas BF16 originales de cada matriz seleccionada, fija checksums de origen, formas de columna, numero de muestras y la imagen de test, y aplica un margen de rango de activacion de 1,25. Las proyecciones fusionadas Q/K/V y gate/up comparten escalas globales, mientras que las escalas de bloque de entrada se calculan dinamicamente durante la inferencia. No hay tensores n-gram en esta familia ni cabeza MTP entrenada. La ejecucion se valido con vLLM 0.25.1, PyTorch 2.11.0+cu130 y CUDA 13.0 sobre RTX 5090 y Jetson Thor, con 144 modulos `CutlassNvFp4LinearKernel` nativos por worker y prefill troceado activado; se rechazan explicitamente Marlin y la emulacion.

## Capacidades

- Generacion de texto conversacional multi-turno a partir de entradas imagen-texto (pipeline `image-text-to-text`).
- Comprension de imagenes y OCR: la prueba de humo del autor verifica el reconocimiento de tres lineas de una pagina de test en ingles.
- Razonamiento visual basico y respuesta a preguntas sobre documentos escaneados, sujeto a la ausencia de certificacion de calidad.
- Soporte de plantilla de chat retenida del tokenizer original de Qwen3-VL.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (codigo, matematicas, tool calling, agentes, multilingue): no verificadas en esta cuantizacion y, por tanto, no garantizadas.
- Sin modo thinking verificado, sin audio y sin cabeza MTP para decodificacion especulativa.

## Casos de uso

- Validacion de kernels NVFP4 en Blackwell: usar el pack para comprobar que vLLM 0.25.1 carga los 144 modulos Cutlass nativos y ejecuta el smoke test con `--require-native-fp4`, antes de adoptar el formato en otros modelos.
- Pruebas de OCR en dispositivos de borde: el recetario probado en Jetson Thor con `--memory-fraction 0.065` sirve para medir si un modelo VL de 8B cuantizado cabe y responde en hardware embebido.
- Benchmarking de latencia y memoria: comparar consumo de VRAM y throughput frente al BF16 original en RTX 5090 para decidir si el ahorro de 4 bits compensa la perdida de precision.
- Prototipado de pipelines imagen-texto en investigación: entornos donde se necesita un modelo VL pequeno con licencia Apache-2.0 y no se requiere certificacion de calidad.
- Evaluacion de toolkits de cuantizacion: servir como referencia reproducible (con `provenance.json`, `activation_calibration.json` y `SHA256SUMS.txt`) para auditar el proceso RTN de AXQuant frente a alternativas como AWQ o GPTQ.
- Docencia y experimentacion: demonstrar el flujo completo de conversion BF16 a NVFP4 con capas protegidas y verificacion de igualdad de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la prueba de ejecucion es una unica pagina en ingles generada y usada tambien para calibracion, no una certificacion de calidad sobre datos held-out, y que no establece razonamiento visual general, precision de video, OCR multilingue, comportamiento en contexto largo ni velocidad de inferencia. El manifiesto del conversor permanece con `runtime_verified=false` y `quality_certified=false`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 7,5 GB y el autor ejecuta con `--memory-fraction 0.30` en RTX 5090 y `--memory-fraction 0.065` en Jetson Thor, lo que sugiere un consumo efectivo muy inferior al BF16.
- GPUs validadas: NVIDIA RTX 5090 y Jetson Thor (arquitectura Blackwell, necesaria para kernels NVFP4 nativos).
- GPUs no validadas: el autor rechaza Marlin y emulacion, por lo que GPUs Ampere o Ada no estan soportadas por esta ruta.
- Despliegue: vLLM 0.25.1 con PyTorch 2.11.0+cu130 y CUDA 13.0; se requiere Pillow para el ejemplo de smoke test.
- Latencia y throughput: no disponibles; los mensajes de arranque en modo eager, JIT y autotuning pueden afectar la latencia.
- Script de prueba: `python examples/image_text_smoke.py --model . --image calibration/nvfp4-ocr-smoke-page.png --output image-text-runtime.json --require-native-fp4 --memory-fraction 0.30`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| AX-Qwen3-VL-8B-Instruct-CUDA-AXQ-NVFP4-W4A4 | 8,77 B (6,95 B en NVFP4) | no disponible | NVFP4 W4A4 nativa | Apache-2.0 | Development preview, 34 descargas |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,77 B | no disponible en esta ficha | BF16 | Apache-2.0 | Modelo oficial de referencia |
| Otros packs AXQuant del mismo autor | no disponible | no disponible | NVFP4 / otras | Apache-2.0 (presumible) | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada. La comparacion se limita a parametros, formato y estado de publicacion.

## Limitaciones y advertencias

- Artefacto de desarrollo no certificado: el propio autor lo describe como evidencia de desarrollo, no como certificado de calidad; el manifiesto mantiene `quality_certified=false`.
- Rebuild anunciado: el pack sera sustituido por una nueva revision con el toolkit AXQuant mejorado; se recomienda fijar un commit si se depende de los ficheros actuales.
- Sin MTP: no hay decodificacion especulativa disponible, lo que limita el throughput frente a variantes con cabeza MTP.
- Validacion restringida: la unica prueba publicada es una pagina OCR en ingles generada por el propio autor; no hay evidencia de razonamiento visual general, video, OCR multilingue ni contexto largo.
- Riesgo de alucinacion: inherente al modelo base y no mitigado por la cuantizacion; sin datos de evaluacion en esta variante.
- Sesgos: no documentados en la informacion disponible; heredables del modelo base Qwen3-VL.
- Idiomas: no declarados en la model card; el smoke test solo cubre ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la falta de certificacion de calidad desaconseja produccion sin evaluacion propia.
- Compatibilidad de hardware: requiere GPUs Blackwell con kernels NVFP4 nativos; Marlin y emulacion se rechazan explicitamente.
- Dependencias estrictas: vLLM 0.25.1, PyTorch 2.11.0+cu130 y CUDA 13.0; otras combinaciones no estan validadas.

## Enlaces

- Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-VL-8B-Instruct-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Repositorio del modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Artefactos de auditoria citados en la model card: `runtime_audit.json`, `provenance.json`, `axquant_cuda_plan.json`, `axquant_cuda_manifest.json`, `activation_calibration.json`, `development_runtime_smoke.json`, `SHA256SUMS.txt` (disponibles en el repositorio del modelo)
- Script de smoke test: `examples/image_text_smoke.py` (incluido en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
