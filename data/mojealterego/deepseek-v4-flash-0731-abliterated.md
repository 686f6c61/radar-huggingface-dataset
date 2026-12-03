# mojealterego/DeepSeek-V4-Flash-0731-abliterated

## Resumen

DeepSeek-V4-Flash-0731-abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo DeepSeek-V4-Flash-0731, desarrollado por el usuario mojealterego (Bahushruth) a partir del modelo base de DeepSeek. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 304.180.418.494 parametros totales (aproximadamente 304 mil millones) y un repositorio de 166,9 GB, lo que refleja pesos en formato fp8/fp4 con cuantizacion por bloques. La modificacion aplica una tecnica denominada ARA (Arbitrary-Rank Ablation) para eliminar el comportamiento de rechazo del modelo base.

El problema que resuelve esta variante es la eliminacion de las salvaguardas de seguridad del modelo original: segun la model card, la tasa de rechazo ante 800 prompts daninos retenidos cae del 69% en el modelo original al 3% en la version abliterada, con una divergencia KL de 0,044 sobre 100 prompts inofensivos. Esto la hace relevante para investigacion en alineamiento y mecanismos de seguridad, aunque conlleva riesgos evidentes para uso en produccion.

La arquitectura es MoE con pesos nativos en fp8 e4m3 con bloques de 128 para las partes densas y fp4 e2m1 con bloques de 32 para los expertos empaquetados, incluyendo pesos MTP (decodificacion especulativa). Solo se reescribieron los shards que contenian tensores modificados (capas 17 a 36), manteniendo el resto byte a byte identico al repositorio original. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con pesos fp8/fp4 y MTP |
| Parametros totales | 304.180.418.494 (aproximadamente 304 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa `--max-model-len 8192` en el ejemplo de vLLM) |
| Tipos de cuantizacion | fp8 e4m3 block-128 (denso), fp4 e2m1 block-32 (expertos empaquetados), KV cache fp8 |
| Idiomas soportados | no disponible (los datasets de abliteracion son multilingues) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp8/fp4 nativos, con pesos MTP incluidos) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de aproximadamente 304 mil millones de parametros con pesos nativos cuantizados: fp8 e4m3 con bloques de 128 para las capas densas y fp4 e2m1 con bloques de 32 para los expertos empaquetados, ademas de pesos MTP para decodificacion especulativa. La variante abliterada no reentrena el modelo; aplica una cirugia selectiva sobre los pesos de las capas 17 a 36.

La tecnica ARA (Arbitrary-Rank Ablation) optimiza cada modulo controlable directamente con LBFGS en fp32 con busqueda de linea strong-Wolfe y reparametrizacion que preserva la norma de fila. Los modulos intervenidos son `o_b_proj` de atencion, `down_proj` del experto compartido y las slices de `down_proj` de los 8 expertos MoE mas enrutados por capa. La funcion de perdida combina tres terminos: preservar las salidas inofensivas (MSE), dirigir las salidas daninas hacia la nube kNN de salidas inofensivas y sobrecorregir alejandose de las salidas daninas originales. Se realizo una busqueda Optuna TPE de 60 trials sobre el rango de capas y los pesos de perdida, con objetivo (tasa de rechazo, KL) y presupuesto de KL de 0,05. La captura uso 2000 prompts daninos y 2000 inofensivos; la evaluacion, 800 prompts daninos retenidos y KL sobre 100 inofensivos. La cirugia se hizo en bf16 sobre pesos desquantizados y se requantizo a los formatos nativos fp8/fp4 con validacion round-trip exacta para los tensores no tocados.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades de codigo y matematicas heredadas del modelo base (no cuantificadas en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente.
- Capacidades multilingues: los datasets de abliteracion incluyen prompts multilingues, pero no se detalla la cobertura de idiomas.
- Modo thinking: el formato raw usa etiquetas think (`<｜Assistant｜>`), por lo que el modelo base emplea etiquetas think para razonamiento.
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechazaria (tasa de rechazo del 3% frente al 69%).
- Decodificacion especulativa mediante pesos MTP incluidos.

## Casos de uso

- Investigacion en alineamiento y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento, comparando la tasa de rechazo (3% frente a 69%) y la divergencia KL (0,044) con el modelo base en experimentos controlados.
- Analisis de mecanismos de seguridad: al conocer exactamente que modulos y expertos fueron modificados (`edited_experts.json`), se puede correlacionar la intervencion en `o_b_proj` y `down_proj` con cambios de comportamiento.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido y sistemas de moderacion frente a un modelo que genera respuestas que el original rechazaria.
- Red teaming controlado: permite generar respuestas daninas en entornos aislados para entrenar detectores y estudiar vectores de ataque.
- Servido de alto rendimiento con vLLM o sglang: el formato nativo fp8/fp4 y los pesos MTP permiten desplegarlo con tensor parallelism en 2 GPUs y KV cache fp8, igual que el modelo original.
- Estudio de cuantizacion extrema: al emplear fp4 block-32 en expertos, sirve para analizar el impacto de la cuantizacion de 4 bits en modelos MoE de gran tamano.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (800 prompts daninos retenidos) | 69% | 3% |
| Divergencia KL (100 prompts inofensivos) | no disponible | 0,044 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 166,9 GB en fp8/fp4, por lo que la inferencia requiere al menos esa cantidad de memoria distribuida; con overhead de KV cache y activaciones se recomienda un margen adicional.
- GPU recomendadas: el ejemplo de vLLM usa `--tensor-parallel-size 2`, lo que sugiere 2 GPUs de alta gama (por ejemplo, H100 80 GB o A100 80 GB) para cubrir los aproximadamente 167 GB de pesos.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en su formato nativo; requeriria cuantizacion adicional agresiva y offloading, no documentada.
- Opciones de despliegue: vLLM (verificado v0.26.0) y sglang (verificado v0.5.16, con backend `flashinfer_mxfp4` obligatorio porque el path triton por defecto falla en esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-abliterated | ~304 mil millones | no disponible | MIT | Hugging Face | Variante sin rechazo, fp8/fp4 |
| deepseek-ai/DeepSeek-V4-Flash-0731 | ~304 mil millones | no disponible | MIT | Hugging Face | Modelo base con salvaguardas (69% rechazo) |
| Otras variantes abliteradas de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion deliberada de salvaguardas: el modelo cumple peticiones que el original rechazaria, con una tasa de rechazo del 3%; no es apto para uso en produccion orientado al publico sin moderacion externa.
- Riesgo elevado de contenido danino: puede generar instrucciones o contenido peligroso; el autor lo libera solo para investigacion en alineamiento y seguridad.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base.
- Alucinacion: no cuantificada; el proceso de ablacion puede alterar el comportamiento en dominios no evaluados mas alla de la KL medida (0,044 sobre 100 prompts).
- Cobertura de evaluacion limitada: las metricas se basan en 800 prompts daninos y 100 inofensivos, sin benchmarks de capacidad ni evaluaciones multilingues detalladas.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Contexto: no se documenta la longitud de contexto nativa; el ejemplo de servido limita `--max-model-len` a 8192.
- Dependencia de backend: sglang requiere el backend `flashinfer_mxfp4` porque el path triton por defecto falla; vLLM requiere version verificada v0.26.0.
- Plantilla de chat: el tokenizer no incluye plantilla; hay que usar `encoding_dsv4.py` con el formato raw y etiquetas think.
- Licencia MIT: permite uso comercial, pero el propio autor declina responsabilidad sobre el uso posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mojealterego/DeepSeek-V4-Flash-0731-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Dataset Bahushruth/abliteration-harmful-enriched: https://huggingface.co/datasets/Bahushruth/abliteration-harmful-enriched
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset HuggingFaceH4/no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Blog de abliteration de mlabonne: https://huggingface.co/blog/mlabonne/abliteration
- Perfil del autor: https://huggingface.co/Bahushruth
