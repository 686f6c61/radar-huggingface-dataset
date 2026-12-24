# chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA

## Resumen

Inkling-2-Mini Typed Answer LoRA es un adaptador LoRA de investigación (no un modelo completo) desarrollado por el usuario chris-lee-mc sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su propósito es inducir un comportamiento de "System 1": responder de forma inmediata sin texto de razonamiento previo, extrayendo la respuesta directamente de las probabilidades del siguiente token y devolviendo una probabilidad calibrada por opción. Soporta tres tipos de pregunta: sí/no (`noul` en el formato de petición), elección entre 2 y 10 opciones, y puntuación sobre una escala ordenada de 2 a 10 niveles.

El adaptador continúa el entrenamiento desde un adaptador anterior denominado One-Pass Answer LoRA y está orientado a investigación sobre respuestas rápidas frente a razonamiento escrito, lectura de probabilidades y calibración, derivación de respuestas dudosas a una pasada más lenta y sensibilidad al orden de las opciones y a los prompts. No está pensado para decisiones críticas de seguridad, moderación, evaluación de personas sin revisión humana, agentes ni despliegue general. Es un proyecto de investigación independiente, no afiliado ni respaldado por Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB; el adaptador es ligero, pero no se indica el número de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; el modelo base se carga en bfloat16 en el ejemplo PEFT) |
| Idiomas soportados | No disponibles (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado con la librería PEFT sobre `thinkingmachines/Inkling-2-Mini`, un modelo multimodal según la clase `AutoModelForMultimodalLM` empleada en el ejemplo de carga. El adaptador no modifica la arquitectura del modelo base; añade pesos de bajo rango que reorientan la distribución de probabilidad del siguiente token hacia respuestas tipadas (sí/no, elección, puntuación) sin generar cadena de razonamiento. La lectura de la respuesta se realiza directamente sobre las probabilidades del siguiente token tras un prefijo de respuesta fijo, con la plantilla de chat configurada a esfuerzo de razonamiento 0.0.

El entrenamiento continúa desde el adaptador One-Pass Answer LoRA y utiliza los datasets `google/civil_comments`, `nvidia/HelpSteer2`, `ybisk/piqa`, `allenai/social_i_qa`, `allenai/cosmos_qa` y `allenai/qasc`. La model card referencia el artículo arXiv 2406.08673. Cada pregunta se evalúa dos veces con las opciones en ambos órdenes; los log-probabilidades de las opciones se promedian y después se calibran para convertirse en probabilidades. El paquete incluye ficheros de calibración (`calibration.json` por defecto y `calibration_preregistered.json`) que permiten activar o desactivar la calibración por tipo de pregunta.

## Capacidades

- Respuestas tipadas de sí/no con probabilidad asociada (`noul`).
- Elección entre 2 y 10 opciones con probabilidad por opción.
- Puntuación sobre escalas ordenadas de 2 a 10 niveles, devolviendo el nivel esperado y la probabilidad por nivel.
- Respuesta inmediata sin texto de razonamiento previo ("System 1"), leyendo la probabilidad del siguiente token.
- Evaluación en doble orden de opciones (dos lecturas) para reducir el sesgo de posición.
- Calibración configurable por tipo de pregunta mediante ficheros JSON.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; la model card excluye explícitamente el uso en agentes.

## Casos de uso

- Investigación sobre calibración de probabilidades: el adaptador permite comparar la probabilidad declarada por el modelo con la frecuencia empírica de acierto en preguntas de sí/no, elección y puntuación, usando los ficheros de calibración incluidos.
- Cascadas de inferencia (confident answers / slower pass): las respuestas con alta probabilidad se aceptan directamente y las dudosas se derivan a una pasada de razonamiento más lenta. La model card recomienda el adaptador anterior para este caso, ya que fue probado específicamente para ello.
- Análisis de sensibilidad al orden de opciones y a los prompts: la doble lectura con opciones invertidas permite medir el sesgo posicional de un modelo en tareas de elección múltiple.
- Clasificación rápida de texto en investigación: preguntas de sí/no sobre fragmentos de texto (por ejemplo, toxicidad en `google/civil_comments`) para estudiar la relación entre probabilidad y etiqueta.
- Evaluación de respuestas de otros modelos: el tipo de pregunta "score" o "noul" puede usarse para juzgar si una respuesta es correcta, aunque la model card advierte de que el rendimiento en este tipo de preguntas es inferior (72.0% frente a más del 97.0% en los tipos más simples).
- Estudio de sesgos de respuesta: la model card documenta un sesgo hacia "no" (42.5% de respuestas afirmativas en 1.200 preguntas equilibradas), lo que lo convierte en un objeto de estudio para medir y corregir sesgos en modelos de lenguaje.
- Prototipado de lectura de probabilidades en Apple Silicon: el script `typed_answers.py` con MLX permite ejecutar peticiones por lotes con múltiples preguntas en un solo fichero JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas específicas del estudio:

| Metrica | Resultado |
|---|---|
| Error medio en 100 preguntas sí/no con probabilidades conocidas | 11 puntos porcentuales; 18% de respuestas con error > 20 puntos |
| Probabilidad declarada del 30% en preguntas con plantilla | Media de respuesta sí/no: 8% |
| Probabilidad declarada del 40% en preguntas con plantilla | Media de respuesta sí/no: 14% |
| Probabilidades declaradas del 60% al 90% | Medias dentro de ~7 puntos |
| Sesgo hacia "no" (1.200 preguntas de negocio, mitad sí/mitad no) | 42.5% de respuestas afirmativas |
| Exactitud en probabilidades de alerta | 75.5% |
| Exactitud en reglas de fechas | 75.0% |
| Exactitud juzgando si una respuesta es correcta | 72.0% |
| Exactitud en los tres tipos más simples | ≥ 97.0% |
| Error frente a valoraciones humanas de utilidad (escala HelpSteer2) | 0.193 (base: 0.195) |
| Error de calibración en elección múltiple general (con calibración de choice) | 0.010 (antes 0.029) |
| Error de calibración en HellaSwag (con calibración de choice) | 0.065 (antes 0.025) |
| Exactitud en 1.200 preguntas de negocio con calibración sí/no desactivada | 86.2% |
| Exactitud en 1.200 preguntas de negocio con calibración sí/no activada | 78.3% (intervalo 95%: +5.9 a +10.0 puntos a favor de desactivada) |

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0.0 GB en el repositorio; el requisito real lo marca el modelo base.
- La model card indica una descarga de 19.5 GB la primera vez que se ejecuta el script MLX, correspondiente al modelo base en el formato empleado por MLX.
- En el ejemplo PEFT el modelo base se carga en `bfloat16` con `device_map="cpu"`, por lo que puede ejecutarse en CPU (a costa de latencia).
- No se especifican GPU recomendadas, VRAM mínima ni throughput en la información disponible.
- Opciones de despliegue documentadas: MLX en Apple Silicon mediante `typed_answers.py` y PEFT/PyTorch con `transformers` + `peft` (requiere NumPy, no requiere MLX).
- La model card advierte de que el modelo se carga en cada ejecución, por lo que recomienda agrupar muchas preguntas en una sola petición para amortizar el coste de carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini Typed Answer LoRA | Adaptador LoRA sobre Inkling-2-Mini | No disponible | No disponible | Métricas específicas del estudio (ver tabla anterior) | Apache-2.0 | Hugging Face |
| Inkling-2-Mini One-Pass Answer LoRA | Adaptador LoRA sobre Inkling-2-Mini | No disponible | No disponible | Probabilidades menos precisas en cuatro tipos de problemas de probabilidad; recomendado para cascadas | No disponible en la información | Hugging Face |
| Inkling-2-Mini (base) | Modelo base multimodal | No disponible | No disponible | Error 0.195 frente a valoraciones humanas de utilidad | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Las probabilidades bajas salen demasiado bajas: con un 30% declarado en el texto la media de respuesta es 8%, y con un 40% es 14%. Si la probabilidad aparece en el texto, conviene leerla en código.
- Los porcentajes pueden desviarse mucho: error medio de 11 puntos en 100 preguntas sí/no con probabilidades conocidas y un 18% de respuestas con error superior a 20 puntos.
- Sesgo hacia "no": 42.5% de respuestas afirmativas en 1.200 preguntas equilibradas.
- Menor rendimiento en preguntas que requieren cálculo o razonamiento (72.0% a 75.5%) frente a los tipos simples (≥ 97.0%).
- Las puntuaciones apenas mejoran respecto al modelo base: error de 0.193 frente a 0.195.
- La calibración no se transfiere de forma uniforme: mejora la elección múltiple general (0.029 a 0.010) pero empeora HellaSwag (0.025 a 0.065). Hay que verificarla en datos propios.
- La calibración de sí/no está desactivada por defecto porque reduce la exactitud en algunos tipos de pregunta (86.2% frente a 78.3%).
- La model card excluye explícitamente su uso en decisiones críticas de seguridad, moderación o evaluación de personas sin revisión humana, agentes y despliegue general.
- No se han publicado datos sobre sesgos demográficos, idiomas soportados ni riesgos de alucinación más allá de las advertencias anteriores.
- Licencia Apache-2.0, que permite uso comercial, pero el autor restringe el uso previsto a investigación.
- Proyecto de investigación independiente, no afiliado ni respaldado por Thinking Machines Lab.

## Enlaces

- Hugging Face: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador anterior: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA
- Artículo arXiv referenciado: https://arxiv.org/abs/2406.08673
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset ybisk/piqa: https://huggingface.co/datasets/ybisk/piqa
- Dataset allenai/social_i_qa: https://huggingface.co/datasets/allenai/social_i_qa
- Dataset allenai/cosmos_qa: https://huggingface.co/datasets/allenai/cosmos_qa
- Dataset allenai/qasc: https://huggingface.co/datasets/allenai/qasc
