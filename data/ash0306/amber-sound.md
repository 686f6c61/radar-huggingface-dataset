# ash0306/amber-sound

## Resumen

Amber sound es un clasificador de audio de muy pequeño tamaño (32 KB en su versión cuantizada) desarrollado por el usuario ash0306 como parte del proyecto Amber, una pulsera wearable basada en ESP32-S3. El modelo recibe dos segundos de audio y asigna una de cuatro etiquetas: meeting, music, noise o speech. Su interés principal no reside en la arquitectura, sino en el ejercicio de ingeniería que documenta: un modelo que alcanzaba 0,94 de macro F1 en datos públicos se degradó hasta 0,10 al desplegarse en el micrófono real del dispositivo, y el autor relata cómo lo corrigió mediante fine-tuning con grabaciones propias.

El modelo se distribuye en formato TensorFlow Lite (int8 y float32) y también como pesos PyTorch en safetensors, lo que permite tanto el despliegue en microcontroladores mediante TFLite Micro como la inspección y el reentrenamiento en un entorno convencional. Es, por tanto, un caso práctico de TinyML aplicado a clasificación de escenas acústicas, no un modelo de propósito general.

La relevancia de esta ficha es doble: por un lado, describe un artefacto concreto y sus cifras reales de rendimiento; por otro, sirve como advertencia metodológica sobre la brecha entre validación con datasets públicos y despliegue en hardware con micrófonos de baja calidad y dominios acústicos distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; se distribuye en TFLite y PyTorch) |
| Parametros totales | no disponible (el artefacto int8 ocupa 32 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 2 segundos de audio a 16 kHz mono 16 bits |
| Tipos de cuantizacion | int8 (version desplegada en el dispositivo) y float32 (precision completa) |
| Idiomas soportados | no disponible; la etiqueta "speech" no implica comprension linguistica |
| Licencia | MIT |
| Formato de pesos | TFLite (int8 y float32), safetensors (PyTorch) y codigo `model.py` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna (tipo de capas, extractor de caracteristicas ni representacion de entrada, por ejemplo mel-espectrogramas). Lo que si se documenta es el proceso de entrenamiento: un primer modelo entrenado con 84.099 clips publicos procedentes de AMI Meeting Corpus y MUSAN (ambos CC BY 4.0), que alcanzo 0,94 de macro F1 en el conjunto de test publico. Tras comprobar que ese mismo modelo solo lograba 0,10 en el microfono de la pulsera, el autor grabo 780 clips con el dispositivo, reentreno con la mitad de ellos y evaluo con grabaciones no vistas.

El resultado de ese reentrenamiento es una mejora sustancial en el dominio real (de 0,10 a 0,67 de macro F1 en 195 clips de la pulsera) a costa de una ligera perdida en el dominio publico (de 0,94 a 0,86). La version int8 de 32 KB mantiene practicamente el rendimiento del modelo float32 en el dispositivo (0,68 frente a 0,67). No se mencionan tecnicas de RLHF, DPO ni innovaciones de decodificacion; el interes tecnico esta en la cuantizacion agresiva y en el ajuste al dominio.

## Capacidades

- Clasificacion de audio en cuatro clases cerradas: meeting, music, noise y speech.
- Procesamiento de ventanas de 2 segundos de audio WAV a 16 kHz, mono, 16 bits.
- Inferencia en microcontrolador: la version int8 de 32 KB esta pensada para ejecutarse en un ESP32-S3 con TFLite Micro.
- Inferencia en host mediante `ai-edge-litert` y NumPy, con el script `predict.py` incluido en el repositorio.
- Reentrenamiento e inspeccion en PyTorch gracias a los pesos safetensors y a `model.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio generativo. Es un clasificador, no un modelo generativo.
- Capacidades multilingues: no disponibles; la clase "meeting" detecta las caracteristicas acusticas de una sala, no el contenido linguistico.

## Casos de uso

- Clasificacion de escenas acusticas en wearables: el modelo cabe en 32 KB y se ejecuta en un ESP32-S3, por lo que puede etiquetar en tiempo real el entorno del usuario (reunion, musica, ruido, habla) sin enviar audio a la nube y sin coste de conectividad.
- Etiquetado previo de grabaciones en dispositivos con recursos limitados: util para segmentar automaticamente archivos de audio largos en tramos de 2 segundos y filtrar los que contienen voz o musica antes de un procesamiento posterior mas costoso.
- Activacion condicional de funciones en un wearable: si la clase detectada es "speech" o "meeting", el dispositivo puede encender un microprocesador de mayor consumo o iniciar una grabacion; en caso de "noise", mantener el modo de bajo consumo.
- Prototipado de TinyML en entornos educativos: el repositorio documenta el ciclo completo (entrenamiento con datos publicos, despliegue, deteccion del fallo de dominio, reentrenamiento con datos propios), lo que lo convierte en un ejemplo didactico reproducible.
- Filtrado de ruido en pipelines de captura: descartar segmentos clasificados como "noise" antes de pasarlos a un sistema de reconocimiento de voz o de diarizacion, reduciendo el coste computacional aguas abajo.
- Monitorizacion de entornos domesticos o de oficina con hardware de bajo coste: un nodo ESP32 puede reportar periodicamente el tipo de sonido dominante (musica, conversacion, ruido) sin necesidad de infraestructura de servidores.
- Base para fine-tuning en un dominio acustico concreto: los pesos PyTorch y el codigo permiten reentrenar el clasificador con grabaciones de un microfono y una sala especificos, replicando el procedimiento que el autor describe.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, expresados como macro F1 (1 = perfecto):

| Conjunto de evaluacion | Antes del reentrenamiento | Despues del reentrenamiento |
|---|---:|---:|
| Clips publicos | 0,94 | 0,86 |
| Pulsera (195 clips) | 0,10 | 0,67 |
| Pulsera, version int8 de 32 KB | no disponible | 0,68 |

Desglose cualitativo en el dominio del dispositivo: en la clase "music" acerto 19 de 45 clips y etiqueto 20 de ellos como "noise". No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, que ademas no aplican a un clasificador de audio de cuatro clases.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en el dispositivo; la version int8 ocupa 32 KB de almacenamiento y su huella en RAM es del orden de decenas de kilobytes, aunque el dato exacto no esta disponible.
- Hardware objetivo: ESP32-S3 con TFLite Micro. Cualquier microcontrolador con suficiente flash y RAM para 32 KB de pesos y el runtime de TFLite Micro deberia poder ejecutarlo.
- GPU: no necesaria para inferencia. Para reentrenamiento, una GPU consumer modesta es mas que suficiente dado el tamano del modelo y del dataset (84.099 clips publicos mas 780 grabaciones propias), aunque no se especifican requisitos concretos.
- Cabe en cualquier GPU consumer e incluso en CPU; el cuello de botella es el preprocesado de audio, no el modelo.
- Opciones de despliegue: TFLite Micro en el dispositivo, `ai-edge-litert` en host segun las instrucciones del repositorio, y PyTorch para los pesos safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La ventana de inferencia es de 2 segundos de audio; la latencia real en el ESP32-S3 no se publica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Cualitativamente, el espacio de clasificadores de escenas acusticas para TinyML incluye alternativas como YAMNet (TensorFlow, orientado a 521 clases, varios megabytes) o modelos de la familia PANNs, pero no se han aportado cifras que permitan contrastarlos con Amber sound en este repositorio. La comparacion con modelos de lenguaje o generativos no procede por categoria.

## Limitaciones y advertencias

- Sobreajuste al dominio de grabacion: los 780 clips de la pulsera provienen de una unica sesion y un unico lugar, por lo que el rendimiento de 0,67-0,68 probablemente no se generalice a otras salas, microfonos o condiciones de ruido.
- Clase "music" debil: solo 19 de 45 clips correctos y 20 etiquetados como "noise" en la evaluacion con el dispositivo.
- "Meeting" describe la acustica de una sala, no comprende palabras ni identifica hablantes; no debe usarse para tareas de comprension del habla.
- Vocabulario cerrado de cuatro clases: cualquier sonido fuera de esas categorias se forzara a una de ellas, con el consiguiente riesgo de etiquetas erroneas.
- Posible sesgo hacia la clase "noise": el fallo documentado antes del reentrenamiento consistia en clasificar casi todo como ruido, lo que sugiere que el modelo puede seguir siendo propenso a esa clase en entornos no vistos.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; los datos de entrenamiento publicos (AMI y MUSAN) son CC BY 4.0 y las grabaciones propias no se publican, lo que limita la reproducibilidad exacta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado documentacion sobre arquitectura ni ficha de parametros; la madurez del artefacto es baja.
- No apto para produccion en escenarios donde la clasificacion erronea tenga consecuencias criticas sin una validacion previa en el dominio de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash0306/amber-sound
- Repositorio del proyecto Amber (pulsera TinyML): https://github.com/Reaper2403/amber-tinyml-portfolio
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- MUSAN: https://www.openslr.org/17/
