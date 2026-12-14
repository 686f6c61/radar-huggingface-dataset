# Maximilian228/Geode-STT-silero-vad

## Resumen

Geode-STT-silero-vad es un paquete de deteccion de actividad de voz (VAD) empaquetado por Maximilian228 para su uso dentro de la aplicacion Android Geode, una app de reconocimiento de voz que funciona de forma local y sin conexion. No se trata de un modelo entrenado por el autor, sino de una redistribucion del fichero `silero_vad.onnx` de Silero, convertido al formato de sherpa-onnx y publicado sin modificaciones respecto al original.

El modelo resuelve un problema concreto: segmentar el flujo de audio continuo en fragmentos de habla delimitados por pausas, de modo que un reconocedor de voz posterior solo procese las regiones con voz y no el silencio o el ruido de fondo. Es la pieza previa al reconocimiento en el modo "manos libres" de Geode, disponible a partir de la version 0.10.11.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue (un fichero ONNX de un VAD ampliamente conocido) con licencia MIT, pensado para inferencia en dispositivo. El autor reporta mediciones en un telefono Redmi, con un pico de memoria de 62 MB para el CLI completo de sherpa-onnx y un tiempo de 0,60 s para procesar un clip de 30 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAD neuronal (modelo Silero VAD, fichero ONNX de sherpa-onnx) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa ventanas de audio; no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (unico fichero publicado); el autor indica que fp32 es mas rapido que int8 en su dispositivo |
| Idiomas soportados | independiente del idioma (VAD acustico, marcado como "*" en la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`silero_vad.onnx`) |

## Arquitectura y entrenamiento

El fichero es el modelo Silero VAD distribuido por el equipo de Silero y reutilizado tal cual por sherpa-onnx. La model card no aporta detalles sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento; unicamente indica que la conversion consiste en el fichero propio de sherpa-onnx sin cambios. Se trata, por tanto, de un VAD neuronal que clasifica tramos de audio como voz o no voz, no de un transformer generativo.

La unica innovacion reseñable en este empaquetado es la decision de mantener la precision fp32 en lugar de int8: el autor mide 0,60 s frente a 0,92 s para un clip de 30 s en un Redmi, es decir, fp32 resulta aproximadamente un 35 % mas rapido en ese hardware. No se documentan datos de entrenamiento, composicion del dataset ni tecnicas de ajuste.

## Capacidades

- Deteccion de actividad de voz: clasifica segmentos de audio como habla o silencio/ruido.
- Segmentacion por pausas: corta cada enunciado en el silencio posterior, habilitando el modo manos libres.
- Independencia de idioma: al ser un detector acustico, no depende de la lengua hablada.
- Ejecucion local y offline: todo el procesamiento ocurre en el dispositivo.
- Integracion con sherpa-onnx: se usa como etapa previa a un reconocedor ASR del mismo ecosistema.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking; no es un modelo de lenguaje.

## Casos de uso

- Reconocimiento de voz manos libres en Android: el VAD detecta el final de cada frase y dispara el reconocimiento solo cuando hay habla, reduciendo consumo y falsos positivos. Es el caso para el que se creo el paquete dentro de Geode.
- Dictado por voz en aplicaciones moviles: integrado en un pipeline sherpa-onnx, filtra el silencio antes del ASR y evita transcripciones vacias o ruido transcrito.
- Ahorro energetico en dispositivos con bateria limitada: al no procesar audio sin voz con el reconocedor, se reduce el tiempo de CPU dedicado a inferencia ASR.
- Transcripcion de reuniones o notas de voz: la segmentacion por pausas facilita dividir grabaciones largas en enunciados manejables antes de transcribir.
- Asistentes por voz siempre activos: el VAD actua como puerta de bajo coste que solo despierta al reconocedor cuando hay actividad vocal.
- Preprocesado en pipelines de audio offline: util para limpiar y trocear corpus de audio antes de tareas de ASR o diarizacion en entornos sin conexion.

## Benchmarks y rendimiento

La model card incluye una tabla de error FLEURS por idioma, pero aparece vacia (sin filas de datos), por lo que no hay resultados de benchmarks publicados en la informacion disponible.

Las unicas metricas reportadas son de despliegue en un telefono Redmi:

| Metrica | Valor |
|---|---|
| Pico de memoria del CLI sherpa-onnx-vad (runtime incluido) | 62 MB |
| Tiempo de procesamiento de un clip de 30 s | 0,60 s (fp32) frente a 0,92 s (int8) |
| Memoria anadida al proceso del reconocedor dentro de la app | ~5 MB |
| Tiempo de carga | no disponible |
| RTF para clip de 10 s | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta pensado para CPU en dispositivos moviles. El CLI completo con runtime pico 62 MB de RSS en un Redmi.
- GPU recomendadas: no disponibles; el caso de uso es inferencia en CPU de telefono.
- Cabe en cualquier dispositivo consumer: si, incluidos telefonos de gama media; el modelo anade unos 5 MB al proceso del reconocedor.
- Opciones de despliegue: sherpa-onnx (CLI y libreria), con el fichero `silero_vad.onnx`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAD.
- Latencia y throughput: 0,60 s para 30 s de audio en un Redmi con fp32; no se publican mas cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto / alcance | Notas |
|---|---|---|---|---|---|
| Geode-STT-silero-vad (este) | VAD | MIT | ONNX (sherpa-onnx) | Ventanas de audio | Redistribucion de Silero VAD; fp32; ~62 MB pico en CLI |
| Silero VAD (original) | VAD | MIT | PyTorch / ONNX | Ventanas de audio | Fuente del fichero; misma funcionalidad |
| WebRTC VAD | VAD clasico | BSD | Codigo nativo | Tramas de audio | No neuronal; menor robustez ante ruido, no comparable en precision |
| Modelos VAD de sherpa-onnx | VAD | segun modelo | ONNX | Ventanas de audio | Mismo runtime; alternativa directa de despliegue |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas; solo detecta voz.
- La tabla de error FLEURS de la model card esta vacia, de modo que no hay evidencia publicada de precision por idioma.
- Las mediciones de rendimiento proceden de un unico dispositivo (Redmi) y no son necesariamente extrapolables.
- Riesgo de falsos positivos y negativos inherente a cualquier VAD: musica, ruido de fondo o respiraciones pueden clasificarse como voz, y habla muy baja puede perderse.
- No se documentan sesgos acusticos especificos, pero al ser un modelo de Silero sin ajuste adicional, hereda las caracteristicas del original.
- Licencia MIT: permite uso comercial y modificacion con atribucion; debe conservarse el aviso de copyright de Silero.
- El repositorio muestra 0 descargas y 0 likes, y el tamano reportado es 0.0 GB; conviene verificar la integridad del fichero antes de usarlo en produccion.
- La fecha de creacion indicada (2026-11-21) es posterior a la actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-silero-vad
- Silero VAD (fuente original): https://github.com/snakers4/silero-vad
- Aplicacion Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- sherpa-onnx: no disponible en la informacion proporcionada.
