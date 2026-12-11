# IteraCompute/Unlimited-OCR-2-NVFP4

## Resumen

Unlimited-OCR-2-NVFP4 es una cuantizacion de precision mixta del modelo baidu/Unlimited-OCR-2, un modelo de vision-lenguaje especializado en OCR y parseo de documentos de horizonte ilimitado, desarrollado originalmente por Baidu. IteraCompute publica esta build en formato NVFP4 (W4A16) usando compressed-tensors, pensada para ejecutarse en GPUs NVIDIA Blackwell consumer con VRAM limitada. El modelo base emplea una arquitectura MoE con atencion de ventana deslizante de referencia dispersa (SR-SWA) y contexto YARN de 128K, lo que le permite procesar documentos de mas de 100 paginas manteniendo coherencia entre paginas.

La aportacion de esta version es la compresion de pesos: pasa de 6,23 GiB en BF16 a 2,95 GiB (un 52,6% menos), manteniendo en BF16 nativo el codificador visual completo (CLIP-L-14, SAM-ViT-B y proyector), los bloques de atencion, los expertos compartidos, los routers y las normas. Solo las matrices de los expertos MoE enrutados y las FFN densas de la capa 0 se cuantizan a NVFP4 E2M1 con grupo de 16 y escalas por bloque FP8-E4M3, alcanzando un SQNR medio de 20,399 dB.

Con 3.343.978.497 parametros totales y aproximadamente 0,5B activos por token, el modelo es relevante ahora porque permite desplegar OCR de documentos largos en tarjetas de 6-8 GB de VRAM (RTX 5060/5070/5080/5090) mediante vLLM o SGLang, algo inviable con el checkpoint original en BF16. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje) con SR-SWA y DASH Sparse Attention |
| Parametros totales | 3.343.978.497 |
| Parametros activos | ~0,5B por token (MoE) |
| Longitud de contexto | 128K (YARN) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3); resto en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, 1 shard, 7.049 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo MoE orientado a parseo de documentos. Combina un codificador visual DeepEncoder compuesto por CLIP-L-14, SAM-ViT-B y un proyector MLP, con un decoder de lenguaje MoE que emplea Sparse Reference Sliding Window Attention (SR-SWA) y DASH Sparse Attention. Esta combinacion permite mantener referencias de trabajo entre paginas y procesar documentos de centenares de paginas con contexto YARN de 128K. El modelo cuenta con 11 expertos compartidos y 11 routers MoE, ademas de expertos enrutados por capa.

Esta version concreta no reentrena el modelo: es una cuantizacion post-entrenamiento construida desde el commit fijado cb16b920ec2249c4b280f3aa67942e00b5099122 de baidu/Unlimited-OCR-2. Se cuantizan a NVFP4 las 2.115 matrices de expertos MoE y FFN densas (2.112 matrices de expertos enrutados mas 3 matrices MLP densas de la capa 0), mientras que el codificador visual (765,6 MiB), los 12 bloques de self-attention y DASH, los expertos compartidos, los routers, los embeddings, el lm_head y las normas permanecen en BF16 byte a byte. Las escalas globales de peso compartidas entre pares (gate_proj, up_proj) estan alineadas con vLLM para garantizar resultados identicos en bits. El autor no detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos.
- Parseo de documentos de horizonte largo: mas de 100 paginas con coherencia entre paginas gracias a SR-SWA y contexto de 128K.
- Extraccion de texto denso, tablas y formulas matematicas con legibilidad preservada por el codificador visual en BF16.
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Generacion de texto estructurado a partir de documentos escaneados.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.
- No se documenta soporte de audio ni de agentes multi-paso.

## Casos de uso

- Digitalizacion masiva de archivos: procesar lotes de documentos escaneados de centenares de paginas en una sola pasada, aprovechando el contexto de 128K y la atencion SR-SWA para mantener coherencia entre paginas.
- Extraccion de tablas financieras: convertir estados de cuentas e informes anuales en tablas estructuradas, beneficiandose de que el codificador visual permanece en BF16 para preservar la legibilidad de cifras y lineas densas.
- Procesamiento de articulos academicos: extraer texto, formulas y referencias de PDFs cientificos en ingles o chino, con el proyector y SAM-ViT-B intactos para ecuaciones complejas.
- Facturacion y contabilidad automatizada: ingerir facturas y albaranes en un pipeline vLLM, desplegado en una RTX 5070 o superior con 8 GB de VRAM, reduciendo el coste de infraestructura frente al checkpoint BF16.
- Atencion al cliente con documentos adjuntos: interpretar contratos o formularios enviados por usuarios y responder preguntas sobre su contenido en conversaciones multi-turno.
- Digitalizacion de patrimonio documental en chino: procesar manuscritos y documentos historicos en chino con un modelo que soporta ese idioma de forma nativa.
- Despliegue en el borde: ejecutar OCR de documentos largos en estaciones de trabajo con GPU consumer Blackwell, sin necesidad de instancias A100 o H100.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MPDocBench, MarathonDocBench) en la informacion disponible; solo menciona que el modelo base alcanza SOTA en MPDocBench y MarathonDocBench, sin cifras. La unica metrica cuantitativa proporcionada es la fidelidad de cuantizacion.

| Metrica | Valor |
|---|---|
| SQNR medio MoE | 20,399 dB |
| SQNR minimo MoE | 20,32 dB |
| Tamano safetensors BF16 (base) | 6,23 GiB (6,69 GB) |
| Tamano safetensors NVFP4 (esta build) | 2,95 GiB (3,17 GB) |
| Reduccion de pesos | 52,6% |
| Tensores totales | 7.049 (1 shard) |
| Tensores cuantizados | 2.115 matrices |
| Tensores protegidos en BF16 | 1,67 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 6-8 GB+ en GPUs NVIDIA Blackwell; el checkpoint pesa 2,95 GiB y deja espacio para la cache KV en documentos largos.
- GPU recomendadas: RTX 5060, 5070, 5080 y 5090 (Blackwell). El formato NVFP4 requiere soporte nativo de Blackwell; no se garantiza en arquitecturas anteriores.
- Cabe en GPU consumer: si, en la gama RTX 50 de NVIDIA.
- Opciones de despliegue: vLLM (libreria declarada) y SGLang. El formato compressed-tensors NVFP4 esta alineado con vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de despliegue: existe una build hermana MXFP4 (IteraCompute/Unlimited-OCR-2-MXFP4) compatible con Blackwell, RTX 30-40 y Hopper via Marlin, y ROCm, para hardware sin soporte NVFP4 nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-OCR-2-NVFP4 | 3,34B totales (~0,5B activos) | 128K | NVFP4 W4A16 | MIT | Blackwell consumer (6-8 GB+) |
| baidu/Unlimited-OCR-2 (BF16) | 3,34B totales (~0,5B activos) | 128K | BF16 | MIT | 12-16 GB+ |
| IteraCompute/Unlimited-OCR-2-MXFP4 | 3,34B totales (~0,5B activos) | 128K | MXFP4 | MIT | Blackwell, RTX 30-40, Hopper, ROCm (4-8 GB+) |

No se dispone de datos de benchmarks comparativos con otros modelos OCR de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Solo se cuantizan los expertos MoE y las FFN densas; el resto permanece en BF16, por lo que la huella no baja de 2,95 GiB.
- El formato NVFP4 depende de hardware NVIDIA Blackwell; en GPUs anteriores hay que recurrir a la build MXFP4.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar texto en zonas ilegibles o de baja calidad, especialmente en documentos escaneados con ruido.
- No se documentan sesgos especificos del modelo base en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base baidu/Unlimited-OCR-2 y de los componentes del codificador visual (CLIP-L-14, SAM-ViT-B) antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines que requieran function calling.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la fecha actual; conviene verificar la disponibilidad real del artefacto antes de planificar su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Unlimited-OCR-2-NVFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Unlimited-OCR-2-MXFP4
- Toolkit de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio web de IteraCompute: https://iteracompute.com/
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
