# kelindi/cohere-transcribe-2.0-blurt

## Resumen
`kelindi/cohere-transcribe-2.0-blurt` es una conversión no oficial de `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático del habla (ASR), al formato cuantizado en 8 bits que consume la librería `blurt`, una herramienta de transcripción para Apple silicon desarrollada por el propio autor de la conversión (`kelindi`). El modelo original lo desarrolla Cohere Labs y la conversión se publica bajo Apache 2.0, con 14 idiomas declarados (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).

El objetivo de esta conversión es permitir la inferencia local de un modelo ASR de calidad competitiva en Macs con Apple silicon, sin depender de PyTorch ni de checkpoints safetensors genéricos: el archivo resultante está pensado para ejecutarse únicamente con la librería `blurt` en macOS 26 o superior. La relevancia de la ficha radica en que, a la fecha de corte (2026-12-28), el repositorio tiene 0 descargas y 0 likes, es decir, es un artefacto recién publicado y muy nichado.

El dato técnico más destacable es que la cuantización a 8 bits con una escala por fila apenas degrada la precisión: los errores de palabra reportados por el autor son prácticamente idénticos a los publicados por Cohere (por ejemplo, 1,33 % frente a 1,34 % en VoxPopuli, o 2,75 % frente a 2,75 % en Monsoon). El tamaño del repo es de 2,1 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `CohereLabs/cohere-transcribe-2.0`; la model card no describe la arquitectura interna) |
| Parametros totales | no disponible (el repo pesa 2,1 GB en formato de 8 bits) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, con una escala por fila en las matrices grandes |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato propio de `blurt`, no un checkpoint safetensors de propósito general) |

## Arquitectura y entrenamiento
La model card no aporta detalles sobre la arquitectura del modelo base (capas, tipo de encoder/decoder, número de parámetros ni datos de entrenamiento). Lo que sí se detalla es la transformación aplicada en la conversión: las matrices grandes se redondean a 8 bits con una escala por fila; algunas capas se pliegan entre sí, por ejemplo las escalas de normalización en la capa siguiente; y se eliminan las partes que `blurt` no utiliza. El script de conversión está publicado en `tools/convert_cohere.py` del repositorio de `blurt`.

No se indica si el modelo original se entrenó con RLHF, DPO u otra técnica de alineación, ni el volumen o composición de los datos de entrenamiento. Tampoco se documentan innovaciones técnicas de inferencia más allá de la propia cuantización y del plegado de capas descrito.

## Capacidades
- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Selección explícita de idioma en la línea de comandos mediante el argumento `--language` (por ejemplo, `--language en`).
- Transcripción de audio en formato WAV de 16 kHz, mono y 16 bits.
- Plegado de capas y eliminación de componentes no usados para reducir el peso y simplificar la inferencia en `blurt`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio más allá de la entrada ASR, ni marcas de salida específicas.

## Casos de uso
- Transcripción local de reuniones en Mac con Apple silicon: el archivo se ejecuta con `blurt` sobre ficheros WAV de 16 kHz, lo que permite procesar audio confidencial sin enviarlo a servicios en la nube, siempre que la máquina tenga macOS 26 o superior.
- Subtitulado y generación de actas en inglés y español: el modelo admite `--language en` o `--language es`, y las puntuaciones de WER reportadas (1,33 % en VoxPopuli, 7,11 % en GigaSpeech) lo hacen viable para almohadillado automático de vídeo y notas de voz.
- Verificación de transcripciones en flujos de investigación: al reproducir casi exactamente las métricas del modelo original (diferencias de 0,00–0,03 puntos porcentuales en los seis conjuntos reportados), sirve como referencia local para validar pipelines ASR sin depender de checkpoints de mayor tamaño.
- Evaluación comparativa de cuantización en ASR: el script de conversión y los resultados de la model card permiten reproducir experimentos de 8 bits frente al modelo original en los conjuntos de Open ASR Leaderboard (AMI, Earnings22, URGENT24).
- Procesamiento por lotes en entornos de desarrollo: al ser un único archivo de 2,1 GB que se carga con `blurt`, se integra en scripts de shell o bots de chat en local para transcribir grabaciones cortas de forma repetida.
- Prototipado de asistentes multilingües en equipos de trabajo: los 14 idiomas declarados cubren los principales idiomas europeos y asiáticos, útil para transcribir audios de soporte o feedback de clientes en pruebas de concepto.

## Benchmarks y rendimiento
Resultados de error de palabra (WER) en conjuntos públicos de Open ASR Leaderboard, medidos por el autor de la conversión con su normalizador y sistema de puntuación:

| Conjunto | Este archivo en blurt | Puntuación publicada por Cohere |
|---|---:|---:|
| VoxPopuli | 1,33 % | 1,34 % |
| Monsoon | 2,75 % | 2,75 % |
| Earnings22 | 4,30 % | 4,27 % |
| AMI | 6,54 % | 6,52 % |
| URGENT24 | 6,76 % | 6,77 % |
| GigaSpeech | 7,11 % | 7,11 % |

No se han publicado resultados para MMLU, HumanEval ni otros benchmarks de razonamiento o código, que no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el repositorio ocupa 2,1 GB en disco, por lo que se espera un consumo de memoria del orden de unos pocos GB durante la carga y la ejecución; no se da una cifra exacta en la model card.
- GPU recomendadas: no hay requisitos de GPU CUDA; el único entorno soportado documentado es Apple silicon con macOS 26 o superior.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple silicon (Mac con chip M), al ser el único entorno que ejecuta `blurt`. No se ha verificado su funcionamiento en tarjetas NVIDIA o AMD.
- Opciones de despliegue: `blurt`, compilado con `blood build blurt.main -o ./blurt`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kelindi/cohere-transcribe-2.0-blurt` (esta conversión) | no disponible (8 bits, 2,1 GB) | no disponible | WER de 1,33 % a 7,11 % en Open ASR Leaderboard | Apache 2.0 | Solo Hugging Face, requiere `blurt` y Mac Apple silicon |
| `CohereLabs/cohere-transcribe-2.0` (original) | no disponible | no disponible | WER de 1,34 % a 7,11 % en los mismos conjuntos | Apache 2.0 | Hugging Face, checkpoint estándar |
| Otras alternativas ASR multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación disponible con datos es con el modelo base original, cuyas métricas coinciden casi al décimo porcentual en los seis conjuntos evaluados. No se dispone de información de modelos competidores en la documentación proporcionada.

## Limitaciones y advertencias
- Conversión no oficial: `kelindi/cohere-transcribe-2.0-blurt` no está afiliada a Cohere y no es un checkpoint safetensors de propósito general; solo funciona con la librería `blurt`.
- Requiere Apple silicon y macOS 26 o posterior; no es ejecutable en Linux, Windows ni sobre GPU NVIDIA.
- El audio de entrada debe ser WAV de 16 kHz, mono y de 16 bits; no se documenta soporte de MP3, FLAC ni otros formatos.
- No se describen sesgos conocidos ni riesgos de alucinación específicos en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Las restricciones de licencia comercial son las de Apache 2.0 (uso comercial permitido), pero la falta de documentación sobre el modelo base limita la evaluación de posibles condiciones adicionales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kelindi/cohere-transcribe-2.0-blurt
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Librería `blurt`: https://github.com/kelindi/blurt
- Script de conversión: https://github.com/kelindi/blurt/blob/main/tools/convert_cohere.py
- Benchmarks de referencia mencionados: Open ASR Leaderboard (conjuntos VoxPopuli, Monsoon, Earnings22, AMI, URGENT24 y GigaSpeech)
