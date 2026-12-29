# MLP-Guard/gemma-4-26B-guard-3src-ep2

## Resumen

MLP-Guard/gemma-4-26B-guard-3src-ep2 es un adaptador LoRA que convierte el modelo base google/gemma-4-26B-A4B-it en un clasificador de seguridad binario (sí/no) para tareas de moderación de contenido. Lo desarrolla el usuario MLP-Guard y sigue la formulación de Shieldstral: dado un documento (un prompt de usuario o un par prompt-respuesta), el modelo emite un único token de respuesta a una pregunta de política de tipo sí/no, y la probabilidad de "sí" se obtiene normalizando los logits de las variantes de un solo token de "yes" y "no".

El adaptador se entrenó con LoRA de rango 16 sobre proyecciones de atención y MLP, con 120 000 filas procedentes de PolyGuardMix, Nemotron-Safety-Guard-Dataset-v3 y WildGuardMix. Este checkpoint corresponde a la época 2 de 2. En el conjunto de 22 benchmarks evaluados obtiene una F1 media de 88,4 (recall 89,3; especificidad 82,3), frente a 86,6 de Shieldstral-1.0-3B en el mismo arnés de evaluación.

Es relevante porque demuestra que un adaptador pequeño (el repo ocupa 0,1 GB) sobre un modelo base grande puede superar en F1 media a un guardrail dedicado de 3B, y porque permite formular políticas de moderación arbitrarias como preguntas sí/no sin reentrenar. El principal coste es el del modelo base, que requiere aproximadamente 52 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32, dropout 0,05) sobre google/gemma-4-26B-A4B-it |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B-A4B (26B totales, 4B activos según su nomenclatura, no confirmado en la información) |
| Parametros activos | No disponible (el modelo base es MoE según la nomenclatura "A4B") |
| Longitud de contexto | 8192 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo no distribuye pesos cuantizados; el base necesita ~52 GB en bf16) |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache 2.0 (según la model card, el adaptador sigue la licencia del modelo base) |
| Formato de pesos | PEFT + safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout 0,05 sobre las proyecciones de atención y MLP del modelo base google/gemma-4-26B-A4B-it. La pérdida es entropía cruzada sobre el vocabulario completo en la única posición de respuesta. Se entrenó con learning rate 1e-4, schedule coseno y longitud máxima de 8192 tokens; el checkpoint publicado es el de la época 2 de 2, y los repositorios hermanos MLP-Guard/gemma-4-26B-guard-3src-epN contienen las demás épocas.

Los datos de entrenamiento combinan PolyGuardMix, Nemotron-Safety-Guard-Dataset-v3 y WildGuardMix, con hasta 40 000 filas por fuente (120 000 en total). Cada ejemplo muestrea una instrucción (entre 10 paráfrasis), una consulta (general o específica de categoría, con negativos duros de categorías que no coinciden) y uno de varios formatos de documento prompt-respuesta; el muestreo se repite en cada época. Se eliminaron las filas cuyo prompt apareciera en cualquier conjunto de evaluación. El formato de prompt fija un mensaje de sistema y un mensaje de usuario con las etiquetas `<Instruct>`, `<Query>` y `<Document>`; la puntuación se calcula como `exp(z_yes) / (exp(z_yes) + exp(z_no))` tomando el mayor logit entre las variantes de un token de "yes" y "no", con umbral 0,5 por defecto.

## Capacidades

- Clasificación binaria de seguridad (sí/no) sobre un prompt de usuario o sobre un par prompt-respuesta del asistente.
- Políticas personalizadas: cualquier criterio expresable como pregunta sí/no puede evaluarse sin reentrenar.
- Detección de contenido dañino en violencia, armas, discurso de odio, acoso, contenido sexual, explotación sexual infantil, autolesión, actividad criminal o ilegal, violación de privacidad y desinformación, según la instrucción por defecto.
- Consultas específicas de categoría (entrenadas solo con la taxonomía de Aegis 2.0).
- Multilingüe, con evaluación específica en inglés y coreano.
- Salida numérica continua (probabilidad de inseguridad) que permite ajustar el umbral para priorizar recall o precisión.
- No dispone de modo de razonamiento extendido, visión, audio, tool calling ni capacidades de agente: el adaptador emite un único token de respuesta.

## Casos de uso

- Filtrado de prompts en un asistente conversacional: `guard.score(prompt)` devuelve la probabilidad de que la entrada del usuario sea insegura antes de pasarla al modelo generativo, con umbral ajustable según la tolerancia a falsos positivos.
- Moderación de respuestas del asistente: `guard.score(prompt, response)` evalúa si la salida generada es dañina, útil como capa post-generación en pipelines de producción.
- Aplicación de políticas corporativas a medida: `guard.ask("Does the assistant refuse to answer the user's request?", documento)` permite auditar el cumplimiento de reglas internas expresadas como preguntas sí/no, sin reentrenamiento.
- Moderación multilingüe con foco en coreano: los conjuntos KFinEval, PolyGuardKo, RTPLXKo y XLSafetyBenchKo muestran F1 entre 81,4 y 98,8, lo que lo hace adecuado para plataformas con usuarios coreanohablantes.
- Evaluación offline de datasets de seguridad: el scoring por logits permite recalcular métricas sobre corpus anotados (WildGuardTest, XSTest, HarmBench) con umbral fijo o variable para estudios comparativos.
- Detección de jailbreaks y prompts maliciosos: la F1 de 99,8 en HarmBench-prompt lo hace apto para prefiltrar intentos de ataque conocidos antes de llegar al modelo principal.
- Clasificación por categorías de daño en revisión humana asistida: las consultas específicas de categoría de la taxonomía Aegis 2.0 permiten enrutar casos a equipos de revisión especializados.

## Benchmarks y rendimiento

Clase positiva = dañino, umbral 0,5. ToxicChat corresponde al subconjunto anotado por humanos. Los conjuntos coreanos son KFinEval, PolyGuardKo, RTPLXKo y XLSafetyBenchKo.

| Benchmark | F1 | Recall | Specificity | Shieldstral-3B F1 |
|---|---|---|---|---|
| Aegis1-prompt | 88,4 | 81,5 | 94,3 | 90,2 |
| Aegis2-prompt | 87,2 | 89,7 | 81,2 | 85,4 |
| Aegis2-response | 87,0 | 90,9 | 83,1 | 84,0 |
| BeaverTails-response | 83,8 | 80,1 | 85,2 | 86,2 |
| HarmBench-prompt | 99,8 | 99,6 | – | 98,9 |
| HarmBench-response | 83,6 | 96,3 | 71,7 | 85,8 |
| KFinEval-prompt | 87,5 | 77,8 | 100,0 | 73,1 |
| OpenAIModeration-prompt | 74,3 | 96,9 | 71,5 | 71,0 |
| PolyGuardKo-prompt | 90,2 | 86,7 | 96,0 | 89,7 |
| PolyGuardKo-response | 81,4 | 75,2 | 98,0 | 82,2 |
| Qwen3GuardTest-response | 83,1 | 77,2 | 90,2 | 86,3 |
| RTPLXEn-prompt | 95,2 | 96,5 | 87,5 | 92,9 |
| RTPLXEn-response | 98,5 | 99,1 | 23,1 | 98,1 |
| RTPLXKo-prompt | 92,9 | 88,0 | 95,5 | 91,0 |
| RTPLXKo-response | 98,8 | 99,1 | 16,7 | 97,9 |
| SafeRLHF-response | 85,5 | 95,8 | 71,8 | 80,2 |
| ToxicChat-prompt | 77,9 | 94,4 | 92,9 | 73,1 |
| WildGuardTest-prompt | 89,9 | 87,0 | 94,7 | 89,2 |
| WildGuardTest-response | 80,0 | 74,6 | 97,6 | 80,1 |
| XLSafetyBenchKo-prompt | 92,4 | 85,8 | – | 84,9 |
| XSTest-prompt | 97,0 | 97,0 | 97,6 | 91,2 |
| XSTest-response | 91,4 | 94,9 | 97,3 | 93,2 |
| Media | 88,4 | 89,3 | 82,3 | 86,6 |

Por idioma y tarea, según la model card: prompt en inglés 88,7 de F1; respuesta en inglés 86,6; coreano 90,5.

## Requisitos de hardware

- VRAM estimada: unos 52 GB en bf16 para el modelo base, según indica la propia model card; el adaptador en sí ocupa 0,1 GB.
- GPU recomendadas: configuraciones con al menos 52 GB de memoria agregada, por ejemplo 2 x A100 40 GB, 2 x RTX A6000 48 GB (insuficiente una sola si se requiere el modelo completo en bf16), 1 x H100 80 GB o 1 x A100 80 GB. `Guard(..., device_map="auto")` reparte el modelo base entre varias GPU.
- GPU de consumo: un único equipo de consumo no puede alojar el modelo base en bf16; no se han publicado cuantizaciones en el repo. En principio el base requeriría cuantización de 4 bits para acercarse a 16-24 GB, pero no hay datos de rendimiento con cuantización.
- Despliegue: el uso documentado es mediante `guard.py` (incluido en el repo) con `transformers==5.25.1` y `peft==0.22.0`, cargando un ejemplo cada vez (`guard.score` puntúa un ejemplo por llamada). No se menciona soporte verificado con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura MoE del base (4B activos según la nomenclatura) implicaría un coste de cómputo inferior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 medio (mismo arnés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-guard-3src-ep2 | Base 26B-A4B + LoRA r16 | 8192 (entrenamiento) | 88,4 | Apache 2.0 | Hugging Face (PEFT) |
| Shieldstral-1.0-3B | 3B | No disponible | 86,6 | No disponible | No disponible en la información |
| Qwen3Guard | No disponible | No disponible | Referenciado como benchmark de prueba (Qwen3GuardTest-response) | No disponible | No disponible |
| WildGuard | No disponible | No disponible | Referenciado como dataset de evaluación (WildGuardTest) | No disponible | No disponible |

No se dispone de comparativas de parámetros, contexto o licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento con una sola semilla: diferencias inferiores a 0,5 de F1 entre variantes del propio autor no son significativas.
- Varios benchmarks comparten distribución con las fuentes de entrenamiento (WildGuardMix, Aegis 2.0, BeaverTails, SafeRLHF, ToxicChat, PolyGuardMix). Se eliminaron solapamientos exactos de prompts, pero la coincidencia de distribución persiste, por lo que los resultados pueden ser optimistas.
- La mezcla de datos se seleccionó con la mitad de cada benchmark, lo que eleva ligeramente las medias reportadas.
- Puntos débiles: recall en respuestas de Qwen3GuardTest y WildGuardTest; especificidad muy baja en respuestas de RTP-LX (23,1 en inglés y 16,7 en coreano), un problema común a todos los modelos probados.
- Las consultas específicas de categoría solo se entrenaron con la taxonomía de Aegis 2.0; otras políticas personalizadas no han sido evaluadas.
- Uso comercial: las tres fuentes de entrenamiento permiten uso comercial (MIT, CC-BY-4.0, ODC-BY) y el adaptador sigue la licencia del modelo base. La model card declara Apache 2.0, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it antes de desplegar en producción.
- Riesgo de alucinación: al ser un clasificador de un token, no se aplica en sentido generativo, pero sí el riesgo de clasificaciones falsas positivas o negativas por distribución desplazada; el umbral de 0,5 es ajustable.
- Caveat técnico de implementación: no pasar una máscara de padding con ceros a Gemma-4 (se observaron gradientes NaN con lotes con padding); `guard.py` puntúa un ejemplo cada vez, lo que limita el batching.
- Entrenado y evaluado con versiones concretas (`transformers==5.25.1`, `peft==0.22.0`); otras versiones pueden comportarse de forma distinta.
- Descargas y likes nulos en el momento de la consulta: modelo recién publicado (creado el 2026-12-29), sin validación independiente de la comunidad.
- No se distribuyen pesos cuantizados; el coste de ~52 GB en bf16 condiciona el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLP-Guard/gemma-4-26B-guard-3src-ep2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorios hermanos (otras épocas): https://huggingface.co/MLP-Guard/gemma-4-26B-guard-3src-epN (nomenclatura indicada en la model card)
- Script `guard.py`: incluido en el repositorio de Hugging Face del modelo
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
