# emmauel/borges-es-piper-onnx

## Resumen

`emmauel/borges-es-piper-onnx` es un paquete de voz neuronal para síntesis de habla (TTS) en español latinoamericano (`es-419`), entrenado sobre la arquitectura Piper VITS y exportado a ONNX para ejecución completamente offline en dispositivos móviles. Lo publica el usuario `emmauel` en Hugging Face y está pensado para integrarse en aplicaciones Android, iOS y Flutter mediante `sherpa-onnx`.

El paquete ocupa unos 78,78 MB descomprimidos e incluye el modelo VITS en FP32 (`borges_es.onnx`, 60,6 MB), su configuración calibrada, un mapa de 166 fonemas, los datos fonéticos de `espeak-ng` y un filtro DSP en Dart para dar color de estudio de televisión a la salida. El autor indica que el entrenamiento se realizó en local hasta la época 2249, con un `val_mos` de 1,9879.

Su relevancia radica en que ofrece una voz conversacional en español latinoamericano lista para producción en móvil sin conexión, con un tamaño reducido y sin degradación del vocoder, algo poco habitual en modelos TTS publicados abiertamente en este idioma y formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (texto a voz neuronal, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | FP32 (sin cuantizacion adicional documentada) |
| Idiomas soportados | Espanol latinoamericano (`es-419`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`borges_es.onnx`) + configuracion JSON, `tokens.txt` y `espeak-ng-data` |
| Tamano del paquete | 78,78 MB descomprimido (modelo ONNX de 60,6 MB) |
| Vocabulario fonetico | 166 fonemas (`tokens.txt`) |
| Epoca de entrenamiento | 2249 (`val_mos=1.9879`) |
| Libreria | piper / sherpa-onnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper VITS, un sistema de síntesis de extremo a extremo basado en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) que combina un codificador de texto, un prior variacional y un vocoder neuronal en un único grafo. El autor lo exporta a ONNX en precisión FP32, manteniendo intacto el vocoder, y lo acompaña de los datos fonéticos de `espeak-ng` para funcionar sin red.

El entrenamiento se realizó en local durante 2249 épocas, con un `val_mos` reportado de 1,9879. La configuración calibrada del modelo fija `noise_scale=0.50`, `noise_w=0.65` y `length_scale=1.05`, parámetros que controlan la variabilidad prosódica y la velocidad de habla. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste como RLHF o DPO, algo por otra parte poco habitual en modelos TTS.

## Capacidades

- Síntesis de voz (texto a audio) en español latinoamericano (`es-419`).
- Ejecución 100 % offline en Android, iOS y Flutter mediante `sherpa-onnx`.
- Control de prosodia y velocidad mediante `noise_scale`, `noise_w` y `length_scale`.
- Mapa de 166 fonemas para conversión texto-fonema con `espeak-ng`.
- Filtro DSP opcional en Dart (`borges_broadcast_dsp.dart`) que aplica un acabado de estudio de televisión con normalización a `-1 dBTP`.
- Inferencia en CPU con configuración de hilos (`numThreads: 2` en el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz en aplicaciones móviles offline: el paquete se integra en Flutter con `sherpa-onnx` y permite generar respuestas habladas en español latinoamericano sin conexión, con un modelo de 60,6 MB que cabe en el almacenamiento de cualquier dispositivo.
- Atención al cliente en kioscos o terminales sin red: la voz puede leer mensajes de bienvenida, confirmaciones y avisos en español latinoamericano, con el filtro DSP aplicado para mejorar la inteligibilidad en entornos ruidosos.
- Accesibilidad y lectura de pantalla: el modelo puede narrar notificaciones, correos o artículos en aplicaciones de lectura, aprovechando la ejecución en CPU y el bajo consumo de memoria.
- Contenido de audio para vídeo y podcast: la configuración de `noise_scale` y `noise_w` permite ajustar la expresividad, y el filtro de estudio a `-1 dBTP` facilita integrar la voz en mezclas finales.
- Sistemas de megafonía y avisos en transporte o comercio: la salida PCM puede reproducirse en altavoces locales sin depender de servicios en la nube, con latencia determinada por el dispositivo.
- Prototipado de interfaces conversacionales en investigación: al ser un paquete ONNX pequeño y reproducible, sirve para evaluar prosodia y naturalidad en español latinoamericano antes de pasar a modelos mayores.
- Aplicaciones educativas de idiomas: permite generar ejemplos de pronunciación en español latinoamericano de forma local, sin enviar texto a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de calidad reportado por el autor es un `val_mos` de 1,9879 tras 2249 épocas, sin comparación con otros modelos ni detalle de la metodología de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; la inferencia se realiza en CPU con un modelo ONNX de 60,6 MB, por lo que el consumo de memoria es del orden de cientos de MB incluyendo `espeak-ng-data` (18,2 MB).
- GPU recomendadas: no se requiere GPU; el ejemplo de la model card usa `provider: 'cpu'` con `numThreads: 2`.
- Cabe en cualquier dispositivo móvil Android o iOS actual, así como en Raspberry Pi y equipos de escritorio modestos.
- Opciones de despliegue: `sherpa-onnx` (Android, iOS, Flutter), y en general cualquier runtime compatible con ONNX y Piper.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del dispositivo y del número de hilos configurado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `emmauel/borges-es-piper-onnx` | Piper VITS ONNX | Espanol `es-419` | 60,6 MB (ONNX) | no disponible | Hugging Face |
| Voces Piper para espanol (p. ej. `es_ES-*`) | Piper VITS ONNX | Espanol de Espana | del orden de decenas de MB | MIT (segun repositorio Piper) | Hugging Face / rhasspy |
| Modelos TTS de mayor tamano (p. ej. XTTS, Bark) | Transformer / codec neuronal | Multilingue | cientos de MB a GB | variable | Hugging Face |

La comparativa se limita a categorías generales porque la información proporcionada no incluye datos de benchmarks ni de licencia del modelo evaluado; no se dispone de cifras verificables para comparar rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El modelo está entrenado únicamente para español latinoamericano (`es-419`); su comportamiento en otras variantes del español no está documentado.
- Al ser un modelo TTS, no procesa texto largo con razonamiento ni mantiene contexto conversacional; la calidad depende de la segmentación previa del texto.
- El `val_mos` de 1,9879 procede del propio autor y no se acompaña de metodología ni de evaluación independiente.
- No se documentan sesgos de voz (género, edad, acento) ni el origen de los datos de entrenamiento, lo que impide evaluar su representatividad.
- El filtro DSP en Dart es opcional y específico del ecosistema Flutter; en otras plataformas habría que reimplementarlo.
- El paquete incluye `espeak-ng-data`, cuya licencia debe verificarse por separado antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/emmauel/borges-es-piper-onnx
- Repositorio Piper: https://github.com/rhasspy/piper
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- espeak-ng: https://github.com/espeak-ng/espeak-ng
