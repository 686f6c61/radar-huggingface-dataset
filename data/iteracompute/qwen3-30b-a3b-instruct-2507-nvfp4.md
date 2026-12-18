# IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer MoE de 30.000 millones de parametros totales con 3.300 millones activos, ventana de contexto nativa de 256K y licencia Apache-2.0. La publica IteraCompute, un tercero especializado en cuantizaciones FP4 de pesos abiertos, no el autor original del modelo base.

El problema que resuelve es de despliegue: el checkpoint BF16 original ocupa 56,87 GiB, lo que obliga a una GPU de 80 GB (A100/H100) o a dos GPUs de 32-48 GB. Esta build comprime los pesos a 18,07 GiB (-68,2%), lo que permite servir el modelo en una sola GPU de 24-32 GB como RTX 5090, RTX 4090 o L4. La cuantizacion aplica NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 sobre las 18.432 proyecciones lineales 2D, manteniendo en BF16 nativo todas las capas de atencion, los routers MoE, los embeddings, el lm_head y las RMSNorm.

Es relevante ahora porque combina una ventana de 256K, arquitectura MoE eficiente en computo y un formato de cuantizacion de 4 bits con fidelidad medida (SQNR medio de 20,455 dB) pensado para la generacion Blackwell de NVIDIA, sin requerir hardware de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM), 48 capas, 128 expertos enrutados por capa, GQA con QK-Norm |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3.3B (3.300 millones) |
| Longitud de contexto | 256K tokens (nativa) |
| Tipos de cuantizacion | NVFP4 (W4A16, E2M1, group_size=16, escalas FP8-E4M3); modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato compressed-tensors, 5 shards, 55.731 tensores, 18,07 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 128 expertos enrutados por capa, de los cuales se activan 3.300 millones de parametros por token. Usa atencion con QK-Norm y GQA, y dispone de una ventana de contexto nativa de 256K tokens. IteraCompute no entrena el modelo: parte del checkpoint Qwen/Qwen3-30B-A3B-Instruct-2507 (commit fijado 0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe) y aplica cuantizacion por streaming.

La innovacion tecnica de esta build es el esquema de proteccion selectiva: las 18.432 proyecciones lineales 2D de los expertos se cuantizan a NVFP4 con group_size=16 y escalas FP8-E4M3 mas un weight_global_scale FP32 co-fusionado, mientras que las 48 capas de self-attention (q, k, v, o), las 96 QK-Norm, los 48 routers MoE (mlp.gate), los 152K embeddings no atados, el lm_head y todas las RMSNorm se conservan en BF16 nativo. El resultado medido es un SQNR medio de 20,455 dB (minimo 20,41 dB, RMSE aproximado del 9,49%). El layout exacto del checkpoint es 15,19 GiB de proyecciones cuantizadas mas 2,87 GiB de modulos BF16 preservados. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y resolucion de problemas multi-paso.
- Generacion de codigo (etiqueta coding en la model card).
- Matematicas y tareas de conocimiento general (capacidades heredadas del modelo base Qwen3-30B-A3B-Instruct-2507).
- Contexto largo de hasta 256K tokens, con atencion preservada en BF16 para mantener el recall en contextos extensos.
- Capacidades multilingues, con soporte principal de ingles y chino.
- El modelo base Qwen3 soporta tool calling y uso en agentes; esta build cuantizada no documenta cambios en esas capacidades, pero la model card no las verifica explicitamente.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 256K tokens, y cabe en una sola GPU de 24 GB, lo que reduce el coste por instancia.
- Generacion de codigo en produccion: la variante instruct con etiqueta coding permite integrarlo en pipelines de asistencia a desarrolladores o revision de codigo, sirviendolo con vLLM en una RTX 5090 o L4.
- Analisis de documentos extensos: resumen y extraccion de informacion sobre contratos, informes o bases de codigo que superan los 100K tokens, aprovechando el contexto nativo y la atencion en BF16 para mantener la precision en recuperacion.
- Agentes con multiples pasos: la arquitectura MoE con 3.3B parametros activos ofrece un coste de computo por token bajo, adecuado para bucles de razonamiento encadenado donde la latencia importa.
- Despliegue on-premise en estaciones de trabajo: al caber en una RTX 4090 o RTX 5090, permite ofrecer un modelo de 30B en entornos sin acceso a GPUs de centro de datos.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye SHA256SUMS, quantization-run.json y scripts de validacion estructural, lo que lo hace util como referencia reproducible para estudiar el impacto de NVFP4 frente a MXFP4.
- Traduccion y procesamiento multilingue ingles-chino: el soporte nativo de ambos idiomas permite tareas de traduccion y generacion bilingue sin modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de proyecciones lineales | 20,455 dB |
| SQNR minimo | 20,41 dB |
| RMSE aproximado | 9,49% |
| Tamano del checkpoint | 18,07 GiB (frente a 56,87 GiB en BF16) |
| Reduccion de tamano | -68,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,07 GiB; con overhead de activaciones y cache KV para contexto largo se recomienda una GPU de 24-32 GB. El autor indica 1x 24-32 GB.
- GPU recomendadas: RTX 5090, RTX 4090 o L4 para despliegue en una sola tarjeta; el formato NVFP4 esta orientado a la generacion Blackwell de NVIDIA (RTX 5090, PRO 6000, B200).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB), segun el autor.
- Opciones de despliegue: vLLM (libreria declarada del repositorio, con formato compressed-tensors). No se documentan otras opciones como llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.
- Alternativa para GPUs no Blackwell: el repositorio hermano MXFP4 (17,22 GiB) esta pensado para Blackwell con Marlin, Ampere/Hopper y AMD ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | SQNR / calidad | Licencia |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales, 3.3B activos | 256K | 56,87 GiB | Referencia | Apache-2.0 |
| IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales, 3.3B activos | 256K | 18,07 GiB | 20,455 dB SQNR | Apache-2.0 |
| IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4 | 30B totales, 3.3B activos | 256K | 17,22 GiB | 18,947 dB SQNR | Apache-2.0 |

La build NVFP4 sacrifica 0,85 GiB de ahorro frente a MXFP4 a cambio de mayor fidelidad (20,455 dB frente a 18,947 dB) y requiere hardware Blackwell; MXFP4 es mas portable entre generaciones de GPU. No hay datos de benchmarks de tareas para comparar el rendimiento funcional frente al modelo base.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida medible de fidelidad (RMSE aproximado del 9,49% en las proyecciones lineales); no se han publicado evaluaciones de tareas que cuantifiquen la degradacion real frente al BF16.
- El formato NVFP4 esta orientado a GPUs Blackwell de NVIDIA; en generaciones anteriores puede no estar soportado o requerir rutas alternativas como la build MXFP4.
- El modelo base puede alucinar y presenta sesgos propios de los datos de entrenamiento de Qwen3; la model card no documenta mitigaciones especificas.
- El soporte multilingue se centra en ingles y chino; el rendimiento en castellano no esta documentado.
- Aunque la licencia Apache-2.0 permite uso comercial, la cuantizacion es un artefacto de terceros (IteraCompute) y no cuenta con validacion oficial de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- La model card no documenta el comportamiento de tool calling ni de agentes tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
