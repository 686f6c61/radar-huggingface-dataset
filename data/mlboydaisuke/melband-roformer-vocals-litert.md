# mlboydaisuke/MelBand-RoFormer-Vocals-LiteRT

## Resumen

MelBand-RoFormer-Vocals-LiteRT es una conversión no oficial del modelo de separación de voces Mel-Band RoFormer (obra de Kimberley Jensen) a formato LiteRT/TFLite, orientada a ejecución en dispositivos. El modelo recibe una canción y devuelve la pista de voces; el script incluido permite además guardar el resto de la mezcla (instrumental). La conversión parte del export a OpenVINO de Karan Shukla (arankays), que contiene los mismos pesos en float32.

La relevancia de esta ficha radica en que traslada un modelo de separación de fuentes musicales de calidad reconocida a un formato ligero (LiteRT) ejecutable en CPU y GPU de móviles y equipos de escritorio, con dos variantes de pesos: float32 (914 MB) y float16 (458 MB). El pipeline completo (preprocesado y postprocesado) se implementa en NumPy, y el modelo procesa la señal en fragmentos solapados de 2,5 segundos.

Se trata de un modelo de audio (no de lenguaje), sin parámetros de contexto ni capacidades multilingües; su licencia es MIT y el repositorio ocupa 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención de banda mel, según el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa fragmentos de 2,5 s) |
| Tipos de cuantizacion | float32 (914 MB) y float16 (458 MB) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |
| Entrada / salida | Entrada `[1, 251, 7916]`, salida `[1, 1, 251, 7916]` |
| Frecuencia de muestreo | 44,1 kHz, estéreo, 16 bits en la salida |
| Repositorio | 1,4 GB |
| Librería | litert (`ai-edge-litert==2.5.0`) |

## Arquitectura y entrenamiento

El modelo base es Mel-Band RoFormer, un transformer diseñado para separación de fuentes musicales que opera sobre representaciones en bandas mel. Esta conversión no entrena pesos nuevos: transforma los pesos existentes del export OpenVINO (float32) a grafos LiteRT en float32 y float16. Las etapas de preprocesado (ventaneo, transformada) y postprocesado (reconstrucción de la señal) se ejecutan en NumPy fuera del grafo LiteRT.

El procesamiento se realiza en fragmentos solapados de 2,5 segundos, a diferencia de los 8 segundos que usa el modelo original en PyTorch. Según la model card, en una canción de 1 min 45 s la diferencia entre las voces del export OpenVINO y el resultado PyTorch a 8 s fue de 18 dB por debajo de las propias voces (correlación 0,992). No se dispone de datos sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO, al no estar incluidos en la información proporcionada.

## Capacidades

- Separación de voces de una mezcla musical: devuelve la pista vocal y, opcionalmente, el instrumental (canción menos voces).
- Procesamiento de audio estéreo a 44,1 kHz y 16 bits.
- Ejecución en CPU y GPU mediante LiteRT (en GPU es obligatorio fijar precisión float32).
- Funcionamiento en dispositivos móviles (probado en Pixel 8a con LiteRT 2.4.1).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye código de aplicación Android; la app debe portar el pre/postprocesado desde `melband_roformer_litert.py`.

## Casos de uso

- Karaoke y eliminación de voz en pistas musicales: el modelo separa las voces y genera un instrumental listo para cantar, adecuado porque produce ambas pistas estéreo a 44,1 kHz/16 bits en una sola pasada.
- Aplicaciones móviles de edición de audio: al ejecutarse en LiteRT sobre CPU/GPU de teléfono (validado en Pixel 8a), permite separar voces sin enviar la canción a la nube, lo que reduce latencia y preserva la privacidad.
- Remezclas y producción musical: extraer la pista vocal para sampleo o para aplicar efectos por separado, aprovechando que el script guarda vocal e instrumental de forma independiente.
- Limpieza de grabaciones con música de fondo: separar voz hablada de música o batería en locuciones y podcasts, ya que la model card reporta pruebas con voz sobre música y voz sobre batería y bajo.
- Transcripción asistida: obtener una pista vocal limpia antes de pasar un ASR, mejorando la relación señal-ruido del audio de entrada.
- Procesamiento por lotes en servidor Linux: el script funciona en Linux x86-64 con Python 3.12 y NumPy, apto para pipelines de separación masiva sin dependencias de GPU dedicada.
- Prototipado de modelos de audio en el borde: servir como referencia para portar el pipeline a otras plataformas (Android, iOS) partiendo del código Python incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de separación en la información disponible. La model card indica explícitamente que la calidad de separación no fue medida; las comprobaciones comparan los ficheros LiteRT con el export OpenVINO, no con voces limpias de referencia.

| Comprobación | Resultado |
|---|---|
| Diferencia máxima por muestra frente al export OpenVINO (float32) | 0,0000013 de escala completa |
| Diferencia máxima por muestra frente al export OpenVINO (float16) | 0,00017 de escala completa |
| Coincidencia en Pixel 8a (CPU y GPU float32) frente a Linux | Diferencia relativa 0,0000002 |
| Diferencia GPU con precisión por defecto en Pixel 8a | Diferencia relativa 0,18 (resultado incorrecto) |
| Diferencia OpenVINO a 2,5 s frente a PyTorch a 8 s (canción de 1 min 45 s) | 18 dB por debajo de las voces, correlación 0,992 |
| Rendimiento en Intel Core Ultra 9 386H, 4 hilos | 20 s de audio en 84 s (carga incluida) |
| Memoria pico | Aproximadamente 2,3 GB |

## Requisitos de hardware

- VRAM/RAM estimada: el proceso alcanzó un pico de unos 2,3 GB de memoria en CPU; el fichero float32 pesa 914 MB y el float16 458 MB.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; en móvil se validó en Pixel 8a (CPU y GPU con precisión float32).
- Cabe en hardware de consumo: sí, en CPU de escritorio y en móviles compatibles con LiteRT; no se probó en Mac, Windows, iPhone, NPU ni otros teléfonos distintos del Pixel 8a.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0`) con el script `melband_roformer_litert.py` y NumPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo de audio).
- Latencia y throughput: 20 segundos de audio procesados en 84 segundos con 4 hilos en un Intel Core Ultra 9 386H (incluye carga del modelo, con el equipo realizando otras tareas); el rendimiento está en ajuste según el autor.

## Comparativa con modelos similares

| Modelo | Formato | Pesos | Licencia | Notas |
|---|---|---|---|---|
| MelBand-RoFormer-Vocals-LiteRT (esta ficha) | LiteRT/TFLite | float32 914 MB / float16 458 MB | MIT | Conversión no oficial; fragmentos de 2,5 s; probado en CPU y Pixel 8a |
| KimberleyJSN/melbandroformer (modelo base) | PyTorch | no disponible | MIT (según la model card) | Modelo original de separación vocal; fragmentos de 8 s |
| arankays/melroformer-vocals-ov | OpenVINO | float32 | no disponible | Export OpenVINO del que deriva esta conversión; misma calidad de referencia |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- En GPU hay que fijar la precisión a float32 (`GpuOptions::SetPrecision` con `GpuOptions::Precision::kFp32`); con el ajuste por defecto en Pixel 8a las voces resultaron incorrectas (diferencia relativa 0,18).
- La calidad de separación no fue medida; las comprobaciones solo validan equivalencia con el export OpenVINO.
- El modelo trabaja en fragmentos de 2,5 segundos, frente a los 8 segundos del original, lo que introduce diferencias respecto al resultado PyTorch (18 dB por debajo de las voces en la canción de prueba).
- No incluye código de aplicación Android; es necesario portar el pre/postprocesado desde el script Python.
- No probado en Mac, Windows, iPhone, NPU ni teléfonos distintos del Pixel 8a; el fichero de 16 bits no se ejecutó en teléfono.
- La entrada debe ser WAV a 44,1 kHz con muestras enteras de 8 a 32 bits, mono o estéreo; otros formatos requieren conversión previa (por ejemplo con ffmpeg).
- Conversión no oficial: el autor no es el desarrollador del modelo original.
- Licencia MIT, que permite uso comercial; el fichero LICENSE cita a Kimberley Jensen (pesos), Phil Wang (código de arquitectura) y Karan Shukla (export OpenVINO).
- No se dispone de información sobre sesgos ni sobre riesgos de alucinación, al no ser un modelo generativo de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/MelBand-RoFormer-Vocals-LiteRT
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
- Export OpenVINO de origen: https://huggingface.co/arankays/melroformer-vocals-ov
- Revisión concreta del export: https://huggingface.co/arankays/melroformer-vocals-ov/tree/9377745f81aa21334ccdfa8d693cea16cdd7b397
- Licencia: https://huggingface.co/mlboydaisuke/MelBand-RoFormer-Vocals-LiteRT/blob/main/LICENSE
