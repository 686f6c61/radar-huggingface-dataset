# IteraCompute/DeepSeek-OCR-NVFP4

## Resumen
IteraCompute/DeepSeek-OCR-NVFP4 es una cuantizacion mixta NVFP4 (W4A16) del modelo deepseek-ai/DeepSeek-OCR, un VLM MoE disperso con 3.300 millones de parametros disenado para compresion optica de documentos y OCR de alta resolucion. Lo publica IteraCompute, un tercero especializado en cuantizacion de pesos abiertos, con licencia MIT heredada del modelo base.

La aportacion principal es la reduccion del checkpoint de 6,21 GiB (BF16) a 2,94 GiB (-52,7%), manteniendo en BF16 nativo los subsistemas criticos para la calidad del OCR: el vision encoder de 24 capas, el encoder SAM de 12 capas, el proyector, las 12 capas de self-attention, los expertos compartidos y los routers del MoE. Solo se cuantizan las 2.115 proyecciones de expertos enrutados y MLP densos.

Es relevante porque permite ejecutar un VLM de OCR de contexto largo en GPU de consumo de 4-6 GB, algo inviable con el checkpoint original en BF16. El modelo soporta ingles, chino y multilingue, usa la libreria vLLM y requiere NVIDIA Blackwell para las instrucciones NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con encoder visual (DeepseekOCRForCausalLM, deepseek_vl_v2); vision transformer de 24 capas + SAM de 12 capas + proyector |
| Parametros totales | 3.300 millones (modelo base) |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 3.3B contextos de compresion optica segun la model card (longitud efectiva no detallada; no disponible) |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 (W4A16); modulos visuales, atencion, expertos compartidos, routers, embeddings, lm_head y RMSNorms en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 6.940 tensores; 2.94 GiB |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-OCR (arXiv:2510.18234), un VLM de arquitectura sparse MoE que combina un vision transformer de 24 capas con un encoder SAM de 12 capas y un proyector hacia el decoder de lenguaje, cuyo backbone es un MoE disperso con expertos compartidos y un router (mlp.gate). El proposito declarado es la compresion optica de documentos: tokenizar imagenes a alta resolucion y reducirlas a un numero compacto de tokens de contexto antes de la generacion. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion de IteraCompute, realizada por streaming desde el commit fijado 9f30c71f441d010e5429c532364a86705536c53a, aplica NVFP4 solo a las 2.115 proyecciones de expertos enrutados y MLP densos (1,28 GiB cuantizados), protegiendo el resto en BF16 (1,65 GiB). Los escalos globales se fusionan en FP32 (weight_global_scale). Se reporta una fidelidad media de 20,440 dB de SQNR (minimo 20,41 dB, RMSE aproximado del 9,51%), y el artefacto incluye la comprobacion estructural scripts/validate_artifact.py, SHA256SUMS y quantization-run.json.

## Capacidades
- Generacion de texto a partir de imagen (image-text-to-text) orientada a OCR de documentos, con alta fidelidad en vision y tokenizacion de alta resolucion.
- Compresion optica de documentos largos para reducir el consumo de contexto.
- Razonamiento visual basicico y extraccion estructurada de contenido documental.
- Capacidad multilingue limitada a ingles, chino y textos multilingues segun la model card.
- Compatible con tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- No se documentan capacidades de audio ni de modo thinking; las etiquetas think no aparecen en la model card.
- Integracion nativa con vLLM (libreria declarada) y codigo personalizado (custom_code) requerido por la arquitectura vision-language.

## Casos de uso
- Digitalizacion masiva de archivos escaneados: el modelo convierte imagenes de documentos en texto estructurado y, al comprimir opticamente las paginas en tokens compactos, permite procesar lotes grandes sin agotar la ventana de contexto.
- Extraccion de datos de facturas y formularios en pipelines documentales: la preservacion en BF16 del vision encoder y del encoder SAM mantiene la fidelidad en texto pequeno y tablas a alta resolucion, adecuada para campos criticos.
- Atencion al cliente con documentos adjuntos: desplegado con vLLM en una GPU de 4-6 GB, puede extraer contenido de contratos o justificantes enviados por usuarios en servicio multi-turno.
- Digitalizacion en el borde: al ocupar 2,94 GiB, cabe en estaciones de trabajo o equipos con GPU de consumo, lo que facilita OCR local en entornos sin conexion o con requisitos de privacidad.
- Procesamiento de documentos bilingues ingles-chino: los idiomas declarados cubren el caso comun de comercio electronico y documentacion tecnica en ambos idiomas.
- Generacion de datasets de OCR para investigacion: el checkpoint cuantizado permite ejecutar evaluaciones a escala reduciendo el coste de GPU frente al BF16.
- Indexacion para RAG documental: extraer texto de PDFs y escaneos antes de almacenarlo en un indice vectorial, con cuantizacion 4 bits para recortar el coste de memoria en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion: SQNR medio de 20,440 dB (minimo 20,41 dB) y RMSE aproximado del 9,51% sobre las proyecciones lineales cuantizadas, sin comparativa contra el BF16 en tareas de benchmark (MMLU, OCRBench, etc.).

## Requisitos de hardware
- VRAM para inferencia: el checkpoint safetensors ocupa 2,94 GiB (3,15 GB); en ejecucion hay que sumar KV cache, activaciones y el codigo personalizado del VLM.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, PRO 6000, B200) para soporte nativo de NVFP4; el checkpoint alternativo MXFP4 de IteraCompute amplia a Hopper/Ampere (Marlin) y AMD ROCm.
- Cabe en GPU de consumo: si, segun la model card en 1 GPU de 4-6 GB; el BF16 original se recomienda en 1 GPU de 12 GB incluyendo KV cache.
- Opciones de despliegue: vLLM (libreria declarada y seccion "Serve with vLLM" en la model card); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio en Hugging Face: 3,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/DeepSeek-OCR-NVFP4 | 3.3B (base) | Compresion optica de documentos; longitud efectiva no disponible | SQNR 20,440 dB (cuantizacion) | MIT | Hugging Face, vLLM |
| deepseek-ai/DeepSeek-OCR (BF16) | 3.3B | Igual que el base | Referencia BF16, sin cuantizar | MIT | Hugging Face |
| IteraCompute/DeepSeek-OCR-MXFP4 | 3.3B (base) | Igual que el base | SQNR medido en su repo; cuantizacion MXFP4 (~-53,5% de peso) | MIT | Hugging Face, Blackwell, Marlin y ROCm |

No se citan otros modelos OCR/VLM comparables en la informacion proporcionada; la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias
- Requiere hardware NVIDIA Blackwell para ejecutar NVFP4 de forma nativa; en GPUs anteriores la caida a otros formatos puede no estar soportada por vLLM con este checkpoint.
- La cuantizacion introduce un error estimado del 9,51% (RMSE) en las proyecciones cuantizadas; el modelo base tambien puede alucinar texto en documentos borrosos o de baja resolucion, especialmente en plantillas complejas.
- Idiomas limitados oficialmente a ingles, chino y multilingue generico; el comportamiento en otras lenguas no esta garantizado.
- La arquitectura usa codigo personalizado (custom_code) y el pipeline image-text-to-text, por lo que no es compatible con todos los backends de inferencia.
- La licencia MIT se hereda del modelo base; aunque permite uso comercial, conviene revisar los terminos del repositorio deepseek-ai/DeepSeek-OCR para evitar discrepancias.
- Creado el 2026-12-29 con 0 descargas y 0 likes: es un artefacto muy reciente y poco validado por la comunidad; se recomienda hacer una evaluacion propia antes de usarlo en produccion.
- La longitud de contexto efectiva del modelo base no se detalla en la informacion disponible; no se debe asumir un limite concreto sin consultar la documentacion de DeepSeek-OCR.
- Los datos de parametros activos del MoE no estan verificados; el recuento de parametros esta marcado como no verificado segun los metadatos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-OCR-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Version MXFP4 hermana: https://huggingface.co/IteraCompute/DeepSeek-OCR-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Paper del modelo base: arXiv:2510.18234
