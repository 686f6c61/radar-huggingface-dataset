# entropicarcade/Entropic-Arcade-Radio-400-Piper

## Resumen

Entropic-Arcade-Radio-400-Piper es un modelo de sintesis de voz (text-to-speech) en ingles, publicado por entropicarcade, que empaqueta una exportacion ONNX del modelo Piper LibriTTS-R Medium de Rhasspy junto con una seleccion fija de 400 voces de las 904 disponibles en el modelo original. El objetivo es reproducir el reparto de voces ("cast") del videojuego Entropic Arcade: el juego elige entre esas 400 voces y conserva el orden exacto para que un piloto recurrente mantenga siempre la misma voz. El repositorio ocupa aproximadamente 0,1 GB y se distribuye como `model.onnx` mas `tokens.txt`, sin configuracion JSON de la CLI de Piper.

Tecnicamente es un modelo VITS (variational inference with adversarial learning for end-to-end text-to-speech) exportado a ONNX Runtime, con fonemizacion mediante eSpeak NG en modo IPA (`en-us`). La salida es audio mono a 22.050 Hz que el juego re-muestrea a 24 kHz y procesa despues (filtrado de radio, cuantizacion a 8 bits y "chop"). La relevancia practica es limitada fuera de su contexto: no es un modelo nuevo ni un checkpoint afinado, sino una redistribucion con metadatos adaptados para sherpa-onnx y una tabla de identificadores de hablante (`cast.csv`) que fija el orden del reparto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no acepta contexto de texto libre) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx`) |
| Idiomas soportados | ingles (`en`); fonemizacion con eSpeak NG `en-us` en modo IPA |
| Licencia | no disponible en el repositorio; el corpus de origen (LibriTTS-R) es CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx`) + tabla de tokens (`tokens.txt`) |

Datos adicionales de la exportacion:

| Aspecto | Valor |
|---|---|
| Frecuencia de muestreo de salida | 22.050 Hz, mono, float |
| Numero de hablantes seleccionados | 400 de 904 del modelo Piper LibriTTS-R Medium |
| Escalas recomendadas | `[0.333, 1.0, 0.333]` |
| Entradas del grafo | `input` int64 [1, N], `input_lengths` int64 [1], `scales` float32 [3], `sid` int64 [1] |
| SHA-256 de `model.onnx` | `7c7acf30604efda3545a506628a66959add1b33ba71e54cd7efb29974de17ba7` |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Piper LibriTTS-R Medium de Rhasspy, una arquitectura VITS que combina un codificador de texto, un prior variacional, un decodificador acustico y un vocoder neuronal en un unico grafo end-to-end. El texto se convierte primero a fonemas IPA con eSpeak NG y luego a identificadores de token mediante `tokens.txt`; el hablante se selecciona con el tensor `sid` (entero de 64 bits de forma [1]) y el ritmo/entonacion se controlan con el tensor `scales` de tres valores.

El entrenamiento original se realizo sobre LibriTTS-R (OpenSLR 141), corpus de voz en ingles derivado de LibriTTS con restauracion de audio, publicado por Koizumi y colaboradores bajo licencia CC BY 4.0. Los detalles completos de entrenamiento estan en el `MODEL_CARD` upstream del repositorio de Piper. Esta publicacion concreta no entrena ni afina pesos: conserva el modelo original, adapta los metadatos ONNX para sherpa-onnx y anade `cast.csv`, que mapea el orden del reparto del juego al `Piper ID` usado como `sid`. La lista de voces se apoya en las descripciones de hablante de Parler-TTS (`libritts-r-filtered-speaker-descriptions`), con 300 voces etiquetadas como americanas y 100 con otras etiquetas de acento; el autor advierte que esas etiquetas son estimaciones.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida mono float a 22.050 Hz.
- Seleccion de voz entre 400 hablantes mediante el tensor `sid` (identificadores documentados en `cast.csv`).
- Control de prosodia basico a traves del tensor `scales` de tres valores (el autor recomienda `[0.333, 1.0, 0.333]`).
- Fonemizacion IPA con eSpeak NG (`en-us`), con tabla de tokens propia en lugar de configuracion JSON de Piper.
- Integracion directa con ONNX Runtime y con runtimes compatibles con VITS/sherpa-onnx.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo "thinking"; es exclusivamente un modelo TTS.
- No incluye el filtrado de radio, la cuantizacion a 8 bits ni el efecto "chop": esos pasos los aplica el juego despues de la sintesis.

## Casos de uso

- Reproduccion fiel del reparto de voces de Entropic Arcade: cargando `cast.csv` en orden y usando la columna `Piper ID` como `sid`, cualquier runtime VITS/ONNX reproduce la misma voz para un mismo piloto recurrente.
- Doblaje o narracion de contenido en ingles con multiples personajes: las 400 voces permiten asignar un `sid` distinto a cada personaje sin reentrenar ni cambiar de modelo.
- Prototipado de interfaces de voz en ingles: el modelo cabe en 0,1 GB y se ejecuta con ONNX Runtime, lo que permite generar avisos y prompts de voz en local sin depender de servicios en la nube.
- Integracion en motores de juego y pipelines de audio: la salida a 22.050 Hz se re-muestrea facilmente a 24 kHz o 48 kHz y se puede encadenar con efectos (filtros, distorsion, compresion) como hace el propio juego.
- Generacion de audio para sherpa-onnx: el export esta adaptado a ese runtime, por lo que sirve como ejemplo funcional de integracion de un VITS con tabla de tokens en lugar de JSON de Piper.
- Pruebas de calidad y comparativas de voces: al conservar 400 hablantes del mismo checkpoint, permite evaluar variabilidad de timbre y prosodia entre hablantes con un unico grafo ONNX.
- Sintesis offline en dispositivos con recursos limitados: al ser un modelo VITS medium en ONNX, es viable en CPU y en equipos sin GPU dedicada para generacion por lotes de clips cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, RTF) ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa ~0,1 GB, por lo que el modelo es de tamano reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un VITS medium en ONNX Runtime, no requiere GPU de datacenter (A100, H100) ni una RTX 4090 para funcionar.
- Cabe en GPU consumer: si, en cualquier GPU con soporte ONNX Runtime (CUDA o DirectML), y tambien en CPU.
- Opciones de despliegue: ONNX Runtime con un runner VITS, sherpa-onnx (los metadatos fueron adaptados para este runtime) y cualquier integracion que respete las entradas `input`, `input_lengths`, `scales` y `sid`. No se distribuye configuracion JSON de la CLI de Piper, por lo que el uso directo con `piper` no esta documentado.
- Latencia y throughput estimados: no disponibles; no se publican medidas de RTF ni de tiempo de sintesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Entropic-Arcade-Radio-400-Piper | no disponible | texto en ingles, 400 voces | en | no disponible (corpus origen CC BY 4.0) | Hugging Face, ONNX + tokens.txt |
| Piper LibriTTS-R Medium (Rhasspy) | no disponible | texto en ingles, 904 voces | en | no disponible en la informacion | Hugging Face (`rhasspy/piper-voices`), ONNX + JSON de configuracion |
| Modelos Piper de otras voces (p. ej. `en_US` de `rhasspy/piper-voices`) | no disponible | texto, una o varias voces segun checkpoint | en y otros | no disponible en la informacion | Hugging Face, ONNX + JSON |

La diferencia clave frente al modelo upstream es el subconjunto de voces (400 de 904) y el formato de configuracion: esta version usa `tokens.txt` y metadatos adaptados para sherpa-onnx, mientras que el Piper original usa un JSON de configuracion de la CLI. No se dispone de datos de rendimiento para comparar calidad de sintesis entre ambos.

## Limitaciones y advertencias

- Solo ingles: la fonemizacion esta fijada a eSpeak NG `en-us`; no hay soporte documentado para otros idiomas o acentos mas alla de las etiquetas estimadas del reparto.
- Las etiquetas de acento de `cast.csv` (300 americanas, 100 con otras etiquetas) son estimaciones del autor, no verificaciones formales.
- La licencia del repositorio figura como "no disponible"; el corpus de origen (LibriTTS-R) es CC BY 4.0, pero no se documenta la licencia de los pesos ni de la exportacion, lo que supone un riesgo para uso comercial.
- No se publican benchmarks de calidad (MOS, inteligibilidad, WER), por lo que no hay evidencia objetiva de rendimiento.
- El modelo no realiza el procesado de radio del juego (filtrado, 8 bits, chop); quien lo use fuera de Entropic Arcade debe aplicar su propio post-procesado.
- Requiere aportar por separado el runtime (ONNX Runtime o sherpa-onnx) y los datos de eSpeak NG; el repositorio no los incluye.
- La salida es a 22.050 Hz y hay que re-muestrearla si el destino trabaja a 24 kHz o 48 kHz.
- Riesgo de alucinacion no aplica en el sentido habitual de LLM, pero si existen artefactos de sintesis propios de VITS en textos largos o fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/entropicarcade/Entropic-Arcade-Radio-400-Piper
- `model.onnx`: https://huggingface.co/entropicarcade/Entropic-Arcade-Radio-400-Piper/resolve/main/model.onnx
- `tokens.txt`: https://huggingface.co/entropicarcade/Entropic-Arcade-Radio-400-Piper/resolve/main/tokens.txt
- Modelo Piper de origen (Rhasspy, LibriTTS-R Medium): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/libritts_r/medium
- Corpus LibriTTS-R: https://openslr.org/141/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Descripciones de hablante Parler-TTS: https://huggingface.co/datasets/parler-tts/libritts-r-filtered-speaker-descriptions
- Sitio del proyecto Entropic Arcade: https://entropicarcade.com/
