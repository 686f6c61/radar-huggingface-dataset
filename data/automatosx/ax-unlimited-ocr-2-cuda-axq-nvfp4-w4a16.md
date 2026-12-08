# AutomatosX/AX-Unlimited-OCR-2-CUDA-AXQ-NVFP4-W4A16

## Resumen

AX-Unlimited-OCR-2 CUDA AXQ NVFP4 W4A16 es una exportación cuantizada del modelo baidu/Unlimited-OCR-2, un sistema de reconocimiento óptico de caracteres (OCR) multimodal desarrollado por Baidu. La cuantización la firma AutomatosX mediante su toolkit AXQuant, que aplica cuantización RTN (round-to-nearest) a NVFP4 en pesos con activaciones declaradas en BF16 (esquema W4A16). El modelo base cuenta con 3.343.978.497 parámetros y está orientado a tareas de OCR multilingüe y procesamiento de documentos de varias páginas.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de compresión agresiva (4 bits por peso en formato NVFP4, nativo de las GPU Blackwell de NVIDIA) aplicada a un modelo de visión-lenguaje especializado en OCR. Por otro, y de forma crítica, el propio autor advierte de que se trata de una exportación de almacenamiento en fase de desarrollo: no se ha verificado ningún runtime de inferencia compatible, no existe certificación de calidad y el pack será reconstruido en una revisión futura.

Por tanto, este repositorio debe interpretarse como evidencia de formato y material de investigación sobre cuantización, no como un artefacto listo para producción. Cualquier evaluación de precisión OCR, latencia o throughput queda pendiente de validación por parte de la comunidad o del propio autor en la reconstrucción anunciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para OCR (model_type=unlimited-ocr, segunda generación con SR-SWA sparse routing, page-aware rotary positions y multi-page state) |
| Parametros totales | 3.343.978.497 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 en pesos (W4A16), escalas de bloque E4M3FN con group size 16, escalas globales FP32; activaciones BF16 sin cuantizar |
| Idiomas soportados | multilingüe (sin listado explícito de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors y custom_code |
| Tamano del repo | 2,9 GB |
| Modelo base | baidu/Unlimited-OCR-2 (revision 9cf077c4b206e0e2a31879df937b0b0bcba3661c) |
| Estado de runtime | no verificado (runtime_verified=false, quality_certified=false) |

## Arquitectura y entrenamiento

El modelo base Unlimited-OCR-2 es un sistema multimodal de OCR construido sobre un transformer con encoder de visión, proyector y cabecera de salida de texto. La segunda generación introduce diferencias arquitectónicas sustanciales respecto a Unlimited-OCR v1 pese a compartir el mismo `model_type`: incorpora SR-SWA (sparse routing con sliding window attention), posiciones rotatorias conscientes de página (page-aware rotary positions) y estado multi-página para el procesamiento de documentos extensos. El pack cuantizado conserva intactos 623 tensores, entre ellos los 108 tensores del router/indexer SR-SWA DASH, los encoders de visión, el proyector, las normalizaciones, los embeddings y la cabeza de salida.

La cuantización afecta a 2.196 matrices de atención de lenguaje, MLP y expertos, convertidas a NVFP4 E2M1 con escalas de bloque E4M3FN (grupo de 16) y escalas globales FP32. El encoder de referencia empleado fue una implementación explícita en NumPy (`backend=numpy-reference`), y los digests SHA-256 de los pesos fuente se verificaron contra los objetos LFS del Hub. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni MTP en este pack; el autor declara explícitamente que no se formula ninguna afirmación de aceleración.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes y documentos, heredado del modelo base Baidu Unlimited-OCR-2.
- Procesamiento de documentos multi-página gracias al estado multi-página y a las posiciones rotatorias conscientes de página.
- Soporte multilingüe (la model card declara `multilingual` sin enumerar idiomas concretos).
- Comprensión de visión-lenguaje: encoder de visión más proyector hacia el espacio de lenguaje.
- Enrutamiento disperso SR-SWA para atención eficiente en ventanas deslizantes.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede procesar documentos escaneados de varias páginas aprovechando el estado multi-página y las posiciones rotatorias conscientes de página, lo que resulta adecuado para expedientes con estructura repetitiva.
- Extracción de datos de facturas y albaranes: el pipeline de OCR sobre imágenes permitiría convertir documentos contables en texto estructurado, si bien la falta de runtime verificado obliga a validar primero la precisión sobre el pack cuantizado.
- Investigación en cuantización NVFP4: el repositorio sirve como caso de estudio de exportación W4A16 con compressed-tensors, útil para quienes desarrollan toolkits de cuantización o integraciones en GPU Blackwell.
- Evaluación de formatos de almacenamiento: los ficheros `axquant_cuda_plan.json` y `axquant_cuda_manifest.json` permiten auditar la asignación por tensor y la correspondencia entre plan y payloads emitidos.
- Benchmarking de degradación por cuantización: comparar la salida del pack NVFP4 frente al BF16 original (una vez exista runtime) permitiría medir la pérdida de precisión OCR a 4 bits.
- Docencia y formación técnica: como ejemplo documentado de las diferencias entre arquitecturas de primera y segunda generación de un mismo `model_type`, y de los riesgos de publicar packs sin verificación de runtime.
- Procesamiento multilingüe de documentos: si el modelo base mantiene su cobertura multilingüe, podría aplicarse a digitalización de contratos o correspondencia en varios idiomas, previa validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que las comprobaciones realizadas (layout de almacenamiento, hashes de origen, igualdad de tensores preservados y cobertura completa del índice de salida) no establecen precisión OCR, funcionalidad con documentos largos, throughput ni cotas de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El pack ocupa 2,9 GB en disco, pero no se han publicado mediciones de memoria en runtime.
- GPU recomendadas: el formato NVFP4 es nativo de las GPU NVIDIA Blackwell (serie RTX 50 y B200/GB200); su uso en arquitecturas anteriores requeriría emulación o no estaría soportado.
- Compatibilidad con GPU de consumo: no verificada. No hay evidencia de que el pack cargue en ninguna GPU concreta.
- Opciones de despliegue: no disponible. El autor indica que no se ha probado la carga ni la generación en CUDA, vLLM, SGLang, Transformers ni AX Engine para este pack exacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| AX-Unlimited-OCR-2 CUDA AXQ NVFP4 W4A16 | 3.343.978.497 | no disponible | NVFP4 W4A16 | MIT | Development, runtime no verificado |
| baidu/Unlimited-OCR-2 (BF16) | no disponible en la informacion | no disponible | BF16 | MIT | Modelo base de referencia |
| Unlimited-OCR v1 | no disponible en la informacion | no disponible | no disponible | no disponible | Generacion anterior, arquitectura distinta |

No se dispone de datos de rendimiento comparativo entre estas variantes. La comparación se limita a parámetros, licencia y estado de disponibilidad.

## Limitaciones y advertencias

- Runtime no verificado: no existe ningún comando de inferencia validado para este repositorio; las instrucciones del modelo BF16 original no pueden asumirse compatibles con los nombres de tensor empaquetados.
- Calidad no certificada: `quality_certified=false`; no se ha medido precisión OCR ni comportamiento con documentos largos.
- Pack en reconstrucción: el autor anuncia que el repositorio se reconstruirá con el toolkit AXQuant mejorado y se reemplazará como nueva revisión; se recomienda fijar un commit si se depende de los ficheros actuales.
- Requisito de doble integración: un runtime necesita tanto el grafo de segunda generación como la integración del almacenamiento NVFP4.
- Arquitectura incompatible con v1: pese a compartir `model_type`, Unlimited-OCR-2 difiere de la primera generación, lo que puede romper cargadores que asuman la arquitectura antigua.
- Sesgos y alucinaciones: no documentados en la información proporcionada; al ser un modelo OCR, persiste el riesgo de transcripción errónea en imágenes de baja calidad o idiomas poco representados.
- Restricciones de licencia: MIT permite uso comercial, pero el pack conserva avisos de Baidu y los ficheros de código originales no están adaptados para consumir tensores NVFP4.
- Sin afirmaciones de aceleración: el autor no formula ninguna promesa de MTP ni de speedup; no deben extrapolarse ganancias de rendimiento por el simple hecho de usar 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Unlimited-OCR-2-CUDA-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2/tree/9cf077c4b206e0e2a31879df937b0b0bcba3661c
- Ficheros de plan y manifiesto incluidos en el repo: `axquant_cuda_plan.json`, `axquant_cuda_manifest.json`
- Model card original incluida: `UPSTREAM_README.md` (en el repositorio)
- Licencia original de Baidu incluida: `LICENSE` (en el repositorio)
- Paper, blog, demo o repositorio de código adicionales: no disponible en la información proporcionada.
