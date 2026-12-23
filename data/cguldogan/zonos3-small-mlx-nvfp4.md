# cguldogan/ZONOS3-Small-MLX-nvfp4

## Resumen

ZONOS3-Small-MLX-nvfp4 es una conversión a Apple Silicon (formato MLX) del modelo de audio ZONOS3-Small de Zyphra, una arquitectura de mezcla de expertos (MoE) de 61.000 millones de parámetros totales con 3,9.000 millones activos, pensada para tareas de audio de extremo a extremo: síntesis de voz, clonación de voz, reconocimiento automático del habla, traducción de voz, diálogo sobre audio y generación de efectos sonoros.

La versión publicada por el usuario cguldogan mantiene los valores cuantizados de los expertos en NVFP4 (4 bits calibrados por Zyphra, sin recuantizar) y conserva los pesos densos en bfloat16, lo que reduce el peso del repositorio a 40,4 GB frente a los 13.435 millones de parámetros del modelo original. El objetivo es hacer viable la ejecución local en equipos Mac con memoria unificada, con un pico de unos 41 GB según las pruebas del autor.

Es relevante porque demuestra que un modelo MoE de audio de gran tamaño puede ejecutarse en hardware de consumo de Apple con calidad numérica muy cercana a la implementación de referencia (diferencias de logits de hasta 0,0006 en float32 y coincidencia del 95,6 % en predicciones de audio en bfloat16), a un ritmo de 0,75-0,85 s por segundo de audio generado una vez calentado el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal de audio; detalles de capas no disponibles |
| Parametros totales | 61.000 millones (según la model card); 13.435.233.216 parámetros registrados en los metadatos del Hub |
| Parametros activos | 3.900 millones |
| Longitud de contexto | No disponible (la transcripción admite llamadas de hasta 300 s de audio) |
| Tipos de cuantizacion | NVFP4 (4 bits) en los expertos, con valores calibrados de Zyphra conservados sin recuantizar; pesos densos en bfloat16 |
| Idiomas soportados | Multilingüe (sin lista detallada de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZONOS3-Small es un modelo de audio con arquitectura de mezcla de expertos (MoE) que integra en un único sistema capacidades de texto a voz, clonación de voz, ASR, traducción de voz, chat sobre audio y generación de sonido. Cuenta con 61.000 millones de parámetros totales y 3.900 millones activos por token. La model card no detalla el número de capas, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión de cguldogan se realizó desde la revisión `80f532a0f8dbc597f04b5858cacd275b03902b6f` del modelo original y se apoya en la librería mlx-audio (rama `zonos3-small` del repositorio de cguldogan). La innovación técnica principal es la preservación exacta de los expertos cuantizados en NVFP4 calibrados por Zyphra, mientras los pesos densos permanecen en bfloat16, lo que permite ejecutar las 48 capas del modelo en Apple Silicon con fidelidad numérica alta respecto a la implementación de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) con control mediante instrucciones de estilo (`instruct`) y etiquetas de pausa como `[pause:1.5]` o efectos como `[laughs]`.
- Clonación de voz a partir de una referencia de audio de 1 a 240 segundos, con la condición de disponer de permiso para usar esa voz.
- Diálogos entre varios hablantes mediante listas de clips de referencia y etiquetas `[speaker:1]`, `[speaker:2]`.
- Reconocimiento automático del habla (transcripción) con la llamada `transcribe`.
- Traducción de voz entre idiomas (por ejemplo, de español a inglés) con la llamada `translate`.
- Chat sobre audio: preguntas y respuestas sobre el contenido de un archivo de audio.
- Generación de efectos sonoros descritos en texto (`generate_sound`) con duración máxima configurable.
- Soporte multilingüe (el listado concreto de idiomas no está disponible).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de modelos de texto.

## Casos de uso

- Audiolibros y narración local en Mac: generar voz sintética de calidad con control de estilo y pausas, ejecutando el modelo íntegramente en un Apple Silicon de 64 GB sin depender de servicios en la nube.
- Clonación de voz con permiso explícito: crear locuciones con la voz de un hablante autorizado a partir de una referencia de 1 a 240 s, útil para doblaje interno o accesibilidad personal.
- Doblaje y traducción de voz: transcribir y traducir grabaciones en un solo flujo (por ejemplo, español a inglés) para previsualizar doblajes antes de la producción final.
- Accesibilidad y lectura de documentos: convertir texto en audio para usuarios con discapacidad visual o para consumo en movilidad, con control de pausas y velocidad mediante la API de `mlx_audio`.
- Generación de efectos de sonido para prototipos: crear ambientes o sonidos breves (lluvia sobre tejado de hojalata, por ejemplo) a partir de descripciones textuales para vídeo, juegos o pruebas de interfaz.
- Análisis y chat sobre grabaciones: transcribir reuniones o entrevistas y hacer preguntas sobre su contenido con la función `chat`, siempre que cada llamada no supere los 300 s de audio.
- Producción de diálogos multi-hablante: generar conversaciones con dos o más voces etiquetadas por hablante para demos, pódcast o material formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, similitud de hablante u otros) en la información disponible. El autor indica explícitamente que no ejecutó ninguno y que las pruebas de transcripción, traducción, chat, generación de sonido y streaming fueron solo comprobaciones rápidas.

Los datos de fidelidad y velocidad publicados por el autor, medidos en un M4 Pro con 64 GB de memoria unificada, son los siguientes:

| Prueba | Resultado |
|---|---|
| Diferencia máxima de logits frente a la implementación de referencia (pesos densos en float32) | 0,0006 |
| Coincidencia de la opción más probable en predicciones de audio (bfloat16) | 95,6 % |
| Coincidencia en predicciones de texto (bfloat16) | 100 % |
| Velocidad en estado caliente | 0,75-0,85 s por segundo de audio |
| Primera ejecución, nueva voz clonada o diálogo | 1,1-2,6 s por segundo de audio |
| Memoria pico | Aproximadamente 41 GB |
| Prueba de transcripción | Seis clips (inglés, alemán, voz clonada, voz descrita, diálogo de dos hablantes) transcritos correctamente por Whisper large-v3-turbo |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 41 GB en pico según las pruebas del autor; el repositorio ocupa 40,4 GB en disco.
- Hardware probado: Apple M4 Pro con 64 GB de memoria unificada.
- No cabe en GPU de consumo con 24 GB o menos; requiere un Mac con al menos 64 GB de memoria unificada, y el autor recomienda cerrar otras aplicaciones grandes.
- No está pensado para GPUs NVIDIA; el formato MLX es específico de Apple Silicon. Para CUDA habría que usar el modelo base Zyphra/ZONOS3-Small en su formato original.
- Despliegue: librería mlx-audio instalada desde la rama `zonos3-small` del repositorio de cguldogan (`pip install "mlx-audio @ git+https://github.com/cguldogan/mlx-audio@zonos3-small"`); no está incluida aún en una release oficial de mlx-audio.
- Latencia y throughput: 0,75-0,85 s de cómputo por segundo de audio en estado caliente; 1,1-2,6 s por segundo de audio en la primera ejecución o al estrenar voz clonada o diálogo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Small-MLX-nvfp4 (esta versión) | 61.000 M totales, 3.900 M activos | Transcripción de hasta 300 s por llamada | Apache 2.0 | Hugging Face, formato MLX para Apple Silicon |
| Zyphra/ZONOS3-Small (base) | 61.000 M totales, 3.900 M activos | No disponible | Apache 2.0 | Hugging Face, formato original |
| Whisper large-v3-turbo | No disponible en la información | No disponible | No disponible en la información | Usado como referencia de transcripción en las pruebas del autor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- No se han ejecutado benchmarks estandar (WER, similitud de hablante); las pruebas de transcripción, traducción, chat, generación de sonido y streaming son superficiales.
- La memoria pico de unos 41 GB limita su uso a equipos Apple con 64 GB o más; en máquinas de 32 GB no es viable.
- La cuantización NVFP4 de los expertos introduce una pérdida de fidelidad respecto al modelo en precisión completa: la coincidencia de predicciones de audio es del 95,6 %, no del 100 %.
- No incluye el normalizador de texto de Zyphra, por lo que los números y abreviaturas pueden leerse de forma incorrecta si su pronunciación importa.
- No admite texto en streaming hacia una locución en curso, ni continuar audio existente, ni transcribir más de 300 s en una sola llamada.
- La clonación de voz exige permiso explícito del hablante; el uso indebido puede vulnerar derechos de imagen y voz.
- El listado concreto de idiomas soportados no está disponible; el etiquetado es simplemente "multilingüe".
- La instalación depende de una rama no publicada de mlx-audio, lo que implica riesgo de cambios incompatibles.
- El modelo está orientado exclusivamente a Apple Silicon; no hay soporte para CUDA en esta conversión.
- Riesgo de alucinación en tareas de transcripción, traducción y chat sobre audio no cuantificado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Zyphra/ZONOS3-Small.

## Enlaces

- Hugging Face: https://huggingface.co/cguldogan/ZONOS3-Small-MLX-nvfp4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Repositorio de mlx-audio con la rama de soporte: https://github.com/cguldogan/mlx-audio/tree/zonos3-small
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
