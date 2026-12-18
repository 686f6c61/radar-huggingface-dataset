# IteraCompute/o11y-1-flash-NVFP4

## Resumen

IteraCompute/o11y-1-flash-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo multimodal grafanalabs/o11y-1-flash, un VLM de 27B orientado a observabilidad, SRE y DevOps, desarrollado por IteraCompute sobre la base de Grafana Labs. El modelo original es un Qwen3_5ForConditionalGeneration con arquitectura hibrida de 64 capas (48 Gated DeltaNet y 16 de atencion completa), 333 tensores de vision y 15 tensores `mtp.*` de decodificacion especulativa.

La relevancia de esta version radica en que reduce el checkpoint de 51,75 GiB en BF16 a 19,18 GiB (-62,9%), permitiendo desplegar el modelo en una unica GPU consumer de 24-32 GB (RTX 5090, RTX 4090 o L4) en lugar de requerir una A100/H100 de 80 GB o dos GPUs. La cuantizacion usa NVFP4 E2M1 con `group_size=16`, escalas FP8-E4M3 por bloque y `weight_global_scale` en FP32, con un SQNR medio de 20,461 dB.

El modelo conserva en BF16 nativo todos los subsistemas sensibles: los 333 tensores del encoder de vision, las 48 compuertas de estado de Gated DeltaNet, los 15 tensores `mtp.*`, los embeddings, el `lm_head`, las QK-Norms y todas las RMSNorms. Se distribuye bajo licencia Apache-2.0 y esta pensado para vLLM sobre hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration hibrida: 64 capas (48 Gated DeltaNet + 16 Full-Attention), multimodal con encoder de vision |
| Parametros totales | 27B (según model card del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con `group_size=16`, escalas FP8-E4M3 y `weight_global_scale` FP32; modulos sensibles en BF16/FP32 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards, 1.999 tensores), libreria vLLM, `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido multimodal de 64 capas que combina 48 capas Gated DeltaNet (state-space/linear attention) con 16 capas de atencion completa, lo que reduce el coste de atencion en contextos largos. Incluye un encoder de vision con 333 tensores para entrada image-text-to-text y 15 tensores `mtp.*` que habilitan decodificacion especulativa multi-token prediction. El checkpoint cuantizado tiene 1.999 tensores en 5 shards: 400 proyecciones cuantizadas (12,74 GiB) y 6,43 GiB de modulos preservados en BF16/FP32.

La cuantizacion se realizo mediante streaming reproducible desde el commit fijado `fa9d1604b16a9f6bbbca0604132d75925a3a186c`, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` exactos y fichero `quantization-run.json`. La fidelidad de pesos alcanza un SQNR medio de 20,461 dB (minimo 20,43 dB, RMSE aproximado del 9,48%). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con inspeccion de dashboards, trazas y graficos de metricas de Grafana.
- Razonamiento orientado a observabilidad, SRE y DevOps.
- Analisis de imagenes: capturas de paneles, graficos de metricas y trazas.
- Decodificacion especulativa mediante tensores `mtp.*` preservados en BF16.
- Soporte multilingue (ingles, chino y otros idiomas).
- Conversacion multi-turno.
- Capacidad de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Diagnostico de incidentes SRE: el modelo puede recibir capturas de dashboards de Grafana junto con texto de alertas y generar hipotesis de causa raiz, aprovechando el encoder de vision preservado en BF16 para leer graficos y metricas sin perdida de fidelidad.
- Asistente de operaciones en produccion: integrado via vLLM en un pipeline de alertas, analiza trazas y paneles para sugerir acciones de remediacion, con la ventaja de caber en una RTX 5090 o L4 de 24 GB.
- Revision de configuraciones y manifiestos DevOps: genera y explica ficheros de configuracion, reglas de alerta o consultas PromQL a partir de descripciones y capturas de paneles existentes.
- Analisis de graficos de metricas: extrae tendencias, picos y anomalias de imagenes de paneles de monitorizacion, tarea para la que el encoder de vision en BF16 nativo es critico.
- Chatbot interno de soporte a desarrolladores: conversaciones multi-turno sobre observabilidad y despliegue, desplegado en una unica GPU consumer para equipos pequenos.
- Evaluacion de modelos en entornos con VRAM limitada: sirve como referencia para comparar la fidelidad NVFP4 frente a MXFP4 o BF16 en tareas de vision y observabilidad.
- Prototipado de agentes multimodales: la decodificacion especulativa via `mtp.*` reduce latencia en generaciones largas, adecuada para iteracion rapida en desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano safetensors (BF16 base) | 51,75 GiB (55,56 GB) |
| Tamano safetensors (NVFP4) | 19,18 GiB (20,59 GB) |
| Ahorro VRAM vs BF16 | -62,9% |
| SQNR medio (lineal) | 20,461 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,48% |
| Proyecciones cuantizadas | 400 |
| Tensores totales | 1.999 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,18 GiB de pesos mas overhead de KV cache y activaciones; cabe en 1x 24-32 GB.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB), L4 (24 GB) para NVFP4; el modelo base BF16 requiere 1x 80 GB A100/H100 o 2x 32-48 GB.
- Cabe en GPU consumer: si, en RTX 5090 y RTX 4090; el formato NVFP4 esta optimizado para Blackwell (RTX 5090, PRO 6000, B200).
- Opciones de despliegue: vLLM (libreria declarada), `compressed-tensors`; para GPUs no Blackwell o AMD ROCm se recomienda la variante MXFP4 hermana.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| grafanalabs/o11y-1-flash (BF16) | 27B | No disponible | 51,75 GiB | Apache-2.0 | 1x 80 GB A100/H100 |
| IteraCompute/o11y-1-flash-NVFP4 | 27B | No disponible | 19,18 GiB | Apache-2.0 | 1x 24-32 GB RTX 5090/4090/L4 |
| IteraCompute/o11y-1-flash-MXFP4 | 27B | No disponible | 18,47 GiB | Apache-2.0 | 1x 24 GB Blackwell/Marlin/ROCm |

La variante NVFP4 ofrece mayor fidelidad (20,461 dB frente a 18,957 dB de MXFP4) gracias a `group_size=16` y escalas FP8-E4M3, mientras que MXFP4 ahorra algo mas de VRAM y ofrece mayor portabilidad entre fabricantes de GPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modelo es de tipo VLM y puede generar descripciones erroneas de graficos o metricas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas principales son ingles y chino, con soporte multilingue no detallado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base grafanalabs/o11y-1-flash.
- El formato NVFP4 esta optimizado para NVIDIA Blackwell; en GPUs Ampere/Hopper o AMD ROCm la variante MXFP4 es mas adecuada.
- No se han publicado benchmarks de calidad downstream del checkpoint cuantizado; el SQNR de 20,461 dB no garantiza equivalencia funcional con el BF16 en todas las tareas.
- El modelo esta especializado en observabilidad/SRE/DevOps, por lo que su rendimiento fuera de ese dominio no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/o11y-1-flash-NVFP4
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Variante MXFP4: https://huggingface.co/IteraCompute/o11y-1-flash-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
