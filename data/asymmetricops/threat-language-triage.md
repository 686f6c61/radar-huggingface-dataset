# asymmetricOps/threat-language-triage

## Resumen

Threat language triage es un clasificador de texto en inglés ajustado a partir de `distilbert/distilroberta-base` por el usuario asymmetricOps. Su propósito concreto es ordenar comentarios por la probabilidad de contener una amenaza directa, de modo que un analista lea primero los mensajes más sospechosos dentro de un volumen grande de tráfico textual. No es un detector binario pensado para decidir de forma autónoma, sino una herramienta de triaje y priorización.

El modelo tiene 82.119.169 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors, con arquitectura RoBERTa destilada (transformer encoder bidireccional con cabecera de clasificación de secuencias). Se entrenó sobre comentarios reales de `google/civil_comments` (29.960 comentarios de entrenamiento, 4.280 de ellos amenazas) y se evaluó sobre 97.320 comentarios con una tasa natural de amenazas del 0,23 %, lo que lo sitúa en un escenario de detección altamente desbalanceado.

Su relevancia radica en que supera claramente a una línea base de palabras clave en la tarea real: obtiene una precisión media (average precision) de 0,456 frente a 0,197 de la línea base, y encuentra el 91 % de las amenazas leyendo solo el 2 % superior de las puntuaciones. Es útil como componente de un flujo de moderación asistida, con revisión humana obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa destilado (base `distilbert/distilroberta-base`) con cabecera de clasificación de texto |
| Parametros totales | 82.119.169 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; hereda la ventana del modelo base (no documentada aqui) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (los pesos; los datos de entrenamiento conservan sus propios terminos) |
| Formato de pesos | `safetensors`, via libreria `transformers` |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilroberta-base`, un encoder RoBERTa destilado, al que se añade una cabecera de clasificación de secuencias. La salida es una puntuación de amenaza por comentario; el modelo no genera texto. No se documenta en la información disponible ningún cambio arquitectónico adicional, mecanismo de atención especial, decodificación especulativa ni técnica de RLHF o DPO.

El ajuste supervisado se realizó con `google/civil_comments` (licencia CC0): 29.960 comentarios de entrenamiento que incluyen 4.280 amenazas, comentarios airados y comentarios calmados no amenazantes. La evaluación se hizo sobre 97.320 comentarios reales con 221 amenazas (0,23 %). El umbral de decisión se seleccionó sobre datos de validación: 0,9981. Se advierte de que 239 comentarios de test aparecen literalmente en el conjunto de entrenamiento; excluyéndolos, la precisión media baja de 0,456 a 0,453. Los datos provienen de sitios de noticias entre 2015 y 2017.

## Capacidades

- Clasificación de texto en inglés y puntuación de riesgo de lenguaje amenazante.
- Ordenación (ranking) de mensajes por probabilidad para triaje de analistas.
- Detección de amenazas directas explícitas con mayor sensibilidad que patrones de palabras clave.
- Integración con `transformers` mediante `pipeline("text-classification")` y con `text-embeddings-inference` / endpoints compatibles (según los tags del repositorio).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento (etiquetas think): es un clasificador puro.
- No es un modelo multilingüe; solo evalúa texto en inglés.

## Casos de uso

- Moderación de comentarios en medios digitales: ordenar por puntuación los comentarios de una sección de noticias y revisar primero el 1 % superior, lo que según la evaluación recupera el 77 % de las amenazas.
- Triaje de bandeja de OSINT y vigilancia de fuentes abiertas: priorizar mensajes entrantes de foros y redes para que un analista humano lea antes los de mayor riesgo.
- Cola de revisión en atención al público: clasificar mensajes de usuarios de formularios y correos para dirigir los de alta puntuación a un procedimiento de escalado.
- Alerta temprana para equipos de seguridad corporativa: filtrar comunicaciones entrantes y marcar candidatos antes de la revisión manual, aceptando falsos positivos por figuras retóricas.
- Investigación académica y periodística sobre lenguaje agresivo: usar el modelo como componente reproducible para estudios de moderación con el conjunto civil_comments.
- Filtrado previo en pipelines de moderación humana asistida: aplicar el umbral de 0,9981 documentado para marcar aproximadamente 241 comentarios por cada 97.320, con una precisión de alrededor del 45 % según la model card.
- Integración en flujos de clasificación como servicio: desplegar con `text-embeddings-inference` o endpoints compatibles para consumir el pipeline desde aplicaciones existentes.

## Benchmarks y rendimiento

Evaluación sobre 97.320 comentarios reales con 221 amenazas (tasa 0,23 %):

| Metrica | Este modelo | Linea base por palabras clave |
|---|---|---|
| Precisión media (average precision) | 0,456 (rango del 95 %: 0,389 a 0,521) | 0,197 (rango: 0,152 a 0,259) |
| Amenazas recuperadas leyendo el 1 % superior | 77 % (170 de 221 amenazas en 973 comentarios) | 56 % |
| Amenazas recuperadas leyendo el 2 % superior | 91 % | 73 % |
| Precisión en el umbral 0,9981 (241 marcas) | Aproximadamente 45 % de marcas correctas | No disponible |
| Exhaustividad en el umbral 0,9981 | 49 % de las amenazas | No disponible |

Una ordenación aleatoria obtendría una precisión media de aproximadamente 0,002. La precisión media sin los 239 comentarios de test presentes en entrenamiento es 0,453. No se publicaron resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales, no disponibles.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB en safetensors (82 M de parámetros), por lo que la inferencia en fp32 necesita del orden de 0,4-0,5 GB de memoria incluyendo activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; cabe holgadamente en RTX 3090, RTX 4090, A100, H100, L4, T4 y similares.
- GPU de consumo: sí, cabe en cualquier GPU de gama media con 2 GB o más de VRAM, e incluso en CPU para lotes pequeños y con latencia mayor.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` y endpoints compatibles (según los tags del repositorio). No se confirma soporte documentado en la información para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se identifican en la información proporcionada modelos comparables de triaje de amenazas con el mismo conjunto de datos o métricas. La única referencia publicada en la model card es la línea base por palabras clave:

| Sistema | Precisión media | Recuperacion top 1 % | Recuperacion top 2 % | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Threat language triage | 0,456 | 77 % | 91 % | Apache-2.0 | Hugging Face, open weights |
| Linea base de palabras clave | 0,197 | 56 % | 73 % | No disponible | No disponible |

Otros modelos comparables de la misma categoría: no disponible.

## Limitaciones y advertencias

- Las figuras retóricas puntúan tan alto como amenazas reales, por ejemplo "I would kill for a coffee right now" u "Our team is going to destroy them on Friday".
- Las noticias que informan sobre amenazas puntúan alto, por ejemplo "Police are investigating a threat to kill the mayor".
- Las amenazas veladas se pasan por alto: "You will regret this. Tick tock." y "I know where you live" puntúan cerca de cero.
- Los comentarios de entrenamiento provienen de sitios de noticias entre 2015 y 2017; plataformas nuevas, jerga reciente y otros idiomas no están evaluados.
- La comprobación de sesgos por grupos (religión, raza, género, orientación sexual) fue débil: cada grupo tenía entre 0 y 5 falsos positivos marcados, por lo que no permite concluir equidad del modelo.
- Las puntuaciones no deben leerse como porcentajes: el entrenamiento usa una proporción de amenazas muy superior a la del tráfico real, con lo que las puntuaciones tienden a ser altas.
- El umbral 0,9981 elegido en validación produce marcas con alrededor del 45 % de acierto: se esperan falsos positivos.
- Restricciones de alcance: puntúa texto, no personas; no está destinado a perfilar individuos, predecir violencia ni tomar decisiones de empleo, vivienda, crédito o aplicación de la ley. Toda salida requiere revisión por un analista formado.
- Licencia Apache-2.0 para los pesos; el conjunto de datos de entrenamiento conserva sus propios términos.
- No es multilingüe: solo inglés.

## Enlaces

- Hugging Face: https://huggingface.co/asymmetricOps/threat-language-triage
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/google/civil_comments
