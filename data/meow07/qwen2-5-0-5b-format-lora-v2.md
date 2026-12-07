# Meow07/qwen2.5-0.5b-format-lora-v2

## Resumen

Meow07/qwen2.5-0.5b-format-lora-v2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. No es un modelo completo, sino un ajuste fino ligero que fuerza al modelo base a responder siempre con una estructura fija de tres secciones: resumen, tres puntos clave y un siguiente paso. Lo desarrolla el usuario Meow07 y se publica bajo licencia Apache 2.0.

El problema que resuelve es la falta de consistencia en el formato de salida de un modelo pequeño: Qwen2.5-0.5B-Instruct, sin instrucciones adicionales, no respeta de forma fiable un formato estructurado. El adaptador consigue que la tasa de cumplimiento estricto del formato pase de 0/40 en el modelo base a 40/40 en una evaluacion de 40 preguntas retenidas.

Es relevante como ejemplo de ajuste fino barato y reproducible: el entrenamiento se hizo en una T4 gratuita de Kaggle con 713 ejemplos de entrenamiento y 79 de validacion, y el autor documenta el codigo y los conjuntos de datos. Conviene subrayar que el adaptador ensena formato, no conocimiento: el modelo subyacente sigue siendo un transformer denso de 0,5 mil millones de parametros con las limitaciones factuales de ese tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso (Qwen2.5-0.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; base de 0,5 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles (el autor filtro caracteres no ingleses en los datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atencion y MLP del modelo base Qwen2.5-0.5B-Instruct, que se mantiene en fp32. El entrenamiento duro 2 epocas con tasa de aprendizaje 2e-4 y tamano de lote efectivo de 16, ejecutado en una GPU T4 gratuita de Kaggle.

Los datos consisten en 713 ejemplos de entrenamiento y 79 de validacion. Las preguntas provienen del conjunto HuggingFaceH4/no_robots y las respuestas fueron generadas por Qwen2.5-7B-Instruct en cuantizacion de 4 bits, usando un prompt de formato que ademas indicaba al profesor mantenerse en el tema y no adivinar. Posteriormente se filtraron por formato y por caracteres no ingleses espurios. El modelo estudiante se entreno sin ese prompt. Respecto a la version v1, que uso 440 ejemplos de un profesor de 1,5 mil millones de parametros, la unica diferencia es el conjunto de datos de entrenamiento.

## Capacidades

- Generacion de texto con formato estructurado fijo: resumen, tres puntos clave y siguiente paso.
- Cumplimiento estricto del formato: 40/40 en la evaluacion retenida de 40 preguntas (frente a 0/40 del modelo base sin prompt de formato).
- Razonamiento basico y respuesta a preguntas generales, limitado por el tamano del modelo base de 0,5 mil millones de parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; los datos de entrenamiento se filtraron para eliminar caracteres no ingleses.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Estandarizacion de respuestas en asistentes ligeros: el adaptador garantiza que cada respuesta siga la plantilla resumen / puntos clave / siguiente paso, lo que simplifica el parseo posterior en aplicaciones que necesitan una estructura predecible.
- Prototipado rapido en local: al ser un adaptador sobre un modelo de 0,5 mil millones de parametros, se puede cargar con transformers y PEFT en hardware modesto para experimentar con formatos de salida controlados.
- Generacion de resumentes estructurados de documentos cortos: el modelo produce un resumen y tres puntos clave, util para preprocesar notas o correos antes de un paso de revision humana.
- Educacion y demostraciones de ajuste fino: sirve como caso practico reproducible de entrenamiento LoRA en una GPU gratuita, con codigo y datos publicados.
- Investigacion sobre control de formato: permite estudiar como cambia la tasa de cumplimiento estricto al variar el tamano del conjunto de datos y el rango de LoRA, tal como documenta el autor.
- Filtrado y enrutamiento en pipelines: el formato fijo facilita extraer campos concretos (por ejemplo, el siguiente paso) y usarlos como entrada de otro componente del sistema.

## Benchmarks y rendimiento

| Metrica | Base | Base + prompt de formato | v1 | v2 |
|---|---|---|---|---|
| Cumplimiento estricto del formato (40 preguntas) | 0/40 | 0/40 | 37/40 | 40/40 |
| Calidad segun juez LLM (1-5) | 3,50 | 3,40 | 3,48 | 3,58 |
| Cumplimiento estricto del formato (111 preguntas) | No disponible | No disponible | 89,2 % | 97,3 % |

El autor advierte que las diferencias de calidad estan dentro del ruido: el juez (Qwen2.5-7B) cambio su veredicto en 15 de 40 pares al invertir el orden de las respuestas, y una comprobacion humana ciega de 10 pares otorgo 6 a v1 y 4 a v2. Solo la mejora en el formato se considera un resultado fiable. En las 111 preguntas retenidas, v2 gano 11 de los 13 desacuerdos frente a v1.

## Requisitos de hardware

- El adaptador en si ocupa un espacio minimo (el repositorio figura como 0,0 GB); el coste real lo determina el modelo base de 0,5 mil millones de parametros.
- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para el modelo base, y menos de 1 GB con cuantizacion de 4 bits (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el entrenamiento se realizo en una T4.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia con cuantizacion.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor); llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF, procedimiento no documentado en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-format-lora-v2 | 0,5 mil millones (base) | No disponible | 40/40 | Apache 2.0 | Hugging Face |
| qwen2.5-0.5b-format-lora (v1) | 0,5 mil millones (base) | No disponible | 37/40 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5 mil millones | No disponible | 0/40 sin prompt | Apache 2.0 | Hugging Face |

La comparativa se limita al propio linaje del adaptador, ya que no se dispone de datos de otros adaptadores de formato comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ensena formato, no hechos: puede inventar nombres, fechas y numeros, igual que el modelo base.
- Los datos de entrenamiento fueron generados por un modelo de 7B y pueden contener errores factuales; no deben usarse como fuente de conocimiento.
- Evaluacion pequena (40 preguntas, una sola ejecucion) y juez de calidad basado en un modelo pequeno que no puede verificar hechos.
- El modelo base de 0,5 mil millones de parametros impone un techo bajo de capacidad de razonamiento y conocimiento.
- Idiomas soportados no documentados; el filtrado de caracteres no ingleses en los datos sugiere un sesgo hacia el ingles.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y posibles sesgos del modelo base Qwen2.5-0.5B-Instruct.
- No recomendado como componente de produccion sin validacion adicional del formato y de la veracidad de las respuestas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Meow07/qwen2.5-0.5b-format-lora-v2
- Adaptador v1: https://huggingface.co/Meow07/qwen2.5-0.5b-format-lora
- Demo en vivo (base vs v1 vs v2): https://huggingface.co/spaces/Meow07/format-lora-demo
- Codigo y conjuntos de datos: https://github.com/Aryan-1947/qwen-format-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
