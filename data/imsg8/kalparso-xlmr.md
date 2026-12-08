# imsg8/kalparso-xlmr

## Resumen

KalParso-XLM-R es un modelo de clasificación de tokens (token classification) especializado en normalización temporal para entradas informales de planificación escritas en hinglish (mezcla de hindi y english en script romano). Lo desarrolla imsg8 (Shivang Gulati y Archana Praveen Kumar, Manipal Institute of Technology, MAHE) y parte de `FacebookAI/xlm-roberta-base`, un encoder transformer de 278 millones de parámetros. El modelo resuelve un problema concreto: convertir expresiones temporales ambiguas como *parso*, *kal* o *saade 5 baje* en una fecha y hora exactas, teniendo en cuenta el tiempo verbal y un ancla temporal de referencia.

La innovación no está solo en el encoder, sino en la combinación con un grounder determinista de 250 líneas (`ground.py`) que realiza la aritmética de calendario. El modelo marca los spans temporales, el tipo de entrada (recordatorio, nota u objetivo) y el tiempo verbal; el grounder traduce esas marcas a `YYYY-MM-DD` y `HH:MM`. Esto evita el fallo típico de los LLM generales con *kal*, que significa mañana o ayer según el contexto temporal de la frase.

Es relevante ahora porque ofrece una alternativa de 278 MB que corre en CPU en 18 ms por entrada con una precisión del 86,0% en el conjunto de test humano, superando a modelos mucho mayores en esta tarea específica. La licencia MIT y la disponibilidad en formato ONNX lo hacen directamente desplegable en producción sin dependencia de PyTorch.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con tres cabezas lineales: `tag` (13 etiquetas BIO), `typ` (3 clases) y `dir` (2 clases) |
| Parametros totales | 278.057.490 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | fp32 ONNX (1,1 GB) e int8 ONNX con pesos de 7 bits y `reduce_range=True` (278 MB) |
| Idiomas soportados | hi, en (hinglish en script romano como caso principal; Devanagari no cubierto por el grounder) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, PyTorch para fine-tuning), ONNX (fp32 e int8 para inferencia) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base fine-tuneado con tres cabezas lineales sobre el encoder: una cabeza de etiquetado BIO de 13 etiquetas para los spans temporales, una cabeza de clasificación de tipo de entrada (3 clases: `reminder`, `note`, `goal`) y una cabeza de dirección temporal (2 clases: futuro/pasado) aplicada sobre el primer token. Los pesos PyTorch se distribuyen en fp16 bajo el prefijo `enc.` más las cabezas `tag`, `typ` y `dir`, correspondientes a la clase `Tagger` del repositorio de código. La inferencia se realiza con ONNX Runtime, sin PyTorch.

El entrenamiento se hizo sobre 29.911 entradas sintéticas del dataset KalParso v3 (generadas por plantillas, con spans a nivel de carácter) más 3.300 tuits PHINC con etiquetas débiles de tiempo verbal derivadas de sus traducciones al inglés. Se usó AdamW con learning rate 3e-5, batch de 32, 3 épocas, decaimiento lineal con 6% de warm-up, longitud máxima de 64 y una única NVIDIA T4. Ninguna entrada del test humano está en los datos de entrenamiento. El checkpoint publicado es la semilla 1 de cinco, seleccionada por puntuación de calibración y nunca por puntuación de test.

## Capacidades

- Extracción de spans temporales en hinglish: identifica expresiones como *parso*, *shaam*, *saade 5 baje*, *agle Friday*.
- Clasificación del tipo de entrada: `reminder`, `note` o `goal`.
- Detección de dirección temporal (futuro o pasado) a partir del tiempo verbal, lo que desambigua *kal*.
- Normalización a fecha exacta (`YYYY-MM-DD`) y hora (`HH:MM`) mediante el grounder determinista incluido.
- Procesamiento de entradas con ancla temporal configurable (por defecto, la fecha y hora actuales).
- Inferencia en CPU sin PyTorch, con latencia de milisegundos.
- Capacidades multilingües limitadas a hinglish en script romano; el grounder no cubre Devanagari formal.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de etiquetado, no generativo.

## Casos de uso

- Asistentes de planificación personal: el modelo convierte una frase como *parso shaam saade 5 baje dentist* en un recordatorio con fecha y hora exactas, integrándose en aplicaciones de calendario o notas con latencia de 18 ms en CPU.
- Normalización de agendas en aplicaciones móviles: al ejecutarse en ONNX Runtime sin PyTorch, puede embeberse en un dispositivo o en un servidor de baja potencia para procesar entradas de usuario en tiempo real.
- Extracción de eventos en mensajería: procesar mensajes de chat en hinglish para detectar compromisos temporales (*kal milte hain*, *agle hafte*) y generar recordatorios automáticos.
- Preprocesamiento para pipelines de NLP: usar los spans y la dirección temporal como features de entrada para sistemas posteriores de resolución de referencias o gestión de tareas.
- Análisis de datos de productividad: procesar grandes volúmenes de entradas de planificación informal para extraer fechas y horas normalizadas y alimentar analítica de hábitos o carga de trabajo.
- Filtrado y enrutamiento de notas: clasificar entradas como recordatorio, nota u objetivo para dirigirlas al flujo adecuado (sistema de tareas, base de conocimiento o gestor de metas).
- Sustitución de parsers de fechas genéricos: en entornos donde `dateparser` rinde un 20,8% en este dominio, KalParso-XLM-R ofrece una alternativa especializada con 86,0% en test humano.

## Benchmarks y rendimiento

Resultados sobre las 706 entradas humanas de test de KalParso (`human/test`), con fecha y hora ambas correctas:

| Modelo | Precisión test | Latencia por entrada | Notas |
|---|---|---|---|
| KalParso-XLM-R fp32 ONNX | 86,4% | 35 ms | 1 núcleo, i7-9700 a 35 W |
| KalParso-XLM-R int8 ONNX | 86,0% | 18 ms | 1 núcleo, i7-9700 a 35 W |
| gemma4:26b (prompting) | 89,0% | 10,8 s | 8 núcleos, misma CPU |
| gemma3:27b (prompting) | 82,3% | no disponible | misma CPU |
| qwen3:32b (prompting) | 69,8% | no disponible | misma CPU |
| llama3.1:8b (prompting) | 52,3% | no disponible | misma CPU |
| dateparser | 20,8% | no disponible | parser genérico |

Media sobre cinco semillas de entrenamiento: 85,4 ± 0,6%. El checkpoint publicado es la semilla 1, seleccionada por calibración (92,98% en fp32, 92,1% en int8 sobre el split de calibración de 262 entradas).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la inferencia está pensada para CPU. En GPU, el modelo fp32 ocupa aproximadamente 1,1 GB y el int8 unos 278 MB.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU con suficiente memoria puede ejecutar la versión ONNX, pero el diseño está optimizado para CPU.
- Cabe en cualquier CPU consumer: el modelo int8 de 278 MB corre en un núcleo de un Intel Core i7-9700 (2019) a 35 W con 18 ms de latencia mediana end-to-end.
- Opciones de despliegue: ONNX Runtime (recomendado), con los ficheros `onnx/model.onnx` o `onnx/model.int8.onnx` y el runtime incluido (`kalparso.py`, `ground.py`, `lexicon.py`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35 ms por entrada en fp32 y 18 ms en int8, un hilo, incluyendo tokenización y grounding. El throughput no se publica, pero a 18 ms por entrada en un solo núcleo equivale a unas 55 entradas por segundo por núcleo.
- Advertencia de cuantización: el int8 usa pesos de 7 bits con `reduce_range=True` porque los kernels de 8 bits de ONNX Runtime pueden saturarse en CPUs x86 con AVX2 pero sin VNNI (como el i7-9700). Si se cuantiza por cuenta propia, hay que re-evaluar en la CPU de destino.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KalParso-XLM-R | 278 M | 64 tokens | 86,0% (int8) / 86,4% (fp32) | MIT | Hugging Face, ONNX |
| kalparso-muril | no disponible | no disponible | más preciso según el autor | no disponible | Hugging Face |
| kalparso-mdistil | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| gemma4:26b (prompting) | 26 B | no disponible | 89,0% | no disponible | no disponible |
| dateparser | no aplica (parser) | no aplica | 20,8% | no disponible | librería |

El autor indica que kalparso-muril es el más preciso y kalparso-mdistil el más pequeño de la familia. Los modelos generativos comparados (gemma4:26b, gemma3:27b, qwen3:32b, llama3.1:8b) se evaluaron con prompting y convenciones equivalentes, no con fine-tuning, por lo que la comparación mide el rendimiento zero-shot en la tarea, no una capacidad general.

## Limitaciones y advertencias

- El grounder sigue las convenciones escritas del dataset; por ejemplo, *agle Friday* significa el viernes de la semana calendario siguiente (lunes a domingo). Conviene leer `spec.md` del dataset antes de confiar en casos límite.
- Entrenado mayoritariamente con hinglish en script romano. En hindi formal en Devanagari, el modelo MuRIL encuentra expresiones temporales zero-shot (span F1 87,0 en NTX), pero el lexicon del grounder no las cubre.
- El conjunto de test humano lo escribió un único hablante, por lo que la precisión puede diferir con los hábitos de otros usuarios.
- Riesgo de alucinación bajo en la parte de etiquetado (es clasificación, no generación), pero el grounder puede producir fechas incorrectas si la convención temporal no coincide con la del usuario.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la sobrerrepresentación del estilo de un solo hablante y del dominio de planificación personal.
- Limitación de contexto: 64 tokens, suficiente para entradas cortas de planificación pero no para párrafos largos.
- Licencia MIT: permite uso comercial sin restricciones indicadas, pero el modelo base XLM-RoBERTa conserva su propia licencia, que conviene verificar.
- Para producción: la cuantización int8 debe re-evaluarse en la CPU de destino por el problema de saturación de kernels en CPUs sin VNNI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsg8/kalparso-xlmr
- Código, entrenamiento y evaluación: https://github.com/imsg8/kalparso
- Dataset KalParso: https://huggingface.co/datasets/imsg8/kalparso
- Variante más precisa (MuRIL): https://huggingface.co/imsg8/kalparso-muril
- Variante más pequeña (Distil): https://huggingface.co/imsg8/kalparso-mdistil
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
