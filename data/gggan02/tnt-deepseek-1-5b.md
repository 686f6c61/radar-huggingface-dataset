# gggan02/TNT-DeepSeek-1.5B

## Resumen

TNT-DeepSeek-1.5B es un modelo de razonamiento hibrido para resolucion de problemas matematicos publicado por el usuario gggan02 en Hugging Face. Se obtiene por ajuste fino mediante aprendizaje por refuerzo de DeepSeek-R1-Distill-Qwen-1.5B, siguiendo el metodo "Thinking-Based Non-Thinking (TNT)" descrito en el articulo arXiv:2601.04805. El resultado es un modelo capaz de generar una traza de razonamiento o de responder directamente, segun convenga.

Arquitectonicamente es un transformer Qwen2 con 1.777.088.000 parametros (aproximadamente 1,5B nominales) y pesos completos en FP32 en formato safetensors, con un tamano de repositorio de 7,1 GB. La licencia es MIT, lo que facilita su integracion en proyectos comerciales y de investigacion.

Su relevancia actual radica en que exemplifica una tendencia creciente: modelos pequenos de razonamiento capaces de alternar entre modo con traza y modo directo, lo que reduce coste de inferencia en tareas sencillas sin renunciar a la precision en problemas matematicos complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (causal LM) |
| Parametros totales | 1.777.088.000 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion (pesos FP32 publicados) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con materiales derivados de Qwen2.5 bajo Apache 2.0) |
| Formato de pesos | Safetensors (FP32 completos) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez deriva de la familia Qwen2.5. Sobre esa base se aplica el metodo de aprendizaje por refuerzo descrito en el articulo "Thinking-Based Non-Thinking (TNT)", cuyo objetivo es que el modelo aprenda a decidir cuando emitir una traza de razonamiento y cuando contestar de forma directa. La arquitectura resultante mantiene el transformer Qwen2 original; no se introduce atencion lineal, decodificacion especulativa ni mezcla de expertos.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO adicionales. La evaluacion se centro en tareas de razonamiento matematico, segun indica el autor. El checkpoint se distribuye con pesos FP32 en safetensors y una plantilla de chat que adjunta al prompt la etiqueta think de apertura, lo que implica que el formato de la conversacion forma parte del comportamiento esperado del modelo.

## Capacidades

- Generacion de texto en modo conversacional.
- Razonamiento matematico con traza intermedia (etiquetas think) o respuesta directa.
- Alternancia entre modo con razonamiento y modo directo (hibrido, segun el metodo TNT).
- Resolucion de problemas aritmeticos y algebraicos (foco principal declarado).
- Integracion con pipelines de transformers mediante AutoModelForCausalLM y AutoTokenizer.
- Compatibilidad con plantillas de chat via apply_chat_template.
- Soporte de tool calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.
- Vision, audio o multilingue: no disponible en la informacion.

## Casos de uso

- Tutoria de matematicas con coste controlado: las escuelas o plataformas educativas pueden desplegar el modelo en modo directo para ejercicios sencillos y activar la traza de razonamiento solo cuando el problema lo exige, reduciendo el numero de tokens generados.
- Generacion de explicaciones paso a paso para problemas de bachillerato: el modelo puede emitir la traza con etiquetas think y luego la solucion final, util para generar material didactico revisable por docentes.
- Verificacion automatica de ejercicios en plataformas de evaluacion: se integra via transformers y puede servir como pre-filtro antes de la revision humana de resultados numericos.
- Benchmark interno de tecnicas de razonamiento: al ser un modelo pequeno con modo hibrido, sirve para comparar en investigacion el coste y la precision del modo directo frente al modo con traza.
- Prototipado de asistentes de resolucion de problemas en entornos con GPU consumer, dado que 1,5B cabe en tarjetas de gama media con cuantizacion.
- Generacion de datos sinteticos de razonamiento matematico: el modo con traza permite producir pares pregunta-traza-respuesta para entrenar modelos mas grandes o destilar tecnicas.
- Integracion en endpoints compatibles con text-generation-inference, gracias a los tags del repositorio, para servir el modelo via API HTTP en un backend existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion se hizo principalmente en tareas de razonamiento matematico, pero no aporta cifras, conjuntos de evaluacion concretos ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 7 GB solo para pesos, mas overhead de activaciones y KV cache (orientativamente 8-10 GB en contexto moderado).
- VRAM estimada en BF16/FP16: aproximadamente 3,5 GB de pesos; en cuantizacion de 4 bits podria reducirse a unos 1 GB, aunque el autor no publica checkpoints cuantizados.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para FP32 sin problemas; RTX 3090/4080/4090 tambien pueden ejecutar en BF16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16; con cuantizacion (no oficial) en tarjetas de 4-6 GB.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp con conversion a GGUF (no se distribuyen GGUF oficiales).
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TNT-DeepSeek-1.5B | 1,5B (1.777.088.000) | No disponible | MIT | Hugging Face (gggan02) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | MIT (segun repositorio upstream) | Hugging Face (deepseek-ai) |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |

El modelo base y Qwen2.5-1.5B-Instruct comparten arquitectura y tamano; la diferencia principal de TNT-DeepSeek-1.5B es el ajuste por RL para alternar entre modo razonamiento y modo directo. No se dispone de comparativas cuantitativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los posibles sesgos del modelo base Qwen2.5.
- Riesgo de alucinacion: el propio autor recomienda verificar las respuestas de forma independiente, especialmente en tareas no familiares.
- Cobertura de idiomas: no disponible; la evaluacion se centro en matematicas y no se documenta el soporte multilingue.
- Contexto: la longitud de contexto no esta declarada; no conviene asumir ventanas largas sin verificar la configuracion del tokenizer.
- Licencia: MIT para los pesos del ajuste, pero los materiales derivados de Qwen2.5 arrastran Apache 2.0; el repositorio incluye LICENSE-APACHE-2.0. Revisar atribuciones antes de redistribuir.
- Repositorio con 0 descargas y 0 likes: modelo reciente y sin validacion comunitaria extensa; la fiabilidad en produccion no esta contrastada.
- La plantilla de chat anade la etiqueta think al final del prompt; si se integra en un framework externo es necesario respetar ese formato para obtener el comportamiento esperado.
- Los pesos publicados estan en FP32, lo que incrementa el coste de almacenamiento (7,1 GB) y de memoria frente a versiones BF16.

## Enlaces

- Hugging Face: https://huggingface.co/gggan02/TNT-DeepSeek-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Articulo TNT (arXiv): https://arxiv.org/abs/2601.04805
- Licencia MIT: https://huggingface.co/gggan02/TNT-DeepSeek-1.5B/blob/main/LICENSE
- Licencia Apache 2.0 (material upstream): https://huggingface.co/gggan02/TNT-DeepSeek-1.5B/blob/main/LICENSE-APACHE-2.0
