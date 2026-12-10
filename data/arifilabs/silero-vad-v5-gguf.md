# ArifiLabs/Silero-VAD-v5-GGUF

## Resumen

Silero VAD v5 (GGUF) es una conversión al formato GGUF del detector de actividad de voz Silero VAD v5, desarrollado originalmente por Silero (snakers4) y empaquetado por Arifi Labs para su motor de voz nativo en C++20, llama-voice.cpp. No se trata de un modelo de lenguaje, sino de un clasificador binario de voz que procesa tramas de audio de 32 ms a 16 kHz (o 8 kHz) y determina si contienen habla humana. Su relevancia radica en que permite eliminar dependencias de ONNX Runtime y PyTorch, ejecutándose íntegramente sobre ggml en CPU con un coste inferior a 0,2 ms por trama y 0 MiB de VRAM.

El modelo resuelve el problema del endpointing en asistentes de voz: detectar cuándo el usuario ha terminado de hablar para cerrar el turno conversacional. La integración con llama-voice.cpp habilita un mecanismo de "Smart EOS" de 420 ms sensible a la puntuación y un sistema de barge-in full-duplex con estilos configurables (Patient, Balanced, Assertive) y reproducción de audio sin cortes mediante FIFO.

Con apenas 309.633 parámetros y 1,2 MiB de pesos, es un componente de infraestructura de latencia ultrabaja pensado para despliegues locales de voz en tiempo real, no para generación de texto. Su licencia MIT y su naturaleza determinista lo hacen adecuado para integrarse en pipelines de voz en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de voz (VAD) sobre ggml; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 309.633 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa tramas de audio de 32 ms (ventana deslizante) |
| Tipos de cuantizacion | F32/F16 (fichero unico `silero-vad-v5.gguf`) |
| Idiomas soportados | Ingles (etiqueta de idioma `en`); la deteccion de voz es en gran medida independiente del idioma |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano de pesos | 1,2 MiB |
| Frecuencia de muestreo | 16 kHz y 8 kHz |
| Latencia por trama | < 0,2 ms por trama de 32 ms en CPU pura |
| VRAM requerida | 0 MiB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal de Silero VAD v5; se sabe que es un detector neuronal de voz empaquetado en un unico fichero GGUF con precision F32/F16 y que opera sobre tramas de audio de 32 ms a 16 kHz u 8 kHz. La conversión a ggml la realiza Arifi Labs para su motor llama-voice.cpp, eliminando las dependencias de ONNX Runtime y PyTorch del modelo original.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens o muestras de audio empleadas, ni sobre si se aplicaron tecnicas de ajuste fino o RLHF. El modelo upstream es snakers4/silero-vad, cuya documentacion original no se incluye en la informacion proporcionada. La innovacion principal del empaquetado es la integracion de un controlador de turnos ("turn controller") que combina la deteccion de voz con un mecanismo Smart EOS de 420 ms y gestion de barge-in full-duplex con estilos de comportamiento.

## Capacidades

- Deteccion de actividad de voz (VAD) binaria sobre tramas de 32 ms a 16 kHz y 8 kHz.
- Endpointing de turno conversacional mediante "Smart EOS" de 420 ms sensible a la puntuacion.
- Barge-in full-duplex con tres estilos configurables: Patient, Balanced y Assertive.
- Reproduccion de audio con replay FIFO sin cortes (zero-clip).
- Ejecucion en CPU pura con ggml, sin ONNX Runtime ni PyTorch.
- Inferencia en tiempo real con latencia inferior a 0,2 ms por trama.
- Integracion nativa con llama-voice.cpp mediante CLI y servidor HTTP.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo; es exclusivamente un detector de voz.

## Casos de uso

- Asistentes de voz locales en tiempo real: el detector identifica el inicio y el fin del habla del usuario para cerrar el turno con el Smart EOS de 420 ms, sin depender de servicios en la nube ni de frameworks de inferencia pesados.
- Barge-in en sistemas de voz full-duplex: permite que el usuario interrumpa al asistente mientras habla, con estilos Patient, Balanced o Assertive segun la agresividad deseada en la deteccion de interrupciones.
- Puerta de activacion (wake gate) en pipelines de ASR: filtra tramas sin voz antes de enviarlas al reconocedor, reduciendo coste computacional y falsos positivos en transcripcion.
- Telefonia y VoIP: al soportar 8 kHz ademas de 16 kHz, puede procesar audio telefonico para detectar silencio, turnos y actividad en centralitas o grabaciones.
- Domotica y Smart Home: integrado en el bundle llama-voice-gguf de Arifi Labs para asistentes de voz embebidos en dispositivos con recursos limitados y sin GPU.
- Monitorizacion de calidad de audio y analitica de llamadas: segmentacion de conversaciones por actividad de voz para calcular tiempos de habla, silencios y solapamientos.
- Sistemas de subtitulado o transcripcion en directo: deteccion de segmentos con habla para trocear el audio antes de pasarlo a un modelo ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es la latencia de inferencia: menos de 0,2 ms por trama de 32 ms en CPU pura, con 0 MiB de VRAM.

## Requisitos de hardware

- VRAM: 0 MiB; el modelo se ejecuta integramente en CPU.
- GPU: no requiere GPU; funciona en cualquier CPU x86 o ARM compatible con ggml.
- Cabe en cualquier GPU consumer, aunque no la necesita; tambien cabe en dispositivos embebidos y SBC.
- Memoria RAM: el fichero de pesos ocupa 1,2 MiB, por lo que el consumo de memoria es minimo.
- Despliegue: llama-voice.cpp mediante `llama-voice-cli` y `llama-voice-server` (puerto por defecto 10208 en el ejemplo de la model card); no se documentan otros runners como vLLM, llama.cpp estandar, Ollama o TGI para este fichero.
- Latencia: inferior a 0,2 ms por trama de 32 ms en CPU; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Silero VAD v5 (GGUF, ArifiLabs) | 309.633 | 16 kHz / 8 kHz, tramas de 32 ms | GGUF (ggml) | MIT | Conversion nativa C++ para llama-voice.cpp, 0 VRAM |
| snakers4/silero-vad (upstream) | No disponible | 16 kHz / 8 kHz | PyTorch / ONNX | MIT | Modelo original; requiere PyTorch u ONNX Runtime |
| WebRTC VAD | No disponible (algoritmo) | 8/16/32/48 kHz | Codigo C | BSD | VAD clasico basado en energia/GMM, sin red neuronal |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un detector de voz, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La etiqueta de idioma es `en`; aunque la deteccion de voz suele ser relativamente independiente del idioma, no se garantiza un rendimiento equivalente en otras lenguas.
- No se han publicado datos sobre sesgos, robustez frente a ruido, acentos o audio de baja calidad.
- Riesgo de falsos positivos y negativos inherente a cualquier VAD; el umbral y el estilo de barge-in deben calibrarse por aplicacion.
- Dependencia del ecosistema llama-voice.cpp de Arifi Labs; no se documenta compatibilidad con otros runners GGUF.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Licencia MIT permisiva para uso comercial, heredada del modelo upstream; conviene verificar los terminos del proyecto snakers4/silero-vad.
- El SHA-256 del fichero solo se publica parcialmente (primeros 16 caracteres), lo que dificulta la verificacion integra de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Bundle Smart Home: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Modelo upstream Silero VAD: https://github.com/snakers4/silero-vad
