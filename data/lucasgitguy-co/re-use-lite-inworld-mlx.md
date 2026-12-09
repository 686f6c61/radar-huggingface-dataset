# Lucasgitguy-co/RE-USE-Lite-Inworld-MLX

## Resumen

RE-USE-Lite-Inworld-MLX es la conversión al framework MLX de Apple del modelo de mejora de voz RE-USE-Lite-Inworld, desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo de audio-a-audio cuyo objetivo es la supresión de ruido y la mejora de la calidad de grabaciones de voz, tomando una forma de onda ruidosa como entrada y devolviendo una versión limpia de la misma. La arquitectura se basa en Mamba (modelo de espacio de estados), una alternativa a los transformers que ofrece un coste computacional lineal respecto a la longitud de la secuencia, lo que resulta adecuado para procesar audio de forma eficiente.

El modelo es extremadamente compacto: apenas 2,38 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros pensados para ejecutarse en hardware modesto, incluidos dispositivos Apple Silicon. Esta versión MLX está pensada para su uso con la librería `mlx-audio` y es una cuantización del modelo original, manteniendo una fidelidad muy alta respecto a la versión PyTorch, según la validación incluida en la model card.

Su relevancia actual radica en la disponibilidad de una implementación nativa para el ecosistema MLX, que permite ejecutar tareas de mejora de voz en Macs y otros dispositivos Apple sin depender de PyTorch, además de ofrecer formatos alternativos (GGUF y MLX) para distintos entornos de despliegue. El modelo está entrenado sobre el dataset VoiceBank-DEMAND-16k y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados, según tag `mamba`; detalles internos no disponibles) |
| Parametros totales | 2.382.659 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa clips de audio; la benchmark usa clips de 3 a 11 s) |
| Tipos de cuantizacion | versión MLX cuantizada del modelo original; tipos exactos no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (MLX); existe también versión GGUF en otro repositorio |
| Pipeline | audio-to-audio |
| Librería | mlx |
| Dataset de entrenamiento | JacobLinCool/VoiceBank-DEMAND-16k |
| Modelo base | Lucasgitguy-co/RE-USE-Lite-Inworld |
| Tamaño del repositorio | 0,0 GB (según Hugging Face) |
| Descargas | 34 |
| Fecha de creación | 2026-12-06 |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `mamba`, lo que indica una arquitectura de espacio de estados selectiva en lugar de un transformer clásico. Este tipo de arquitectura procesa secuencias con coste lineal y mantiene un estado recurrente, lo que encaja bien con el procesamiento de audio de longitud variable. No se proporcionan detalles sobre el número de capas, dimensión de estado, tamaño del kernel de convolución ni otros hiperparámetros internos, por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó sobre el dataset VoiceBank-DEMAND-16k, un corpus estándar en tareas de mejora de voz que combina grabaciones de VoiceBank con ruidos de DEMAND. El modelo base es RE-USE-Lite-Inworld, y esta versión MLX es una cuantización del mismo. La model card remite a los directorios `training/` y `calibration/` del repositorio para obtener detalles sobre el proceso de entrenamiento, el ajuste fino y las herramientas de calibración (lvw-calibrate). No se especifica si se emplearon técnicas de RLHF, DPO ni el número exacto de tokens o horas de audio utilizadas.

La validación incluida compara la salida MLX con la del modelo PyTorch original (commit `cf82b44`) sobre ocho clips de voz ruidosa (hablantes de LibriTTS-R test-clean mezclados con ruido MUSAN a 0-10 dB, clips de 3 a 11 s). La métrica empleada es la relación señal-diferencia (SDR) de la salida mejorada, con un mínimo de 65,8 dB y una media de 72,3 dB, lo que indica que la salida MLX es prácticamente idéntica a la de PyTorch (a 40 dB la diferencia es el 1 % de la amplitud de la señal).

## Capacidades

- Mejora de voz (speech enhancement): eliminación de ruido de fondo y mejora de la calidad de grabaciones de voz ruidosas.
- Procesamiento audio-to-audio: recibe una forma de onda y devuelve otra forma de onda mejorada.
- Ejecución nativa en MLX mediante `mlx_audio.sts.load('.').generate(waveform, sample_rate=16000)`.
- Procesamiento de clips de audio de duración variable (la validación cubre clips de 3 a 11 s).
- Soporte exclusivo para inglés (idioma declarado en la model card).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni audio-texto.
- No se declara modo de razonamiento (thinking) ni otras capacidades especiales.

## Casos de uso

- Limpieza de grabaciones de voz para podcasts y reuniones: el modelo puede procesar clips de audio ruidosos y devolver una versión con el ruido de fondo atenuado, adecuado para mejorar la inteligibilidad antes de publicar o transcribir.
- Preprocesado para sistemas de reconocimiento automático de voz (ASR): aplicar la mejora de voz antes de enviar el audio a un motor ASR puede reducir errores en entornos ruidosos, gracias a la supresión de ruido sobre clips de varios segundos.
- Transcripción de llamadas y atención al cliente: al mejorar la calidad del audio de llamadas grabadas, se facilita la transcripción posterior y el análisis de conversaciones en centros de soporte.
- Procesamiento en dispositivos Apple Silicon: al estar implementado en MLX, puede ejecutarse localmente en Macs sin GPU dedicada, lo que permite la mejora de voz en aplicaciones de escritorio con privacidad de datos (el audio no sale del dispositivo).
- Mejora de audio en aplicaciones de accesibilidad: limpiar el audio de grabaciones domésticas o de dispositivos de bajo coste para mejorar la comprensión en herramientas de subtitulado o lectura.
- Integración en pipelines de edición de vídeo: como paso previo a la mezcla final, limpiar las pistas de voz grabadas en exteriores o con ruido ambiental, aprovechando la ligereza del modelo (2,38 M de parámetros) para procesar varios clips en poco tiempo.
- Investigación en mejora de voz: servir como referencia ligera y reproducible para comparar arquitecturas Mamba frente a transformers en tareas de speech enhancement, con la ventaja de disponer de versiones MLX y GGUF.

## Benchmarks y rendimiento

La model card incluye una validación de fidelidad entre la versión MLX y la versión PyTorch, medida el 2026-12-08 sobre ocho clips de voz ruidosa (LibriTTS-R test-clean + MUSAN, 0-10 dB, 3-11 s), con la relación señal-diferencia (SDR) de la salida mejorada:

| Formato | Mínimo | Media |
|---|---:|---:|
| MLX (`model.safetensors`, mlx-audio) | 65,8 dB | 72,3 dB |

No se han publicado resultados de benchmarks de calidad de mejora de voz (PESQ, STOI, SI-SDR, etc.) en la información disponible para esta versión MLX; la model card remite a la tarjeta del modelo original para los resultados de calidad, que se consideran aplicables por la alta fidelidad de la conversión. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 2,38 M de parámetros el modelo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras exactas.
- GPU recomendadas: no disponibles; al ser una versión MLX, está orientada a Apple Silicon (chips M1/M2/M3/M4 y posteriores) mediante el framework MLX de Apple.
- Cabe en GPU consumer: sí, por tamaño (2,38 M de parámetros), aunque la versión MLX está pensada para hardware Apple; para GPU NVIDIA se dispone de la versión GGUF del modelo original.
- Opciones de despliegue: `mlx-audio` (librería MLX); para otros entornos, la versión GGUF del modelo base o la versión PyTorch original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente referencia las otras distribuciones del mismo modelo (original PyTorch y GGUF), no alternativas de otros autores.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| RE-USE-Lite-Inworld-MLX (este) | 2,38 M | no disponible | openmdw-1.1 | safetensors (MLX) |
| RE-USE-Lite-Inworld (original) | no disponible | no disponible | no disponible | PyTorch |
| RE-USE-Lite-Inworld-GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte para otros idiomas.
- Modelo especializado exclusivamente en mejora de voz; no genera texto, código ni realiza tareas de razonamiento.
- No se documentan sesgos conocidos, pero al entrenarse sobre VoiceBank-DEMAND-16k puede heredar las características y sesgos de ese corpus (dominio, acentos y condiciones de grabación específicas).
- Riesgo de alucinación no aplicable en el sentido textual, pero sí posible introducción de artefactos o distorsión en la señal de audio mejorada en condiciones fuera de distribución.
- La licencia es openmdw-1.1, etiquetada como `other`; es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones exactas de uso comercial.
- El modelo está cuantizado respecto al original; aunque la fidelidad medida es muy alta (mínimo 65,8 dB de SDR), pueden existir diferencias menores en casos límite.
- No se especifican límites de longitud de audio procesable; la validación cubre clips de 3 a 11 s, por lo que el comportamiento con clips mucho más largos no está documentado.
- El repositorio tiene un tamaño declarado de 0,0 GB y muy pocas descargas (34), lo que sugiere un modelo reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-MLX
- Modelo original (PyTorch): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-GGUF
- Repositorio de código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/re-use-lite-inworld
- Script de validación de formatos (lvw-clone): https://github.com/Gitguy268/lvw-clone
- Herramientas de calibración (lvw-calibrate): https://github.com/Gitguy268/lvw-calibrate
- Dataset de entrenamiento: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
