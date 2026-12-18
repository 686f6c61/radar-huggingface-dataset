# alesha-pro/Looped-Qwen3.8-Flash-Next

## Resumen

Looped-Qwen3.8-Flash-Next es un adaptador de profundidad recurrente (looped transformer) desarrollado por alesha-pro sobre el modelo base congelado Qwen/Qwen3.8-Flash-Next, un MoE de 125B parametros totales y 6B activos con 51.2B parametros adicionales de PLE. El adaptador introduce una capa de superposicion ("overlay") de 70.2M parametros en FP32 (268 MB, un 0.056% del modelo base) que permite reutilizar los bloques del transformer en multiples pasadas, aumentando la profundidad efectiva de forma configurable en tiempo de ejecucion (T = 1, 2 o 3) sin modificar ningun peso del modelo base.

La relevancia de esta tecnica reside en que ofrece un mecanismo de escalado de capacidad de razonamiento sin incrementar el numero de parametros ni reentrenar el modelo base: basta con aplicar el adaptador sobre los pesos originales y seleccionar el numero de pasadas. El proyecto se distribuye con licencia MIT, incluye soporte para vLLM (fork con arquitectura LoopedQwen4ExpForCausalLM) y para el motor CUDA Strata, y se acompana de un kit de cuantizacion GGUF (GSQ-RCO) orientado a GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (recurrent-depth) sobre base MoE Qwen3.8-Flash-Next |
| Parametros totales | 70.2M en el adaptador (0.056% del base); base: 125B-A6B + 51.2B PLE |
| Parametros activos | 6B (base MoE); adaptador: 70.2M |
| Longitud de contexto | Hasta 65.536 tokens (evaluacion 64k); 32.768 en configuracion consumer |
| Tipos de cuantizacion | GGUF: IQ3_S, IQ2_XS, IQ3_XXS, Q2_0, UD-IQ4_XS; FP8 en datacenter |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador, 268 MB FP32) y GGUF (base cuantizado) |

## Arquitectura y entrenamiento

El adaptador implementa una arquitectura de profundidad recurrente ("looped transformer") sobre el modelo base congelado. En lugar de anadir capas nuevas, el adaptador introduce una superposicion de 70.2M parametros que se aplica en cada pasada del transformer, de modo que el modelo puede ejecutar T = 1, 2 o 3 pasadas sobre los mismos bloques, duplicando o triplicando la profundidad efectiva (por ejemplo, T=2 con 32 capas equivale a 64 capas efectivas). El adaptador se entrena en una etapa de RLVR (Reinforcement Learning with Verifiable Rewards) de Stage 2, segun se indica en la model card, y no requiere modificar los pesos del base, que permanecen 100% congelados.

La model card menciona tambien el soporte de decodificacion especulativa mediante DFlash2 (draft model cuantizado q4_0-selq4) y la integracion con vLLM 0.34+ mediante la arquitectura LoopedQwen4ExpForCausalLM, con parametros de control como VLLM_LOOPED_NUM_PASSES y VLLM_LOOPED_CD_OMEGA (omega = 0.0 en la evaluacion publicada). No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados ni la composicion del mismo.

## Capacidades

- Generacion de texto y razonamiento con profundidad efectiva configurable en tiempo de ejecucion (T = 1, 2, 3).
- Modo thinking nativo del modelo base Qwen3.8, con muestreo oficial de Qwen3.8 para tareas de razonamiento.
- Generacion de codigo: la evaluacion publicada incluye LiveCodeBench v6 con un 85.7% en el modelo base FP8.
- Soporte de decodificacion especulativa con DFlash2 para acelerar la inferencia.
- Compatibilidad con cuantizacion GGUF (IQ3_S, IQ2_XS, IQ3_XXS, Q2_0) para despliegue en GPUs de consumo.
- Soporte de tool calling y agentes: heredado del modelo base Qwen3.8-Flash-Next (no detallado en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento de multiples pasos en produccion: configurando T=2 o T=3 en tiempo de ejecucion, el modelo reutiliza los bloques del transformer para profundizar el razonamiento sin cargar un modelo mas grande, lo que resulta adecuado para tareas de analisis complejo con presupuesto de VRAM limitado.
- Generacion de codigo asistida en pipelines de CI/CD: el modelo base evaluado en LiveCodeBench v6 (85.7%) y la integracion con vLLM permiten desplegar un endpoint de generacion de codigo con decodificacion especulativa DFlash2 para reducir latencia.
- Despliegue en GPU de consumo: con el kit GGUF GSQ-RCO (IQ3_S, IQ2_XS, IQ3_XXS, Q2_0) y el motor Strata, el modelo cabe en una unica RTX 3090 de 24 GB con offload a RAM, lo que habilita inferencia local de un MoE de 125B.
- Evaluacion de investigacion sobre profundidad recurrente: el adaptador de 268 MB permite experimentar con T=1/2/3 sobre el mismo checkpoint base congelado, facilitando estudios controlados de escalado por profundidad frente a escalado por parametros.
- Servicio de inferencia en datacenter con vLLM: sobre H200 con pesos FP8 y vLLM 0.34+, el fork LoopedQwen4ExpForCausalLM expone el adaptador como variable de entorno, integrable en infraestructura de serving existente.
- Atencion al cliente o asistentes multi-turno: la ventana de contexto de hasta 65.536 tokens permite mantener conversaciones largas con historial extenso, aunque no hay datos publicados especificos de calidad conversacional.
- Aceleracion mediante decodificacion especulativa: el uso de DFlash2 con draft model cuantizado q4_0-selq4 y --spec 4 permite alcanzar 92.1 tok/s en RTX 3090 segun las mediciones de la model card.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion pareada de 731 items, vLLM 0.34.0 FP8 sobre H200, max_tokens = 65.536):

| Metrica | Valor |
|---|---|
| LiveCodeBench v6 (base FP8, 64k) | 85.7% |
| Reduccion de tokens | -34.2% |
| Throughput en RTX 3090 (UD-IQ4_XS + DFlash2) | 92.1 tok/s |
| Porcentaje asociado a DFlash2 en RTX 3090 | 88.5% |

La model card menciona una evaluacion pareada completa de 64k comparando Stock T=1 frente a Stage 2 RLVR ckpt_final (Looped T=2, omega=0.0), pero los resultados desglosados de esa comparacion no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 268 MB en FP32; el modelo base de 125B-A6B requiere cuantizacion para GPUs de consumo. Con IQ3_S cabe en 1x RTX 3090 (24 GB) con offload a RAM; con UD-IQ4_XS se recomienda 1x o 2x RTX 3090 con --layer-split auto.
- GPU recomendadas: H200 para FP8 en datacenter con vLLM 0.34+; RTX 3090 para el kit consumer con Strata.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) con cuantizacion IQ3_S o UD-IQ4_XS y offload parcial a RAM.
- Opciones de despliegue: vLLM 0.34+ (fork Strata con arquitectura LoopedQwen4ExpForCausalLM), motor CUDA Strata (rama feat/looped-qwen4exp), GGUF con cuantizaciones GSQ-RCO.
- Latencia y throughput estimados: 92.1 tok/s en RTX 3090 con UD-IQ4_XS y DFlash2; no se dispone de datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next | 70.2M adaptador + 125B-A6B base | 64k | 85.7% LiveCodeBench v6 (base FP8) | MIT | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | 125B-A6B + 51.2B PLE | 64k | Referencia base | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 | 125B-A6B + 51.2B PLE | 64k | 85.7% LiveCodeBench v6 | No disponible | Hugging Face |
| alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF | 125B-A6B (GGUF) | 32k en consumer | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo es compatible con el modelo base Qwen/Qwen3.8-Flash-Next; no es un modelo autonomo y requiere descargar los pesos base por separado.
- La ventana de contexto en configuracion consumer se limita a 32.768 tokens (frente a 65.536 en datacenter), lo que restringe el historial en despliegues locales.
- El modo thinking del modelo base puede degradar la calidad en prompts directos no-thinking; la model card recomienda --loop-passes 1 para comportamiento stock T=1.
- Los datos de evaluacion publicados corresponden a FP8 en H200; el rendimiento en cuantizaciones GGUF de baja precision (IQ2_XS, Q2_0) puede degradarse y no se han publicado metricas especificas.
- El kit "uncensored" GSQ-RCO incluye un vector de proyeccion de rechazo de 480 KB que modifica el comportamiento de seguridad del modelo base; su uso en produccion requiere evaluacion de riesgos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del adaptador.
- El modelo base tiene 125B parametros; el despliegue en GPU de consumo depende de offload a RAM y de cuantizaciones agresivas, con impacto en latencia y calidad.
- La licencia MIT del adaptador no cubre necesariamente los terminos de uso de los pesos base de Qwen, que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Repositorio de codigo (Strata + vLLM): https://github.com/alesha-pro/Strata/tree/feat/looped-qwen4exp
- Kit GSQ-RCO GGUF: https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos FP8 del base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Pesos GGUF Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
