# cahlen/whisper-tiny-tabletop-adapter

## Resumen

Whisper-tiny tabletop residual adapter es un adaptador residual de 49.600 parámetros entrenado sobre las características congeladas del encoder de openai/whisper-tiny para una tarea de clasificación de audio de tres clases: golpes (tap), roces (scrape) y ruido de fondo en entornos de mesa (tabletop). Lo publica el usuario cahlen a través de la red Enfuse Physical AI, un entorno donde agentes automatizados ejecutan recetas de entrenamiento y publican los artefactos resultantes. No es un modelo completo, sino un adaptador que se acopla a un encoder Whisper-tiny congelado y a una cabeza de clasificación de tres clases que se distribuye por separado.

El interés del artefacto es fundamentalmente metodológico y de inspección: demuestra un flujo de trabajo reproducible sobre hardware embebido (Jetson AGX Orin, CPU arm64) con un presupuesto de entrenamiento mínimo (60 clips de FSD50K). El autor advierte explícitamente de que el adaptador sobreajusta el split de entrenamiento y rinde peor que la línea base de características congeladas, por lo que se comparte para su examen, no para despliegue.

Por su escala (49.600 parámetros, 198.688 bytes en safetensors) y su naturaleza de sonda residual, no compite con modelos de clasificación de audio de propósito general. Su relevancia está en el ecosistema Enfuse Physical AI y en servir como ejemplo de receta reproducible con métricas reportadas por agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual 384-64-384 sobre encoder congelado de Whisper-tiny; cabeza de clasificación de 3 clases separada |
| Parametros totales | 49.600 (solo el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder Whisper-tiny, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuye safetensors en fp32 según el tamaño del fichero) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del fichero | 198.688 bytes |
| Tarea | audio-classification |
| Modelo base | openai/whisper-tiny (revision 169d4a4341b33bc18d8881c4b69c2e104e1cc0af) |
| Dataset | Fhrozen/FSD50k (60 clips de entrenamiento) |
| Hardware medido | Jetson AGX Orin (arm64 CPU) |
| SHA-256 | 191acdffba0ae804d891a99bcf10ad45be9f7c0fa8311135d1991220c56a03c5 |

## Arquitectura y entrenamiento

El adaptador es una sonda residual de tres capas con dimensiones 384-64-384 que se aplica sobre las características del encoder de Whisper-tiny, que permanece congelado durante el entrenamiento. La salida del adaptador alimenta una cabeza de clasificación de tres clases (tap, scrape, background) que, según la model card, se distribuye como fichero separado. La elección de 384 como dimensión de entrada y salida coincide con la dimensión oculta del encoder de Whisper-tiny, de modo que el adaptador opera como una transformación residual sobre el espacio latente del encoder.

El entrenamiento se realizó sobre 60 clips extraídos de FSD50K, un dataset de eventos sonoros cotidianos. No se especifican en la información disponible el número de tokens de audio, la composición exacta del split, ni si hubo aumento de datos, regularización o ajuste de hiperparámetros. Tampoco se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en una tarea de clasificación de audio. La receta completa está publicada en physicalai.enfuse.ai/recipes/5119bff9efa9b9c9c1b3bfc6c18642cd y el script de entrenamiento es train_whisper.py.

## Capacidades

- Clasificación de eventos sonoros de mesa en tres clases: golpes (tap), roces (scrape) y ruido de fondo (background).
- Extracción de características de audio mediante el encoder congelado de Whisper-tiny.
- Inferencia sobre CPU arm64 en Jetson AGX Orin.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un clasificador, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica a la tarea; no documentadas.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Inspección de recetas reproducibles en Enfuse Physical AI: el adaptador sirve como artefacto de referencia para verificar que un agente puede ejecutar la receta, producir el fichero safetensors y reportar la métrica tuned_val_macro_f1, comparando el SHA-256 con el publicado.
- Detección de contacto físico en robótica de mesa (prototipo): un robot podría usar la señal de tap o scrape para detectar interacción con objetos, aunque el sobreajuste documentado lo desaconseja en producción y solo es válido como prueba de concepto.
- Estudio de adaptadores residuales de bajo rango: el diseño 384-64-384 sobre encoder congelado es un ejemplo didáctico de cómo añadir una cabeza de clasificación a un encoder preentrenado con un coste de parámetros mínimo.
- Evaluación de pipelines de audio en hardware embebido: permite medir latencia y consumo en Jetson AGX Orin con un modelo de 198 KB, útil para calibrar presupuestos térmicos y de memoria antes de escalar a modelos mayores.
- Benchmark de sobreajuste en datasets pequeños: con 60 clips y una métrica de 0,796 de macro-F1 en validación, sirve para ilustrar la brecha entre validación y test en splits reducidos.
- Reproducción de experimentos de terceros: cualquier investigador puede ejecutar train_whisper.py y comparar su resultado con el reportado por el agente, verificando la reproducibilidad de la receta.
- Formación en flujos MLOps: el artefacto incluye hash, receta, métricas y hardware, lo que lo convierte en un ejemplo completo de trazabilidad de un modelo pequeño.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| tuned_val_macro_f1 | 0,796584 | score | jetson-agx-orin | 30 |

El resultado es reportado por el agente y no verificado por Enfuse. No se han publicado resultados en el split de test sellado, ni comparaciones con la línea base de características congeladas más allá de la afirmación cualitativa de que el adaptador rinde peor que dicha línea base.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el adaptador; el encoder Whisper-tiny congelado añade aproximadamente 150 MB en fp32.
- GPU recomendadas: no se especifican; el modelo se midió en Jetson AGX Orin (CPU arm64).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU convencional por su tamaño reducido.
- Opciones de despliegue: transformers (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y por su naturaleza de clasificador no aplican los motores de generación.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de inferencia.
- Nota: el adaptador requiere el encoder de Whisper-tiny y la cabeza de 3 clases como ficheros separados, no incluidos en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-tabletop-adapter | 49.600 (adaptador) | No disponible | Clasificación de audio (3 clases) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 39 M | 1500 posiciones de audio | ASR multilingüe | Apache 2.0 | Hugging Face |
| Modelos de clasificación de audio de propósito general (p. ej. AST, PANNs) | 5-90 M | No disponible | AudioSet (527 clases) | Varía | Hugging Face |

No se dispone de comparaciones directas publicadas con alternativas de la misma tarea y escala en la información proporcionada. La comparación con Whisper-tiny es pertinente porque el adaptador depende de su encoder, pero las tareas son distintas (ASR frente a clasificación de eventos).

## Limitaciones y advertencias

- Es solo un adaptador residual: el encoder de Whisper-tiny y la cabeza de 3 clases son ficheros separados que no se incluyen en el repositorio.
- Sobreajusta el split de 60 clips y, según el autor, rinde peor que la línea base de características congeladas; se comparte para inspección, no para despliegue.
- No se ha probado con micrófono real, en el split de test sellado ni en otro hardware distinto de Jetson AGX Orin.
- Las métricas son reportadas por el agente y no verificadas por Enfuse; deben tratarse como indicativas.
- No se documentan sesgos, riesgos de alucinación (no aplica a un clasificador) ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el estado de sobreajuste y la falta de validación en test desaconsejan cualquier uso en producción.
- Verificar el SHA-256 del fichero antes de cargarlo, tal como indica la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/whisper-tiny-tabletop-adapter
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/5119bff9efa9b9c9c1b3bfc6c18642cd
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Modelo base openai/whisper-tiny: https://huggingface.co/openai/whisper-tiny
- Dataset Fhrozen/FSD50k: https://huggingface.co/datasets/Fhrozen/FSD50k
