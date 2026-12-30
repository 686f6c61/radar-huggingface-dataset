# IteraCompute/Qwen4-35B-A3B-Thinkingless-MXFP4

## Resumen

Qwen4-35B-A3B-Thinkingless-MXFP4 es una cuantizacion del modelo base Ash-Eriga/Qwen4-35B-A3B-Thinkingless, un modelo Mixture of Experts (MoE) de la familia Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token, en su variante "Thinkingless" (respuesta directa sin proceso de razonamiento explicito). La cuantizacion ha sido desarrollada por IteraCompute y aplica el esquema OCP MXFP4 (E2M1 con escalas E8M0 por grupo de 32) junto con una tabla PLE (Per-Layer Embeddings) en FP8-E4M3, usando el formato `compressed-tensors` compatible con vLLM.

El problema que resuelve es la huella de memoria: el modelo upstream en BF16 ocupa 105,84 GiB, lo que obliga a configuraciones multi-GPU de 80 GB. Esta version reduce el artefacto a 40,95 GiB (-61,3 %), con 21,88 GiB de pesos en GPU y 19,07 GiB de PLE descargable, permitiendo inferencia en una unica GPU de 32 GB (RTX 5090) o 48 GB. El pipeline declarado es `image-text-to-text`, por lo que el modelo conserva capacidades de vision.

Es relevante porque demuestra un patron de cuantizacion selectiva: los modulos sensibles (vision, MTP, routers MoE, gates de expertos compartidos, gates de estado DeltaNet, embeddings, `lm_head` y normas) se mantienen en BF16 (24,39 GiB) mientras se cuantizan 20.610 matrices en MXFP4, con una fidelidad de reconstruccion de pesos medida de 18,901 dB de SQNR medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con componentes DeltaNet y MTP; cuantizacion OCP MXFP4 + FP8 PLE |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + E8M0, grupo 32), FP8-E4M3 para PLE, BF16 para modulos protegidos, formato `compressed-tensors`; existe edicion NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10 shards, 40,95 GiB totales); compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B de parametros totales y ~3B activos, en variante "Thinkingless": segun la model card upstream se trata de una version de respuesta directa ("Weight-Space Direct-Answer") sin trazas de razonamiento. El repositorio menciona explicitamente la presencia de routers MoE, gates de expertos compartidos, gates de estado DeltaNet (componente de atencion lineal/hibrida), un modulo MTP (Multi-Token Prediction) y una torre de vision (`model.visual.*`), lo que indica una arquitectura hibrida MoE con vision y decodificacion especulativa mediante MTP. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta publicacion es la cuantizacion: IteraCompute aplica OCP MXFP4 (tipo E2M1 con escalas E8M0 por grupo de 32) a 20.610 matrices (16,57 GiB empaquetados) y FP8-E4M3 con escala global escalar a la tabla PLE (19,07 GiB), manteniendo en BF16 nativo 24,39 GiB correspondientes a 333 tensores de vision, 31 tensores de MTP, routers MoE, gates de expertos compartidos, gates DeltaNet, embeddings, `lm_head` y normas. La verificacion incluye divisibilidad por grupo 32, formas de escalas E8M0, ausencia de NaN/Inf y hashes SHA256.

## Capacidades

- Generacion de texto y respuesta directa sin modo de razonamiento explicito (variante Thinkingless).
- Comprension de imagenes y texto (pipeline `image-text-to-text`, torre de vision preservada en BF16).
- Razonamiento y resolucion de problemas en modo directo, sin cadenas de pensamiento intermedias.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante el modulo MTP conservado sin cuantizar.
- Eficiencia MoE: solo ~3B parametros activos por token, lo que reduce el coste computacional frente a un modelo denso de 35B.
- Compatibilidad declarada con vLLM y `compressed-tensors`; tags de transformers y endpoints compatibles.
- No se declara soporte explicito de tool calling, function calling ni uso agentico en la informacion disponible.

## Casos de uso

- Despliegue en una unica GPU de 32 GB: con 21,88 GiB de pesos en GPU mas la tabla PLE descargable, el modelo cabe en una RTX 5090 o GPU de 48 GB, lo que permite servir un MoE de 35B en hardware de gama alta de escritorio o un nodo unico.
- Asistente multimodal de escritorio: la torre de vision preservada en BF16 permite procesar imagenes junto a texto en aplicaciones locales tipo asistente, con latencia baja por los ~3B parametros activos.
- Atencion al cliente en ingles y chino: la variante Thinkingless evita latencia de razonamiento explicito y responde directamente, adecuada para turnos cortos en produccion.
- Clasificacion y extraccion de informacion sobre documentos con imagenes: el pipeline image-text-to-text permite extraer datos de capturas o formularios escaneados.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible de cuantizacion selectiva MXFP4 + FP8 PLE con metricas de SQNR y verificacion SHA256, util para estudiar el impacto de cuantizar vs. proteger modulos sensibles.
- Evaluacion comparativa de formatos FP4: la existencia de ediciones MXFP4 y NVFP4 del mismo modelo permite comparar ambos esquemas en el mismo hardware y runtime.
- Servicio de inferencia con vLLM: el formato `compressed-tensors` esta soportado por vLLM, lo que facilita integrar el modelo en un servidor compatible con APIs de estilo OpenAI.

## Benchmarks y rendimiento

La model card declara un `model-index` con la lista de resultados vacia: no se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unica metrica publicada: fidelidad de reconstruccion de pesos (SQNR) de 18,901 dB de media (minimo 16,80 dB, RMSE equivalente 11,35 %), medida sobre 1.677 tensores de salida frente al BF16 upstream. Esta metrica refleja fidelidad de pesos, no rendimiento downstream: la propia model card advierte de que los benchmarks de codigo, razonamiento y latencia deben validarse en el runtime vLLM/SGLang objetivo.

## Requisitos de hardware

- VRAM en GPU: 21,88 GiB de pesos cuantizados; la tabla PLE en FP8-E4M3 (19,07 GiB) puede descargarse a CPU/RAM o mantenerse en GPU segun el runtime.
- Objetivo minimo declarado: 1x GPU de 32 GB (RTX 5090, Blackwell W4A4/Marlin) o 1x GPU de 48 GB; el upstream BF16 requeria 2x 80 GB.
- Compatibilidad declarada con NVIDIA Blackwell, Ampere, Hopper y AMD ROCm.
- Opciones de despliegue: vLLM (soporte `compressed-tensors`), transformers; SGLang mencionado como runtime a validar. No se indica soporte de llama.cpp ni Ollama (el formato MXFP4 empaquetado no es GGUF).
- Latencia y throughput: no disponibles; dependen del runtime y del hardware, y deberan medirse.
- Nota: el recuento de parametros del repo es no verificado y no debe usarse para inferir el tamano de pesos ni la VRAM; las cifras anteriores son las medidas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-Thinkingless-MXFP4 | 35B totales / ~3B activos (no verificado) | no disponible | safetensors, MXFP4 + FP8 PLE, `compressed-tensors` | Apache-2.0 | Hugging Face, vLLM |
| Ash-Eriga/Qwen4-35B-A3B-Thinkingless (upstream BF16) | 35B totales / ~3B activos | no disponible | safetensors BF16 (105,84 GiB) | Apache-2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-Thinkingless-NVFP4 | 35B totales / ~3B activos | no disponible | safetensors NVFP4 | Apache-2.0 | Hugging Face |

Las tres variantes comparten el mismo modelo base y difieren solo en el esquema de cuantizacion; no se dispone de datos de rendimiento downstream para comparar calidades.

## Limitaciones y advertencias

- La model card no publica evaluaciones de razonamiento, codigo o latencia; el SQNR de 18,901 dB mide solo fidelidad de pesos, por lo que la degradacion real en tareas debe medirse en el runtime objetivo.
- La cuantizacion FP4 implica perdida de precision inherente; la propia documentacion pide validar los benchmarks dentro de vLLM/SGLang.
- Idiomas limitados a ingles y chino; no se garantiza buen rendimiento en castellano.
- Longitud de contexto no disponible; no debe asumirse una ventana concreta sin consultar la model card upstream.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en todo LLM, requiere validacion en produccion.
- La variante Thinkingless elimina el razonamiento explicito: puede rendir peor que una variante con modo thinking en tareas que requieren descomposicion logica.
- Licencia Apache-2.0 heredada, permite uso comercial; se recomienda conservar avisos de atribucion al modelo base y a la cuantizacion.
- La model card incluye promocion comercial del ecosistema IteraCompute (API con 8 % de recargo no reembolsable, IteraBot); se trata de contenido promocional, no de especificacion tecnica.
- El recuento de parametros del repositorio no esta verificado; no usarlo para calculos de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: poca comunidad y validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Thinkingless-MXFP4
- Modelo base: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless (revision fijada: 94e61b0bee6b23ae04b22452fdcac7636a417f86)
- Edicion NVFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Thinkingless-NVFP4
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- IteraCompute: https://iteracompute.com/ y catalogo https://iteracompute.com/models/
- API: https://api.iteracompute.com/v1 y documentacion https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/ y https://apps.microsoft.com/detail/9MT45W3LQC6N
- Checksums: SHA256SUMS en el repositorio de Hugging Face
