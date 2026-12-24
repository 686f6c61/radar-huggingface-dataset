# mlboydaisuke/VoxCPM2-LiteRT

## Resumen

VoxCPM2-LiteRT es una conversión a formato LiteRT (TFLite) del modelo de síntesis de voz openbmb/VoxCPM2, de 2.000 millones de parámetros, publicada por el usuario mlboydaisuke. El repositorio ofrece el modelo troceado en 13 ficheros `.tflite` con pesos int8 en el modelo de lenguaje, junto con los datos auxiliares (embeddings en bf16, tokenizador, tablas RoPE y de ruido) y dos scripts de Python que generan un WAV de 48 kHz a partir de texto en inglés.

La relevancia de esta conversión es la ejecución completamente offline en CPU: una vez descargados los 3,9 GB del repositorio, el modelo sintetiza voz sin acelerador GPU ni conexión de red, con un pico de memoria de unos 3,8 GB usando los kernels internos de LiteRT. El autor lo ha probado en Linux x86-64 y en un Galaxy S26 con Snapdragon SM8850, donde generó 2,24 s de audio en 13,95 s de cómputo.

Se trata de un conjunto de ficheros y scripts, no de una aplicación cerrada, y la voz la elige el modelo sin posibilidad de configurarla. La conversión no expone el clonado de voz ni el streaming del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz por difusión con modelo de lenguaje base y residual (VoxCPM2); empaquetado en 13 subgrafos TFLite (base_lm, residual_lm, bridge, encoder, diffusion, vae) |
| Parametros totales | 2B (según la model card del original) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Espacio fijo compartido de 256 posiciones para texto y audio: 1 posición por token de texto y 1 por cada 0,16 s de voz |
| Tipos de cuantizacion | Pesos int8 en el modelo de lenguaje; embeddings en bf16 |
| Idiomas soportados | Inglés (solo inglés probado; el original declara 30 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT/TFLite (`.tflite`) más `embedding.bf16`, `noise.bin`, `rope.bin`, `schedule.bin`, `tokenizer.json`, `voxcpm2.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de VoxCPM2 de OpenBMB, un sistema de texto a voz de 2B parámetros que combina modelos de lenguaje (uno base y otro residual) con un módulo de difusión y un VAE que produce el audio final. Esta conversión mantiene esa estructura dividida en subgrafos: siete ficheros `base_lm_*.tflite`, dos `residual_lm_*.tflite`, más `bridge.tflite`, `encoder.tflite`, `diffusion.tflite` y `vae.tflite`, con pesos int8 en el modelo de lenguaje y embeddings en bf16 almacenados aparte.

No se dispone de información sobre los datos de entrenamiento del modelo original (tokens, composición del corpus, uso de RLHF o DPO) ni sobre innovaciones de decodificación especulativa en esta conversión. El autor documenta la cuantización y el particionado como única modificación técnica, con `NOTICE.txt` indicando los cambios realizados respecto al modelo base.

## Capacidades

- Síntesis de voz en inglés a partir de texto libre, con salida en WAV a 48 kHz.
- Elección automática de la voz por parte del modelo: no existe opción de configurar ni clonar la voz con los scripts incluidos.
- Ejecución completamente offline en CPU tras la descarga inicial del repositorio.
- Dos modos de ejecución: kernels internos de LiteRT (`time_host.py --kernels=builtin`, ~3,8 GB de memoria) o delegado CPU por defecto XNNPACK (`speak.py`, ~7,4 GB, configurable con `--threads`).
- No soporta clonado de voz ni streaming (presentes en el modelo original pero no expuestos aquí).
- El diseño de voz por descripción en paréntesis del original no se ha probado; no se garantiza su funcionamiento.

## Casos de uso

- **Avisos y notificaciones con voz en aplicaciones de escritorio o móviles**: el modelo funciona offline en CPU con 3,8 GB de memoria, por lo que puede integrarse en un dispositivo sin conexión para leer mensajes, alertas o recordatorios en inglés.
- **Lectura de mensajes cortos en entornos industriales o sanitarios sin red**: un mensaje de 42 palabras generó 11,7 s de audio con 0 errores de transcripción en whisper-small.en, lo que permite su uso en intranets aisladas donde no se puede dependir de servicios en la nube.
- **Prototipado de interfaces de voz en aplicaciones móviles Android**: la ejecución en un Galaxy S26 con CPython 3.12 para aarch64 muestra que la conversión es viable en hardware de consumo con Snapdragon; útil para estudios de usabilidad antes de comprometerse con un TTS en la nube.
- **Generación de audio para pruebas de sistemas de reconocimiento de voz**: el pipeline convierte texto en WAV de 48 kHz y ha sido validado contra whisper-small.en con 0 errores de palabra en 106 palabras, así que sirve para crear corpus de prueba controlados.
- **Accesibilidad offline en entornos de baja conectividad**: al no requerir red ni GPU, se puede desplegar en equipos con CPU x86-64 para leer en voz alta contenido generado localmente (informes, resultados de scripts), respetando la limitación de longitud de 256 posiciones compartidas.
- **Integración en pipelines de CI para regresión de audio**: los dos scripts devuelven una línea JSON con `load_s`, `synth_s`, `audio_s` y `vmhwm_kb`, lo que permite monitorizar latencia y memoria de forma automatizada en cada actualización de esta conversión.
- **Desarrollo de aplicaciones LiteRT/TFLite personalizadas**: el repositorio actúa como referencia de cómo trocear un TTS en subgrafos con pesos int8 para ejecutar con la librería `ai-edge-litert`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta mediciones propias de conversión y velocidad:

| Entorno | Prueba | Resultado |
|---|---|---|
| Conversión (Linux x86-64, delegado CPU por defecto) | 8 textos cortos en inglés, 106 palabras en total; transcripción con whisper-small.en | 0 errores de palabra para el original y para los ficheros convertidos |
| Galaxy S26 (Snapdragon SM8850), CPU, 4 hilos | Carga de ficheros + síntesis de "Please call me back when you get this message." | 0,14 s de carga; 13,95 s de cómputo para 2,24 s de audio; pico de memoria ~3,9 GB; 0 errores de palabra en 9 palabras |
| Linux x86-64, kernels internos | Texto de 42 palabras (el más largo que produjo WAV) | 11,7 s de audio; 0 errores de palabra en whisper-small.en |
| Linux x86-64, kernels internos | Texto de 221 palabras | Se lanzó `ValueError: speech exceeds the exported cache` (síntesis truncada sin WAV) |

El autor advierte que las cifras son de una sola ejecución y que la velocidad sigue en ajuste.

## Requisitos de hardware

- VRAM/RAM de inferencia: ~3,8 GB con los kernels internos (`time_host.py --kernels=builtin`); ~7,4 GB con el delegado CPU XNNPACK por defecto (`speak.py`), que mantiene una copia empaquetada de los pesos en memoria.
- GPU: no disponible; la conversión está pensada para CPU, sin delegados de GPU documentados.
- Consumidor: no requiere GPU; funciona en CPU de Ludicrous. Probado en Galaxy S26 (Snapdragon SM8850) y en Linux x86-64. Tamaño del repo: 3,9 GB en disco.
- Despliegue: librería `ai-edge-litert==2.4.1` (Python 3.12), con `numpy==2.5.5`, `tokenizers==0.22.2` y `soundfile==0.14.0`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo es TTS, no LLM de texto).
- Latencia y throughput: en Galaxy S26, 0,14 s de carga y 13,95 s para 2,24 s de audio (6,2 s de cómputo por segundo de voz) con 4 hilos. No se publican mediciones de throughput en x86-64 más allá de las de validación.
- Paralelismo: `speak.py` acepta `--threads` (por defecto 4); `time_host.py` usa siempre 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de síntesis | Idiomas | Licencia | Formato | Ejecución offline |
|---|---|---|---|---|---|---|
| VoxCPM2-LiteRT (esta conversión) | 2B (valor del original) | 256 posiciones compartidas (texto + 0,16 s de audio por posición) | Inglés probado (original declara 30) | Apache-2.0 | TFLite/LiteRT | Sí, CPU |
| openbmb/VoxCPM2 (original) | 2B | No disponible | 30 (según el original) | Apache-2.0 (según metadatos) | No disponible | No disponible |
| whisper-small.en | No disponible en la información | No aplica (reconocimiento, no síntesis) | Inglés | No disponible en la información | No disponible | Usado solo como verificador en las pruebas |

No se dispone de suficiente información sobre alternativas comparables de síntesis de voz del mismo tamaño en formato LiteRT para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- **Longitud de entrada**: texto y audio comparten un espacio fijo de 256 posiciones. Un texto puede pasar la comprobación inicial y fallar después con `ValueError: speech exceeds the exported cache` (ocurrió con 221 palabras) sin escribir WAV; el texto más largo que produjo audio fue de 42 palabras.
- **Errores de los scripts**: fallos documentados para texto vacío (`ValueError: empty prompt`), texto demasiado largo para la caché exportada, y ficheros `.tflite` ausentes (`Could not open 'vae.tflite'`). La extensión de salida debe ser `.wav`; con `.part` el proceso termina con `TypeError` después de generar el audio.
- **Idiomas**: solo se probó inglés; aunque el original declara 30 idiomas, el comportamiento en otros idiomas no está validado en esta conversión.
- **Voz no configurable**: el modelo elige la voz; no hay clonado con clip de referencia ni diseño por descripción (este último no fue probado en esta conversión, aunque el original lo describe).
- **Reproducibilidad en móvil**: la ejecución en Galaxy S26 usó un CPython 3.12 standalone para aarch64 con su propia libc, no incluido en el repositorio, por lo que las cifras no se repiten solo con los ficheros publicados.
- **Evaluación limitada**: las comprobaciones se basan en transcripción con whisper-small.en (0 errores de palabra) y similitud numérica; no se evalúa la naturalidad de la voz percibida por personas.
- **Licencia y uso**: Apache-2.0, pero el modelo original restringe explícitamente el uso para suplantación, fraude o desinformación, y exige etiquetar el contenido generado por IA.
- **Estabilidad**: el autor indica que la velocidad sigue en ajuste y que las mediciones provienen de una única ejecución; los pesos int8 del modelo de lenguaje pueden afectar la calidad respecto al original, aunque no se cuantifica esa diferencia.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/VoxCPM2-LiteRT
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Verificador usado en pruebas: https://huggingface.co/openai/whisper-small.en/tree/e8727524f962ee844a7319d92be39ac1bd25655a
