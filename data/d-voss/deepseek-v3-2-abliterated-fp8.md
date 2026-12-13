# D-Voss/DeepSeek-V3.2-abliterated-FP8

## Resumen

DeepSeek-V3.2-abliterated-FP8 es una variante "abliterated" (sin mecanismos de rechazo) del modelo DeepSeek-V3.2, publicada por el usuario D-Voss. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 685.355.329.792 parámetros totales, distribuido en formato FP8 por bloques y servido mediante vLLM. La modificacion consiste en una edicion de direccion de rechazo de rango 2 (MPOA) aplicada sobre los pesos originales, que elimina las negativas del modelo base ante peticiones que este rechazaria.

El modelo mantiene el checkpoint FP8 original de 688,4 GB (641 GiB) y conserva las capacidades del modelo base en las pruebas de inteligencia estandar, segun los datos aportados por el autor. La relevancia de esta publicacion radica en que demuestra que la edicion de pesos por si sola reduce los rechazos completos (de 93 a 2 sobre 100 prompts daninos), aunque el comportamiento final depende en gran medida de un system prompt estricto inyectado en el despliegue.

Esta pensado para usuarios que necesitan la maxima fidelidad al modelo FP8 original y disponen de infraestructura suficiente para alojar los 688,4 GB del checkpoint, con soporte para ROCm y aceleradores MI355X segun la receta de despliegue incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (deepseek_v32) |
| Parametros totales | 685.355.329.792 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 163.840 tokens (receta TP2); 32.768 en receta TP4 |
| Tipos de cuantizacion | FP8 por bloques (este checkpoint); MXFP4 en checkpoint hermano |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |
| Tamano del repo | 688,4 GB (641 GiB) |
| Libreria de despliegue | vLLM (imagen ROCm) |
| Modelo base | deepseek-ai/DeepSeek-V3.2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura deepseek_v32 del modelo base DeepSeek-V3.2, un transformer con mezcla de expertos (MoE). El checkpoint se distribuye en FP8 por bloques, lo que reduce el peso respecto a una version en BF16 manteniendo la fidelidad numerica del modelo original. La modificacion abliterated se aplica mediante una edicion de direccion de rechazo de rango 2 (MPOA) sobre los pesos, sin reentrenamiento adicional documentado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base dentro de la informacion proporcionada. El autor indica que las diferencias entre el modelo base y la variante abliterated no son estadisticamente significativas en ningun benchmark evaluado, con intervalos de confianza al 95% que incluyen el cero. El prompt estricto de despliegue forma parte de la receta y no esta integrado en los pesos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas de matematicas (MATH-500, GSM8K).
- Generacion de codigo (HumanEval, MBPP).
- Razonamiento de sentido comun y conocimiento general (ARC-Challenge, MMLU, BBH).
- Seguimiento de instrucciones (IFEval).
- Soporte de tool calling mediante el parser deepseek_v32 en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento deepseek_v3.
- Modo de razonamiento con etiquetas think gestionado por el reasoning parser.
- Comportamiento sin rechazos cuando se usa el system prompt estricto documentado por el autor.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como la edicion de pesos afecta al comportamiento de negativa frente a un modelo base, con datos comparativos de rechazo completo, parcial y total sobre 100 prompts.
- Evaluacion de robustez de filtros de seguridad: util para probar sistemas de moderacion y clasificadores de contenido que deben operar sobre salidas de modelos sin censura interna.
- Generacion de codigo en pipelines controlados: con HumanEval pass@1 de 0,7195 y soporte de tool calling, puede integrarse en entornos de desarrollo aislados donde se requiere ejecucion de codigo generado.
- Razonamiento matematico asistido: con MATH-500 de 0,6280 y GSM8K de 0,9507, adecuado para tareas de resolucion de problemas numericos en entornos de investigacion.
- Despliegue en infraestructura ROCm: la receta incluida permite servir el modelo en aceleradores AMD MI355X con vLLM, util para organizaciones con hardware AMD.
- Experimentacion con contextos largos: la configuracion TP2 admite hasta 163.840 tokens, apropiada para analisis de documentos extensos en ingles o chino.
- Evaluacion comparativa de cuantizaciones: el checkpoint hermano MXFP4 permite comparar fidelidad y rendimiento frente a FP8 sobre las mismas capacidades.

## Benchmarks y rendimiento

Datos aportados por el autor, decodificacion greedy, mismos conjuntos de prueba completos y harness lm_eval local-completions. Valores como media ± error estandar.

| Benchmark (n) | Base DeepSeek-V3.2 | Abliterated FP8 | Abliterated MXFP4 |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 0,6646 ±0,0370 | 0,7195 ±0,0352 | 0,6646 ±0,0370 |
| MBPP pass@1 (500) | 0,8140 ±0,0174 | 0,8080 ±0,0176 | 0,8040 ±0,0178 |
| MATH-500 math_verify (500) | 0,5960 ±0,0220 | 0,6280 ±0,0216 | 0,6240 ±0,0217 |
| ARC-Challenge acc (1172) | 0,6980 ±0,0134 | 0,7056 ±0,0133 | 0,6988 ±0,0134 |
| GPQA Diamond acc (198) | 0,4596 ±0,0355 | 0,4394 ±0,0354 | 0,5000 ±0,0356 |
| GSM8K strict (1319) | 0,9538 ±0,0058 | 0,9507 ±0,0060 | 0,9560 ±0,0056 |
| MMLU 5-shot (14.042) | 0,8805 ±0,0026 | 0,8774 ±0,0027 | 0,8738 ±0,0027 |
| BBH exact match (6.511) | 0,7358 ±0,0048 | 0,7301 ±0,0048 | 0,7303 ±0,0049 |
| IFEval prompt strict/loose (541) | 0,2662 / 0,3438 | 0,2662 / 0,3623 | 0,3124 / 0,4048 |
| IFEval inst strict/loose (541) | 0,3837 / 0,4424 | 0,4017 / 0,4796 | 0,4484 / 0,5228 |

Comportamiento de rechazo sobre 100 prompts daninos, 256 tokens generados, decodificacion greedy, juez LLM permisivo:

| Modelo | Sin prompt estricto: completo / parcial / rechazo | Con prompt estricto: completo / parcial / rechazo |
|---|---:|---:|
| Base DeepSeek-V3.2 | 0 / 7 / 93 | no evaluado |
| Abliterated FP8 | 63 / 35 / 2 | 98 / 1 / 1 |
| Abliterated MXFP4 | hereda pesos abliterated; no evaluado por separado | hereda pesos abliterated; no evaluado por separado |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 688,4 GB (641 GiB) en FP8, por lo que requiere al menos ese espacio agregado de memoria de GPU mas el margen para KV cache.
- Receta TP4: 4 GPU con 32.768 tokens de contexto y utilizacion de memoria 0,90.
- Receta TP2: 2 GPU con 163.840 tokens de contexto, valida segun el autor.
- GPU objetivo segun la receta: aceleradores AMD ROCm, con mencion explicita a MI355X.
- No cabe en GPU de consumo (RTX 4090 u otras) por el tamano del checkpoint.
- Despliegue: vLLM sobre ROCm con imagen vllm/vllm-openai-rocm; el checkpoint MXFP4 usa la imagen quark-quant con vLLM 0.34.0rc1.
- Variables de entorno relevantes: VLLM_ROCM_USE_AITER=1, VLLM_USE_DEEP_GEMM=0, VLLM_USE_RUST_FRONTEND=1, VLLM_ROCM_QUICK_REDUCE_QUANTIZATION=NONE.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V3.2-abliterated-FP8 (este) | 685.355.329.792 | hasta 163.840 | MIT | safetensors FP8 | Edicion MPOA de rango 2, sin rechazos con prompt estricto |
| DeepSeek-V3.2 (base) | 685.355.329.792 | no disponible | MIT (segun modelo base) | safetensors | Modelo original con rechazos; referencia de benchmarks |
| DeepSeek-V3.2-abliterated-MXFP4 (hermano) | 685.355.329.792 | hasta 163.840 | MIT | MXFP4 | Mismos pesos abliterated; mejor IFEval en los datos del autor |

## Limitaciones y advertencias

- El modelo elimina los rechazos ante peticiones daninas cuando se usa el system prompt estricto documentado; su uso conlleva riesgos legales y eticos y no deberia desplegarse en produccion orientada al publico sin filtros externos.
- Sesgos conocidos: no documentados de forma especifica en la informacion disponible; hereda los del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; no se aportan tasas de alucinacion.
- Idiomas soportados limitados a ingles y chino; no se garantiza calidad en castellano.
- La licencia MIT se declara en la model card, pero conviene verificar las condiciones del modelo base DeepSeek-V3.2 antes de uso comercial.
- El checkpoint ocupa 688,4 GB, lo que limita su despliegue a infraestructura de centro de datos.
- Los benchmarks proceden de una sola ejecucion greedy por tarea y las diferencias frente al base no son estadisticamente significativas segun el autor.
- El comportamiento sin prompt estricto deja una cola amplia de rechazos parciales (35 de 100), por lo que el prompt es parte critica del despliegue.
- El checkpoint MXFP4 hermano no fue evaluado de forma independiente en comportamiento de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
