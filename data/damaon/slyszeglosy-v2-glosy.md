# Damaon/slyszeglosy-v2-glosy

## Resumen

słyszę głosy V2: głosy es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por Damaon. Se trata de un ajuste fino (fine-tuning) del modelo base słyszę głosy V2, del que hereda la arquitectura y el pipeline de inferencia, pero que añade diez voces femeninas distintas entrenadas a partir de grabaciones de Mozilla Common Voice 27.0 en polaco.

El modelo resuelve la necesidad de disponer de múltiples voces sintéticas en polaco con un peso muy reducido: 4 536 523 parámetros y un fichero ONNX de 22,4 MB en float32. Mantiene la misma interfaz de entrada que la versión base (texto fonemizado mediante la librería `wymowa`), de modo que cualquier integración existente para V2 puede reutilizarse cambiando únicamente el índice de voz.

Es relevante porque ofrece una alternativa ligera, con licencia Apache-2.0 (uso comercial permitido) y exportación ONNX lista para producción, para aplicaciones de TTS en polaco que necesiten varias voces sin depender de modelos de cientos de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador fuente-filtro (source-filter), con enkoder de texto, predictor de longitud de fonemas, decodificador de prosodia y acústica y generador de onda |
| Parametros totales | 4 536 523 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la entrada es texto fonemizado, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache-2.0 (pesos y código) |
| Formato de pesos | PyTorch (.pt, float32) y ONNX (opset 17, float32) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de generador fuente-filtro con un enkoder de texto y un predictor de longitud de fonemas congelados respecto al modelo base V2. Sobre esa base se entrenaron el decodificador de prosodia y acústica, el generador de onda y los vectores de voz. Cada voz dispone de su propio vector de hablante mientras el decodificador es compartido, lo que permite que voces con pocos minutos de grabación suenen razonables y que las voces con más datos ayuden al modelo a aprender palabras y transiciones de fonemas.

El ajuste fino se realizó sin entrenamiento desde cero, partiendo de los pesos de słyszę glosy V2. Los datos de entrenamiento consisten en 7 409 grabaciones (aproximadamente 8,3 horas) de 11 hablantes femeninas procedentes de Common Voice 27.0 en polaco. El entrenamiento se llevó a cabo en una única GPU A100 (Colab) en dos fases: 6 000 pasos para un primer run con 7 voces y 30 000 pasos para un segundo run con 11 voces. Las funciones de pérdida fueron pérdidas espectrales multirresolución y una pérdida adversaria, las mismas que en V2. Tres de las voces (`daria`, `ewa`, `gosia`) se grabaron en banda estrecha (8–11 kHz).

## Capacidades

- Síntesis de voz en polaco a partir de texto, con salida de audio mono a 24 kHz.
- Diez voces femeninas seleccionables por índice o nombre: `agata`, `bogna`, `celina`, `daria`, `ewa`, `fela`, `gosia`, `zosia`, `iza`, `jola` (índices 0–9).
- Control de velocidad mediante el parámetro `speed`.
- Control de tono mediante `pitch_shift` y `pitch_range`.
- Entrada de texto mediante fichero (`--text-file`) además de texto directo.
- Conversión de texto a fonemas mediante la librería `wymowa`, con diccionario de fonemas y huella del front-end (`frontend_fingerprint`) compartidos con V2.
- Inferencia en PyTorch y en ONNX Runtime, con la misma firma de entradas que el modelo base.
- No soporta tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente TTS.

## Casos de uso

- Locución de avisos y anuncios en polaco: el modelo puede generar mensajes hablados como avisos de reunión, horarios o recordatorios utilizando cualquiera de las diez voces, con control de velocidad para adaptar la locución a la duración disponible.
- Sistemas de megafonía y atención telefónica automatizada: al ser un modelo de 4,5 millones de parámetros con exportación ONNX, puede desplegarse en entornos con recursos limitados para generar respuestas habladas en polaco con voz consistente por canal o departamento.
- Accesibilidad y lectura de contenido: conversión de texto a voz para lectores de pantalla o lectura de artículos, con la posibilidad de elegir entre diez timbres distintos según preferencia del usuario.
- Asistentes de voz embebidos: el tamaño reducido del fichero ONNX (22,4 MB) permite integrar el modelo en dispositivos con poca memoria o en aplicaciones de escritorio que necesiten síntesis local sin conexión.
- Generación de audiolibros y pódcast sintéticos: el control de tono (`pitch_shift`, `pitch_range`) y velocidad permite ajustar la locución, y las diez voces facilitan la producción de contenido con varios personajes o narradores.
- Pruebas y prototipado de interfaces conversacionales: al compartir el front-end con V2, un equipo que ya use el modelo base puede evaluar diez voces distintas cambiando solo el índice de voz, sin modificar el pipeline de fonemización.
- Dooblaje o locución de material formativo en polaco: la licencia Apache-2.0 permite su uso comercial en cursos, tutoriales o vídeos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,5 millones de parámetros en float32 (18,2 MB en PyTorch, 22,4 MB en ONNX) el modelo cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una A100, pero la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en equipos sin GPU mediante ejecución en CPU.
- Opciones de despliegue: PyTorch (paquete `tiny_voca` del repositorio del autor) y ONNX Runtime (opset 17). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos TTS en polaco en la informacion proporcionada. Como referencia estructural, el modelo base del que deriva (słyszę glosy V2, de Damaon) comparte arquitectura, tamaño (4,5 millones de parámetros) y fichero ONNX, diferenciándose únicamente en que V2 ofrece una voz masculina (`MC`) frente a las diez voces femeninas de esta variante.

| Modelo | Parametros | Voces | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| słyszę głosy V2: głosy | 4 536 523 | 10 femeninas | No disponible | Apache-2.0 | PyTorch, ONNX |
| słyszę głosy V2 (base) | 4 536 523 | 1 masculina (`MC`) | No disponible | Apache-2.0 | PyTorch, ONNX |
| Otros modelos TTS en polaco | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta polaco; no se documenta soporte multilingüe.
- Los nombres de las voces son convencionales y no corresponden a las personas que grabaron los datos.
- Tres voces (`daria`, `ewa`, `gosia`) proceden de grabaciones en banda estrecha (8–11 kHz), lo que puede afectar a su calidad respecto a las demás.
- El modelo se entrenó con datos de Common Voice, por lo que puede heredar sesgos de pronunciación, acento o vocabulario del corpus.
- No se han publicado evaluaciones formales (MOS, benchmarks) que permitan valorar la calidad subjetiva o comparar con alternativas.
- La salida es audio mono a 24 kHz; no se documenta soporte de otros formatos o frecuencias de muestreo.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` del repositorio para conocer las atribuciones exigidas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio se indica como 0.0 GB en los metadatos de Hugging Face, lo que puede reflejar un cálculo incompleto de la plataforma y no el tamaño real de los ficheros descritos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Damaon/slyszeglosy-v2-glosy
- Modelo base (słyszę głosy V2): https://huggingface.co/Damaon/slyszeglosy-v2
- Repositorio de código: https://github.com/damaon/slyszeglosy
- Muestras de audio: https://huggingface.co/Damaon/slyszeglosy-v2-glosy/resolve/main/samples/
