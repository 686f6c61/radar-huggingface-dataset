# aufr33/Denoise-Mel-Band-RoFormer

## Resumen

Denoise-Mel-Band-RoFormer es un par de modelos de eliminación de ruido (denoising) de audio estéreo a 44,1 kHz desarrollados por aufr33, autor de la plataforma UVR Online. El modelo resuelve el problema de la restauración de audio contaminado por ruido, ofreciendo dos variantes: una estándar, entrenada principalmente con ruidos estacionarios de nivel moderado, y una agresiva, entrenada con ruidos más fuertes e irregulares como viento, hielo crujiendo, ruido urbano o maquinaria.

La arquitectura se basa en Mel-Band RoFormer, una variante de RoFormer (transformer con atención rotatoria) aplicada a bandas mel en el dominio de la separación de fuentes musicales. Se distribuye en formato de checkpoints `.ckpt` con una configuración YAML común, y está pensado para ejecutarse dentro del framework Music-Source-Separation-Training (MSST). Su relevancia actual radica en que ofrece una alternativa abierta (licencia MIT) y de alta calidad (SDR cercano a 28 dB) para tareas de restauración de audio donde la mayoría de soluciones son propietarias o de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención rotatoria sobre bandas mel) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante originales, `.ckpt`) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (checkpoint de PyTorch) con configuración `.yaml` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mel-Band RoFormer, derivada del trabajo BS-RoFormer de lucidrains y adaptada por ZFTurbo en el framework MSST. Se trata de un transformer con atención rotatoria (RoPE) que opera sobre representaciones en bandas mel en el dominio de la frecuencia, una formulación propia de tareas de separación de fuentes musicales que se ha extendido a la reducción de ruido. El modelo procesa audio estéreo a 44,1 kHz y genera directamente una señal limpia a partir de la señal de entrada.

Se distribuyen dos variantes entrenadas con distribuciones de ruido distintas: la versión estándar se entrenó principalmente con ruido estacionario de nivel reducido, mientras que la agresiva se entrenó con ruido más intenso e irregular, incluyendo grabaciones de viento, hielo crujiendo, ruido urbano y maquinaria. Ambas comparten configuración (`model_mel_band_roformer_denoise.yaml`). No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Los pesos originales se publicaron en agosto de 2024 en la versión v1.0.7 del repositorio Music-Source-Separation-Training.

## Capacidades

- Eliminación de ruido en audio estéreo a 44,1 kHz, con dos variantes de agresividad configurable.
- Separación opcional del ruido eliminado (`--extract_instrumental`), lo que permite conservar el residuo como pista independiente.
- Salida de audio limpio etiquetado como `dry`, con opción de exportación a FLAC de 24 bits (`--flac_file --pcm_type PCM_24`).
- Ejecución en CPU mediante `--force_cpu` (rendimiento mucho menor).
- Integración en pipelines de restauración de audio a través del framework MSST.
- No dispone de capacidades de texto, visión, tool calling ni razonamiento; es exclusivamente un modelo audio-to-audio.

## Casos de uso

- Restauración de grabaciones musicales de campo: eliminar ruido ambiente estacionario (tráfico lejano, aire acondicionado) de maquetas o directos grabados con micrófonos móviles antes de la mezcla final.
- Limpieza de entrevistas y podcasts: reducir el ruido de fondo de grabaciones domésticas con la variante estándar, preservando la voz y exportando el resultado en FLAC de 24 bits para su posterior masterización.
- Restauración de audio de archivo: recuperar grabaciones históricas digitalizadas que presentan ruido continuo de cinta o soporte analógico, usando la variante estándar por su menor agresividad con contenido musical.
- Grabaciones exteriores con ruido irregular: emplear la variante agresiva para audio captado con viento, ruido urbano o maquinaria pesada, donde la variante estándar no elimina suficiente ruido.
- Producción de bandas sonoras y efectos: separar el ruido de fondo de grabaciones de ambiente, conservando el residuo descartado como material potencialmente reutilizable mediante `--extract_instrumental`.
- Preprocesado para pipelines de reconocimiento de voz o transcripción: reducir el ruido de audio antes de alimentar un sistema downstream, mejorando la SNR de la señal de entrada.
- Restauración de audio de videojuegos retro: aunque el modelo card recomienda DeQuant para este caso, la variante estándar puede servir como paso de limpieza en grabaciones de audio de juegos antiguos.

## Benchmarks y rendimiento

La model card reporta una métrica SDR (signal-to-distortion ratio) para cada variante:

| Version | Ruido de entrenamiento | SDR |
|---|---|---|
| Standard | Mayoritariamente ruido estacionario a nivel reducido | 27.9959 |
| Aggressive | Ruido más fuerte, incluyendo viento, hielo crujiendo, ruido urbano, maquinaria, etc. | 27.9768 |

No se han publicado resultados de benchmarks adicionales (e.g., MOS, PESQ, comparación con otros denoisers) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,8 GB (incluye los dos checkpoints y la configuración), por lo que la inferencia de una variante requiere aproximadamente 1-2 GB de VRAM en punto flotante.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en GPUs modernas de gama de entrada.
- Caber en GPU de consumo: sí, en la mayoría de GPUs de consumo actuales (por ejemplo, GTX 1650 o superiores).
- Opciones de despliegue: el modelo dispone de script de inferencia propio en Music-Source-Separation-Training (`inference.py`). No se documenta soporte directo con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo de audio). Ejecución en CPU disponible con `--force_cpu`, con rendimiento lento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. El modelo card menciona DeQuant (de aufr33, https://huggingface.co/aufr33/DeQuant), fine-tuned a partir de la versión estándar y entrenado específicamente para preservar efectos de sonido de videojuegos antiguos, pero no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- Los efectos de sonido con carácter ruidoso (truenos, explosiones, retumbe de motores) pueden eliminarse junto con el ruido objetivo, con resultados que varían entre pasajes.
- Para audio de videojuegos antiguos, la model card recomienda usar DeQuant en lugar de este modelo, ya que aquel fue ajustado para preservar ese tipo de efectos.
- No hay idiomas aplicables (modelo de audio), pero no se detalla cobertura de tipos de ruido más allá de lo mencionado.
- El modelo requiere el framework MSST y un proceso de configuración manual (carpetas `denoise`, `input`, `output`), lo que añade fricción a la puesta en producción.
- Licencia MIT: permite uso comercial, pero el autor solicita crédito explícito.
- MSST puede escribir un WAV en punto flotante en lugar de 24 bits si el resultado supera 0 dBFS, lo que exige controlar el headroom en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria pública más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/aufr33/Denoise-Mel-Band-RoFormer
- UVR Online: https://uvronline.app
- Repositorio MSST: https://github.com/ZFTurbo/Music-Source-Separation-Training
- Release MSST v1.0.7: https://github.com/ZFTurbo/Music-Source-Separation-Training/releases/tag/v.1.0.7
- Implementación BS-RoFormer (lucidrains): https://github.com/lucidrains/BS-RoFormer
- Modelo DeQuant (mencionado en la model card): https://huggingface.co/aufr33/DeQuant
