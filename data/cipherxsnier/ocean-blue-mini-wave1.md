# cipherxsnier/ocean-blue-mini-wave1

## Resumen

Ocean Blue Mini Wave 1 es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) desarrollado por el usuario cipherxsnier dentro del proyecto Ocean Blue. Se trata de un ajuste fino por destilación sobre Qwen2.5-3B-Instruct, entrenado sobre 7.376 filas de datos propios verificados mediante pruebas de ejecución, con respuestas generadas por modelos maestros abiertos de mayor tamano (gpt-oss-120b y Qwen2.5-Coder-32B) y por generaciones anteriores del propio pipeline. El objetivo declarado es ofrecer un modelo pequeno que funcione en CPU y que mejore el razonamiento y la generacion de codigo respecto a su base.

La relevancia del modelo reside en su enfoque de destilacion con verificacion por ejecucion: solo se incorporan al dataset respuestas que pasan tests automaticos, lo que en teoria reduce el ruido de destilacion. Segun las cifras del propio autor, Wave 1 mejora el rendimiento en un banco de razonamiento de 300 problemas con correccion de codigo del 14,7% de la base al 31,3%, manteniendo el 52,5% en codigo. No obstante, estas cifras proceden de un harness propio y no de un leaderboard publico.

El modelo se distribuye en safetensors y en una cuantizacion GGUF de 4 bits (Q4_K_M) para llama.cpp, lo que facilita su despliegue en hardware modesto. La licencia heredada de Qwen2.5-3B-Instruct es la Qwen Research License, restringida a uso no comercial, lo que limita su adopcion en produccion empresarial. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (precision completa) y GGUF Q4_K_M (4 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por causalidad estandar y mecanismos de RoPE y SwiGLU propios de la familia Qwen2.5. No se documentan modificaciones arquitectonicas respecto a la base; el trabajo del autor se concentra en el ajuste fino por destilacion. El contexto maximo no se especifica en la model card, aunque al heredar la arquitectura de Qwen2.5-3B-Instruct es previsible que soporte ventanas largas, si bien el dato no esta confirmado en la informacion disponible.

El entrenamiento se realizo sobre 7.376 filas de datos propios. La composicion incluye respuestas de modelos maestros abiertos (gpt-oss-120b y Qwen2.5-Coder-32B), respuestas de generaciones anteriores de Ocean Blue que superaron tests de ejecucion, respuestas cientificas verificadas por codigo y respuestas de persona fundamentadas en una constitucion escrita. El autor afirma que no se emplean salidas de modelos cerrados. Wave 1 no es un ajuste fino de Mini v1 (30 de noviembre, 4.878 lecciones), sino una destilacion nueva desde la base. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-3B-Instruct.
- Razonamiento sobre problemas con correccion de codigo, segun el harness propio del autor.
- Generacion de codigo, con un resultado del 52,5% en el harness del autor.
- Respuestas de persona fundamentadas en una constitucion escrita, segun la descripcion del dataset.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de codigo en entornos de desarrollo: el modelo puede emplearse como asistente de autocompletado y generacion de fragmentos en ingles, con la advertencia de que el autor recomienda revisar el codigo antes de ejecutarlo. Su tamano de 3B permite ejecutarlo en CPU o en GPU de gama media.
- Prototipado rapido en local: gracias a la cuantizacion GGUF Q4_K_M, puede desplegarse con llama.cpp en portatiles sin GPU dedicada, lo que lo hace util para pruebas de concepto y demos internas.
- Educacion y experimentacion con destilacion: investigadores pueden estudiar el efecto de la verificacion por ejecucion en datasets de destilacion comparando Wave 1 con Mini v1 y con la base.
- Respuestas conversacionales de dominio general en ingles: adecuado para chatbots de baja latencia en escenarios no criticos donde el coste de inferencia es prioritario.
- Evaluacion de pipelines de datos: el modelo sirve como referencia para medir la calidad de datasets destilados con filtros de ejecucion, dado que el autor publica sus veredictos.
- Tareas de razonamiento cientifico acotadas: el dataset incluye respuestas cientificas verificadas por codigo, por lo que puede emplearse en preguntas de ciencia de nivel basico o medio, siempre con supervision humana.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del harness propio del autor, no de un leaderboard publico. Se presentan tal cual, con la advertencia de que no son comparables directamente con MMLU, HumanEval o GSM8K.

| Modelo | Razonamiento (300 problemas con correccion de codigo) | Codigo (harness propio) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 14,7% | 44,0% |
| Ocean Blue Mini v1 (30 nov 2026) | 23,3% | 52,5% |
| Ocean Blue Mini Wave 1 (2 dic 2026) | 31,3% | 52,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 2 GB para pesos, con un consumo total tipico de 3-4 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para precision completa; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en fp16 y en GPU con 4 GB o mas usando Q4_K_M.
- Ejecucion en CPU: viable segun el autor, especialmente con el GGUF de 4 bits mediante llama.cpp.
- Opciones de despliegue: llama.cpp (GGUF), transformers, text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); Ollama y vLLM no se mencionan explicitamente pero son compatibles con el formato GGUF y safetensors respectivamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ocean Blue Mini Wave 1 | 3,09B | no disponible | qwen-research (no comercial) | Hugging Face, safetensors y GGUF |
| Qwen2.5-3B-Instruct | 3,09B | no disponible en la informacion | qwen-research (no comercial) | Hugging Face, safetensors y GGUF |
| Ocean Blue Mini v1 | 3,09B (derivado de Qwen2.5-3B) | no disponible | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3,09B | no disponible en la informacion | qwen-research (no comercial) | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de datos de rendimiento de otras alternativas en la informacion proporcionada. Wave 1 supera a su base y a Mini v1 en el harness del autor, pero no hay datos que permitan compararlo con Qwen2.5-Coder-3B-Instruct en codigo ni con otros modelos de 3B en benchmarks estandar.

## Limitaciones y advertencias

- Modelo pequeno (3B): el propio autor advierte que puede equivocarse, a veces con seguridad, y recomienda revisar el codigo antes de ejecutarlo.
- Riesgo de alucinacion: inherente a los modelos de este tamano y agravado por la destilacion de respuestas generadas por otros modelos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Restriccion de licencia: la Qwen Research License limita el uso a fines no comerciales, lo que impide su adopcion en produccion comercial sin autorizacion.
- Datos de rendimiento no auditados: las cifras de benchmarks proceden de un harness propio del autor y no de un leaderboard independiente.
- Contexto no documentado: se desconoce la longitud maxima de contexto efectiva del modelo.
- Fecha de creacion futura: la model card indica fechas de diciembre de 2026, lo que resulta anomalo y conviene verificar la procedencia y autenticidad del repositorio antes de usarlo en produccion.
- Contenido promocional en la model card: incluye enlaces a servicios de pago y a una web externa (aioceanblue.com) que no deben interpretarse como parte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-mini-wave1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Verificacion de resultados (autor): https://aioceanblue.com/weights/
- Prueba de modelo (autor): https://aioceanblue.com/agentproof/prove/
- Servicio de pago del autor: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
