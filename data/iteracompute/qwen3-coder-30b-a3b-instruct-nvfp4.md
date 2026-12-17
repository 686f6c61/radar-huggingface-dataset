# IteraCompute/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

IteraCompute/Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen3-Coder-30B-A3B-Instruct, desarrollado por IteraCompute a partir del checkpoint oficial de Qwen (Alibaba). Se trata de un modelo MoE (Mixture of Experts) orientado a generacion de codigo y flujos agenticos, con 30.000 millones de parametros totales y 3.300 millones activos por token, disenado para despliegue en una unica GPU de 24-32 GB.

La relevancia de esta ficha radica en que reduce el peso del checkpoint BF16 original de 56,87 GiB a 18,07 GiB (una reduccion del 68,2%), manteniendo las capas de atencion, routers MoE, embeddings y normalizaciones en BF16 nativo. Esto permite ejecutar un modelo de codigo agentico de nivel flagship en GPUs de consumo como la RTX 4090 o la RTX 5090, con margen suficiente para cache KV en contextos largos.

La cuantizacion utiliza NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, aplicada exclusivamente a las 18.432 proyecciones de expertos enrutados (48 capas x 128 expertos x 3 proyecciones). El modelo conserva la licencia Apache-2.0 del modelo base y el contexto nativo de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (transformer MoE, 48 capas) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.300 millones (3.3B) |
| Longitud de contexto | 256K tokens (nativo) |
| Tipos de cuantizacion | NVFP4 E2M1, group_size=16, escalas FP8-E4M3, W4A16; atencion/routers/embeddings en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 55.731 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 128 expertos enrutados y 3.300 millones de parametros activos por token. La cuantizacion NVFP4 se aplica exclusivamente a las proyecciones de los expertos (gate_proj, up_proj, down_proj), que suman 18.432 matrices 2D desplegadas y ocupan 15,19 GiB del checkpoint. Las 48 capas de atencion (q, k, v, o_proj), los 48 routers MoE (mlp.gate), las 96 QK-Norms, los 152K embeddings no atados (embed_tokens y lm_head) y todas las RMSNorms permanecen en BF16 nativo, lo que preserva la fidelidad en sintaxis, formato de diffs y fiabilidad de tool calling.

El proceso de cuantizacion parte del commit b2cff646eb4bb1d68355c01b18ae02e7cf42d120 del modelo base y se valida con un script de preflight estructural, sumas SHA256 y un fichero quantization-run.json. La fidelidad de la cuantizacion se mide con un SQNR medio de 20,453 dB (minimo 20,41 dB) y un RMSE aproximado del 9,49%. No se dispone de informacion detallada sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con enfasis en tareas agenticas.
- Razonamiento multi-paso y soporte de agentes para edicion de repositorios y uso de herramientas.
- Tool calling y function calling, con fiabilidad reforzada al mantener routers y atencion en BF16.
- Contexto largo de 256K tokens, adecuado para trabajar con repositorios completos o conversaciones extensas.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Modo instructivo (Instruct) para seguir instrucciones y generar respuestas conversacionales.
- No se dispone de informacion sobre capacidades de vision, audio ni modo de razonamiento extendido en la documentacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar y editar codigo dentro de un repositorio completo gracias a su contexto de 256K tokens y a la preservacion de atencion en BF16, que mantiene la precision en sintaxis y diffs.
- Agentes autonomos de edicion de repositorios: con 3.300 millones de parametros activos y soporte de tool calling, puede planificar y ejecutar tareas multi-paso como crear ficheros, ejecutar tests y corregir errores.
- Generacion de codigo en pipelines de CI/CD: integrable via vLLM para revisar pull requests, generar parches o completar tests de forma automatizada.
- Atencion al cliente tecnica: el contexto de 256K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion tecnica adjunta.
- Despliegue en estacion de trabajo con GPU de consumo: al ocupar 18,07 GiB, cabe en una RTX 4090 (24 GB) o RTX 5090 (32 GB), lo que permite uso local sin infraestructura de datacenter.
- Prototipado de agentes de codigo en investigacion: la licencia Apache-2.0 y el formato safetensors compatible con vLLM facilitan la experimentacion y la reproducibilidad.
- Traduccion y generacion de documentacion tecnica multilingue: el soporte de ingles, chino y otros idiomas permite generar documentacion o comentarios en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion: SQNR medio de 20,453 dB, SQNR minimo de 20,41 dB y RMSE aproximado del 9,49%. No se incluyen resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,07 GiB de pesos (19,40 GB) mas cache KV; el checkpoint esta disenado para caber en una GPU de 24-32 GB con margen para contexto largo.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB), L4 (24 GB); el formato NVFP4 esta orientado a NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) y requiere soporte de NVFP4 en vLLM.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090.
- Opciones de despliegue: vLLM (libreria declarada en el repo), con soporte de compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR / rendimiento | Licencia |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-Coder-30B-A3B-Instruct-NVFP4 | 30B totales, 3.3B activos | 256K | 18,07 GiB | 20,453 dB SQNR | Apache-2.0 |
| IteraCompute/Qwen3-Coder-30B-A3B-Instruct-MXFP4 | 30B totales, 3.3B activos | 256K | 17,22 GiB | 18,974 dB SQNR | Apache-2.0 |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30B totales, 3.3B activos | 256K | 56,87 GiB | Referencia BF16 | Apache-2.0 |

La version NVFP4 ofrece mayor fidelidad de cuantizacion que la MXFP4 (20,453 dB frente a 18,974 dB) a cambio de un checkpoint ligeramente mayor (18,07 GiB frente a 17,22 GiB). La MXFP4 esta orientada a mayor versatilidad entre GPUs (Ampere/Hopper con Marlin y AMD ROCm), mientras que NVFP4 esta optimizada para NVIDIA Blackwell. No se dispone de comparativas con otros modelos de codigo de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medida (RMSE aproximado del 9,49%), que puede afectar a tareas de codigo muy sensibles a la precision numerica.
- El despliegue requiere soporte de NVFP4 en vLLM y, preferiblemente, hardware NVIDIA Blackwell; en GPUs Ampere o Hopper puede no ser la opcion optima frente a la variante MXFP4.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- La informacion sobre sesgos conocidos y limitaciones de idioma del modelo base no esta disponible en la documentacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3-Coder-30B-A3B-Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se han publicado benchmarks estandar, por lo que el rendimiento real en tareas de codigo no esta verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen3-Coder-30B-A3B-Instruct-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
