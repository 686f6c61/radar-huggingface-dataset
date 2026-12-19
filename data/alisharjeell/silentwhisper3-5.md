# alisharjeell/SilentWhisper3.5

## Resumen

Kespora Silent Whisper 3.5 es un modelo de lectura de labios (lip-reading) desarrollado por alisharjeell para la aplicación de dictado silencioso Kespora. A diferencia de los modelos de reconocimiento automático del habla (ASR) convencionales, este sistema no procesa audio: toma como entrada secuencias de recortes de boca en escala de grises de 88x88 píxeles a 25 Hz, obtenidos mediante seguimiento facial, y predice el texto correspondiente a partir únicamente del movimiento labial. El repositorio distribuye dos grafos ONNX cuantizados en int8: un encoder visual de tipo Conformer adaptado (`sw35_encoder_ctc.int8.onnx`) y un decoder de atención (`sw35_decoder_attn.int8.onnx`).

La versión 3.5, denominada internamente "Grid1", incorpora una adaptación de atención de rango 8 sobre un backbone visual de la Experiment 2 y un ajuste final con 258 ejemplos silenciosos y 288 comandos GRID silenciados. El modelo reutiliza el vocabulario visual, los grafos acústicos Pro y los ficheros de idioma de Silent Whisper 3, y añade en la aplicación de escritorio un modo "Video" que lee movimientos labiales desde ficheros locales, pantallas o ventanas seleccionadas. El repositorio ocupa 0,4 GB y solo incluye los dos grafos de inferencia, no los datos de entrenamiento.

Su relevancia radica en que demuestra un pipeline completo de reconocimiento visual del habla ejecutable en local con cuantización int8, aunque con un rendimiento muy limitado y personalizado: las tasas de error de palabra (WER) reportadas en los replays de desarrollo oscilan entre el 3,80% en susurros cortos con Boost y el 58,25% en tomas silenciosas personales. Es un modelo de investigación y uso no comercial, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual Conformer adaptado (CTC) + decoder de atención; adaptación de atención de rango 8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada visual de 88x88 a 25 Hz; longitud de secuencia no especificada) |
| Tipos de cuantizacion | int8 (grafos ONNX cuantizados) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible en el repositorio; la model card indica "research and non-commercial use" con términos upstream aplicables |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento visual del habla (VSR) en dos etapas. El encoder visual es un Conformer adaptado que procesa recortes de boca en escala de grises de 88x88 píxeles a 25 Hz y produce representaciones para una cabeza CTC. El decoder de atención consume esas representaciones y genera la transcripción; la model card menciona un "English scorer" que tiene en cuenta la longitud del candidato, además de un ranker mixto experimental y una segunda pasada de formato largo que permanecen como características de investigación. La adaptación de atención es de rango 8 sobre el backbone visual de la Experiment 2.

El ajuste final de Grid1 se realizó con 258 ejemplos silenciosos y 288 comandos GRID silenciados. El repositorio solo incluye los dos grafos de inferencia, no los pesos de entrenamiento ni los datos. Los datos de origen citados incluyen Auto-AVSR, LRS3, los datasets Shofo, StormHacks, Heard y Confusable-100, y el corpus GRID de Cooke et al. (a través de los recortes labiales de MaximilianH, CC BY 4.0, redimensionados a 88x88). No se distribuyen grabaciones originales en el repositorio. El preprocesado (seguimiento facial, extracción de recortes) y la decodificación los realiza la aplicación de escritorio, no el modelo.

## Capacidades

- Reconocimiento visual del habla en inglés a partir de movimientos labiales, sin usar micrófono ni pista de audio.
- Modo "Video" en la aplicación de escritorio: lectura de labios desde un fichero local, una pantalla o una ventana seleccionada. No transcribe la banda sonora; el soporte de códecs depende del reproductor de Windows y de OpenCV.
- Dictado silencioso en tiempo real mediante la aplicación Windows de Kespora (entrada de texto por movimiento labial).
- Decodificación CTC con decoder de atención y scorer en inglés que penaliza/pondera según la longitud del candidato.
- Características experimentales: ranker mixto y segunda pasada para formato largo (marcadas como investigación).
- Reutilización de los grafos acústicos Pro y los ficheros de idioma de Silent Whisper 3 dentro de la aplicación.
- No dispone de soporte multilingüe (solo inglés), ni de tool calling, ni de capacidades de agente o razonamiento multi-paso.

## Casos de uso

- Dictado silencioso en entornos ruidosos o donde no se puede hablar: la aplicación captura los movimientos labiales con la cámara y los convierte en texto, útil en oficinas abiertas, bibliotecas o salas de reunión donde el audio no es viable.
- Accesibilidad para personas con discapacidad vocal: un usuario que no puede emitir voz puede introducir texto moviendo los labios frente a la cámara, siempre que el modelo se haya personalizado con sus propios datos.
- Investigación en reconocimiento visual del habla: el par de grafos ONNX int8 permite reproducir y comparar pipelines VSR (Conformer + CTC + decoder de atención) en local sin depender de GPUs de gran tamaño.
- Prototipado de interfaces manos libres: integración en aplicaciones de escritorio Windows que necesiten entrada de texto por gesto labial en modo experimental, con revisión manual antes de enviar.
- Análisis de vídeo pregrabado con permiso: el modo Video permite transcribir movimientos labiales de un fichero o ventana capturada para revisar y copiar el resultado, por ejemplo en estudios de usabilidad o demos.
- Evaluación comparativa de cuantización int8 en modelos de visión: sirve como caso de estudio de hasta qué punto la cuantización int8 degrada un encoder Conformer visual en tareas de VSR.
- Automatización de comandos GRID: para conjuntos cerrados de comandos silenciados (el entrenamiento incluye 288 comandos GRID), puede usarse en experimentos de control por voz silenciosa con vocabulario restringido.

## Benchmarks y rendimiento

La model card reporta replays de desarrollo offline con la misma política de puntuación estándar. Menos es mejor. El primer hablante aportó datos de calibración; la última fila repite un mismo prompt.

| Replay de desarrollo | Errores 3 Pro | Errores 3.5 | WER 3.5 |
|---|---:|---:|---:|
| Silencioso, 58 tomas personales | 274 / 400 | 233 / 400 | 58,25% |
| Silencioso, 57 tomas de otro hablante | 212 / 410 | 164 / 410 | 40,00% |
| Susurros cortos con Boost, 41 tomas | 10 / 237 | 9 / 237 | 3,80% |
| Susurros largos con Boost, cuatro repeticiones | 45 / 112 | 45 / 112 | 40,18% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LRS3 WER oficial, etc.) en la información disponible. Los propios autores advierten de que estos resultados no establecen la precisión para nuevos hablantes ni para captura en vivo con Video.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 0,4 GB y los grafos están cuantizados en int8, por lo que la inferencia cabe holgadamente en GPUs de consumo; una estimación conservadora sería de 1 a 2 GB de VRAM para los dos grafos más los buffers de activación, pero no está confirmada por el autor.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente; también es plausible la ejecución en CPU con ONNX Runtime dado el tamaño reducido.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM; no hay requisitos oficiales publicados.
- Opciones de despliegue: los grafos ONNX son compatibles con ONNX Runtime; el flujo oficial es la aplicación Windows de Kespora (instalador en GitHub Releases). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La entrada es de 25 Hz (frames de 88x88), lo que sugiere inferencia en tiempo real en la aplicación, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kespora Silent Whisper 3.5 | VSR (Conformer + decoder atención, ONNX int8) | no disponible | 88x88 a 25 Hz | WER 3,80%-58,25% en replays propios | no disponible / no comercial | Hugging Face + app Windows |
| Silent Whisper 3 (mismo autor) | VSR + ASR acústico | no disponible | no disponible | 3 Pro: 274/400 en tomas personales | no disponible | Hugging Face |
| Auto-AVSR (upstream citado) | VSR (AVSR) | no disponible | recortes labiales | no disponible en esta ficha | términos upstream | GitHub |
| Modelos ASR de audio (p. ej. Whisper) | ASR acústico | no aplica (requiere audio) | audio | no comparable directamente | variable | amplia |

La comparación directa con modelos ASR de audio no es significativa porque Silent Whisper 3.5 no procesa audio. Frente a Silent Whisper 3, la versión 3.5 mejora en las tomas personales (233 frente a 274 errores) y en las de otro hablante (164 frente a 212), pero empata en susurros largos (45/112). No se dispone de datos de otros modelos VSR comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está personalizado para un hablante concreto (el primero aportó datos de calibración) y puede rendir de forma desigual según la cara, la posición de la cámara y el estilo de habla.
- Las tasas de error son altas en habla silenciosa (40%-58% WER en los replays); solo los susurros cortos con Boost alcanzan un 3,80%.
- Riesgo alto de errores en nombres, números y negaciones; la model card recomienda comprobarlos antes de enviar el texto.
- No hay resultados que establezcan precisión para nuevos hablantes ni para captura en vivo con el modo Video.
- Solo soporta inglés; no hay capacidades multilingües.
- Licencia: no disponible en el repositorio; la model card restringe el uso a investigación y no comercial, con términos upstream aplicables (Auto-AVSR, LRS3, GRID CC BY 4.0, etc.). No se debe asumir uso comercial sin verificar los términos de cada fuente.
- El repositorio no incluye datos de entrenamiento ni grabaciones originales; solo los dos grafos de inferencia.
- El preprocesado (seguimiento facial, extracción de recortes de 88x88) y la decodificación dependen de la aplicación de escritorio, no del modelo; usar los grafos fuera de la app requiere reimplementar ese pipeline.
- El modo Video no transcribe audio y el soporte de códecs depende del reproductor de Windows y de OpenCV; se debe usar material con permiso de procesamiento.
- El ranker mixto y la segunda pasada de formato largo son características de investigación, no validadas para producción.
- No se recomienda su uso para instrucciones críticas.

## Enlaces

- Hugging Face: https://huggingface.co/alisharjeell/SilentWhisper3.5
- Silent Whisper 3: https://huggingface.co/alisharjeell/SilentWhisper3
- GitHub: https://github.com/AliSharjeell/SilentWhisper
- Instalador Windows (release v3.5.0): https://github.com/AliSharjeell/SilentWhisper/releases/tag/v3.5.0
- Manifest versionado de assets: https://github.com/AliSharjeell/SilentWhisper/blob/v3.5.0/lipreader/assets.py
- Web: https://kespora.co
- Auto-AVSR: https://github.com/mpc001/auto_avsr
- Dataset Shofo: https://huggingface.co/datasets/Shofo/shofo-talking-head-en
- Dataset StormHacks: https://huggingface.co/datasets/eschmechel/stormhacks-lipread-recordings
- Dataset Heard: https://huggingface.co/datasets/eschmechel/heard-lipread-pairs
- Dataset Confusable-100: https://huggingface.co/datasets/diddmstjr/confusable-100-lipreading
- GRID (Cooke et al.): https://zenodo.org/records/3625687
- Recortes labiales GRID de MaximilianH: https://huggingface.co/datasets/MaximilianH/grid-lipread
