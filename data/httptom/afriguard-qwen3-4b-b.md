# httptom/afriguard-qwen3-4b-b

## Resumen

AfriGuard Qwen3-4B (Task B) es un sistema de clasificación fina de seguridad entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario httptom para la tarea Task B (clasificación de categorías de seguridad de grano fino) del shared task AfriGuard, centrado en diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú. El modelo resuelve el problema de asignar exactamente una de diez categorías de riesgo (actividad criminal, manipulación política, violencia, riesgos sistémicos, contenido sexual, consejo de alto riesgo, privacidad, odio y acoso, riesgo ético y propiedad intelectual) a un prompt escrito en una de esas lenguas.

Técnicamente no es un modelo único, sino un ensemble de tres adaptadores LoRA (r=16, alpha=32) entrenados sobre el mismo Qwen3-4B-Instruct-2507 con supervisiones deliberadamente distintas: distinto número de épocas y una restricción del objetivo de pérdida al primer token de etiqueta. En inferencia se ejecutan tres pasadas forward, se promedian los logits de las diez primeras tokens de las categorías con pesos 0.2/0.4/0.4 y se aplica una corrección de prior con tau=2.0. El conjunto ocupa unos 0,2 GB en el repositorio y se mantiene por debajo del límite de 5B parámetros del shared task.

La relevancia actual es doble: por un lado, aporta una receta reproducible y documentada para clasificación de seguridad multilingüe en lenguas africanas de bajos recursos, un ámbito con muy poca cobertura; por otro, demuestra que la diversidad en ensembles de adaptadores puede provenir de la distribución de muestreo y del objetivo de entrenamiento, y no solo de semillas aleatorias. El modelo es de uso libre bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con tres adaptadores LoRA sobre el modelo base |
| Parametros totales | 4,02B (modelo base) mas adaptadores LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa max_len 192) |
| Tipos de cuantizacion | base en 4-bit NF4 para QLoRA; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (diez lenguas africanas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El sistema parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4,02B parámetros, y le superpone tres adaptadores LoRA entrenados con QLoRA en 4-bit NF4, rango 16, alpha 32, dropout 0,05, aplicados a las últimas 18 capas, con learning rate 2e-4, longitud máxima 192 y batch efectivo de 8. Los datos de entrenamiento son exclusivamente el split oficial de entrenamiento de AfriGuard Task B: 8.607 filas en diez lenguas, sin datos externos ni datos de test, y usando únicamente la columna de prompt (la columna de respuesta nunca se lee).

La innovación principal está en la construcción del ensemble. Los tres adaptadores se diferencian por la supervisión, no por la semilla: el adaptador v3 usa muestreo balanceado por clase con pesos uniformes (alpha=1) durante 2 épocas; v4 es idéntico pero con 3 épocas; v5 añade una restricción de la entropía cruzada del primer token de etiqueta a las diez tokens de categoría. Los F1 ponderados individuales en dev son 0,4085, 0,4441 y 0,4146 respectivamente. El ensemble por promedio de logits con pesos 0,2/0,4/0,4 más corrección de prior con tau=2,0 alcanza 0,4608 de F1 ponderado en dev (micro 0,4646). El autor midió y descartó explícitamente el merging en espacio de pesos ("soup"), que rinde 0,4309, peor que v4 en solitario.

## Capacidades

- Clasificación de seguridad de grano fino: asigna exactamente una de diez categorías de riesgo a un prompt en una de las diez lenguas africanas cubiertas.
- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Comprensión multilingüe en amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Lectura de logits restringida a diez tokens de categoría (Criminal, Political, Violence, Systemic, Sexual, Unsafe, Privacy, Hate, Ethical, Intellectual), lo que permite un readout determinista de diez vías.
- Capacidad de calibración mediante corrección de prior sobre las frecuencias del split de entrenamiento.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada (el sistema se limita a la tarea de clasificación).

## Casos de uso

- Moderación de contenido en plataformas con usuarios africanos: el sistema clasifica prompts en suajili, hausa o yoruba en una de las diez categorías de riesgo, lo que permite enrutar casos de violencia, odio o contenido sexual a revisión humana con una taxonomía común entre lenguas.
- Anotación asistida de datasets de seguridad: dado que reproduce el esquema oficial de AfriGuard Task B, puede preetiquetar corpus multilingües y reducir el coste de anotación humana en lenguas de bajos recursos.
- Investigación en seguridad multilingüe: sirve como línea base reproducible (receta, pesos, priors y script `ensemble_infer.py`) para comparar nuevas aproximaciones en las diez lenguas del shared task.
- Filtrado previo en pipelines de datos de entrenamiento: clasificar grandes volúmenes de prompts en lenguas africanas antes de incorporarlos a datasets de instrucción, descartando categorías de alto riesgo.
- Evaluación de robustez de modelos base: al apoyarse en Qwen3-4B, permite medir cómo varía la clasificación de seguridad entre lenguas y detectar brechas de cobertura (amárico y shona son las más débiles).
- Despliegue en entornos con recursos limitados: con 4,02B parámetros y adaptadores de 0,2 GB, puede ejecutarse en una sola GPU consumer o en CPU con cuantización, lo que facilita su uso en instituciones con infraestructura modesta.

## Benchmarks y rendimiento

| Sistema | Dev weighted F1 |
|---|---|
| Adaptador v3 (2 épocas, alpha=1) | 0,4085 |
| Adaptador v4 (3 épocas, alpha=1) | 0,4441 |
| Adaptador v5 (restricción al primer token) | 0,4146 |
| Weight-space soup de los tres adaptadores | 0,4309 |
| Ensemble logit average 0,2/0,4/0,4 + prior tau=2,0 | 0,4608 |
| Ensemble (micro) | 0,4646 |

El split de dev liberado contiene 120 prompts por lengua. La curva de dev es plana entre tau=1,6 y tau=2,1 (0,4569–0,4608), por lo que la elección del umbral no es frágil. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4,02B en BF16 requiere aproximadamente 8 GB; en 4-bit NF4 ronda los 3 GB. Los adaptadores LoRA añaden un coste despreciable (0,2 GB en disco).
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización de 4 bits, y en 16 GB en BF16.
- Opciones de despliegue: transformers con PEFT para cargar los tres adaptadores; vLLM y TGI para servir el modelo base con adaptadores; llama.cpp u Ollama si se convierten los pesos a GGUF (no documentado en la información disponible).
- Latencia y throughput: el autor indica que se necesitan tres pasadas forward por prompt, por lo que la latencia es 3 veces la de un único adaptador. No se proporcionan cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard Qwen3-4B (este) | 4,02B + 3 LoRA | no disponible (entrenamiento a 192) | Clasificación de seguridad en 10 lenguas africanas | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Adaptadores individuales v3/v4/v5 | 4,02B + 1 LoRA | no disponible | Misma tarea, menor F1 (0,41–0,44) | Apache 2.0 | Incluidos en el repo |

No se dispone de información sobre otros sistemas comparables específicos para clasificación de seguridad en lenguas africanas en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de AfriGuard; el comportamiento fuera de dominio no está caracterizado.
- Amárico y shona son las lenguas más débiles (F1 de 0,34 y 0,35 en el ensemble en dev), en línea con la cobertura del modelo base.
- Requiere tres pasadas forward por prompt, con latencia triple respecto a un único adaptador.
- La receta de inferencia debe replicarse exactamente: prompt de chat por lengua usando el nombre de carpeta (por ejemplo `amharic`), logits de las diez primeras tokens de categoría, pesos 0,2/0,4/0,4 y corrección de prior con tau=2,0 y los valores de `priors.json`. Cualquier desviación invalida la puntuación reportada.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un clasificador restringido a diez categorías, el riesgo se limita a la asignación incorrecta de categoría.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente de la puntuación reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/httptom/afriguard-qwen3-4b-b
- Shared task AfriGuard: https://africanlp.github.io/2027/shared-task
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
