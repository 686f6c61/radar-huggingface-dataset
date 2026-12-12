# IteraCompute/prelude-base-MXFP4

## Resumen

IteraCompute/prelude-base-MXFP4 es una cuantización de 4 bits en formato OCP MXFP4 del modelo base `openeurollm/prelude-base`, un transformer denso de tipo `Qwen3ForCausalLM` con 9.093.567.488 parámetros desarrollado por OpenEuroLLM. La cuantización la firma IteraCompute y reduce el peso de los safetensors de 16,94 GiB a 7,44 GiB (un 56,1 % menos), lo que permite servir el modelo en GPUs de consumo de 10-12 GB con espacio para una caché KV de 32K tokens.

El modelo base es un modelo de fundación multilingüe orientado a lenguas europeas, y el propósito de esta versión es abaratar el despliegue sin destruir la calibración de probabilidades del vocabulario multilingüe: las capas de embeddings, `lm_head` y las RMSNorm se mantienen en BF16 nativo (4,00 GiB del total), y solo se cuantizan las 252 matrices lineales del backbone (3,44 GiB). La fidelidad medida es de 19,007 dB de SQNR medio en las capas lineales.

Es relevante ahora porque emplea un formato abierto (OCP MXFP4 con `group_size=32` y escalas E8M0) compatible con Marlin en RTX 30/40 y Hopper, con Blackwell y con ROCm, lo que lo convierte en la opción de mayor cobertura de hardware frente a su hermano NVFP4, que ofrece mejor fidelidad pero queda restringido a Blackwell. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `Qwen3ForCausalLM` (familia Qwen3) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona caché KV para 32K) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, `group_size=32`, escalas E8M0 en `uint8`), pesos empaquetados de 4 bits; embeddings, `lm_head` y RMSNorm en BF16 nativo |
| Idiomas soportados | Ingles y multilingue (etiquetas `en`, `multilingual`); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), 2 shards, 651 tensores |
| Tamano del checkpoint | 7,44 GiB (7,99 GB) frente a 16,94 GiB (18,19 GB) del base |
| Modelo base | `openeurollm/prelude-base` (commit `cca9d8d3011da93ac28043d3afe35379b96f4858`) |
| SQNR medio (capas lineales) | 19,007 dB (minimo 18,80 dB, ~11,21 % RMSE relativo) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso decoder-only de la familia Qwen3, con 9.093 millones de parametros, implementado como `Qwen3ForCausalLM`. La cuantizacion afecta exclusivamente a las 252 matrices lineales del backbone (3,44 GiB), que se empaquetan en MXFP4 con tamano de grupo 32 y escalas de bloque E8M0 (`uint8`) seleccionadas mediante una búsqueda MSE entre tres candidatas. Los tensores de `embed_tokens`, `lm_head` y RMSNorm (4,00 GiB en total) se conservan byte a byte en BF16 nativo para preservar la calibración de probabilidades del vocabulario multilingüe.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF, DPO u otras fases de alineamiento. La model card tampoco documenta innovaciones de decodificacion (especulativa, attention lineal u otras). La innovacion destacable de esta ficha es la propia receta de cuantizacion: validacion estructural previa (`scripts/validate_artifact.py`), registro completo de SQNR por capa en `quantization-run.json` y sumas SHA256 publicadas en el repositorio `IteraCompute/qwen4-35b-a3b-quant` de GitHub.

## Capacidades

- Generacion de texto autoregresiva con el modelo base `prelude-base`, orientado a lenguas europeas.
- Capacidades multilingues heredadas del vocabulario del modelo base, con proteccion explicita de la calibracion de tokens no ingleses.
- Razonamiento y generacion de codigo y matematicas: presumibles por la familia Qwen3, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (modelo solo de texto).
- Inferencia nativa en vLLM con kernels Marlin (RTX 30/40, Hopper), Blackwell y ROCm.

## Casos de uso

- Servicio de generacion de texto en una unica GPU de 12 GB: el checkpoint de 7,44 GiB deja margen para una cache KV de 32K tokens, de modo que se puede atender a varios usuarios concurrentes en una RTX 3060 de 12 GB o similar.
- Asistente multilingue para lenguas europeas: al mantener embeddings y `lm_head` en BF16, se preserva la calibracion de tokens de idiomas minoritarios, lo que lo hace adecuado para traduccion y redaccion en lenguas de la UE.
- Prototipado e investigacion en estaciones de trabajo con GPUs de consumo: permite experimentar con un modelo de 9B de fundacion sin acceso a A100/H100, acelerando iteraciones de evaluacion.
- Fine-tuning ligero sobre el modelo cuantizado o sobre el base: sirve como referencia de calidad para comparar el impacto de la cuantizacion antes de decidir un despliegue en produccion.
- Despliegue en infraestructura AMD (ROCm): es la variante recomendada frente a NVFP4 cuando el parque de GPUs es heterogeneo o incluye aceleradores AMD.
- Generacion de embeddings o puntuacion de texto a gran escala en pipelines por lotes: el menor footprint permite mayor densidad de replicas por nodo.
- Base para aplicaciones de chat y resumen de documentos largos, aprovechando la ventana de contexto del modelo base (longitud exacta no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion:

| Metrica | Base (BF16) | MXFP4 (este repo) | NVFP4 (hermano) |
|---|---|---|---|
| Tamano de safetensors | 16,94 GiB | 7,44 GiB (-56,1 %) | 7,64 GiB (-54,9 %) |
| SQNR medio (capas lineales) | Referencia | 19,007 dB | 20,448 dB |
| SQNR minimo por capa | No disponible | 18,80 dB | No disponible |
| RMSE relativo | No disponible | ~11,21 % | No disponible |
| Grupo de cuantizacion | No aplica | 32 | 16 |
| Escalas de bloque | No aplica | E8M0 (`uint8`) | FP8-E4M3 |

## Requisitos de hardware

- VRAM estimada: 7,44 GiB de pesos mas cache KV; con 32K de contexto la model card apunta a un objetivo practico de 10-12 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070, 5080, 5090, B200), RTX 30/40 y Hopper mediante kernels Marlin, y GPUs AMD con ROCm.
- Cabe en GPU de consumo: si, en tarjetas de 10-12 GB o superiores; es la ventaja principal frente al base de 16,94 GiB, que exige 24 GB o mas.
- Opciones de despliegue: vLLM con soporte `compressed-tensors` y kernels Marlin; no se documentan en la informacion disponible otras rutas como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | SQNR / calidad | Licencia | Hardware |
|---|---|---|---|---|---|---|
| IteraCompute/prelude-base-MXFP4 | 9,09B | No disponible | MXFP4, `group_size=32` | 19,007 dB | Apache 2.0 | RTX 30/40, Hopper, Blackwell, ROCm |
| IteraCompute/prelude-base-NVFP4 | 9,09B | No disponible | NVFP4, `group_size=16` | 20,448 dB | Apache 2.0 | Solo NVIDIA Blackwell |
| openeurollm/prelude-base (BF16) | 9,09B | No disponible | Safetensors BF16 | Referencia | Apache 2.0 | 24 GB+ de VRAM |

La comparativa con otros modelos de 9B de la familia Qwen3 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: 19,007 dB de SQNR medio y hasta ~11,21 % de RMSE relativo en las capas lineales, inferior a la variante NVFP4 (20,448 dB).
- No se han publicado evaluaciones de tareas downstream que cuantifiquen la degradacion real en razonamiento, codigo o matematicas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La cobertura de idiomas no esta detallada; solo se declaran ingles y multilingue, sin lista cerrada.
- La longitud de contexto del modelo base no se especifica en la informacion disponible.
- El soporte de tool calling y agentes no esta confirmado para este checkpoint.
- Requiere un runtime con soporte de `compressed-tensors` y MXFP4 (vLLM con kernels Marlin o equivalentes); otras herramientas pueden no cargar los pesos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openeurollm/prelude-base`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/prelude-base-MXFP4
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Variante NVFP4: https://huggingface.co/IteraCompute/prelude-base-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts y sumas SHA256: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
