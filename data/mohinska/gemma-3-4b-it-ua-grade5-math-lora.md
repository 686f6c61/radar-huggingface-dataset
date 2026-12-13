# mohinska/gemma-3-4b-it-ua-grade5-math-lora

## Resumen

El modelo `gemma-3-4b-it-ua-grade5-math-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por Maryna Ohinska (usuario `mohinska` en Hugging Face) sobre el modelo base `google/gemma-3-4b-it`. Su proposito es resolver problemas matematicos de quinto grado del sistema educativo ucraniano, razonando paso a paso y terminando cada respuesta con el formato canonico `Відповідь: <число>`. El adaptador se entrena mediante destilacion con rejection sampling a partir de un modelo profesor abierto (Qwen3-4B-Instruct-2507), sin uso de modelos propietarios.

El modelo resuelve un problema acotado y bien definido: la resolucion de problemas verbales de matematicas en ucraniano, una tarea en la que los modelos generalistas suelen fallar por la combinacion de razonamiento aritmetico y comprension lectora en un idioma de recursos limitados. El adaptador se presenta como parte de la tarea 4 del curso de IA de la Universidad Catolica Ucraniana (UCU), en el contexto de una competicion de Kaggle sobre Kmit Math 5.

Se trata de un adaptador de parametros eficientes (PEFT) de aproximadamente 0,2 GB, no de un modelo completo. Requiere cargar el modelo base Gemma 3 de 4.000 millones de parametros y aplicar el adaptador mediante `merge_and_unload()`. La relevancia actual radica en su enfoque de destilacion verificada: solo se conservan las soluciones del profesor cuya respuesta final coincide con la referencia, lo que garantiza la calidad del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3) |
| Parametros totales | 4.000 millones (modelo base Gemma 3 4B); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena en float32; el modelo base soporta las cuantizaciones de Gemma 3) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05 aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje de Gemma 3 4B. El entrenamiento se realizo durante 2 epocas, con batch de 16, learning rate de 1e-4 con scheduler coseno y 10 pasos de warmup, longitud maxima de 1024 tokens, precision float32 y una unica GPU NVIDIA A100-SXM4-40GB, con un tiempo total de 22 minutos. La perdida se calcula unicamente sobre los tokens de la solucion.

Los datos de entrenamiento se generaron por destilacion con rejection sampling. Un modelo profesor abierto (Qwen3-4B-Instruct-2507) resolvio los 1.220 problemas de la particion de entrenamiento (29 habilidades distintas), con dos muestras por problema a temperatura 0,7. Se conservo una solucion por problema solo si su respuesta final coincidia con la referencia, resultando en 1.212 soluciones verificadas. La ultima linea de cada solucion se reescribio al formato canonico de respuesta. No se usaron los problemas de validacion ni modelos propietarios. El prompt de entrenamiento e inferencia es identico, lo que evita desajustes entre fases.

## Capacidades

- Resolucion de problemas verbales de matematicas de quinto grado en ucraniano, con razonamiento paso a paso.
- Generacion de respuestas en formato canonico verificable (`Відповідь: <число>`), lo que facilita la evaluacion automatica por exact-match.
- Razonamiento aritmetico multi-paso acotado al dominio de educacion primaria.
- Capacidades heredadas del modelo base Gemma 3 4B (generacion de texto, comprension lectora, instrucciones generales), aunque el adaptador esta especializado y puede degradar el rendimiento general fuera de su dominio.
- No se documenta soporte de tool calling ni de function calling en el adaptador.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del dominio matematico.
- Capacidad multilingue limitada al ucraniano para la tarea objetivo; el modelo base soporta otros idiomas, pero el adaptador no fue entrenado para ellos.
- No se documenta modo thinking explicito ni capacidades de vision o audio en el adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas: el adaptador genera la solucion paso a paso y termina con el formato canonico, lo que permite a un sistema educativo extraer la respuesta final por expresion regular y compararla con la solucion de referencia sin intervencion humana.
- Tutoria educativa en ucraniano: el modelo explica el razonamiento detras de cada problema, adecuado para un asistente de estudio dirigido a alumnos de quinto grado que necesitan ver el proceso y no solo el resultado.
- Generacion de datasets sinteticos verificados: dado que el adaptador produce respuestas en formato parseable, se puede usar para generar pares problema-solucion en ucraniano y filtrar por exact-match contra un solucionario, ampliando corpus educativos.
- Evaluacion de modelos en idiomas de bajos recursos: sirve como referencia especializada para medir la brecha entre modelos generalistas y adaptadores afinados en ucraniano sobre una tarea concreta con metrica objetiva.
- Prototipado rapido de asistentes educativos: al ser un adaptador de 0,2 GB sobre un modelo de 4B, se puede desplegar en una unica GPU consumer para validar un producto de tutoria matematica antes de invertir en modelos mayores.
- Investigacion en destilacion con rejection sampling: el adaptador y su notebook asociado documentan un pipeline reproducible de destilacion verificada que puede replicarse para otros dominios e idiomas.
- Filtrado de contenido en plataformas educativas: el formato de salida fijo permite detectar y validar respuestas generadas por el modelo en un entorno de produccion educativo con requisitos de trazabilidad.

## Benchmarks y rendimiento

Resultados de exact-match sobre la particion de validacion (estratificada por habilidad, semilla 42), decodificacion greedy:

| Configuracion | Precision |
|---|---|
| Gemma 3 con chain-of-thought, sin entrenamiento | 84,3% |
| Mejor prompting (self-consistency de mamay) | 90,8% |
| Gemma 3 con chain-of-thought + SFT (este adaptador) | 96,4% |

El adaptador mejora en 12,1 puntos porcentuales la linea base sin entrenamiento y en 5,6 puntos el mejor prompting evaluado. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en float32 requiere aproximadamente 16 GB; en float16 unos 8 GB; en cuantizacion de 4 bits unos 3-4 GB. El adaptador anade un sobrecoste minimo (0,2 GB).
- GPU recomendadas: NVIDIA A100-SXM4-40GB fue la usada en entrenamiento; para inferencia son suficientes una RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso GPUs con 8-12 GB si se cuantiza el modelo base.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y similares con cuantizacion; en float32 requiere al menos 16 GB.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload()`), vLLM tras fusionar el adaptador, llama.cpp y Ollama si se convierte el modelo fusionado a GGUF, TGI con soporte de adaptadores PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota importante: Gemma 3 desborda en float16 segun la model card; se recomienda float32 o bfloat16 para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-ua-grade5-math-lora | 4B (base) + LoRA r=16 | 1024 (entrenamiento) | Adaptador LoRA especializado en matematicas de 5º grado en ucraniano | Gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | 4B | no disponible | Modelo generalista multimodal | Gemma | Hugging Face (ampliamente usado) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo generalista de instrucciones, profesor en la destilacion | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa directa con alternativas especializadas en matematicas en ucraniano no esta disponible en la informacion proporcionada. El adaptador se distingue por su enfoque de destilacion verificada y su tamano reducido, pero su alcance es muy acotado frente a los modelos generalistas.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve problemas de matematicas de quinto grado en ucraniano; fuera de ese ambito el rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion: aunque el entrenamiento filtra por respuesta correcta, el modelo puede generar razonamientos plausibles con respuestas incorrectas en problemas fuera de la distribucion de entrenamiento.
- Sesgo de dominio: entrenado sobre 1.220 problemas de una competicion concreta (Kmit Math 5), lo que puede limitar la generalizacion a otros curriculos o estilos de enunciado.
- Limitacion de contexto: la longitud maxima de entrenamiento es de 1024 tokens, insuficiente para problemas largos o conversaciones multi-turno extensas.
- Limitacion de idioma: solo se documento entrenamiento en ucraniano; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: la licencia Gemma impone terminos de uso comercial y de redistribucion que deben revisarse antes de un despliegue en produccion; no es una licencia permisiva tipo Apache o MIT.
- Precaucion tecnica: el modelo base Gemma 3 desborda en float16; usar float32 o bfloat16 en inferencia.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- Dependencia del modelo base: requiere descargar y cargar Gemma 3 4B ademas del adaptador, con el coste de VRAM y licencia asociado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mohinska/gemma-3-4b-it-ua-grade5-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo y notebook de entrenamiento: https://github.com/mohinska/ai-hw4-ua-school-math/blob/main/notebooks/06_sft_lora.ipynb
- Perfil del autor en Hugging Face: https://huggingface.co/ohinska/models
- Datasets del autor: https://huggingface.co/ohinska/datasets
