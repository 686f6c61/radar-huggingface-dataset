# IteraCompute/Qwen3-30B-A3B-NVFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-30B-A3B, un transformer MoE de 30.500 millones de parametros totales con 3.300 millones de parametros activos, desarrollado originalmente por Alibaba Qwen. La version cuantizada la publica IteraCompute y reduce el checkpoint de 56,87 GiB en BF16 a 18,07 GiB, un 68,2 % menos, lo que permite ejecutar el modelo en una unica GPU de 24-32 GB (RTX 4090, RTX 5090 o L4).

La cuantizacion aplica NVFP4 E2M1 con `group_size=16` y escalas de bloque FP8-E4M3 a las 18.432 matrices de expertos enrutados (48 capas x 128 expertos x gate_proj/up_proj/down_proj), manteniendo en BF16 nativo todas las proyecciones de atencion, los 96 QK-Norms, los 48 routers MoE y los embeddings y lm_head no atados. IteraCompute reporta una fidelidad de cuantizacion de 20,455 dB de SQNR medio (RMSE aproximado del 9,49 %).

Es relevante porque acerca un modelo MoE de 30B con modo de razonamiento y contexto largo a hardware de consumo, manteniendo la fidelidad de atencion y enrutamiento. La arquitectura y el contexto son los del modelo base Qwen3-30B-A3B; la model card no detalla la longitud de contexto en esta ficha, por lo que se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM): 48 capas, 128 expertos, enrutamiento top-8 |
| Parametros totales | 30.500 millones (30,5B) |
| Parametros activos | 3.300 millones (3,3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 con `group_size=16` y escalas FP8-E4M3 en matrices de expertos (W4A16); atencion, routers, embeddings y norms en BF16 nativo |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 55.731 tensores), libreria vLLM, `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 128 expertos por capa y enrutamiento top-8, con 30,5B de parametros totales y 3,3B activos por token. Esta version cuantizada conserva integramente en BF16 las 48 capas de proyecciones de atencion (q, k, v, o), los 96 QK-Norms, los 48 routers MoE (`mlp.gate`) y los `embed_tokens` y `lm_head` no atados de 152K vocabulario. Solo se cuantizan las 18.432 matrices de expertos enrutados, lo que suma 15,19 GiB en NVFP4 frente a 2,87 GiB de tensores preservados en BF16.

La cuantizacion se construyo a partir del commit fijado `ad44e777bcd18fa416d9da3bd8f70d33ebb85d39` del modelo base, con verificacion estructural previa (`scripts/validate_artifact.py`), sumas SHA256 exactas y un pipeline abierto en el repositorio `IteraCompute/qwen4-35b-a3b-quant`. La model card no detalla el numero de tokens de entrenamiento del modelo original ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen3-30B-A3B y no se reproducen aqui.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento en modo pensamiento (etiquetas think), segun las etiquetas `reasoning` y `qwen3` de la model card.
- Razonamiento matematico y generacion de codigo (capacidades heredadas del modelo base Qwen3-30B-A3B).
- Capacidad multilingue con soporte principal de ingles y chino.
- Enrutamiento MoE top-8 exacto gracias a los routers preservados en BF16.
- Atencion de contexto largo con fidelidad BF16 en todas las proyecciones de atencion.
- Compatibilidad con vLLM y `compressed-tensors` para despliegue en produccion.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni vision.

## Casos de uso

- Despliegue en GPU de consumo: ejecutar un MoE de 30B en una unica RTX 4090 (24 GB) o RTX 5090 (32 GB) gracias a los 18,07 GiB del checkpoint, dejando margen para KV cache.
- Asistente de razonamiento en local: usar el modo de pensamiento (etiquetas think) para tareas de analisis multi-paso en entornos sin conexion o con requisitos de privacidad.
- Generacion de codigo en pipelines de desarrollo: integrar el modelo via vLLM como endpoint compatible con OpenAI para autocompletado y explicacion de codigo.
- Atencion al cliente multilingue: conversaciones multi-turno en ingles y chino con el modelo servido en un L4 o RTX 5090.
- Prototipado e investigacion de cuantizacion: comparar NVFP4 frente a la version MXFP4 gemela (17,22 GiB, SQNR 18,945 dB) para medir el impacto de la precision en tareas de razonamiento.
- Servicio de inferencia de bajo coste: servir el modelo con vLLM en una sola GPU 24-32 GB para reducir el coste por token frente a un A100/H100 de 80 GB.
- Evaluacion de fidelidad de atencion: usar la preservacion en BF16 de atencion y routers para experimentos que requieran rutas de enrutamiento exactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 20,455 dB |
| SQNR minimo | 20,42 dB |
| RMSE aproximado | 9,49 % |
| Tamano del checkpoint | 18,07 GiB (-68,2 % vs 56,87 GiB BF16) |
| Matrices cuantizadas | 18.432 (expertos enrutados) |
| Tensores totales | 55.731 en 5 shards |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,07 GiB de pesos; con KV cache y overhead de vLLM, encaja en una GPU de 24 GB con margen limitado y en 32 GB con holgura.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para NVFP4 nativo; RTX 4090 y L4 como tier de 24 GB segun la model card.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB).
- Opciones de despliegue: vLLM con `compressed-tensors` (libreria declarada); la model card incluye instrucciones de servicio con vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / rendimiento | Licencia |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-30B-A3B-NVFP4 | 30,5B totales / 3,3B activos | no disponible | 18,07 GiB | 20,455 dB SQNR | Apache-2.0 |
| IteraCompute/Qwen3-30B-A3B-MXFP4 | 30,5B totales / 3,3B activos | no disponible | 17,22 GiB | 18,945 dB SQNR | Apache-2.0 |
| Qwen/Qwen3-30B-A3B (BF16) | 30,5B totales / 3,3B activos | no disponible | 56,87 GiB | referencia | Apache-2.0 |

La version MXFP4 es la hermana de IteraCompute con formato OCP MXFP4 (`group_size=32`, escalas E8M0), compatible con Marlin en Hopper/Ampere, Blackwell y AMD ROCm, con un tamano ligeramente menor pero menor SQNR. La version BF16 es la referencia sin cuantizar y requiere 80 GB o dos GPU de 40-48 GB.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision en las matrices de expertos (RMSE aproximado del 9,49 %); el impacto en tareas de razonamiento no esta medido con benchmarks publicados.
- El formato NVFP4 esta orientado a NVIDIA Blackwell; en arquitecturas anteriores puede requerir rutas de ejecucion distintas o no ser compatible de forma nativa.
- La model card no documenta el contexto maximo, por lo que no se puede garantizar el comportamiento en ventanas largas sin consultar el modelo base.
- Soporte de idiomas limitado principalmente a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de seguridad o sesgo publicadas en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Version MXFP4 gemela: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
