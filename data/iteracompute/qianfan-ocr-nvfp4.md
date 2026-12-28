# IteraCompute/Qianfan-OCR-NVFP4

## Resumen

Qianfan-OCR-NVFP4 es una cuantización en NVFP4 (formato de 4 bits con escalas FP8 y FP32, esquema W4A16) del modelo multimodal baidu/Qianfan-OCR, publicada por IteraCompute. El modelo original es un vision-language encoder-decoder pensado para inteligencia documental y OCR: combina un codificador ViT de 24 capas con resolución dinámica (teselas de 448 px, hasta 12 parches más miniatura) y un proyector MLP de estilo InternVL, seguido de un decodificador de lenguaje Qwen3-4B de 36 capas con 32.768 tokens de contexto.

La variante NVFP4 reduce el peso total de 8,83 GiB (BF16) a 3,97 GiB (-55,1 %), lo que rebaja el requisito de GPU de 12-16 GB a 6-8 GB y permite desplegar OCR de documentos de calidad alta en una RTX 3060, RTX 4060 o GPU de portátil. Para conseguirlo cuantiza solo las 252 matrices lineales del decodificador (q/k/v/o, gate/up/down) y mantiene en BF16 nativo el codificador de visión, el proyector mlp1, los embeddings, la lm_head y las 145 normas.

Es relevante ahora porque el autor declara que el modelo base lidera OmniDocBench v1.5 (93,12) y OlmOCR (79,8), y esta cuantización es la primera en NVFP4/compressed-tensors publicada para ese modelo, con licencia Apache-2.0 y compatibilidad con vLLM. El modelo se publicó el 28 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder-decoder: ViT de 24 capas con resolución dinámica + proyector MLP mlp1 (estilo InternVL) + decodificador Qwen3-4B de 36 capas (GQA 32/8, head_dim 128) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (arquitectura del decodificador) |
| Tipos de cuantizacion | NVFP4 de dos niveles (E2M1, grupo 16, escala de bloque FP8 E4M3 + escala global FP32, W4A16); codificador, proyector, embeddings, lm_head y normas en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 (heredada del modelo original) |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized); un solo shard de 4,26 GB (3,97 GiB) |

## Arquitectura y entrenamiento

El modelo base, baidu/Qianfan-OCR (clase QianfanOCRForConditionalGeneration, tipo qianfan_ocr), agrupa un codificador de visión ViT de 24 capas que procesa documentos en teselas dinámicas de 448 px (hasta 12 parches y una miniatura) y un proyector mlp1 que traduce las representaciones visuales al espacio del decodificador. El decodificador es Qwen3-4B: 36 capas, hidden_size 2560, intermediate_size 9728, atención con GQA de 32 cabezas de consulta y 8 de clave/valor, head_dim 128 y un vocabulario de 153.678 tokens con embeddings y lm_head sin atar.

La cuantización de IteraCompute aplica NVFP4 únicamente a las 252 matrices lineales del decodificador (1,90 GiB empaquetados): las proyecciones q, k, v, o, gate, up y down de las 36 capas. Las parejas q/k/v y gate/up comparten un weight_global_scale unificado para alinearse con los cargadores fusionados QKVParallelLinear y MergedColumnParallelLinear de vLLM, y se preserva en BF16 todo lo que afecta a la fidelidad óptica: vision_model.*, mlp1.*, embed_tokens, lm_head y las 145 tensores de RMSNorm y QK-Norm (2,06 GiB en BF16). El autor mide una SQNR media de reconstrucción de pesos de 20,454 dB (mínimo 20,42 dB, RMSE equivalente del 9,49 %) sobre 1.249 tensores de salida frente a baidu/Qianfan-OCR@623bf5d2, y declara una verificación de integridad offline (SHA256SUMS, sin NaN/Inf).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para el modelo base.

## Capacidades

- OCR y extraccion de texto de documentos, incluidos escaneos, texto manuscrito y documentos con estructura compleja (tablas, formulas, diseños multicolumna).
- Comprension de documentos de extremo a extremo: parseo de estructura, tablas y formulas para inteligencia documental.
- Generacion de texto multimodal conversacional (pipeline image-text-to-text) con seguimiento de conversaciones de varios turnos.
- Razonamiento visual sobre la imagen: preguntas y respuestas acerca del contenido de la imagen o del documento.
- Capacidades multilingues: soporte declarado de ingles, chino y otros idiomas.
- Salidas estructuradas mediante prompts de extraccion (la model card no detalla tool calling ni function calling).
- Procesamiento de imagenes de resolucion variable con hasta 12 teselas de 448 px y miniatura.

## Casos de uso

- Digitalizacion masiva de archivo historico y administrativo: el modelo puede procesar lotes de escaneos con una ventana de contexto de 32.768 tokens, permitiendo introducir documentos largos o una secuencia de imagenes en un mismo prompt sin truncar.
- Extraccion de tablas y formulas de articulos cientificos e informes financieros: la preservacion en BF16 del ViT y del proyector mlp1 mantiene la fidelidad de bordes de tabla, formulas y texto manuscrito, lo que es critico para tareas de parseo documental.
- Facturacion y contabilidad automatica: se pueden enviar facturas escaneadas y obtener campos estructurados (importes, fechas, proveedores) en un pipeline de back-office; el tamaño cuantizado (3,97 GiB) permite ejecutarlo en servidores con GPU de gama media.
- Atencion al usuario con soporte de imagenes: el modelo puede integrare en un sistema conversacional que reciba capturas o documentos adjuntos y responda preguntas multi-turno; el formato W4A16 es compatible con vLLM, lo que facilita el despliegue en produccion con baja latencia.
- Despliegue en dispositivo o borde (edge): al caber en una GPU de 6-8 GB, es viable ejecutar OCR local en estaciones de trabajo con RTX 3060/4060 o en portatiles, por ejemplo en entornos sanitarios o legales donde los documentos no pueden salir de la organizacion.
- Indexado y preprocesado para RAG: el modelo puede convertir PDFs e imagenes de documentos en texto y Markdown estructurado antes de alimentar un almacen vectorial, mejorando la recuperacion posterior al conservar tablas y formulas.
- Verificacion de documentos de identidad o formularios multilingues: su soporte declarado de ingles, chino y otros idiomas lo hace adecuado para procesos con documentacion mixta, siempre que se valide la calidad en el idioma concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo model-index de la model card aparece con la lista de resultados vacia.

La model card del autor cita cifras del modelo base que no se han podido verificar de forma independiente: OmniDocBench v1.5 93,12 y OlmOCR 79,8, presentadas como las mejores de un VLM de inteligencia documental de extremo a extremo. No se aportan resultados de la variante cuantizada NVFP4 frente al BF16 original, salvo la SQNR de reconstruccion de pesos de 20,454 dB.

## Requisitos de hardware

- VRAM estimada: unos 3,97 GiB de pesos en NVFP4 (4,26 GB en disco), mas la cache KV y las activaciones. El autor indica una GPU unica de 6-8 GB como objetivo minimo con teselado dinamico de documentos a 448 px; el modelo original en BF16 requiere 12-16 GB.
- GPU recomendadas: Ampere, Ada, Hopper o Blackwell segun el autor (el formato nvfp4-pack-quantized con kernel Marlin esta soportado en estas generaciones). Para produccion, H100 o L40S con vLLM; para uso local, RTX 3060, RTX 4060 o portatiles con 8 GB.
- GPU de consumo: si, cabe en una RTX 3060, RTX 4060 o GPU de portatil con 8 GB. No se recomienda en GPUs por debajo de 6 GB o sin soporte de kernels cuantizados NVFP4/Marlin.
- Opciones de despliegue: vLLM >= 0.8.5 con compressed-tensors y transformers >= 4.53.0, con el comando vllm serve y los parametros --dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90 que indica el autor. La model card no documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Variante | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| baidu/Qianfan-OCR | BF16 original | No disponible en la informacion | 32.768 | OmniDocBench v1.5 93,12; OlmOCR 79,8 (menos de 40 epochs?) no: cifras citadas por el autor | Apache-2.0 | Hugging Face, 15,8K+ descargas/mes y 874 likes segun el autor |
| IteraCompute/Qianfan-OCR-NVFP4 | NVFP4 W4A16 | Peso 3,97 GiB | 32.768 | SQNR de reconstruccion 20,454 dB; sin benchmarks de tarea | Apache-2.0 | Hugging Face, 0 descargas en el momento de esta ficha |
| IteraCompute/Qianfan-OCR-MXFP4 | OCP MXFP4 | No disponible en la informacion | 32.768 (asumido del modelo base) | No disponible | Apache-2.0 (asumida del repositorio) | Hugging Face |

La model card no menciona otros modelos OCR comparables; las alternativas de la misma categoria no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en OCR: el modelo es generativo, por lo que puede inventar texto o reconstruir caracteres erroneos en zonas degradadas; conviene validar las extracciones criticas.
- No hay benchmarks de la variante cuantizada frente al BF16 original; la unica metrica objetiva es la SQNR de pesos de 20,454 dB, que no garantiza la misma precision en tarea.
- Las cifras de calidad citadas (OmniDocBench v1.5, OlmOCR) corresponden al modelo base y son declaradas por el autor, sin verificacion independiente.
- Los idiomas soportados se declaran como ingles, chino y multilingue, pero la model card no ofrece datos de rendimiento por idioma; el comportamiento en castellano no esta documentado.
- El tamaño de contexto del decodificador es de 32.768 tokens, pero el ejemplo de despliegue con vLLM lo limita a 16.384, lo que reduce el numero de imagenes o documentos por prompt.
- La cuantizacion deja solo en 4 bits las matrices del decodificador; documentos con texto denso o tablas muy finas pueden perder precision en la transcripcion respecto a BF16, aunque el codificador de vision se mantenga en BF16.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial; conviene revisar las limitaciones adicionales del modelo base baidu/Qianfan-OCR.
- Pruébase solo en vLLM y transformers segun el autor; no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no existe validacion comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qianfan-OCR-NVFP4
- Modelo base: https://huggingface.co/baidu/Qianfan-OCR
- Edicion MXFP4: https://huggingface.co/IteraCompute/Qianfan-OCR-MXFP4
- Coleccion NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/
- API: https://iteracompute.com/models/
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/46_colab_qianfan_ocr_nvfp4_mxfp4.ipynb
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Imagen de portada del repositorio: https://huggingface.co/IteraCompute/Qianfan-OCR-NVFP4/resolve/main/assets/iteracompute-cover.png
