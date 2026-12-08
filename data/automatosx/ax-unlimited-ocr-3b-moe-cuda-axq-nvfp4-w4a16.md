# AutomatosX/AX-Unlimited-OCR-3B-MoE-CUDA-AXQ-NVFP4-W4A16

## Resumen

AX-Unlimited-OCR-3B-MoE-CUDA-AXQ-NVFP4-W4A16 es una conversión cuantizada del checkpoint baidu/Unlimited-OCR, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) con arquitectura Mixture of Experts y 3.336.106.240 parámetros en su forma original. Lo publica AutomatosX bajo licencia MIT y está empaquetado con su propia herramienta AXQuant, que aplica un empaquetado de pesos NVFP4 mediante round-to-nearest (RTN), sin usar AWQ en ningún punto del proceso.

El objetivo del paquete es reducir el peso del checkpoint de aproximadamente 6,7 GB en BF16 a 2,93 GB, manteniendo en BF16 las partes sensibles (visión, routers, embeddings, normalización y LM head) y comprimiendo solo las proyecciones de atención, MLP y expertos individuales del decodificador de lenguaje. El resultado es un checkpoint W4A16: pesos FP4 con escalas de bloque E4M3FN y activaciones en BF16, sin cuantización de activaciones.

Es relevante ahora porque demuestra una ruta de compresión agresiva para modelos MoE multimodales sobre hardware NVIDIA reciente (Blackwell), con evidencia de ejecución en vLLM 0.25.1 sobre RTX 5090 y Thor. No obstante, el propio autor lo etiqueta como development preview y advierte de que será reconstruido con una versión mejorada de la herramienta, por lo que debe tratarse como evidencia de desarrollo y no como un artefacto certificado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Experts (modelo base baidu/Unlimited-OCR); detalles de capas y número de expertos no disponibles |
| Parametros totales | 3.336.106.240 (original); 2.602.844.160 en el checkpoint NVFP4 empaquetado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos E2M1 FP4, escalas de bloque E4M3FN de 16 valores, activaciones BF16); tensores protegidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 2.931.515.952 bytes (un único archivo de pesos) |
| Tensores | 2.196 tensores cuantizados; 514 tensores protegidos en precisión original |
| Biblioteca de inferencia | vLLM (probado con vLLM 0.25.1) |
| Hardware objetivo | NVIDIA (kernels Marlin NVFP4; probado en RTX 5090 y Thor) |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-OCR, un checkpoint multimodal de tipo image-text-to-text con arquitectura Mixture of Experts y 3.336.106.240 parámetros. La model card del paquete cuantizado no detalla la composición interna (número de capas, número de expertos, dimensión oculta) ni los datos de entrenamiento originales: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Esa información correspondería a la model card del modelo base, que no forma parte de la información disponible.

La innovación técnica de este paquete es la conversión AXQuant: un empaquetado RTN de pesos en NVFP4 sobre las proyecciones de atención de lenguaje, MLP y expertos individuales, dejando intactos en BF16 los tensores de visión, routers, embeddings, normalización y LM head. Las proyecciones paralelas Q/K/V y gate/up comparten escalas globales para permitir la fusión en tiempo de ejecución. El codificador de referencia usado en la exportación es el `numpy-reference` de AXQuant, con paridad de bytes verificada por separado para el codificador CUDA en pruebas con GPU real. El SHA-256 de los pesos originales se verificó contra el objeto inmutable del Hub (revisión `07dea832e22aefee32ad281d4b80551282e1c168`).

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de documentos: el pipeline es image-text-to-text y está orientado a extraer texto de páginas escaneadas o capturas.
- Generación de texto asociada a la imagen de entrada, con soporte de etiquetas think según el modelo base (no confirmado en la información disponible).
- Procesamiento multimodal imagen-texto mediante los procesadores OCR nativos de vLLM.
- Inferencia con atención de visión Torch SDPA y atención de texto Triton en el ejemplo de reproducción incluido.
- Ejecución sobre kernels Marlin NVFP4 (`MarlinNvFp4LinearKernel`) y backend MoE `MARLIN` NVFP4 en vLLM.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni otros idiomas distintos del inglés (la página de prueba del smoke es en inglés).

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede extraer líneas de texto como números de factura e importes de una página escaneada; el smoke incluido reconoce exactamente "Invoice 12345" y "Total USD 42.50", lo que lo hace adecuado para pipelines de captura de documentos estructurados.
- Procesamiento de formularios y documentos administrativos en lote: al ser un checkpoint de 2,93 GB con cuantización FP4, permite desplegar OCR en GPUs de consumo Blackwell (RTX 5090) sin depender de un clúster de A100/H100.
- Extracción de texto en aplicaciones de archivo y gestión documental: integrable vía vLLM como servicio image-text-to-text con procesadores OCR nativos, lo que simplifica la exposición de un endpoint HTTP para digitalización bajo demanda.
- Prototipado e investigación en cuantización: sirve como evidencia reproducible de la ruta AXQuant NVFP4 W4A16 sobre un MoE multimodal, útil para equipos que evalúan compresión de modelos OCR antes de adoptar la versión W4A4.
- Despliegue en dispositivos edge con GPU NVIDIA (por ejemplo Thor): el autor documenta una receta con `--memory-fraction 0.035` para Thor, lo que apunta a escenarios de OCR embebido con memoria limitada.
- Validación comparativa de precisión de cuantización: al conservar 514 tensores en BF16 y ofrecer un control BF16, permite medir la degradación introducida por el empaquetado FP4 en tareas de OCR antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una prueba de humo cualitativa de una página en inglés:

| GPU | Carga del checkpoint NVFP4 | Líneas de texto esperadas con min_tokens=16 |
|---|---|---|
| GeForce RTX 5090 | Correcta | Las tres presentes |
| Thor | Correcta | Las tres presentes |

Las tres líneas esperadas eran "AXQuant NVFP4", "Invoice 12345" y "Total USD 42.50". El autor advierte que se trata de comprobaciones de una sola página y que no certifican calidad OCR ni rendimiento. También documenta un comportamiento de EOS temprano con el mínimo de tokens por defecto (cero) en RTX 5090, que se corrige con `min_tokens=16`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 2,93 GB; con overhead de activaciones, caché KV y procesadores de visión, el autor usa `--memory-fraction 0.30` en RTX 5090 y `0.035` en Thor para el smoke de una página. El consumo real para documentos y concurrencia requiere dimensionado independiente.
- GPU recomendadas: NVIDIA con soporte de kernels Marlin NVFP4, es decir, generación Blackwell. Probado en GeForce RTX 5090 y en Thor.
- Cabe en GPU de consumo: sí, en RTX 5090 (Blackwell). No hay evidencia de funcionamiento en GPUs Ampere o Ada en la información disponible.
- Opciones de despliegue: vLLM 0.25.1 con PyTorch 2.11.0+cu130 y CUDA 13.0; kernels `MarlinNvFp4LinearKernel` y backend MoE `MARLIN` NVFP4. El ejemplo incluido habilita chunked prefill y usa Torch SDPA para visión y Triton para texto.
- Latencia y throughput: no disponibles. La model card no publica métricas de velocidad; solo indica que el paquete W4A16 usa compresión weight-only Marlin y que el sucesor W4A4 verifica kernels nativos CUTLASS y MoE cuantizado nativo en ambas GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Unlimited-OCR-3B-MoE-CUDA-AXQ-NVFP4-W4A16 | 3,34 B (2,60 B empaquetados) | no disponible | NVFP4 W4A16 | MIT | Hugging Face, 48 descargas |
| AX-Unlimited-OCR-3B-MoE-CUDA-AXQ-NVFP4-W4A4 | no disponible | no disponible | NVFP4 W4A4 | no disponible | Hugging Face (sucesor recomendado por el autor) |
| baidu/Unlimited-OCR | 3,34 B | no disponible | BF16 original | MIT | Hugging Face (modelo base) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes. La diferencia principal entre el paquete W4A16 y el W4A4 es que el segundo verifica cómputo FP4 nativo con kernels CUTLASS y MoE cuantizado nativo en RTX 5090 y Thor, mientras que el W4A16 usa compresión weight-only Marlin.

## Limitaciones y advertencias

- Estado development preview: el autor anuncia que el paquete será reconstruido con una versión mejorada de AXQuant y reemplazado como nueva revisión; recomienda fijar un commit si se depende de los archivos actuales.
- Sin certificación de calidad: la model card declara explícitamente que no se certifican calidad OCR, rendimiento, exactitud MTP ni velocidad. La evidencia de ejecución es de una sola página en inglés.
- Comportamiento de EOS temprano: con el mínimo de tokens por defecto (cero), la ejecución en RTX 5090 terminó antes de producir el contenido de la página; también ocurrió en el control BF16. Se requiere `min_tokens=16` en el ejemplo, pero el autor aclara que no es una garantía general de precisión OCR.
- Sin cuantización de activaciones: el paquete es W4A16, por lo que no aprovecha el cómputo FP4 nativo de Blackwell; el propio autor remite al sucesor W4A4 para cómputo FP4 verificado.
- Idiomas: no se especifican idiomas soportados; la única prueba documentada es en inglés.
- Sesgos y alucinación: no hay información sobre sesgos conocidos ni tasas de alucinación en la documentación disponible.
- Contexto: no se documenta la longitud de contexto del modelo base en esta ficha.
- Licencia MIT: permite uso comercial, pero el estado de desarrollo y la falta de certificación desaconsejan su uso en producción sin validación independiente con documentos reales y pruebas de concurrencia.
- Memoria: el dimensionado de memoria para documentos reales y concurrencia debe hacerse de forma independiente; el smoke de una página no es representativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Unlimited-OCR-3B-MoE-CUDA-AXQ-NVFP4-W4A16
- Modelo base baidu/Unlimited-OCR: https://huggingface.co/baidu/Unlimited-OCR
- Sucesor W4A4 recomendado por el autor: https://huggingface.co/AutomatosX/AX-Unlimited-OCR-3B-MoE-CUDA-AXQ-NVFP4-W4A4
- Archivo de auditoría de runtime (incluido en el repo): runtime_audit.json
- Evidencia de smoke de desarrollo (incluida en el repo): development_runtime_smoke.json
- Plan de cuantización CUDA (incluido en el repo): axquant_cuda_plan.json
- Manifiesto CUDA (incluido en el repo): axquant_cuda_manifest.json
