# listeningpost/LP-Decision-Audio-12B

## Resumen

LP-Decision-Audio-12B es un modelo de decisión sobre audio desarrollado por Listening Post, ajustado a partir de google/gemma-4-12B-it. A diferencia de los modelos de audio generativos, no produce texto: ejecuta en una sola pasada forward una tarea de decisión tipada sobre el audio en bruto, con probabilidades calibradas. Admite tres tipos de tarea: elección entre hasta 64 opciones (choice), compuerta binaria sí/no calibrada (noul) y escalas ordinales (score). El audio se codifica una vez con atención bidireccional sobre sus frames, se cachea el prefijo KV y se ramifican múltiples preguntas sobre el mismo clip sin volver a codificar el audio.

El modelo pesa 12B parámetros (base Gemma 4 12B instruct, con encoder de audio Conformer nativo) y el adaptador ocupa 376 MB: un LoRA de rango 48, una cabeza de decisión tipada de 1,1 MB y diales de calibración en CPU. En la evaluación v5 publicada por el autor obtiene un compuesto de 73,39 en 8 tareas (2.162 ítems) y 66,22 en 11 tareas (2.875 ítems), con una latencia mediana de 77,9 ms por pregunta en una H100. Es relevante ahora porque propone una alternativa determinista y de baja latencia a los modelos de audio generativos para tareas de enrutado, clasificación y política sobre llamadas y grabaciones.

La licencia es MITNC-1.0 (MIT + NO CLAUDE), el pipeline es audio-classification y el modelo declara origen 100% estadounidense con base Apache-2.0. El repositorio incluye el adaptador, la cabeza de decisión, el parche de calibración en CPU, el código de carga en Python y los informes completos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de audio Conformer nativo (base google/gemma-4-12B-it) + adaptador LoRA rango 48 + cabeza de decisión tipada; atención bidireccional con prefijo KV cacheado |
| Parametros totales | 12B en el modelo base; adaptador y cabeza adicionales de 376 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | Inglés (en) y multilingüe; identificación de idioma evaluada en 12 idiomas de FLEURS |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE); modelo base Google Gemma 4 12B bajo Apache-2.0 |
| Formato de pesos | safetensors (lora_adapter/adapter_model.safetensors, decision_head.safetensors, cpu_sidecar_patch/patch.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, que incorpora un encoder de audio Conformer nativo. Sobre esa base, Listening Post añade un mecanismo de atención bidireccional con prefijo cacheado orientado a audio: el clip se codifica una única vez con atención bidireccional sobre todos los frames de audio, se guarda el prefijo KV y las distintas preguntas se evalúan contra ese prefijo sin repetir la codificación. Esto explica por qué 15 preguntas sobre un mismo clip tardan 1,20 s frente a 81,6 ms de una sola codificación de prefijo.

La cabeza de decisión tipada (decision_head.safetensors) inicializa sus representaciones a partir de los embeddings del vocabulario y soporta hasta 64 opciones de elección, una compuerta binaria calibrada y escalas de valoración ordenadas. Los diales de calibración (temperatura y sesgo) viven en un sidecar de CPU que se aplica después de la inferencia con retorno bit-exacto verificado por SHA-256 (mediana de 1,38 µs). El adaptador es un LoRA de rango 48 entrenado por el autor; los detalles sobre volumen de datos, composición del dataset y si se usó RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Decisión de elección múltiple sobre audio en bruto (hasta 64 opciones) con probabilidades calibradas y sin generar texto.
- Compuerta binaria sí/no calibrada (tarea noul).
- Valoraciones ordinales sobre escalas ordenadas (tarea score).
- Identificación de idioma hablado (99,6% de precisión en FLEURS sobre 12 idiomas).
- Reconocimiento de intención del cliente en voz (95,0% en MINDS-14).
- Evaluación comparativa de calidad de audio por pares A/B (100% de acierto en ambos órdenes de clip, 160 ítems).
- Estimación de limpieza/SNR de audio (87,0% como 1 − MAE).
- Detección de momento de cambio de turno en conversación (79,4% en Smart Turn).
- Verificación de hablante (73,3% de precisión).
- Preguntas y respuestas generales sobre audio (58,0% en MMAU-mini, precisión nativa).
- Reconocimiento de emoción en voz (46,0% esperado en CREMA-D), género musical (36,9% en GTZAN) y sonidos ambientales (4,8% en ESC-50 de 50 clases).
- Reutilización del prefijo de audio cacheado para evaluar varias preguntas y políticas sobre la misma grabación.
- Soporte de contexto textual para aplicar políticas en la decisión ("context" en la API de ejemplo).

## Casos de uso

- Enrutado de llamadas de atención al cliente: con la API decide() se pasa la grabación y una lista de intenciones (saldo, fraude, cambio de dirección, baja) y el modelo devuelve la elección con probabilidades en una sola pasada, sin generar texto; útil para triaje de call centers con cientos de llamadas por minuto.
- Detección de fraude y operaciones sensibles: usando la pregunta de política ("Policy: Flag unauthorized transactions for immediate card freeze") y la tarea binaria noul, el modelo devuelve una compuerta calibrada que puede disparar automáticamente bloqueos de tarjeta o escalado a revisión humana.
- Control de calidad de audio en pipelines de grabación: la tarea de limpieza/SNR (87% de 1 − MAE) permite descartar grabaciones ruidosas antes de transcribirlas o almacenarlas, reduciendo coste aguas abajo.
- Detección de fin de turno en agentes de voz: la evaluación de Smart Turn (79,4%) apunta a su uso como detector de cambio de turno en diálogos conversacionales, con una latencia mediana de 77,9 ms que encaja en bucles de voz casi en tiempo real.
- Verificación de hablante en accesos telefónicos: la precisión de 73,3% lo hace apto como señal auxiliar de autenticación (no como único factor) en flujos con llamada entrante y número verificado.
- Análisis por lotes de múltiples preguntas sobre una misma llamada: al cachear el prefijo KV del audio, se pueden lanzar 15 preguntas (intención, emoción, idioma, cumplimiento de política) sobre el mismo clip en 1,20 s en una H100, lo que abarata el análisis integral de grabaciones de cumplimiento.
- Clasificación de contenido multimedia en catálogos: identificación de género musical (36,9% en GTZAN) y de sonidos ambientales (4,8% en ESC-50) como señal preliminar que requiera confirmación humana o modelos especializados.

## Benchmarks y rendimiento

Resultados publicados en reports/lp_12b_v5_report.json (informe v5 del autor):

| Benchmark | Metrica | LP-Decision-Audio-12B (v5) | Items evaluados |
|---|---|---:|---:|
| Compuesto Core 8 tareas | Compuesto | 73,39 | 2.162 |
| Compuesto Full 11 tareas | Compuesto | 66,22 | 2.875 |
| Calidad de audio A/B por pares | Ambos órdenes correctos | 100,0% | 160 |
| Identificación de idioma (FLEURS, 12 idiomas) | Exactitud | 99,6% | 240 |
| Intención hablada del cliente (MINDS-14) | Exactitud | 95,0% | 300 |
| Limpieza / calidad SNR de audio | 1 − MAE | 87,0% | 240 |
| Timing de turno conversacional (Smart Turn) | Exactitud | 79,4% | 360 |
| Verificación de hablante | Exactitud | 73,3% | 240 |
| QA general de audio (MMAU-mini) | Exactitud nativa | 58,0% | 300 |
| Política de audio (AudioDecisionBench ctx) | Exactitud | 56,5% | 80 |
| AudioDecisionBench global | Exactitud | 48,3% | 382 |
| Emoción en voz (CREMA-D) | Exactitud esperada | 46,0% | 300 |
| Género musical (GTZAN) | Exactitud | 36,9% | 103 |
| Sonidos ambientales, 50 clases (ESC-50) | Exactitud | 4,8% | 250 |

Comparativa declarada por el autor frente al flagship de audio de 35B anterior: +6,47 en el compuesto Core 8 (73,39 vs 66,92), +1,13 en el compuesto Full 11 (66,22 vs 65,09), un tercio del tamaño y 5,3 veces más rápido en una sola GPU.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El base es un modelo de 12B y el material adicional (adaptador, cabeza y parche de CPU) suma 376 MB en disco; el peso del base condiciona la VRAM según la precisión elegida.
- GPU de referencia medida: 1 × H100 para todas las cifras de latencia (77,9 ms mediana por pregunta simple, 81,6 ms de codificación de prefijo, 1,20 s para 15 preguntas sobre un clip).
- Compatibilidad con GPU de consumo: no disponible; no se publican mediciones en RTX ni en tarjetas de gama de consumo.
- Opciones de despliegue: la model card documenta una ruta propia (paquete lp_audio_decision con torch, transformers ≥ 5.20.0, peft, accelerate, safetensors, huggingface_hub, soundfile, scipy y numpy). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 77,9 ms por pregunta; 5,3× frente al baseline de audio de 35B; 1,38 µs de mediana para el retorno de los diales de calibración en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Decision-Audio-12B | 12B base + 376 MB adaptador | no disponible | Core 8: 73,39; Full 11: 66,22; 77,9 ms | MITNC-1.0 (base Apache-2.0) | Hugging Face y GitHub del autor |
| Flagship de audio 35B anterior (sin identificar en la model card) | 35B | no disponible | Core 8: 66,92; Full 11: 65,09 | no disponible | no disponible |
| google/gemma-4-12B-it (modelo base) | 12B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La model card únicamente compara el modelo con el flagship de audio de 35B anterior y con el base Gemma 4 12B . No se aportan datos de otros modelos comparables de clasificación de audio en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse como ajuste de un base de Google, pueden heredar sesgos del mismo, que la ficha no cuantifica.
- Riesgo de alucinación: no aplica en el sentido habitual porque el modelo no genera texto; la salida es una elección con probabilidades. El riesgo análogo es la sobreconfianza, mitigada parcialmente con los diales de temperatura y sesgo en CPU.
- Rendimiento bajo en varias tareas: emoción en voz (46,0%), género musical (36,9%) y sonidos ambientales de 50 clases (4,8%) son débiles y no deberían usarse como clasificadores fiables sin verificación.
- AudioDecisionBench global (48,3%) y política de audio (56,5%) quedan cerca del azar para tareas multicategoría complejas; conviene revisar la calibración por caso de uso.
- Restricciones de licencia: MITNC-1.0 (MIT + NO CLAUDE) prohíbe un uso concreto que no se detalla en la información disponible (la referencia es el archivo LICENSE del repositorio); verificar antes de uso comercial en producción. El modelo base es Apache-2.0.
- Dependencia de la versión de librerías: la ruta de carga exige transformers ≥ 5.20.0.
- Modelo recién publicado (repositorio creado el 16 de diciembre de 2026, actualizado el 20 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia comunitaria independiente y todas las cifras provienen del informe del autor.
- Las mediciones de latencia son de una única H100; no hay datos de throughput ni de comportamiento en GPUs más modestas.
- No se especifica la longitud máxima de audio admitida ni la ventana de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-Audio-12B
- Organización en Hugging Face: https://huggingface.co/listeningpost
- Repositorio GitHub: https://github.com/ListeningPost/LP-Decision-Audio-12B
- Página de Listening Post: https://listeningpost.ai
- Centro de confianza (certificaciones SOC 2 Type II y CASA Tier 2): https://trust.listeningpost.ai/
- Modelo base: google/gemma-4-12B-it (referenciado en la model card)
- Contacto comercial: dsteele@listeningpost.ai
