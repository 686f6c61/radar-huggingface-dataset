# gggan02/TNT-DeepScaleR-1.5B

## Resumen

TNT-DeepScaleR-1.5B es un modelo de razonamiento hibrido orientado a la resolucion de problemas matematicos, derivado de DeepScaleR-1.5B (a su vez basado en DeepSeek-R1-Distill-Qwen-1.5B, cuyo origen es Qwen2.5) mediante el metodo de aprendizaje por refuerzo Thinking-Based Non-Thinking (TNT) descrito en el articulo arXiv:2601.04805. Lo publica el usuario gggan02 en Hugging Face bajo licencia MIT.

La propuesta tecnica del modelo es la generacion selectiva de trazas de razonamiento: puede emitir una cadena de razonamiento completa o responder de forma directa, lo que permite ajustar el coste computacional segun la dificultad del problema. Su arquitectura declarada es Qwen2 (transformer causal decoder-only) con aproximadamente 1.777 millones de parametros totales y pesos completos en FP32 en formato Safetensors.

Es relevante porque ofrece una via de entrenamiento con RL para controlar el uso de razonamiento en modelos pequenos (1.5B), un tamano que puede desplegarse en GPU de consumo. La informacion disponible es escasa: la model card no detalla datos de entrenamiento, benchmarks ni longitudes de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal decoder-only) |
| Parametros totales | 1.777.088.000 (aprox. 1,78B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT (con material upstream bajo Apache License 2.0) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo parte de DeepScaleR-1.5B, que a su vez desciende de DeepSeek-R1-Distill-Qwen-1.5B y, en ultima instancia, de Qwen2.5. La arquitectura es la de Qwen2: transformer causal decoder-only. La model card no indica el numero de tokens de entrenamiento, la composicion del corpus ni detalles sobre RLHF o DPO en la fase previa.

La innovacion declarada es el metodo TNT (Thinking-Based Non-Thinking), un enfoque de aprendizaje por refuerzo que ensena al modelo a decidir entre generar una traza de razonamiento o responder directamente. La plantilla de chat incluida por el autor anade al final un prompt TNT con etiquetas think, de modo que el modo de razonamiento se activa a traves del propio template. El checkpoint contiene pesos completos en FP32.

## Capacidades

- Resolucion de problemas matematicos y tareas de razonamiento formal.
- Generacion de trazas de razonamiento paso a paso o respuesta directa (modo híbrido TNT).
- Generacion de texto conversacional, segun indica el tag `conversational` y el pipeline `text-generation`.
- Carga mediante `AutoModelForCausalLM` y `AutoTokenizer`, con `apply_chat_template(add_generation_prompt=True)`.
- Compatibilidad con el ecosistema transformers y text-generation-inference.
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de resolucion de problemas de matematicas educativa: el modo directo reduce el coste por consulta en preguntas sencillas y el modo con traza se activa en ejercicios complejos, mostrando el procedimiento al estudiante.
- Verificacion de calculos simbolicos en pipelines educativos: se puede integrar en un chatbot de apoyo que explique pasos intermedios y contraste el resultado final con un CAS.
- Generacion de problemas y soluciones para bancos de ejercicios: con `apply_chat_template` se producen trazas etiquetables como datos de micro-ajuste para modelos mas pequenos.
- Elemento base de investigacion en RL para razonamiento: el checkpoint y el articulo permiten reproducir el metodo TNT sobre un modelo 1.5B en una sola GPU de consumo.
- Prototipos de clasificacion o extraccion de datos numericos con justificacion: el modo no-thinking permite procesar lotes grandes con baja latencia cuando el razonamiento no es necesario.
- Evaluacion de comportamientos de razonamiento corto frente a largo en laboratorio: permite medir el efecto de la longitud de traza sobre la precision en benchmarks como AIME o MATH.
- Componente dentro de un sistema de agentes matematicos: el modelo actua como resolvedor intermedio de subpasos generados por un planificador de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 7 GB solo para pesos, mas KV cache; el repo ocupa 7,1 GB.
- Con cuantizacion en FP16/BF16, si se convierte posteriormente, se requeririan aproximadamente 3,5 GB de pesos; con INT8 o INT4 el requisito desciende a 2 GB o 1 GB respectivamente, aunque estos formatos no se distribuyen en el repo.
- GPU recomendadas: RTX 4090, RTX 3090, A100 u H100 pueden servir de sobra; una GPU de 8-12 GB puede cargar los pesos FP32 si se deja espacio para el KV cache.
- Cabe en GPU de consumo si se cuantiza el checkpoint a FP16 o inferior; en FP32 es ajustado para GPUs de 8 GB.
- Opciones de despliegue: transformers, vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` asi lo indican); no se declara soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TNT-DeepScaleR-1.5B | 1,78B | no disponible | MIT | Derived de DeepScaleR-1.5B, RL con TNT |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | MIT (segun enlace de la model card) | Modelo base upstream |
| DeepScaleR-1.5B | 1,5B | no disponible | no disponible | Predecesor directo con RL para matematicas |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens (segun qwen2.5, dato no verificado en esta ficha) | Apache 2.0 | Familia base de la que desciende |
| Qwen2.5-Math-1.5B | 1,5B | no disponible | Apache 2.0 | Alternativa de la misma familia orientada a matematicas |

La comparativa de contexto y rendimiento entre estos modelos no esta respaldada por datos de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo ha sido evaluado principalmente en tareas de razonamiento matematico; su comportamiento en otros dominios debe verificarse de forma independiente.
- La model card no documenta datos de entrenamiento, sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: presente en cualquier modelo generativo; puede inventar pasos de razonamiento o resultados, por lo que conviene validar las respuestas con herramientas externas.
- La longitud de contexto no se declara; no hay garantia de comportamiento consistente en conversaciones largas.
- Los idiomas soportados no se especifican; el tag `conversational` sugiere funcionamiento en ingles, pero no hay confirmacion multilingue.
- Mitigar el uso abusivo de razonamiento depende del prompt TNT: cargar el modelo sin la plantilla de chat del repo puede alterar el comportamiento esperado.
- La licencia MIT aplica a los archivos de TNT, pero los pesos upstream proceden de DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5 (Apache 2.0); es necesario conservar los avisos de Apache 2.0 al redistribuir.
- No se distribuyen pesos cuantizados en el repositorio, por lo que un despliegue en produccion debera convertirlos previamente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-24: no hay historial publico de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/gggan02/TNT-DeepScaleR-1.5B
- Articulo TNT: https://arxiv.org/abs/2601.04805
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Licencia Apache 2.0 incluida: https://www.apache.org/licenses/LICENSE-2.0
