# IteraCompute/Relic-Y2K-20B-Chat-NVFP4

## Resumen

Relic-Y2K-20B-Chat-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo Relic-Y2K-20B-Chat, un transformer de razonamiento historico de 20.000 millones de parametros desarrollado por GeneralReasoning y cuantizado por IteraCompute. El modelo base esta especializado en razonamiento "point-in-time" con corte de conocimiento anterior al ano 2000 y una ventana de contexto de 131.000 tokens, orientado a tareas de previsión y analisis historico.

La relevancia de esta version reside en la compresion: reduce el checkpoint BF16 de 37,92 GiB a 12,24 GiB (-67,7%), lo que permite ejecutar un modelo de 20B en una unica GPU consumer de 16-24 GB (RTX 4080, 4090, 5080, L4 o 3090) con margen para la cache KV. La cuantizacion emplea NVFP4 E2M1 con group_size=16, escalas FP8-E4M3 por bloque y proteccion nativa en BF16 para embeddings, lm_head y todas las RMSNorm de Q/K.

El modelo se distribuye bajo licencia Apache-2.0 con runtime personalizado (modeling_relic.py, paquetes vllm y sglang) para preservar la arquitectura Y2kSwaForCausalLM del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Y2kSwaForCausalLM (50 capas, atencion deslizante de 1.024 tokens alternada con atencion global cada 5 capas) |
| Parametros totales | 20B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.000 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3, weight_global_scale FP32); embeddings, lm_head y RMSNorm en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 3 shards, 1.253 tensores, 13,1 GB en repo |

## Arquitectura y entrenamiento

El modelo base es un transformer de 50 capas con un esquema de atencion hibrida: atencion deslizante (sliding window) de 1.024 tokens combinada con atencion global cada quinta capa, lo que reduce el coste computacional de la ventana de 131.000 tokens. La cuantizacion de IteraCompute aplica NVFP4 a las 350 proyecciones lineales de las 50 capas (10,05 GiB) y mantiene 2,19 GiB de modulos en BF16 nativo: el vocabulario de 131.000 tokens de model.embed_tokens, el lm_head sin atar y las 200 RMSNorm de Q/K y LayerNorm.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion reporta una fidelidad de peso de 20,436 dB de SQNR medio (minimo 20,38 dB, RMSE aproximado del 9,51%), medida sobre las proyecciones lineales. El repositorio incluye el runtime personalizado (modeling_relic.py, vllm/, sglang/, NOTICE), ficheros SHA256SUMS y quantization-run.json del commit cbaa70b4916569483293b65ea74b383b87b7364f.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas (multilingue).
- Razonamiento historico "point-in-time" con corte de conocimiento anterior al ano 2000.
- Tareas de forecasting y analisis de series historicas.
- Razonamiento de multiples pasos y conversaciones multi-turno gracias a la ventana de 131.000 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Analisis financiero retroactivo: el modelo puede razonar sobre datos y contextos previos al ano 2000 sin contaminacion de conocimiento posterior, util para backtesting de estrategias y simulacion de decisiones con informacion de la epoca.
- Investigacion historica asistida: conversaciones multi-turno con documentos extensos (hasta 131.000 tokens) para sintetizar fuentes historicas y mantener coherencia temporal.
- Generacion de escenarios contrafactuales: forecasting de eventos con restricciones de conocimiento point-in-time, evitando que el modelo filtre informacion posterior al corte.
- Atencion al cliente en dominios con base de conocimiento historica: gestion de conversaciones largas con contexto extenso sobre catalogos o normativas antiguas.
- Evaluacion de sesgos temporales en IA: uso como referencia para estudiar como un modelo con corte pre-2000 responde a preguntas actuales.
- Despliegue en estaciones de trabajo con GPU consumer: inferencia local en una RTX 4090 o L4 para prototipos de investigacion sin acceso a clústeres de 80 GB.
- Generacion de codigo: no confirmada en la informacion disponible; el modelo no declara capacitacion especifica en programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de fidelidad de cuantizacion: SQNR medio de 20,436 dB (minimo 20,38 dB) sobre las 350 proyecciones lineales cuantizadas, con RMSE aproximado del 9,51%.

## Requisitos de hardware

- VRAM para inferencia: checkpoint de 12,24 GiB (13,14 GB); con cache KV para 131K tokens el consumo total depende de la configuracion de batch y precision de cache.
- GPU recomendadas: 1x 16-24 GB (RTX 4080, RTX 4090, RTX 5080, L4, RTX 3090). El modelo base BF16 requeria 1x 48-80 GB (A6000, A100) o 2x 24 GB.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores.
- Opciones de despliegue: vLLM (libreria declarada, con paquete vllm/ incluido), sglang (paquete incluido), Transformers con modeling_relic.py. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: NVFP4 esta orientado a NVIDIA Blackwell; para Hopper/Ampere o AMD ROCm el autor recomienda la variante MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Relic-Y2K-20B-Chat-NVFP4 | 20B | 131K | NVFP4 W4A16, 12,24 GiB | Apache-2.0 | Hugging Face (22 descargas) |
| GeneralReasoning/Relic-Y2K-20B-Chat (base) | 20B | 131K | BF16, 37,92 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/Relic-Y2K-20B-Chat-MXFP4 | 20B | 131K | MXFP4, ~11,68 GiB | Apache-2.0 | Hugging Face |

La variante NVFP4 prioriza fidelidad de peso (group_size=16, escalas FP8-E4M3, SQNR ~20,46 dB) en Blackwell; la MXFP4 prioriza versatilidad entre GPUs (Blackwell, Marlin en Hopper/Ampere y ROCm). No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- Corte de conocimiento anterior al ano 2000: el modelo no conoce hechos posteriores y no es adecuado para consultas sobre eventos recientes.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; en tareas historicas y de forecasting el riesgo de inventar datos es relevante.
- Cobertura idiomatica: solo se declaran ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime personalizado (modeling_relic.py, vllm/, sglang/) debe revisarse por separado.
- Compatibilidad de hardware: NVFP4 requiere soporte de NVIDIA Blackwell para maximo rendimiento; en otras arquitecturas puede no funcionar o degradarse.
- Dependencia de codigo personalizado: requiere confiar en el codigo incluido en el repositorio (custom_code) para cargar la arquitectura Y2kSwaForCausalLM.
- Recuento de parametros sin verificar: el tamano de 20B proviene del nombre del modelo, no de un recuento confirmado.
- Adopcion muy baja (22 descargas, 0 likes): no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-NVFP4
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Variante MXFP4: https://huggingface.co/IteraCompute/Relic-Y2K-20B-Chat-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
