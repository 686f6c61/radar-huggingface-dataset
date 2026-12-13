# IteraCompute/Nanbeige4.3-3B-MXFP4

## Resumen

Nanbeige4.3-3B-MXFP4 es una cuantizacion de 4 bits del modelo Nanbeige4.3-3B, publicada por IteraCompute bajo licencia Apache 2.0. El modelo base, desarrollado por Nanbeige, es un transformer compacto de aproximadamente 4.170 millones de parametros orientado a generacion de texto, conversacion y razonamiento bilingue (ingles y chino). Esta version cuantizada reduce el peso de los safetensors de 7,77 GiB a 3,46 GiB, lo que supone una reduccion del 55,5 % y permite desplegar el modelo en GPUs de consumo de 4 a 8 GB.

La cuantizacion emplea el formato OCP MXFP4 mediante la libreria `compressed-tensors`, con `group_size=32` y escalas de bloque E8M0 en `uint8`. Se cuantizan las 154 matrices lineales del backbone (1,56 GiB), mientras que los embeddings, `lm_head` y las capas de normalizacion se mantienen en BF16 nativo (1,90 GiB) para preservar la fidelidad de los logits. El SQNR medio medido es de 18,986 dB, con un minimo de 18,80 dB por capa.

Su relevancia actual radica en que combina un modelo de razonamiento compacto con un formato de cuantizacion abierto y ampliamente soportado (vLLM con kernels Marlin, Blackwell nativo y ROCm), lo que facilita su integracion en entornos de produccion con hardware heterogeneo y presupuestos de VRAM ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); pesos cuantizados con `compressed-tensors` en formato OCP MXFP4 |
| Parametros totales | 4.169.800.704 (4,17 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, `group_size=32`, escalas E8M0 en `uint8`); embeddings, `lm_head` y normas en BF16 nativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico shard, 355 tensores, 3,7 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 4,17 mil millones de parametros. Esta publicacion no aporta informacion sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el proceso de cuantizacion. Se cuantizaron las 154 matrices lineales del backbone con el esquema `mxfp4-pack-quantized` de `compressed-tensors`, usando escalas de bloque E8M0 seleccionadas mediante una busqueda MSE entre tres candidatas. Las 1,90 GiB correspondientes a `embed_tokens`, `lm_head` y pesos de normalizacion se conservan byte a byte en BF16. El artefacto se construyo a partir del commit fijado `e46ac262e4e8baad8ac4c34ea96e49ab4d3a81de` del modelo base, con validacion estructural previa (`scripts/validate_artifact.py`) y sumas SHA256 publicadas. Existe una variante gemela en NVFP4 con `group_size=16` y escalas FP8-E4M3 que alcanza 20,446 dB de SQNR, frente a los 18,986 dB de esta version MXFP4.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento: el modelo base esta etiquetado como `reasoning` y emplea etiquetas think para el modo de razonamiento.
- Capacidades bilingues limitadas a ingles y chino.
- Inferencia eficiente en GPUs de consumo gracias a la cuantizacion MXFP4 con kernels Marlin y soporte nativo en Blackwell.
- Compatibilidad con vLLM como motor de despliegue principal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede desplegarse en portatiles con 6-8 GB de VRAM y mantener conversaciones multi-turno en ingles y chino sin depender de la nube, gracias al peso de 3,46 GiB y al margen de memoria para la cache KV.
- Razonamiento en dispositivos de borde: su tamano compacto y el soporte de ROCm y Blackwell permiten ejecutar tareas de razonamiento en GPUs integradas o de gama media dentro de entornos con recursos limitados.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de desarrollo para validar pipelines de generacion de texto antes de migrar a modelos mayores, ya que comparte la API de vLLM y `transformers`.
- Procesamiento de texto bilingue en produccion: adecuado para tareas de resumen, clasificacion o extraccion de informacion en corpus en ingles y chino con latencia baja.
- Despliegue en clusters heterogeneos: el formato MXFP4 funciona en RTX 30/40 mediante Marlin, en Hopper, en Blackwell y en AMD ROCm, lo que simplifica la operacion en infraestructuras mixtas.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye telemetria por capa (`quantization-run.json`) y sumas de verificacion, lo que lo convierte en un artefacto de referencia para comparar MXFP4 frente a NVFP4 en tareas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 18,986 dB |
| SQNR minimo por capa | 18,80 dB |
| RMSE relativo aproximado | 11,24 % |
| Matrices lineales cuantizadas | 154 |
| Tamano de safetensors | 3,46 GiB (frente a 7,77 GiB del base) |
| Reduccion de tamano | 55,5 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,46 GiB de pesos mas la cache KV y el overhead del runtime; en la practica encaja en GPUs de 4 a 8 GB.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060, 5070, 5080, 5090) con soporte nativo MXFP4; RTX 30/40 y Hopper mediante kernels Marlin; GPUs AMD con ROCm.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB como la RTX 5060 o modelos equivalentes de gama media.
- Opciones de despliegue: vLLM como motor principal; el formato `compressed-tensors` tambien es compatible con el ecosistema `transformers`. Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Contexto | SQNR | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-MXFP4 (esta ficha) | 4,17 mil millones | 3,46 GiB | no disponible | 18,986 dB | Apache 2.0 | 4-8 GB (Blackwell, Marlin, ROCm) |
| Nanbeige4.3-3B-NVFP4 | 4,17 mil millones | 3,55 GiB | no disponible | 20,446 dB | Apache 2.0 | 6-8 GB NVIDIA Blackwell |
| Nanbeige4.3-3B (base) | 4,17 mil millones | 7,77 GiB | no disponible | referencia | Apache 2.0 | 12-16 GB o superior |

No se dispone de informacion sobre otros modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible (18,986 dB de SQNR, aproximadamente 11,24 % de RMSE relativo), inferior a la de la variante NVFP4; puede afectar a tareas sensibles a la precision numerica.
- El soporte linguistico se limita a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de generacion de texto; no se han publicado evaluaciones especificas de fiabilidad.
- Sesgos conocidos: no disponible.
- La longitud de contexto no esta especificada en la informacion proporcionada, lo que impide planificar cargas de trabajo con ventanas largas.
- El soporte de kernels MXFP4 depende del hardware y del motor: en Blackwell es nativo, mientras que en RTX 30/40 y Hopper requiere Marlin, lo que puede afectar al rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Nanbeige4.3-3B por si imponen condiciones adicionales.
- El modelo es una cuantizacion de terceros (IteraCompute), no una publicacion oficial de Nanbeige; para produccion conviene verificar las sumas SHA256 incluidas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-MXFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts y sumas de verificacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
