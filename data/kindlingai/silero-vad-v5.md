# kindlingai/silero-vad-v5

## Resumen

Silero VAD v5 es un detector de actividad de voz (voice activity detection, VAD) de proposito especifico, no un modelo de lenguaje. Esta ficha corresponde a una conversion a formato safetensors de los pesos de 16 kHz del release `v5.1.2` del proyecto original `snakers4/silero-vad`, publicada por el usuario `kindlingai`. El modelo original lo desarrolla el equipo de Silero; esta publicacion concreta solo reformatea los pesos sin modificar la arquitectura ni los valores numericos.

El modelo resuelve un problema acotado y bien definido: determinar, en flujos de audio PCM mono a 16 kHz, que fragmentos de 32 ms contienen voz humana y cuales son silencio o ruido. Con 309.633 parametros en `float32` (1,24 MB), es un modelo extremadamente ligero disenado para ejecutarse en tiempo real incluso en CPU, lo que lo hace util como etapa de preprocesado en pipelines de reconocimiento de voz, diarizacion o asistentes de voz.

Su relevancia practica no viene de capacidades generativas (no las tiene), sino de su bajo coste computacional y de que la conversion a safetensors permite cargarlo con librerias modernas de tensores sin depender de TorchScript. La licencia MIT del proyecto original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1D (4 bloques Conv1d) + STFT + LSTMCell + proyeccion Conv1d 1x1 |
| Parametros totales | 309.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa chunks de 512 muestras (32 ms) con contexto rodante de 64 muestras |
| Tipos de cuantizacion | no disponible (pesos publicados en `float32`) |
| Idiomas soportados | no disponible (deteccion de voz, independiente del idioma en teoria) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 15 tensores `float32`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de senal clasico optimizado para latencia baja. La entrada es PCM mono a 16 kHz en `float32` dentro de `[-1.0, 1.0]`. El frontend calcula una STFT de 256 puntos con `hop=128` y relleno por reflexion a la derecha de 64 muestras, produciendo magnitudes de forma `[129, 4]`. Sobre esas magnitudes se aplican cuatro bloques `Conv1d` con canales `129 -> 128 -> 64 -> 64 -> 128`, `kernel_size=3`, strides `[1, 2, 2, 1]` y activacion ReLU.

La cabeza de secuencia es una `LSTMCell` de una capa con `hidden_size=128`, seguida de ReLU, una proyeccion `Conv1d` de kernel 1x1 y una sigmoide que devuelve la probabilidad de voz en `[0, 1]`. El modelo procesa chunks de 512 muestras (32 ms) manteniendo un contexto rodante de 64 muestras, lo que le permite estimar la probabilidad de voz de forma incremental y con estado.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens (no aplica, es audio), la composicion de los datos ni si hubo etapas de ajuste fino con RLHF o DPO. La model card solo documenta la conversion: los 15 tensores se preservan literalmente desde `silero_vad.jit` (rama de 16 kHz) y se incluyen sumas SHA-256 para verificar integridad.

## Capacidades

- Deteccion de actividad de voz binaria/probabilistica por chunk de 32 ms en audio mono a 16 kHz.
- Salida de probabilidad continua en `[0, 1]`, apta para umbralizar y para suavizado temporal.
- Procesamiento incremental con estado (contexto rodante de 64 muestras), adecuado para streaming.
- Ejecucion en tiempo real en CPU por su tamano (309.633 parametros, 1,24 MB).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio generativo.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo multilingue en el sentido linguistico; la deteccion de voz no depende del idioma, pero no se documenta evaluacion por idioma.
- No dispone de modo thinking ni capacidades especiales mas alla del VAD.

## Casos de uso

- Preprocesado de ASR en streaming: colocar el VAD delante de un reconocedor para enviar solo fragmentos con voz, reduciendo coste y latencia en transcripcion de reuniones o llamadas.
- Deteccion de turnos en asistentes de voz: usar la probabilidad por chunk para decidir cuando el usuario ha empezado o dejado de hablar y activar el reconocimiento.
- Filtrado de silencio en grabaciones largas: eliminar segmentos sin voz antes de archivar o procesar audio, reduciendo almacenamiento y tiempo de transcripcion.
- Diarizacion y segmentacion: generar marcas temporales de voz para alimentar un diarizador o un modelo de speaker embedding.
- Control de ruido en pipelines de telefonia o VoIP: detectar tramas activas para aplicar supresion de ruido solo donde hay voz.
- Wake-word y activacion por voz en dispositivos embebidos: ejecutar el VAD en CPU o microcontrolador como etapa previa de bajo consumo antes de un modelo mayor.
- Monitorizacion de calidad de audio: medir proporcion de voz frente a silencio en grabaciones para validar datasets o detectar microfonos silenciados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; 1,24 MB de pesos en `float32`, ejecutable en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero es sobredimensionada para esta tarea.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU y en muchos microcontroladores.
- Opciones de despliegue: carga directa de safetensors con librerias de tensores (la model card menciona `tessera`); el proyecto original `snakers4/silero-vad` ofrece el modelo en TorchScript/JIT y ONNX. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por diseno procesa chunks de 32 ms, lo que sugiere aptitud para tiempo real, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| Silero VAD v5 (esta publicacion) | 309.633 | 512 muestras (32 ms) + 64 de contexto | MIT | safetensors en Hugging Face |
| Silero VAD (original, snakers4) | mismo modelo | mismo | MIT | TorchScript/JIT y ONNX en GitHub |
| WebRTC VAD | no disponible | tramas de 10/20/30 ms | BSD (aprox., verificar) | libreria WebRTC |
| pyannote VAD | no disponible | ventanas variables | MIT/otros segun componente | Hugging Face / pip |

La comparativa con alternativas concretas (WebRTC VAD, pyannote) no se puede completar con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible. La diferencia principal frente al original `snakers4/silero-vad` es solo el formato de pesos: esta version expone los tensores en safetensors en lugar de TorchScript.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas. Cualquier uso fuera de VAD es inadecuado.
- Solo soporta entrada mono a 16 kHz; otras frecuencias de muestreo requieren remuestreo previo.
- La salida es una probabilidad por chunk; el umbral y el suavizado temporal son responsabilidad del integrador.
- No se documentan sesgos especificos, pero la deteccion de voz puede degradarse en audio con ruido fuerte, musica o voces muy bajas; no hay evaluacion publicada en esta ficha.
- Riesgo de falsos positivos y negativos segun el umbral elegido; no se aportan curvas ROC ni tasas de error.
- Licencia MIT: permite uso comercial y modificacion, con atribucion al equipo de Silero; conservar el archivo `LICENSE` y la atribucion.
- Esta publicacion concreta (`kindlingai/silero-vad-v5`) tiene 0 descargas y 0 likes en el momento de la consulta; para produccion conviene verificar los checksums `SHA256SUMS` y, si es posible, usar el repositorio original como referencia.
- La model card no documenta idiomas soportados ni evaluacion multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/silero-vad-v5
- Repositorio original: https://github.com/snakers4/silero-vad
- Release original citado: `v5.1.2`, commit `6478567951ae5c9979ad7b234185b5515f4be7a1`
