# kugu/AIAMD

## Resumen

AIAMD es un detector de contestador automático (*answering machine detection*, AMD) para llamadas salientes de telefonía, publicado por el usuario kugu en Hugging Face. Su tarea es decidir, a partir del audio del receptor y mientras la llamada sigue en curso, si ha respondido una persona o una máquina (buzón de voz, filtro de llamadas, IVR o tonos de red). Implementa el enfoque del artículo *A Recurrent Neural Network Approach to the Answering Machine Detection Problem* (Altwlkany et al., 2024, arXiv:2410.08235).

El pipeline es un clasificador de audio en Keras: un extractor YAMNet congelado convierte cada ventana de 0,96 s (con salto de 0,48 s) en 1.024 características, y sobre ellas una capa densa de 32 unidades con activación tanh, una GRU de 48 unidades y una capa densa sigmoidea producen `p(machine)` cada 0,48 s. El modelo entrenable es muy pequeño: 44.657 parámetros por versión.

La relevancia actual está en su despliegue en producción real: procesa audio telefónico de 8 kHz, aplica reglas de decisión asimétricas (exige más confianza para colgar a una persona que para detectar una máquina) y publica métricas sobre 3.503 llamadas reales retenidas, con una tasa de acierto de persona del 99,75 % y de captura de máquina del 65,5 % en la versión recomendada v2.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YAMNet congelado (extractor de características de audio) seguido de Dense(32, tanh) -> GRU(48) -> Dense(1, sigmoid) |
| Parametros totales | 44.657 parámetros entrenables; el extractor YAMNet congelado se suma aparte y su tamaño no se indica |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica como ventana de texto: trabaja con ventanas de audio de 0,96 s cada 0,48 s, con hasta 5 s de escucha adaptativa (y 8 s para detectar ausencia de voz) |
| Tipos de cuantizacion | No disponible (pesos Keras en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (clasificador acústico independiente del idioma; no se declara cobertura lingüística) |
| Licencia | No disponible |
| Formato de pesos | `model.keras` (Keras), junto con `calibration.json`, `config.yaml`, `inference.py`, `training_summary.json`, `history.csv` y `evaluation.json` por versión |

## Arquitectura y entrenamiento

El flujo de inferencia es: audio de 8 kHz al que se rellena con silencio digital y se aplica un filtro paso bajo a 3,6 kHz, remuestreo a 16 kHz, YAMNet congelado, Dense(32, tanh), GRU(48) y Dense(1, sigmoid) que emite `p(machine)` cada 0,48 s. El modelo no aprende el extractor acústico, solo la capa recurrente que integra la evolución temporal de las características de YAMNet.

Los datos de entrenamiento no se han publicado. Proceden de grabaciones de 8 kHz de llamadas salientes de un marcador VICIdial: primeras respuestas humanas y máquinas (saludos de buzón, filtros de llamadas, IVR, mensajes de red y tonos), con etiquetas de proveedor y de llamadas posteriores. La versión v2.4 usa aproximadamente 17.900 llamadas humanas y 14.500 de máquina. El particionado es por llamada, las copias de una misma grabación de operadora comparten partición y se ponderan como 1/copias, y las máquinas copian el arranque y la duración de un ejemplo humano aleatorio para que la duración no filtre la clase. La aumento solo se aplica en entrenamiento (+/-20 dB de volumen y ruido de fondo real en ambas clases) y las etiquetas en vivo se limpiaron con reconocimiento de voz para retirar de los conjuntos humanos clips con frases de buzón, IVR o filtro. Las reglas de decisión en streaming (MACHINE con p(machine) >= 0,95 tras al menos 1 s de voz, HUMAN con p(machine) <= 0,15 tras 0,5 s de voz, regla de pausa de 0,8 s con p(machine) < 0,3, "no seguro tras 5 s" como humano y `no_speech` si nadie habla en 8 s) se ajustan sin reentrenar.

## Capacidades

- Clasificación binaria de audio en tiempo real: persona frente a máquina, con probabilidad `p(machine)` emitida cada 0,48 s.
- Detección de buzón de voz, filtro de llamadas, IVR y tonos de red mediante el bloque `stream:` de `config.yaml`.
- Escucha adaptativa con decisión temprana: los umbrales exigen más evidencia para declarar máquina que para declarar persona.
- Regla específica de pausa tras la primera intervención del receptor.
- Gestión explícita de la ausencia de voz: si nadie habla en 8 s se devuelve `no_speech` y se trata como persona.
- Inferencia reproducible mediante `inference.py`, con la misma etiqueta, motivo y probabilidad que el servicio original (verificado en 40 llamadas reales).
- No dispone de generación de texto, tool calling, capacidades de voz generativa ni multilingüismo declarado.

## Casos de uso

- Marcadores predictivos y campañas salientes: integrar `inference.py` en el flujo del dialer para decidir si transferir la llamada a un agente o colgar y programar reintento cuando se detecta buzón; la arquitectura GRU con YAMNet congelado permite ejecutarlo con muy pocos recursos por llamada.
- Detección de buzón de voz automatizada a escala: con ventanas de 0,96 s y decisión cada 0,48 s, un contact center puede procesar miles de llamadas concurrentes y clasificar saludos de buzón sin escuchar la grabación completa.
- Filtrado de IVR y filtros de llamadas antes de la atención humana: el modelo distingue máquinas por características acústicas, de modo que las enrolladoras pueden enrutar a un flujo de navegación de IVR en lugar de esperar a un operador.
- Registro y analítica de calidad de personas frente a máquinas: usar las salidas `p_machine` y `decided_after_speech_s` para auditar la tasa de colgadas erróneas a personas y recalibrar umbrales en `config.yaml` sin reentrenar.
- Segmentación de datos para mejora de modelos de reconocimiento de voz: clasificar llamadas humanas antes de alimentar conjuntos de entrenamiento de ASR o de análisis conversacional, evitando contaminar los corpora con mensajes de buzón y de IVR.
- Ajuste de política de decisión en tiempo de ejecución: evaluar en las propias llamadas distintas combinaciones de umbral (0,95 / 0,15 / 0,3) y tiempo de escucha para equilibrar el coste de colgar a una persona frente al coste de mantener a un agente esperando una máquina.
- Proyectos de investigación sobre detección de contestadores con restricciones de cómputo: el modelo actúa como línea base reproducible (44.657 parámetros entrenables) sobre la implementación del artículo en arXiv:2410.08235.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El autor publica tasas de evaluación en vivo sobre 3.503 llamadas reales retenidas del mismo marcador (1.571 personas y 1.932 máquinas):

| Version | Cambio principal | Personas en vivo detectadas | Maquinas en vivo detectadas |
|---|---|---|---|
| v2.4 (recomendada) | Receta v2.2 + ~1.600 humanos en vivo más (locutores tempranos y todas las duraciones, incluidas > 6 s); llamadas mal etiquetadas eliminadas | 99,75 % | 65,5 % |
| v2.3 | v2.2 con buzones en vivo infravalorados y locutores tempranos sobrevalorados | 99,55 % | 60,9 % |
| v2.2 | + ~5.000 humanos en vivo (3-6 s y < 3 s) y ~5.000 buzones en vivo | 99,87 % | 61,2 % |
| v2.1 | + buzones en vivo y personas en vivo; escucha adaptativa (hasta 5 s) y regla de pausa | 99,36 % | 55,6 % |
| v2 | Entrenada solo con llamadas propias de un marcador; el reloj arranca en la primera voz | No medida | No medida |
| v1 | Receta del artículo sobre los primeros 3 s (fuentes separadas de humano y máquina; ver limitaciones) | No medida | No medida |

Las cifras de máquina en vivo son cotas inferiores, porque las grabaciones de prueba se cortan donde el AMD del dialer original tomó su decisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita por parte del autor; con 44.657 parámetros entrenables más el extractor YAMNet congelado, el requisito es de cientos de MB, no de GB.
- GPU recomendadas: no hay recomendaciones del autor; cualquier GPU con soporte de TensorFlow es suficiente, y el despliegue típico es en CPU por canal.
- Cabida en GPU de consumo: sí, el modelo pequeño cabe en versión CPU y en cualquier GPU de consumo con TensorFlow instalado; no se documentan mediciones específicas por tarjeta.
- Opciones de despliegue: TensorFlow y TensorFlow Hub (dependencias `tensorflow`, `tensorflow-hub`, `setuptools<81`, `soundfile`, `scipy`, `numpy`, `pyyaml`, `huggingface_hub`); el autor proporciona `inference.py` y descarga vía `hf download kugu/AIAMD --include "v2.4/*"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y su formato nativo (`model.keras`) no es GGUF.
- Latencia y throughput: el modelo decide cada 0,48 s de audio con hasta 5 s de escucha adaptativa (8 s para declarar `no_speech`); no se publican cifras de latencia por llamada ni de llamadas concurrentes.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de contestador en la información proporcionada. Como referencia de la misma categoría, el propio artículo arXiv:2410.08235 compara su enfoque con métodos anteriores, pero los resultados numéricos de esa comparación no figuran en la información disponible.

| Modelo | Parametros | Contexto / ventana | Rendimiento en vivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIAMD v2.4 (kugu) | 44.657 entrenables + YAMNet congelado | Ventanas de 0,96 s, salto 0,48 s; escucha hasta 5 s | 99,75 % personas / 65,5 % máquinas (3.503 llamadas retenidas) | No disponible | Hugging Face, 102 descargas |
| Otros detectores de contestador | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los buzones no detectados contienen habitualmente palabras de máquina: alrededor de 9 de cada 10 falsos negativos de máquina incluyen frases como "leave a message" o "not available". YAMNet percibe sonido, no palabras, por lo que los saludos que arrancan igual que una persona ("Hi, this is ...") son el error principal; el autor propone combinarlo con reconocimiento de voz.
- Las grabaciones de prueba en vivo se detienen antes de tiempo (en el punto de decisión del AMD del dialer original), de modo que las tasas de captura de máquina son cotas inferiores.
- Las máquinas silenciosas (sin voz) se clasifican como persona por diseño.
- Las etiquetas provienen del AMD del dialer y de la duración de la conversación, limpiadas de forma automática; no todos los clips fueron revisados a oído.
- Los datos son audio telefónico de 8 kHz de un único marcador: las puntuaciones en otros sistemas o en audio de banda ancha pueden diferir, y los umbrales deberían ajustarse con llamadas propias.
- La licencia no está declarada en la información disponible: no puede asumirse uso comercial libre sin confirmarlo con el autor.
- La ventana de evaluación máxima es de 5 s de voz (hasta 8 s para ausencia de voz); no se documenta comportamiento en saludos más largos.
- No se declara cobertura lingüística ni sesgos por acento o idioma, aunque la dependencia de características acústicas de YAMNet puede variar según la lengua y el canal.
- La decisión de colgar a una persona es un riesgo de producción relevante: el umbral de máquina exige 0,95 tras 1 s de voz, pero conviene monitorizar la tasa de falsos positivos con llamadas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kugu/AIAMD
- Versión recomendada v2.4: https://huggingface.co/kugu/AIAMD/tree/main/v2.4
- Artículo: https://arxiv.org/abs/2410.08235
- Referencia de YAMNet en TF Hub: https://tfhub.dev/google/yamnet/1
