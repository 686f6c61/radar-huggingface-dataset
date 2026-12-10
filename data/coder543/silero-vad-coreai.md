# coder543/silero-vad-coreai

## Resumen

Silero VAD para Glade es una conversión del detector de actividad de voz (VAD) oficial de Silero a las APIs de Apple Core AI, empaquetada por el usuario coder543 bajo el identificador `coder543/silero-vad-coreai`. No se trata de un modelo de lenguaje, sino de un modelo recurrente pequeño (LSTM) especializado en determinar, fotograma a fotograma, si un fragmento de audio de 16 kHz contiene voz. El repositorio contiene los pesos convertidos y la configuración de ejecución necesaria para integrarlo en la librería Glade sobre macOS 27 e iOS 27.

La relevancia de esta ficha es acotada: el modelo original de Silero es un estándar de facto en detección de voz por su tamaño reducido y su baja latencia, y esta conversión permite ejecutarlo con aceleración nativa en Apple Silicon mediante Core AI. El bundle agrupa ocho fotogramas consecutivos de 32 ms (256 ms por llamada) y conserva el estado LSTM de 128 dimensiones y el contexto de audio de 64 muestras entre llamadas, con todos los tensores en FP16.

El autor publica mediciones de conversión y de rendimiento, no de precisión de detección: en un MacBook Air M3 la especialización CPU-only tardó 0,10 s, y en un MacBook Pro M5 Max el procesamiento de una grabación completa de 1.095,3 segundos alcanzó 0,618 s (1.773,3× RTFx). El modelo se distribuye con licencia MIT, heredada del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM recurrente (modelo VAD de Silero, 16 kHz) convertido a Apple Core AI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 ms por llamada (8 fotogramas de 32 ms); estado LSTM de 128 dimensiones y contexto de audio de 64 muestras persistente entre llamadas |
| Tipos de cuantizacion | FP16 (todos los tensores del bundle); el checkpoint original de referencia es FP32 JIT |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | assets y configuracion para Core AI / Glade (sin assets compilados AOT incluidos); `metadata.json` define convenciones de batch y estado |

## Arquitectura y entrenamiento

El modelo subyacente es el VAD oficial de Silero para audio de 16 kHz, una red recurrente basada en LSTM que clasifica ventanas de audio en voz o no voz. Esta conversión no reentrena el modelo: toma los pesos del `silero_vad.jit` oficial (revisión `5cd7945676eb32225748052e2e6a0580e4686a08` del repositorio `snakers4/silero-vad`) y los adapta a las APIs de Apple Core AI. La interfaz de inferencia trabaja con tensores de entrada de forma `[8, 1, 1, 576]`, donde cada fotograma incluye las 64 muestras de contexto previo y las 512 muestras actuales, y con estados `h` y `c` de forma `[1, 128, 1, 1]`. Las salidas son `probability`, `next_h` y `next_c`.

La innovación técnica del bundle es el batching de ocho fotogramas consecutivos (256 ms) manteniendo la recurrencia entre llamadas: el estado debe inicializarse a cero al comenzar una grabación, no resetearse entre actualizaciones, y los lotes incompletos deben bufferizarse hasta disponer de más audio, aplicando zero-padding solo al lote final y descartando las probabilidades correspondientes al padding. El autor recomienda especialización CPU-only para este modelo recurrente pequeño. No se dispone de información sobre el dataset de entrenamiento original en la documentación proporcionada.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio de 16 kHz, fotograma a fotograma, con probabilidad de voz como salida.
- Procesamiento por lotes de 256 ms (ocho fotogramas de 32 ms) con estado recurrente persistente entre llamadas.
- Mantenimiento de contexto de audio de 64 muestras entre actualizaciones, lo que evita discontinuidades en los bordes de los lotes.
- Ejecución CPU-only en Apple Silicon mediante Core AI, con especialización nativa para macOS 27 e iOS 27.
- Integración con la librería Glade y su harness de benchmark nativo (`vad-coreai-bench`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un componente de preprocesado de audio.
- Capacidades multilingües: no aplica; la detección de voz no depende del idioma.

## Casos de uso

- Segmentación de audio en pipelines de ASR: el modelo permite recortar silencios y ruido antes de enviar audio a un motor de reconocimiento de voz, reduciendo el cómputo y el coste por minuto procesado gracias a su procesamiento a 1.773× RTFx en M5 Max.
- Detección de turnos en asistentes de voz: integrado en una app iOS o macOS, el VAD identifica cuándo el usuario empieza y termina de hablar, habilitando la interrupción (barge-in) en conversaciones con el asistente.
- Filtrado de llamadas y reuniones: en herramientas de transcripción, el modelo descarta tramos sin voz de grabaciones largas, como demuestra el procesamiento de la grabación JFK de 1.095 segundos en 0,618 s.
- Activación de micrófono con bajo consumo: al ejecutarse CPU-only con un modelo recurrente pequeño, es adecuado para mantener una escucha continua en segundo plano en dispositivos Apple sin agotar la batería.
- Moderación y análisis de contenido de audio: detección de presencia de voz en flujos subidos por usuarios para decidir si requieren transcripción, revisión humana o almacenamiento.
- Telemetría de calidad de llamadas: medir proporción de voz frente a silencio y ruido en llamadas VoIP para generar métricas de participación y detectar problemas de audio.
- Preprocesado en dispositivos edge: al no requerir GPU, puede desplegarse en el propio dispositivo antes de cualquier envío a la nube, preservando la privacidad del audio.

## Benchmarks y rendimiento

Los datos publicados por el autor son verificaciones de conversión y de rendimiento, no benchmarks de precisión de detección de voz.

| Metrica | Entorno | Resultado |
|---|---|---|
| Tiempo de especializacion CPU-only | MacBook Air M3 | 0,10 s |
| Procesamiento de 688 fotogramas (22,0 s de audio con silencio y ruido) | MacBook Air M3 | 0,024 s (excluye preparacion y E/S) |
| Error medio de probabilidad frente al checkpoint FP32 JIT oficial | MacBook Air M3 | 0,00081 |
| Error maximo de probabilidad frente al checkpoint FP32 JIT oficial | MacBook Air M3 | 0,01681 |
| Decisiones distintas al umbral 0,5 | MacBook Air M3 | 0 |
| Procesamiento de grabacion JFK completa (1.095,3 s) | MacBook Pro M5 Max (18 CPU, 40 GPU, 64 GB), macOS 27.2.1 | 0,618 s (1.773,3× RTFx) |

El benchmark de M5 Max se ejecutó con el harness nativo Release `vad-coreai-bench`, con tres pasadas medidas tras un calentamiento completo, en modo CPU-only y preservando el estado recurrente entre fragmentos de un segundo. El cronómetro incluye inferencia, copias en host y agregación de probabilidades; excluye carga, reset, calentamiento, lectura de audio y escritura de salida.

## Requisitos de hardware

- VRAM: no aplica; la especialización recomendada es CPU-only.
- GPU recomendadas: ninguna; el autor indica explícitamente CPU-only para este modelo recurrente pequeño.
- CPU: Apple Silicon. Las mediciones publicadas corresponden a M3 (MacBook Air) y M5 Max (MacBook Pro, 18 núcleos de CPU, 40 de GPU, 64 GB).
- ¿Cabe en GPU consumer? No aplica; no requiere GPU. El modelo es lo bastante pequeño para ejecutarse en CPU en dispositivos Apple.
- Sistema operativo: macOS 27 e iOS 27 (APIs de Apple Core AI).
- Opciones de despliegue: librería Glade con Core AI; harness `vad-coreai-bench` para benchmarking. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 0,618 s para 1.095,3 s de audio en M5 Max (1.773,3× RTFx); 0,024 s para 22,0 s de audio en M3, excluyendo preparación y E/S.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto por llamada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| coder543/silero-vad-coreai | LSTM VAD convertido a Core AI | 256 ms (8 fotogramas de 32 ms) | MIT | Hugging Face, formato Core AI/Glade | Mediciones de conversion y throughput publicadas; sin benchmark de precision propio |
| Silero VAD oficial (`snakers4/silero-vad`) | LSTM VAD en PyTorch/JIT | 32 ms por fotograma (procesamiento por ventanas) | MIT | GitHub y PyTorch Hub | Referencia FP32 usada para validar esta conversion; error medio 0,00081 |
| WebRTC VAD | Algoritmo GMM | 10, 20 o 30 ms | BSD | Incluido en WebRTC | No disponible en la informacion proporcionada para comparacion cuantitativa |

No se dispone de datos de benchmarks de precisión que permitan una comparación cuantitativa con alternativas como WebRTC VAD o modelos VAD neuronales de otros proveedores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código y no soporta tool calling ni agentes.
- Las cifras publicadas son verificaciones de conversión y rendimiento, no un estudio de precisión de detección de voz; el autor lo advierte explícitamente.
- El error máximo de probabilidad frente al checkpoint FP32 es de 0,01681, por lo que pueden existir diferencias puntuales en los valores de salida, aunque en la prueba no cambió ninguna decisión al umbral 0,5.
- Requiere gestión correcta del estado: inicializar `h`, `c` y contexto a cero al empezar una grabación, no resetear entre actualizaciones, bufferizar lotes incompletos y descartar las probabilidades del padding final. Un uso incorrecto degrada la detección.
- Dependencia de plataforma: macOS 27 e iOS 27 con Apple Core AI; no es portable a otros entornos sin reconversión.
- No se incluyen assets compilados ahead-of-time; el despliegue requiere el proceso de especialización de Core AI.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento original ni comportamiento en idiomas o acentos concretos.
- La licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright original del proyecto Silero.
- El repositorio tiene un tamaño de 0,0 GB y un número muy bajo de descargas (7) y likes (0); es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/silero-vad-coreai
- Repositorio original de Silero VAD: https://github.com/snakers4/silero-vad
- Revisión concreta del código fuente: https://github.com/snakers4/silero-vad/tree/5cd7945676eb32225748052e2e6a0580e4686a08
