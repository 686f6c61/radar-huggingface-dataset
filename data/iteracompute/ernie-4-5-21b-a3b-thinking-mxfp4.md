# IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4

## Resumen

ERNIE-4.5-21B-A3B-Thinking-MXFP4 es una version cuantizada en OCP MXFP4 del modelo Baidu ERNIE-4.5-21B-A3B-Thinking, publicada por IteraCompute. Se trata de un modelo Mixture-of-Experts (MoE) esparcido de 28 capas con 21.000 millones de parametros totales y 3.000 millones activos, especializado en razonamiento de cadena de pensamiento profundo, con etiquetas think en su modo de inferencia.

La contribucion principal de esta ficha es la compresion del checkpoint original en BF16 (40,66 GiB) hasta 12,65 GiB (-68,9 %), lo que permite desplegar el modelo en una unica GPU de 16-24 GB. La cuantizacion aplica OCP MXFP4 con `group_size=32` y escalas E8M0 a 5.187 proyecciones lineales, manteniendo en BF16 nativo todas las capas de atencion, los expertos compartidos, los routers MoE en FP32 y las RMSNorm.

Es relevante ahora porque demuestra que un MoE de 21B con modo de razonamiento puede ejecutarse en hardware de consumo y en plataformas AMD ROCm, no solo en Blackwell, con una fidelidad de reconstruccion de pesos de 18,998 dB de SQNR medio. El modelo base esta bajo licencia Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE esparcido (Ernie4_5_MoeForCausalLM), 28 capas, 64 expertos enrutados + 2 compartidos por capa MoE |
| Parametros totales | 21B (21.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (E8M0, group_size=32) en 5.187 proyecciones; BF16 nativo en atencion, expertos compartidos, embeddings, lm_head y RMSNorm; FP32 en routers MoE y bias de correccion |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 10.679 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE esparcido de 28 capas, con 64 expertos enrutados y 2 expertos compartidos por cada capa MoE. Los routers MoE (`mlp.gate`) y el `e_score_correction_bias` se conservan en FP32 para garantizar una seleccion exacta de expertos, mientras que las proyecciones de atencion y los expertos compartidos permanecen en BF16 nativo. Esta combinacion busca preservar la coherencia del razonamiento que exige el modo thinking.

La cuantizacion MXFP4 se aplica a 5.187 proyecciones elegibles con `group_size=32` y escalas de potencia de dos E8M0 seleccionadas mediante busqueda MSE con 3 candidatos por bloque. El resultado son 10,13 GiB de pesos cuantizados y 2,52 GiB de modulos preservados en BF16/FP32. El checkpoint se construyo desde el commit fijado `4341bb42644d5422859509fa25d41544c57181f8` con un proceso de cuantizacion por streaming reproducible, validacion estructural mediante `scripts/validate_artifact.py`, sumas SHA256 y un fichero `quantization-run.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento profundo con cadena de pensamiento mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas multi-paso.
- Generacion y analisis de codigo.
- Razonamiento multi-paso y soporte para flujos de agentes.
- Tool calling y function calling (segun las capacidades del modelo base, no detalladas en la informacion disponible).
- Capacidades multilingues (ingles, chino y multilingue).
- No se dispone de informacion sobre capacidades de vision o audio.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos activando su modo thinking, lo que resulta util en tutoria educativa o generacion de soluciones verificables con traza de razonamiento.
- Generacion de codigo con explicacion: al soportar razonamiento explicito, puede producir codigo acompanado de justificacion paso a paso, adecuado para revisiones en pipelines de desarrollo.
- Agentes autonomos multi-paso: su modo thinking y su ventana de contexto (no disponible en la informacion) permiten encadenar decisiones en tareas de planificacion y uso de herramientas.
- Atencion al cliente en chino e ingles: el soporte multilingue y conversacional cubre conversaciones multi-turno en mercados asiaticos y occidentales.
- Analisis y sintesis de documentos tecnicos: el razonamiento estructurado ayuda a extraer conclusiones de textos largos, siempre que el contexto lo permita.
- Despliegue en infraestructura limitada: al ocupar 12,65 GiB, cabe en una GPU de 16-24 GB, lo que habilita prototipado y servicios de inferencia en estaciones de trabajo con RTX 4090, RTX 5090, L4 o GPUs AMD ROCm.
- Evaluacion de modelos de razonamiento en investigacion: la cuantizacion de bajo coste permite comparar el efecto del modo thinking frente al checkpoint BF16 con una penalizacion de fidelidad conocida (18,998 dB SQNR).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la fidelidad de cuantizacion: SQNR medio de 18,998 dB y minimo de 18,80 dB, con RMSE aproximado del 11,22 % en las proyecciones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 12,65 GiB en pesos; con overhead de KV cache y activaciones se recomienda una GPU de 16-24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, PRO 6000, B200), NVIDIA Hopper/Ampere con Marlin, y GPUs AMD ROCm. El checkpoint BF16 original requeria 48 GB (L40S) o 80 GB (A100).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 5090 (24 GB) y L4 (24 GB) segun la tabla del autor.
- Opciones de despliegue: vLLM (libreria declarada), con soporte para kernels Marlin y ROCm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4 | 21B totales / 3B activos | no disponible | MXFP4, 12,65 GiB | Apache-2.0 | SQNR 18,998 dB; compatible Blackwell, Marlin y ROCm |
| IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4 | 21B totales / 3B activos | no disponible | NVFP4, 13,25 GiB | Apache-2.0 | SQNR 20,441 dB; orientado a Blackwell con group_size=16 |
| baidu/ERNIE-4.5-21B-A3B-Thinking (BF16) | 21B totales / 3B activos | no disponible | BF16, 40,66 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 48-80 GB |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce una perdida de fidelidad de pesos medible (SQNR medio 18,998 dB, RMSE aproximado del 11,22 %), inferior a la variante NVFP4 (20,441 dB); puede afectar a tareas de razonamiento muy sensible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking no lo elimina.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar tareas de contexto largo.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion deben respetarse.
- El modelo esta etiquetado como cuantizado y su despliegue depende de vLLM con kernels Marlin o ROCm; no se menciona soporte para llama.cpp, Ollama o TGI.
- El alcance del recuento de parametros no esta verificado por la plataforma; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- El modelo base no documenta datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-Thinking
- Variante NVFP4: https://huggingface.co/IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
