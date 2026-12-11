# IteraCompute/Unlimited-OCR-2-MXFP4

## Resumen

Unlimited-OCR-2-MXFP4 es una version cuantizada en formato MXFP4 del modelo multimodal baidu/Unlimited-OCR-2, desarrollada por IteraCompute. Se trata de un modelo especializado en OCR y parsing de documentos con horizonte ilimitado, construido sobre una arquitectura MoE con atencion SR-SWA (sliding window attention) y 128K de contexto YARN. El modelo base lo desarrollo Baidu y esta liberado bajo licencia MIT. Esta version cuantizada reduce el peso de los safetensors de 6,23 GiB (BF16) a 2,88 GiB, un 53,8% menos, manteniendo el encoder visual DeepEncoder, las atenciones, los routers y los expertos compartidos en BF16 nativo.

La relevancia de esta build radica en que permite ejecutar un modelo OCR de gama documental en GPUs de consumo de 4-8 GB (RTX 3060, 3090, 4070, 4090, 5070, 5090) y en servidores Ampere/Hopper mediante Marlin W4A16 en vLLM, ademas de soportar AMD ROCm. Es la primera build estandar de `compressed-tensors` con OCP MXFP4 para este modelo, con busqueda de escalas E8M0 por bloque que alcanza un SQNR medio de 19,373 dB en las matrices MoE cuantizadas.

El modelo resuelve el problema del coste de VRAM en pipelines de OCR a gran escala: con 3.343.978.497 parametros totales y aproximadamente 0,5B activos por token, ofrece un equilibrio entre capacidad de parsing de documentos largos y huella de memoria reducida, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con DeepEncoder, atencion SR-SWA y DASH sparse attention |
| Parametros totales | 3.343.978.497 |
| Parametros activos | ~0,5B (aproximado, segun model card) |
| Longitud de contexto | 128K (YARN) |
| Tipos de cuantizacion | MXFP4 (W4A16) con escalas E8M0 por bloque de 32 elementos; tensores protegidos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 4.934 tensores |

## Arquitectura y entrenamiento

El modelo base Unlimited-OCR-2 de Baidu emplea una arquitectura MoE multimodal orientada a parsing de documentos. Incluye un encoder visual DeepEncoder compuesto por `vision_model`, `sam_model` y `projector`, junto con 12 bloques de self-attention y DASH sparse attention, 11 expertos compartidos y 11 routers MoE. La atencion SR-SWA permite un horizonte de contexto extendido hasta 128K tokens mediante YARN. Los detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset y el uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

La build de IteraCompute aplica cuantizacion MXFP4 unicamente a las 2.115 matrices de FFN y expertos enrutados, manteniendo en BF16 nativo el encoder visual completo, las atenciones, los expertos compartidos, los routers, `embed_tokens`, `lm_head` y las RMSNorms. La cuantizacion usa una busqueda de escalas E8M0 por bloque de 32 elementos con tres candidatos de exponente (`floor(log2(amax/6)) + {-1, 0, +1}`) para minimizar el error cuadratico de reconstruccion, alcanzando un SQNR medio de 19,373 dB y minimo de 19,06 dB. El artefacto se construyo desde el commit `cb16b920ec2249c4b280f3aa67942e00b5099122` del modelo base, con validacion estructural y sumas SHA256.

## Capacidades

- OCR y parsing de documentos con horizonte ilimitado gracias a la ventana de 128K tokens.
- Procesamiento de imagen a texto (pipeline image-text-to-text).
- Manejo de documentos largos y multiples paginas en una sola pasada.
- Soporte multilingue limitado a ingles y chino.
- Inferencia optimizada mediante vLLM y SGLang con kernels Marlin W4A16.
- Compatibilidad con GPUs Blackwell, RTX 30/40, Hopper y AMD ROCm.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de archivos: el modelo puede procesar documentos de hasta 128K tokens de contexto, lo que permite extraer texto de expedientes completos o libros sin fragmentacion, reduciendo errores de continuidad entre paginas.
- Extraccion de datos estructurados de facturas y formularios: al ser un modelo image-text-to-text especializado en parsing, se puede integrar en pipelines de contabilidad para convertir documentos escaneados en JSON o CSV, ejecutandose en GPUs de 8 GB como la RTX 4070.
- Procesamiento de documentacion tecnica en ingles y chino: adecuado para empresas con documentacion bilingue, ya que soporta ambos idiomas de forma nativa y mantiene el encoder visual en BF16 para preservar la calidad de reconocimiento.
- Despliegue en entornos con VRAM limitada: con 2,88 GiB de pesos, cabe en GPUs de consumo de 4 GB (RTX 3050) y en servidores A100/L40S/H100 mediante Marlin W4A16 en vLLM, lo que permite montar servicios de OCR sin GPUs de gama alta.
- Servicio de OCR como API en produccion: al soportar vLLM y SGLang, se puede exponer como endpoint compatible con OpenAI para que aplicaciones de gestion documental envien imagenes y reciban texto estructurado.
- Analisis de contratos y documentos legales largos: la ventana de 128K tokens permite introducir un contrato completo junto con instrucciones de extraccion, aunque el soporte idiomatico se limita a ingles y chino.
- Investigacion en cuantizacion: el repositorio incluye scripts de validacion, `quantization-run.json` y sumas SHA256, lo que lo convierte en un artefacto reproducible para estudiar el impacto de MXFP4 frente a NVFP4 en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (matrices MoE cuantizadas) | 19,373 dB |
| SQNR minimo | 19,06 dB |
| Reduccion de peso vs BF16 | 53,8% (6,23 GiB a 2,88 GiB) |
| Tensores cuantizados | 2.115 matrices FFN/expertos enrutados |
| Tensores en BF16 nativo | Encoder visual, atenciones, expertos compartidos, routers, embeddings, lm_head, norms (1,67 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,88 GiB de pesos en MXFP4; con cache KV para contexto largo se recomienda 4-8 GB segun la longitud de secuencia.
- GPUs recomendadas: RTX 3060 (4 GB+), RTX 3090, RTX 4070, RTX 4090, RTX 5070, RTX 5090; A100, L40S, H100 mediante Marlin W4A16 en vLLM; AMD Instinct con ROCm.
- Cabe en GPU de consumo: si, en RTX 3060, 3090, 4070, 4090, 5070 y 5090.
- Opciones de despliegue: vLLM (libreria declarada), SGLang, kernels Marlin W4A16 para Ampere/Ada/Hopper, soporte ROCm.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ecosistema |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-OCR-2-MXFP4 | 3,34B (~0,5B activos) | 128K | MXFP4 W4A16 | MIT | Blackwell, RTX 30/40, Hopper, ROCm |
| IteraCompute/Unlimited-OCR-2-NVFP4 | 3,34B (~0,5B activos) | 128K | NVFP4 (group_size=16) | MIT | NVIDIA Blackwell |
| baidu/Unlimited-OCR-2 (BF16) | 3,34B (~0,5B activos) | 128K | BF16 | MIT | 12-16 GB+ |

La build NVFP4 ofrece mayor fidelidad (aproximadamente 20,5 dB de SQNR) pero se limita a Blackwell; la build BF16 es la referencia sin perdida pero requiere mas VRAM. No se dispone de datos de benchmarks de calidad OCR para comparar el rendimiento funcional entre estas variantes.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantizacion MXFP4 introduce un SQNR medio de 19,373 dB, inferior al de la build NVFP4 (aproximadamente 20,5 dB); puede haber degradacion en tareas de OCR especialmente sensibles.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en documentos con ruido, baja resolucion o layouts complejos.
- No hay datos publicados de benchmarks de calidad OCR (precision, recall, CER/WER) en la informacion disponible, por lo que la evaluacion funcional queda pendiente.
- El rendimiento con contexto de 128K puede requerir VRAM adicional por el cache KV, superior a los 2,88 GiB de pesos.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la fecha actual, lo que puede indicar un artefacto de metadata a verificar.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Unlimited-OCR-2-MXFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/Unlimited-OCR-2-NVFP4
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/
