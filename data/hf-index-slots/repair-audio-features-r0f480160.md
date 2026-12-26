# hf-index-slots/repair-audio-features-r0f480160

## Resumen

`repair-audio-features-r0f480160` es un clasificador de sonido de bombas (pump sound classifier) publicado en Hugging Face por el usuario `hf-index-slots`. No es una red neuronal profunda: el pipeline extrae características log-mel por clip (media, desviación estándar y dispersión del percentil 10-90 de cada banda mel a lo largo del tiempo), las estandariza y las alimenta a una regresión logística multinomial. El artefacto se distribuye como un directorio de modelo con scripts de entrenamiento (`train.py`) y predicción (`predict.py`), más ficheros de configuración (`config.json`, `metrics.json`).

La relevancia de esta versión concreta está en las correcciones aplicadas sobre la versión anterior: el cargador `features.load` ahora promedia canales estéreo a mono y remuestrea cada clip a 16 kHz (antes se intercalaban canales y se ignoraba la frecuencia de muestreo real, lo que desplazaba todas las frecuencias por el cociente de tasas), `predict.py` reutiliza el escalador ajustado en entrenamiento en lugar de reajustar un `StandardScaler` sobre el lote de test, y el cálculo log-mel incorpora un épsilon para evitar valores `-inf` en bandas silenciosas. Además se limitan las bandas mel por debajo de Nyquist, se añade una estadística de dispersión temporal y se aumenta la constante de regularización, ajustada mediante macro-F1 con validación cruzada de 5 pliegues.

Se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y sin idiomas especificados. Su interés es práctico para monitorización acústica de equipos de bombeo mediante clasificación ligera y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial sobre características log-mel agregadas (no es una red neuronal) |
| Parametros totales | no disponible (no se publica el número de coeficientes del clasificador) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada por clip de audio; duración no especificada) |
| Tipos de cuantizacion | no disponible (no hay pesos con cuantización; los coeficientes son de precisión estándar) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | Directorio de modelo con `config.json`, `metrics.json` y pesos del clasificador (formato exacto no disponible) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal. El frontend de características (`features.py`, configurado por `config.json`) calcula espectrogramas log-mel a 16 kHz y resume cada banda mel a lo largo del tiempo con tres estadísticas: media, desviación estándar y dispersión entre percentiles 10 y 90. El vector resultante se estandariza con el `StandardScaler` ajustado durante el entrenamiento y se clasifica con una regresión logística multinomial con constante de regularización incrementada.

El entrenamiento se lanza con `python train.py --data <dir with clips/*.wav + labels.csv + classes.json> --out <model dir>`, lo que implica un dataset supervisado con ficheros WAV, un CSV de etiquetas y un JSON de clases. El autor reporta que la evaluación se realiza con macro-F1 en validación cruzada de 5 pliegues, y que el resultado del último entrenamiento queda en `metrics.json` dentro del directorio del modelo. No se especifican el número de clips, la duración, la composición del dataset, ni si hubo aumentado de datos.

Las correcciones técnicas sobre la versión anterior son explícitas: conversión de estéreo a mono por promedio, remuestreo a 16 kHz, uso del escalador de entrenamiento en predicción, épsilon en log-mel para bandas silenciosas, recorte de bandas mel bajo Nyquist y una estadística adicional de dispersión temporal.

## Capacidades

- Clasificación por clip de sonido de bombas en etiquetas definidas por el usuario en `classes.json`.
- Extracción robusta de características log-mel con remuestreo automático desde 22.05 kHz o 44.1 kHz a 16 kHz.
- Normalización de audio estéreo a mono.
- Cálculo de tres estadísticas temporales por banda mel (media, desviación estándar, dispersión 10-90).
- Inferencia por lotes sobre un directorio de WAV con salida en JSONL (`{"id": <file stem>, "label"}`).
- Entrenamiento y evaluación reproductibles con macro-F1 por validación cruzada de 5 pliegues.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, texto ni capacidades multilingües.

## Casos de uso

- Monitorización de bombas industriales: alimentar clips de micrófono o sensores de carcasa y clasificar estado (operación normal, cavitación, cavitación por succión, rodamiento dañado) mediante el etiquetado de `classes.json`, con inferencia por lotes con `predict.py` sobre directorios de WAV de una ronda de capturas.
- Mantenimiento predictivo en planta: procesar grabaciones periódicas de una bomba y detectar transiciones de etiqueta entre rondas para programar inspecciones, aprovechando la línea base de log-mel que es estable frente a cambios de frecuencia de muestreo del grabador.
- Auditoría de calidad de datos de sensores: usar la corrección de estéreo a mono y el remuestreo a 16 kHz para homogeneizar clips procedentes de grabadores heterogéneos (22.05 y 44.1 kHz) antes de entrenar o puntuar.
- Clasificación en dispositivos de borde: el modelo lineal es de coste mínimo en memoria y cómputo, por lo que puede ejecutarse en Raspberry Pi o en un microcontrolador con audio preprocesado, sin GPU.
- Etiquetado asistido de nuevos datasets: ejecutar `predict.py` sobre una colección de clips para preanotar y después corregir manualmente, acelerando la construcción de un corpus supervisado.
- Investigación de técnicas de clasificación de audio: como línea base reproducible y con métrica macro-F1 en 5 pliegues para comparar frente a CNN o modelos de audio preentrenados.
- Control de ruido y verificación de firmware: comprobar que clips capturados con distintos ajustes de grabación producen predicciones consistentes tras las correcciones de muestreo y de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la macro-F1 de 5 pliegues del último entrenamiento está en `metrics.json` dentro del directorio del modelo, pero esa cifra no aparece en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU. El modelo es una regresión logística sobre un vector de características log-mel y se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente. Si se usa GPU para el cálculo de log-mel (librosa/torchaudio), es opcional.
- Cabe en una GPU de consumo: sí, de forma innecesaria; el cuello de botella es la lectura y el preprocesado del audio.
- Opciones de despliegue: scripts propios `train.py` y `predict.py`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador lineal de audio).
- Latencia y throughput estimados: no disponibles; dependen de la longitud de los clips y del coste del cálculo log-mel, no del clasificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `repair-audio-features-r0f480160` | Regresión logística sobre log-mel agregado | no disponible | Clip de audio a 16 kHz | MIT | Hugging Face (0 descargas) |
| Clasificadores de audio con CNN (YAMNet, PANNs) | CNN preentrenada | Millones de parámetros | Fragmentos de audio a 16 kHz | Apache-2.0 / CC | Disponibles en repositorios públicos |
| AST (Audio Spectrogram Transformer) | Transformer | ~87 M | 10 s a 16 kHz | BSD-3-Clause | Disponible en Hugging Face |
| Línea base MFCC + SVM | Modelo clásico | no aplica | Clip de audio | según implementación | Genérico |

No se dispone de datos de rendimiento de este modelo que permitan compararlo numéricamente con las alternativas citadas.

## Limitaciones y advertencias

- Licencia MIT, permisiva, sin restricciones documentadas para uso comercial.
- Dataset de entrenamiento no descrito: no se conoce el número de clips, la diversidad de condiciones de bomba ni el balance de clases, por lo que la generalización fuera del dominio de entrenamiento es incierta.
- Riesgo de sobreajuste al entorno acústico del corpus: cambios en micrófono, distancia, ruido de fondo o tipo de bomba pueden degradar la clasificación.
- El modelo solo clasifica etiquetas definidas en `classes.json`; no detecta clases desconocidas fuera de ese conjunto.
- No dispone de mecanismo de estimación de confianza documentado más allá de la salida del clasificador; los umbrales de rechazo deben calibrarse por el usuario.
- Al ser un clasificador lineal sobre estadísticas agregadas por clip, no modela estructura temporal fina (orden de eventos dentro del clip); perfiles de fallo con patrones secuenciales pueden confundirse.
- No hay información sobre sesgos de dominio, idiomas (no aplica), duración máxima de clip soportada ni sobre el formato exacto de los pesos.
- En producción conviene fijar la versión del modelo y el `StandardScaler` de entrenamiento; el autor indica que la versión anterior tenía un fallo por reajustar el escalador en el lote de test.
- Las métricas reales (macro-F1 en 5 pliegues) no están en la información pública revisada; hay que consultarlas en `metrics.json` del directorio del modelo antes de evaluar su idoneidad.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/repair-audio-features-r0f480160
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
