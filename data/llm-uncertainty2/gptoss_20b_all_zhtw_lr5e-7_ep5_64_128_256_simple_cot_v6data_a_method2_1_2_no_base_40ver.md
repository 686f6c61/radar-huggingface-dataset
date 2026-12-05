# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base_40ver

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer denso de aproximadamente 21.000 millones de parametros publicado por OpenAI bajo licencia Apache 2.0. El adaptador ha sido desarrollado por el usuario `LLM-Uncertainty2` mediante Llama Factory y esta orientado a tareas de estimacion de incertidumbre y generacion de cadenas de razonamiento simples (simple chain-of-thought) sobre consultas con informacion ambigua, irrelevante o incompleta.

El entrenamiento se realizo sobre ocho conjuntos de datos pre-tokenizados de 10.240 ejemplos cada uno, que cubren escenarios como llamadas a funciones mal formadas (antes y despues), parametros ausentes, consultas truncadas e informacion irrelevante. La perdida de validacion final reportada es de 0,5813 tras cinco epocas con un learning rate muy bajo de 5e-7, lo que sugiere un ajuste fino conservador destinado a preservar las capacidades originales del modelo base mientras se especializa en la deteccion de incertidumbre.

El interes de este adaptador reside en su enfoque: en lugar de entrenar un modelo desde cero, aprovecha un modelo base ya capaz y lo especializa en un dominio muy concreto mediante LoRA. El repositorio pesa 6,5 GB (principalmente pesos del adaptador en safetensors) y acumula 36 descargas en el momento de la consulta. No se proporcionan datos sobre idiomas soportados ni sobre la composicion exacta de los datasets mas alla de sus nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `openai/gpt-oss-20b`); adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | ~21.000 millones (modelo base); adaptador LoRA de tamano reducido (repo de 6,5 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base gpt-oss-20b soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion MXFP4 nativa) |
| Idiomas soportados | No disponible |
| Licencia | `other` (el modelo base es Apache 2.0; la licencia del adaptador no esta detallada) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.18.1, Transformers 4.57.6, PyTorch 2.8.0+cu128 |
| Modelo base | `openai/gpt-oss-20b` |
| Tamano del repositorio | 6,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un transformer denso de OpenAI con aproximadamente 21.000 millones de parametros. El entrenamiento se realizo con Llama Factory usando PEFT 0.18.1, con un learning rate de 5e-7, batch efectivo de 256 (batch 2 x acumulacion de gradientes 128), optimizador AdamW fused, scheduler coseno con 50 pasos de calentamiento y 5 epocas completas (600 pasos). El seed fue 42 y el tamano de evaluacion tambien de 2.

Los datos de entrenamiento consisten en ocho datasets pre-tokenizados de 10.240 ejemplos cada uno, cuyos nombres indican escenarios de incertidumbre: `apigen_simple_cot`, `irrelevance_simple_cot`, `miss_func_before_v6`, `miss_func_after_v6`, `miss_para`, `miss_func_before_truncated_800_to2`, `miss_func_after_truncated_800_to1` y `miss_param_aug_truncated_800_to2`. Todos ellos comparten la variante `only_answer_loss`, lo que indica que la perdida se calcula unicamente sobre la respuesta final y no sobre la cadena de razonamiento, y la mayoria incorpora `simple_cot` (cadena de pensamiento simple). No se especifica el numero total de tokens ni la composicion linguistica del corpus.

La innovacion principal es el enfoque de entrenamiento: se busca que el modelo aprenda a reconocer cuando la informacion de entrada es insuficiente, ambigua o irrelevante, y a generar una respuesta calibrada en consecuencia. El uso de `only_answer_loss` sugiere que el autor prioriza la calidad de la respuesta final sobre la fidelidad de la cadena de razonamiento intermedia. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, heredada del modelo base.
- Razonamiento con cadena de pensamiento simple (simple chain-of-thought) sobre consultas con informacion incompleta.
- Deteccion de incertidumbre: el adaptador esta entrenado para identificar cuando una consulta carece de parametros, contiene informacion irrelevante o ha sido truncada.
- Manejo de llamadas a funciones (tool calling) mal formadas o incompletas, segun los nombres de los datasets de entrenamiento.
- Generacion de respuestas calibradas ante ambiguedad, en lugar de alucinar datos faltantes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).
- Modo thinking: no confirmado en la informacion proporcionada (el modelo base gpt-oss si lo soporta, pero este adaptador no lo documenta).

## Casos de uso

- **Sistemas de atencion al cliente con consultas incompletas**: el adaptador puede detectar cuando un usuario no ha proporcionado datos necesarios (por ejemplo, un numero de pedido) y solicitar la informacion faltante en lugar de inventar una respuesta, gracias al entrenamiento sobre datasets `miss_para` y `miss_func_before`.
- **Validacion de llamadas a funciones en pipelines de agentes**: cuando un agente genera una llamada a herramienta con parametros ausentes o mal formados, el modelo puede identificar el error y reformular la llamada, segun el entrenamiento sobre `miss_func_after_v6` y `miss_param_aug_truncated_800_to2`.
- **Filtrado de informacion irrelevante en RAG**: el adaptador esta entrenado para reconocer cuando el contexto recuperado no es relevante para la consulta (`irrelevance_simple_cot`), lo que permite descartar pasajes ruidosos antes de generar una respuesta.
- **Estimacion de incertidumbre en entornos de investigacion**: el nombre del autor (`LLM-Uncertainty2`) y los datasets sugieren un uso orientado a medir y calibrar la confianza del modelo, util en evaluaciones academicas de fiabilidad.
- **Preprocesamiento de consultas truncadas**: el modelo puede manejar entradas truncadas (datasets `truncated_800_to2` y `truncated_800_to1`) y generar respuestas parciales o solicitar aclaracion, util en sistemas con limites de longitud de entrada.
- **Generacion de respuestas con cadena de razonamiento corta**: el uso de `simple_cot` lo hace adecuado para aplicaciones donde se requiere una justificacion breve pero explicita antes de la respuesta final, como asistentes de soporte tecnico.
- **Prototipado rapido de adaptadores especializados**: al ser un LoRA sobre un modelo base abierto, sirve como plantilla para equipos que quieran replicar el enfoque de ajuste fino conservador con Llama Factory.

## Benchmarks y rendimiento

La model card declara un unico resultado en el conjunto de evaluacion: **Loss de validacion = 0,5813**. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El model-index del repositorio contiene una entrada con `results: []`, es decir, sin metricas declaradas.

Evolucion de la perdida durante el entrenamiento:

| Epoca | Paso | Training loss | Validation loss |
|---|---|---|---|
| 0,40 | 50 | 1,0797 | 1,1342 |
| 0,79 | 100 | 0,8849 | 1,0003 |
| 1,18 | 150 | 0,8499 | 0,8248 |
| 1,58 | 200 | 0,8200 | 0,7155 |
| 1,98 | 250 | 0,7682 | 0,6555 |
| 2,36 | 300 | 0,7285 | 0,6229 |
| 2,76 | 350 | 0,6363 | 0,6043 |
| 3,15 | 400 | 0,5974 | 0,5934 |
| 3,55 | 450 | 0,6809 | 0,5873 |
| 3,94 | 500 | 0,6611 | 0,5838 |
| 4,33 | 550 | 0,6232 | 0,5821 |
| 4,73 | 600 | 0,5890 | 0,5821 |

La perdida de validacion se estabiliza en torno a 0,582 en las ultimas 50 iteraciones, sin signos claros de sobreajuste, aunque la diferencia entre training y validation loss en las ultimas epocas es pequena.

## Requisitos de hardware

- **VRAM para el adaptador solo**: el adaptador LoRA pesa aproximadamente 6,5 GB en safetensors, pero requiere cargar el modelo base completo para inferencia.
- **VRAM para el modelo base en BF16**: aproximadamente 42 GB (21.000 millones de parametros x 2 bytes), lo que requiere GPU de 48 GB o superior (A100 80GB, H100, L40S).
- **VRAM con cuantizacion 4-bit**: aproximadamente 12-14 GB, lo que permite ejecucion en RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso RTX 4080 (16 GB) con margen ajustado.
- **GPU recomendadas**: A100 80GB o H100 para inferencia en BF16 sin cuantizar; RTX 4090 o A6000 para cuantizacion 4-bit u 8-bit.
- **Cabe en consumer GPU**: si, en RTX 4090/3090 con cuantizacion 4-bit; en RTX 4080/4070 Ti Super (16 GB) de forma ajustada.
- **Opciones de despliegue**: vLLM (soporte de adaptadores LoRA), TGI, llama.cpp (si se convierte el modelo base a GGUF y se aplica el adaptador), Ollama (mediante importacion de GGUF), Transformers + PEFT para prototipado.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| **Este adaptador** (sobre gpt-oss-20b) | ~21B (base) + LoRA | No disponible | `other` | safetensors (PEFT) | Especializado en incertidumbre y CoT simple; loss val 0,5813 |
| `openai/gpt-oss-20b` (base) | ~21B | 131.072 tokens | Apache 2.0 | safetensors, MXFP4 | Modelo generalista de OpenAI; sin especializacion en incertidumbre |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 131.072 tokens | Llama 3.1 Community | safetensors, GGUF | Menor tamano, licencia mas restrictiva para uso comercial a gran escala |
| `Qwen/Qwen2.5-14B-Instruct` | 14B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa abierta de tamano intermedio con buen rendimiento en tool calling |

La comparativa se limita a caracteristicas estructurales; no se dispone de resultados de benchmarks comparables para este adaptador frente a las alternativas.

## Limitaciones y advertencias

- **Licencia `other`**: la licencia del adaptador no esta detallada en la model card; el modelo base es Apache 2.0, pero el autor no especifica los terminos del adaptador. Verificar antes de uso comercial.
- **Documentacion incompleta**: la model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento. No hay informacion sobre sesgos, idiomas o limitaciones conocidas.
- **Riesgo de alucinacion**: aunque el adaptador esta entrenado para detectar incertidumbre, no se han publicado evaluaciones que midan la tasa de alucinacion real; el modelo base subyacente conserva sus riesgos.
- **Idiomas no especificados**: no se confirma que el adaptador mantenga el multilingüismo del modelo base; el entrenamiento con datasets de nombres en ingles y posiblemente chino (`zhtw` en el ID) sugiere un sesgo hacia esos idiomas.
- **Sobreajuste a dominios concretos**: los datasets de entrenamiento son muy especificos (llamadas a funciones mal formadas, parametros ausentes, truncamientos), lo que puede degradar el rendimiento en tareas generales fuera de ese dominio.
- **Sin benchmarks publicados**: no hay resultados en MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad relativa frente a otros modelos.
- **Contexto no confirmado**: no se especifica si el adaptador preserva la ventana de 131.072 tokens del modelo base; el truncamiento a 800 tokens en los datasets de entrenamiento sugiere un enfoque en entradas cortas.
- **Repositorio de investigacion**: con 36 descargas y 0 likes, es un artefacto de investigacion sin validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- [Hugging Face - LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base_40ver](https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base_40ver)
- [Modelo base - openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [Llama Factory (framework de entrenamiento)](https://github.com/hiyouga/LLaMA-Factory)
- [PEFT (libreria de adaptadores)](https://github.com/huggingface/peft)
