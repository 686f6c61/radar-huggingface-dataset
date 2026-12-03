# moonbox-dev/voice-isolator-realtime-MLX

## Resumen

Voice Isolator (realtime) MLX es una conversión a MLX del modelo Inworld Voice Isolator (realtime) de Inworld, realizada por moonbox-dev para su ejecución nativa en Apple Silicon. Se trata de un modelo de audio-a-audio causal de 58 millones de parámetros que aísla la voz y elimina ruido, música y reverberación de audio mono a 48 kHz en tiempo real, procesando la señal a medida que llega sin necesidad de disponer del archivo completo.

El modelo resuelve el problema de la supresión de ruido y la mejora de voz en escenarios de streaming, donde la latencia es crítica: llamadas, videoconferencias, grabación en directo o pipelines de voz en producción. Al ser causal y trabajar con un look-ahead de solo dos tramas (20 ms), puede integrarse en cadenas de captura de audio en vivo con una latencia muy baja.

La relevancia de esta ficha concreta radica en que el repositorio no contiene el modelo original en PyTorch, sino cuatro builds cuantizados en MLX (bf16, fp16, 8bit y 6bit) con verificaciones numéricas explícitas frente al original (PESQ, STOI y SI-SDR), lo que permite ejecutar el pipeline completo de streaming en un Mac sin dependencia de PyTorch. El repo ocupa 0,3 GB y cada carpeta de precisión contiene el runtime MLX completo (`mlx_model.py`, `config.json` y `model.safetensors`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de audio-a-audio causal para aislamiento de voz (arquitectura interna no detallada en la información disponible) |
| Parámetros totales | 58 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de streaming; look-ahead de 2 tramas, 20 ms) |
| Tipos de cuantización | bf16, fp16, 8bit, 6bit |
| Idiomas soportados | No disponible (procesamiento de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Frecuencia de muestreo | 48 kHz, mono, full-band |
| Tamaño del repo | 0,3 GB |
| Modelo base | inworld/voice-isolator (relación: quantized) |
| Librería | MLX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de bloques, mecanismo de atención o composición del dataset de entrenamiento). Lo que sí se especifica es su carácter causal: el modelo procesa audio de 48 kHz en mono a medida que llega, manteniendo únicamente un look-ahead de dos tramas (20 ms). El model card indica que los look-ahead de 0 y 4 tramas también fueron entrenados, lo que sugiere una familia de variantes con distintos compromisos de latencia.

El repositorio de moonbox-dev no reentrena el modelo, sino que convierte los pesos de PyTorch a MLX en cuatro precisiones y verifica numéricamente cada build contra el original. La conversión incluye un runtime de un solo archivo (`mlx_model.py`) que depende únicamente de mlx y numpy, sin PyTorch. La build fp16 almacena en fp16 pero calcula en fp32, porque el cálculo en fp16 desborda. No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Aislamiento de voz: conserva la voz y elimina ruido, música y reverberación de audio mono a 48 kHz.
- Procesamiento causal en streaming: genera salida a medida que llega la señal, con look-ahead de 2 tramas (20 ms).
- Procesamiento de archivos completos: el método `isolate()` recibe una señal completa y la procesa internamente en streaming.
- Streaming por bloques: el método `stream()` con `push()` acepta piezas de audio de cualquier tamaño (por ejemplo, 1920 muestras o 40 ms) y devuelve las muestras que han quedado finalizadas.
- Full-band a 48 kHz: trabaja con el rango completo de frecuencias de la señal de 48 kHz.
- Ejecución en Apple Silicon sin PyTorch: runtime MLX de un solo archivo con dependencias mínimas (mlx y numpy).
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada distinto a voz o modos de razonamiento, ya que no es un modelo de lenguaje.

## Casos de uso

- Llamadas y videoconferencias en vivo: el modelo procesa el audio de micrófono por bloques de 20-40 ms con un look-ahead de solo 20 ms, lo que permite limpiar la voz del usuario en tiempo real antes de enviarla al codificador de la aplicación.
- Grabación de voz en directo en Mac: una aplicación de captura puede canalizar el audio del micrófono a través de `stream.push()` y escribir únicamente las muestras finalizadas, eliminando ruido de fondo y reverberación de la sala durante la grabación.
- Pipelines de voz en producción (ASR): limpiar la señal antes de enviarla a un sistema de reconocimiento de voz reduce errores en entornos ruidosos; la naturaleza causal y el bajo look-ahead permiten encadenarlo con ASR en streaming.
- Herramientas de creación de contenido en Apple Silicon: podcasters y creadores pueden limpiar pistas de voz grabadas en condiciones no ideales usando `isolate()` sobre el archivo completo, sin depender de servicios en la nube.
- Prototipado e investigación en mejora de voz: las cuatro precisiones con métricas verificadas (PESQ, STOI, SI-SDR) permiten estudiar el impacto de la cuantización en la calidad de la separación sin reentrenar el modelo.
- Aplicaciones de comunicación en tiempo real de baja latencia: al ser causal y con look-ahead de 20 ms, es adecuado para integrarse en clientes de VoIP o chats de voz donde no se puede acumular audio antes de procesar.
- Preprocesado en dispositivos con recursos limitados: la build de 6bit ocupa 50,1 MB y la de 8bit 64,2 MB, lo que facilita su inclusión en aplicaciones de escritorio para Mac con requisitos de memoria moderados.

## Benchmarks y rendimiento

El model card proporciona métricas de fidelidad de cada build MLX frente al modelo original en PyTorch sobre las mismas entradas, además de las métricas absolutas de calidad:

| Precisión | PESQ | STOI | SI-SDR | Distancia al original |
|---|---|---|---|---|
| bf16 | 2,929 | 0,9329 | 19,89 dB | 54,6 dB (peor archivo 34,8 dB) |
| fp16 (almacenamiento fp16, cálculo fp32) | 2,909 | 0,9318 | 19,90 dB | 85,1 dB (peor 74,0 dB) |
| 8bit | 2,934 | 0,9329 | 19,89 dB | 51,2 dB (peor 42,9 dB); vía `push()` en piezas de 20 ms: 51,4 dB (peor 43,0 dB) |
| 6bit | 2,951 | 0,9333 | 19,88 dB | 43,8 dB (peor 30,1 dB) |
| Original (PyTorch) | 2,909 | 0,9318 | 19,90 dB | — |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de aislamiento de voz.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entre 50,1 MB (6bit) y 117,2 MB (fp16) solo para los pesos; el consumo total del proceso incluye el runtime MLX y los búferes de audio.
- Hardware objetivo: Apple Silicon (Mac con chip M1 o posterior), ya que el repositorio usa MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el repositorio está construido específicamente para MLX en Apple Silicon.
- Cabe en cualquier Mac con Apple Silicon; el tamaño reducido de los pesos hace que la elección de precisión dependa más de la fidelidad deseada que de la memoria.
- Despliegue: runtime propio `mlx_model.py` con dependencias mlx y numpy; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: look-ahead de 2 tramas (20 ms); el model card ejemplifica el streaming con piezas de 1920 muestras (40 ms). No se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, las cuatro precisiones del propio repositorio se comparan entre sí en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo audio mono a 48 kHz: la entrada debe ser mono y muestreada a 48 kHz; no se documenta soporte para estéreo u otras frecuencias.
- Modelo de audio, no de lenguaje: no genera texto, no soporta tool calling ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Dependencia de Apple Silicon: el repositorio está construido para MLX y no es portable directamente a CUDA u otras plataformas sin conversión.
- fp16 requiere cálculo en fp32: el cálculo en fp16 desborda, por lo que la build fp16 no ofrece la reducción de cómputo que cabría esperar.
- Métricas de fidelidad, no de calidad absoluta: las distancias al original (43,8-85,1 dB) miden la proximidad al modelo PyTorch, no la calidad de la separación en dominios distintos a los evaluados.
- Sin información sobre sesgos, dominios de entrenamiento ni robustez ante tipos de ruido no vistos; no se puede garantizar el comportamiento fuera de las condiciones evaluadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base inworld/voice-isolator, ya que este repositorio solo redistribuye pesos convertidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/voice-isolator-realtime-MLX
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Configuración bf16: https://huggingface.co/moonbox-dev/voice-isolator-realtime-MLX/blob/main/bf16/config.json
- Runtime MLX bf16: https://huggingface.co/moonbox-dev/voice-isolator-realtime-MLX/blob/main/bf16/mlx_model.py
- Pesos bf16: https://huggingface.co/moonbox-dev/voice-isolator-realtime-MLX/blob/main/bf16/model.safetensors
