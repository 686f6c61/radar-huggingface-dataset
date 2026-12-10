# Koying/Qwen3-30B-A3B-MXFP6-E3M2-W6A16

## Resumen

Qwen3-30B-A3B-MXFP6-E3M2-W6A16 es una version cuantizada del modelo Qwen3-30B-A3B de Alibaba Qwen, publicada por el usuario Koying. La cuantizacion se ha realizado con AMD Quark 0.12 al formato OCP MX MXFP6 E3M2 (pesos de 6 bits con bloques de 32 elementos y escalas E8M0) manteniendo las activaciones en 16 bits, lo que da lugar a un checkpoint W6A16. El modelo base es un transformer de tipo Mixture of Experts con 30.500 millones de parametros totales (23.057.872.896 segun los safetensors) y aproximadamente 3.000 millones activos por token.

La relevancia de este checkpoint es fundamentalmente tecnica: no busca mejorar la calidad del modelo original, sino servir como material de revision y reproduccion del soporte nativo de MXFP6 para capas MoE en vLLM sobre GPUs AMD gfx950 (MI350/MI355). El autor lo publica junto al PR vllm-project/vllm#73135 y la issue #73134, y demuestra que la inferencia en formato MXFP6 nativo reduce el peso de 62,13 GiB en bf16 a 22,97 GiB en vLLM, con una perdida de precision minima en GSM8K (0,889 en bf16 frente a 0,879 en MXFP6 nativo).

Es, por tanto, un artefacto orientado a ingenieros de infraestructura que quieran validar el pipeline de cuantizacion MXFP6 de AMD Quark y el backend de expertos MXFP6 de vLLM en hardware AMD, mas que un modelo listo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 23.057.872.896 (segun safetensors); el modelo base se denomina 30B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 4096`) |
| Tipos de cuantizacion | MXFP6 E3M2 (W6A16): pesos de 6 bits en bloques de 32 elementos con escalas E8M0, activaciones de 16 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Quark/vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-30B-A3B, un transformer con arquitectura Mixture of Experts en el que cada capa MoE contiene multiples expertos y un router (`mlp.gate`). No se ha reentrenado ni ajustado: la unica modificacion respecto al original es la cuantizacion de pesos y un cambio de configuracion en los nombres de los routers.

La cuantizacion se realizo con AMD Quark 0.12 y transformers 5.24. Se aplico `OCP_MXFP6E3M2Spec` con `ch_axis=-1` e `is_dynamic=False` a todas las capas lineales (proyecciones de atencion y todos los expertos MoE), con redondeo al mas cercano y sin datos de calibracion. Quedaron excluidos de la cuantizacion `embed_tokens`, `lm_head`, el router MoE (`mlp.gate`) y `shared_expert_gate`, que permanecen en bf16. Antes de cuantizar se ejecuto `preprocess_for_quantization`, que fusiona los expertos en `nn.Linear` individuales. Tras el export, los routers aparecian como `model.layers.N.mlp.gate.linear` en `quantization_config.exclude` y se renombraron a `model.layers.N.mlp.gate` (nombre de modulo de vLLM) para que vLLM los mantenga en bf16; no se modifico ningun peso. La innovacion tecnica principal es el uso del formato OCP MX MXFP6 con escalas E8M0 por bloque de 32 elementos, que permite almacenar pesos de 6 bits y ejecutar expertos de forma nativa en gfx950.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredadas del modelo base Qwen3-30B-A3B.
- Razonamiento y matematicas: el checkpoint se evalua con GSM8K, lo que confirma capacidad de resolucion de problemas aritmeticos de varios pasos.
- Capacidad multilingue: no confirmada en la informacion proporcionada para este checkpoint; depende del modelo base, cuyos idiomas no se detallan aqui.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada para este checkpoint.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.
- Inferencia acelerada en hardware AMD gfx950 mediante el backend nativo `RocmMxfp6Experts` de vLLM, con ruta de emulacion (descuantizacion a bf16) para el resto de GPUs.

## Casos de uso

- Validacion de infraestructura MXFP6 en AMD: servir el modelo con vLLM sobre MI350/MI355 para comprobar que los expertos MoE se ejecutan de forma nativa (`Using RocmMxfp6Experts for w_mxfp6_e3m2`) y comparar con la ruta de emulacion.
- Reproduccion de resultados de investigacion: el checkpoint permite replicar la evaluacion GSM8K 5-shot del PR #73135 y verificar la perdida de precision de la cuantizacion (0,889 bf16 frente a 0,879 nativo).
- Reduccion de huella de memoria en despliegues MoE: pasar de 62,13 GiB en bf16 a 22,97 GiB en vLLM permite alojar el modelo en GPUs con menos memoria o servir mas instancias por nodo.
- Benchmarking de backends de cuantizacion: comparar el rendimiento y la latencia del camino nativo MXFP6 frente a la emulacion en el mismo hardware para decidir que ruta usar en produccion.
- Generacion de texto y asistencia conversacional en entornos controlados donde se acepte una ligera perdida de precision a cambio de menor coste de memoria.
- Pruebas de integracion en pipelines de CI que validen la carga de checkpoints W6A16 con versiones de vLLM que incluyan el soporte de MoE MXFP6.

## Benchmarks y rendimiento

Evaluacion GSM8K, 5-shot, 1319 preguntas (script `tests/evals/gsm8k/gsm8k_eval.py` de vLLM), sobre 1x MI350X:

| Modelo | Precision |
|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | 0,889 |
| Este modelo, nativo (vLLM #73135) | 0,879 |
| Este modelo, emulacion | 0,877 |

La diferencia respecto al bf16 es de 0,010 puntos en la ruta nativa y 0,012 en emulacion. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,97 GiB de pesos en vLLM en formato MXFP6; en bf16 el mismo modelo ocupa 62,13 GiB.
- GPU recomendadas: AMD Instinct MI350 y MI355 (gfx950) para ejecucion nativa de expertos MXFP6; otras GPUs funcionan mediante emulacion (descuantizacion a bf16), lo que incrementa el uso de memoria hacia el equivalente bf16.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; con 22,97 GiB de pesos mas overhead de KV cache, un modelo MoE de este tamano requiere GPUs de gama alta con al menos 24-32 GB, y la ruta nativa MXFP6 solo esta disponible en gfx950.
- Opciones de despliegue: vLLM con el PR #73135 (versiones anteriores fallan al cargar un checkpoint MoE W6A16); comando de ejemplo `vllm serve Koying/Qwen3-30B-A3B-MXFP6-E3M2-W6A16 --max-model-len 4096`. La opcion `--moe-backend emulation` fuerza la ruta de descuantizacion a bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-MXFP6-E3M2-W6A16 (este) | 23,06 B totales / ~3 B activos | No disponible | 0,879 (nativo) / 0,877 (emulacion) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B (bf16) | 30,5 B totales / ~3 B activos | No disponible | 0,889 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | Variable | No disponible | No disponible | Apache 2.0 (segun derivado) | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo checkpoint; no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: GSM8K baja de 0,889 a 0,879 (nativo) y 0,877 (emulacion); el impacto en otras tareas no se ha medido en la informacion disponible.
- Requiere una version de vLLM con el PR #73135; en versiones anteriores el checkpoint W6A16 MoE no carga.
- La ejecucion nativa MXFP6 solo esta disponible en AMD gfx950 (MI350/MI355); en el resto de GPUs se usa emulacion, con mayor consumo de memoria y posible impacto en latencia.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-30B-A3B.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue de este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado conviene revisar la licencia del modelo base Qwen3-30B-A3B.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Koying/Qwen3-30B-A3B-MXFP6-E3M2-W6A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE
- Documentacion de AMD Quark: https://quark.docs.amd.com/
- PR de vLLM con soporte MXFP6 MoE: https://github.com/vllm-project/vllm/pull/73135
- Issue relacionada de vLLM: https://github.com/vllm-project/vllm/issues/73134
