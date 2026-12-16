# listeningpost/LP-Decision-Audio-12B

## Resumen

LP-Decision-Audio-12B es un modelo de decisión sobre audio desarrollado por Listening Post, construido como un ajuste fino (LoRA de rango 48 más una cabeza de decisión tipada) sobre el modelo base google/gemma-4-12B-it. Su propósito no es generar texto, sino resolver decisiones de opción fija directamente desde audio bruto en un único forward pass: selección entre hasta 64 opciones (`choice`), compuerta binaria calibrada sí/no (`noul`) y escalas ordinales (`score`), devolviendo probabilidades calibradas sin decodificación autoregresiva.

El modelo destaca por su eficiencia: con 12B de parámetros base y solo 376 MB de artefactos adicionales (adaptador LoRA, cabeza de decisión y diales de calibración en CPU), reporta una latencia mediana de 77,9 ms por pregunta en una H100 y una codificación de prefijo de audio de 81,6 ms, lo que permite ramificar múltiples preguntas sobre el mismo clip sin recodificar el audio. Según el autor, supera a un modelo de audio de 35B en los composites Core 8-task (73,39 frente a 66,92) y Full 11-task (66,22 frente a 65,09) con un tercio del tamaño y 5,3 veces más velocidad.

Es relevante ahora porque propone un patrón distinto al de los modelos de audio conversacionales: en lugar de generar respuestas en lenguaje natural, expone una interfaz de clasificación estructurada y calibrada, orientada a sistemas de decisión en producción (enrutado de llamadas, control de calidad, verificación de locutor, políticas sobre grabaciones) con licencia Apache-2.0 y origen estadounidense declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base google/gemma-4-12B-it con encoder de audio Conformer nativo; atención bidireccional sobre frames de audio con prefijo KV cacheado; cabeza de decisión tipada de un solo paso |
| Parámetros totales | 12B (modelo base) más adaptador LoRA de rango 48 (375 MB) y cabeza de decisión (1,1 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`); identificación de idioma evaluada en 12 idiomas de FLEURS |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, cabeza de decisión y parche sidecar de CPU) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, que incluye un encoder de audio Conformer nativo. Sobre esa base, Listening Post aplica un adaptador LoRA de rango 48 y añade una cabeza de decisión tipada (`decision_head.safetensors`) inicializada desde los embeddings del vocabulario, capaz de puntuar hasta 64 opciones (`choice`), una compuerta binaria calibrada (`noul`) y escalas de valoración ordenadas (`score`). La innovación principal es la atención bidireccional con prefijo cacheado: el clip de audio se codifica una sola vez con atención bidireccional entre frames, se cachea el prefijo KV y las preguntas sucesivas se ramifican sobre ese mismo clip sin volver a codificar el audio.

El sistema incorpora además unos diales de calibración en CPU (`cpu_sidecar_patch/`) que aplican temperatura y sesgo con verificación bit-exacta (`torch.equal` y SHA-256) y un rollback mediano de 1,38 microsegundos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; el autor indica que el entrenamiento es privado y que el modelo se distribuye como adaptador sobre el base.

## Capacidades

- Decisión de opción fija (`choice`) entre hasta 64 alternativas directamente desde audio, con probabilidades calibradas y sin texto generado.
- Compuerta binaria calibrada sí/no (`noul`) para filtrar o habilitar decisiones.
- Valoraciones ordinales (`score`) sobre escalas ordenadas.
- Codificación de audio con atención bidireccional y prefijo KV cacheado para múltiples preguntas sobre un mismo clip.
- Identificación de idioma en 12 idiomas (99,6% de precisión en FLEURS según el autor).
- Clasificación de intención de cliente hablado (95,0% en MINDS-14).
- Comparación A/B de calidad de audio (100,0% en ambos órdenes de clip, 160 ítems).
- Evaluación de limpieza/SNR de audio (87,0% como 1 - MAE).
- Detección de fin de turno conversacional (79,4% en Smart Turn).
- Verificación de locutor (73,3%).
- Respuesta a preguntas generales sobre audio (58,0% en MMAU-mini).
- Llamadas de política sobre audio con contexto textual (56,5% en AudioDecisionBench ctx).
- Reconocimiento de emoción vocal (46,0% esperado en CREMA-D), género musical (36,9% en GTZAN) y sonidos ambientales en 50 clases (4,8% en ESC-50).
- No se documenta soporte de tool calling, function calling ni modos de razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutado de llamadas de atención al cliente: el modelo recibe la grabación y una lista de intenciones (por ejemplo, consultar saldo, reportar fraude, cambiar dirección) y devuelve la opción más probable con probabilidades calibradas, lo que permite integrarlo en un flujo de triaje sin generar texto.
- Cumplimiento de políticas sobre grabaciones: con el modo `choice` y un campo `context` que incluye la política (por ejemplo, congelar tarjeta ante transacciones no autorizadas), el modelo emite la llamada de política directamente desde el audio; el autor reporta 56,5% en AudioDecisionBench ctx, adecuado como primera capa con revisión humana.
- Control de calidad de audio en pipelines de producción: la tarea de limpieza/SNR (87,0% como 1 - MAE) permite puntuar automáticamente la calidad de grabaciones antes de enviarlas a transcripción o a modelos posteriores.
- Detección de fin de turno en asistentes de voz: la tarea Smart Turn (79,4%) sirve para decidir si el usuario ha terminado de hablar, reduciendo latencia percibida en sistemas conversacionales.
- Verificación de locutor en acceso telefónico: la tarea de speaker verification (73,3%) puede usarse como señal adicional en autenticación o en auditoría de llamadas, siempre acompañada de controles adicionales.
- Comparación A/B de calidad entre dos clips: el modelo acierta el orden en el 100,0% de los 160 ítems evaluados, lo que lo hace útil para seleccionar la mejor toma en producción de audio o en evaluación de códecs.
- Análisis multilingüe de llamadas: la identificación de idioma en 12 idiomas (99,6%) permite dirigir cada grabación al pipeline o al agente adecuado antes de cualquier procesamiento posterior.
- Clasificación de intención hablada en encuestas o buzones de voz: con 95,0% en MINDS-14, el modelo puede etiquetar automáticamente intenciones de cliente en grabaciones masivas sin coste de generación de texto.

## Benchmarks y rendimiento

Resultados reportados por el autor en `reports/lp_12b_v5_report.json` (2.875 ítems congelados en total):

| Benchmark | Métrica | LP-Decision-Audio-12B (v5) | Ítems |
|---|---|---:|---:|
| Core 8-task composite | Composite | 73,39 | 2.162 |
| Full 11-task composite | Composite | 66,22 | 2.875 |
| Pairwise A/B audio quality | Ambos órdenes correctos | 100,0% | 160 |
| Language ID (FLEURS, 12 idiomas) | Accuracy | 99,6% | 240 |
| Spoken customer intent (MINDS-14) | Accuracy | 95,0% | 300 |
| Audio cleanliness / SNR quality | 1 - MAE | 87,0% | 240 |
| Conversational turn timing (Smart Turn) | Accuracy | 79,4% | 360 |
| Speaker verification | Accuracy | 73,3% | 240 |
| General audio QA (MMAU-mini) | Native accuracy | 58,0% | 300 |
| Audio policy calls (AudioDecisionBench ctx) | Accuracy | 56,5% | 80 |
| AudioDecisionBench overall | Accuracy | 48,3% | 382 |
| Voice emotion (CREMA-D) | Expected accuracy | 46,0% | 300 |
| Music genre ID (GTZAN) | Accuracy | 36,9% | 103 |
| Environmental sounds, 50-way (ESC-50) | Accuracy | 4,8% | 250 |

Perfil de ejecución medido en 1x H100 según el autor:

| Comprobación | Resultado medido |
|---|---|
| Latencia mediana por pregunta | 77,9 ms |
| Codificación de prefijo de audio | 81,6 ms |
| 15 preguntas sobre un clip | 1,20 s (5,3x más rápido que el baseline de audio de 35B) |
| Rollback del sidecar en CPU pura (`torch.equal` bit-exacto) | 1,38 us mediano (SHA-256 verificado) |
| Tamaño de adaptador + cabeza de decisión | 376 MB (LoRA rango 48 + cabeza tipada + diales CPU) |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un modelo base de 12B en precisión de 16 bits, la estimación razonable ronda los 24-26 GB de VRAM solo para pesos, más el coste del encoder de audio y del prefijo KV cacheado; en cuantización de 8 bits bajaría a unos 12-14 GB, aunque el autor no documenta cuantizaciones soportadas.
- GPU recomendadas: el autor mide en 1x H100; por tamaño, cabría esperar ejecución en A100 40/80 GB y en GPUs de 24 GB solo con cuantización, dato no confirmado en la información disponible.
- Cabe en consumer GPU: no confirmado; con 12B en 16 bits no cabría en una RTX 4090 de 24 GB sin cuantización.
- Opciones de despliegue: el repositorio incluye un cargador Python propio (`lp_audio_decision`) con dependencias torch, transformers>=5.20.0, peft, accelerate, safetensors, huggingface_hub, soundfile, scipy y numpy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 77,9 ms medianos por pregunta y 1,20 s para 15 preguntas sobre un mismo clip en H100, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Decision-Audio-12B | 12B base + 376 MB de adaptador | No disponible | Core 8-task 73,39; Full 11-task 66,22; 77,9 ms mediana | Apache-2.0 | Hugging Face y GitHub del autor |
| Baseline de audio 35B citado por el autor | 35B | No disponible | Core 8-task 66,92; Full 11-task 65,09 | No disponible | No disponible |
| google/gemma-4-12B-it | 12B | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |

La comparación con el baseline de 35B procede exclusivamente de las cifras del autor; no se dispone de evaluación independiente ni de la identidad exacta de ese modelo. Frente al base gemma-4-12B-it, la diferencia es funcional: el base es un modelo generativo con encoder de audio, mientras que LP-Decision-Audio-12B expone una cabeza de decisión tipada y calibrada sin generación de texto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el base google/gemma-4-12B-it, es razonable esperar los sesgos del modelo base, pero el autor no los detalla.
- Riesgo de alucinación: bajo en el sentido de generación de texto, ya que el modelo no genera texto; sin embargo, las probabilidades calibradas pueden estar mal calibradas fuera de la distribución de evaluación y producir decisiones erróneas con alta confianza.
- Rendimiento desigual por tarea: los resultados caen notablemente en tareas fuera de su foco, como emoción vocal (46,0%), género musical (36,9%), sonidos ambientales 50-way (4,8%) y AudioDecisionBench overall (48,3%); no debe asumirse un rendimiento uniforme.
- Límites de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se declara pero solo se evalúa la identificación de idioma en 12 idiomas, no las tareas de decisión en esos idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-12B-it también debe cumplir su propia licencia Apache-2.0; el autor declara origen 100% estadounidense.
- Caveat para producción: todas las métricas son autoinformadas por el autor y no se han verificado de forma independiente; el modelo se distribuye como adaptador LoRA sobre el base, por lo que requiere descargar google/gemma-4-12B-it y cargarlo con el runtime propio del repositorio, no con pipelines estándar de transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El runtime depende de transformers>=5.20.0 y de módulos Python propios (`lp_audio_decision`, `common`), lo que añade superficie de mantenimiento y riesgo de incompatibilidades.
- El autor comercializa modelos privados entrenados con datos propios; conviene revisar si el modelo público tiene limitaciones de soporte o actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-Audio-12B
- Repositorio GitHub y código de runtime: https://github.com/ListeningPost/LP-Decision-Audio-12B
- Web de Listening Post: https://listeningpost.ai
- Organización en Hugging Face: https://huggingface.co/listeningpost
- Portal de confianza y certificaciones: https://trust.listeningpost.ai/
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Contacto comercial: dsteele@listeningpost.ai
