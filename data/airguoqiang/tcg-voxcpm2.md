# airguoqiang/TCG-VoxCPM2

## Resumen

TCG-VoxCPM2 es un modelo de síntesis de voz (text-to-speech) especializado en vocalizaciones no verbales, desarrollado por Guoqiang Hu y colaboradores en el marco del NVVSpeech Challenge (Track 2). Se trata de un ajuste fino del baseline VoxCPM2, un modelo de aproximadamente 2.290 millones de parámetros, y su aportación principal es la capacidad de emitir sonidos como risas, toses, suspiros o carraspeos insertados mediante etiquetas textuales directamente en el texto de entrada.

El modelo resuelve un problema concreto de los sistemas TTS convencionales: la ausencia de prosodia no verbal natural en el habla sintetizada. En lugar de limitarse a leer el texto, TCG-VoxCPM2 interpreta etiquetas como `[laugh]`, `[sigh]` o `[cough]` y las vocaliza en la posición exacta en la que aparecen, lo que permite generar habla más expresiva y realista.

Es relevante ahora porque acompaña a una publicación académica (arXiv 2611.35660) sobre destilación de guía contrastiva por etiquetas, y porque ofrece clonación de voz opcional mediante audio de referencia. Su alcance lingüístico se limita al mandarín y al inglés, y su licencia restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (modelo base NVVSpeech-Challenge Track-2); detalles internos no disponibles |
| Parametros totales | 2.290.102.848 (~2,29 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino mandarin (zh), ingles (en) |
| Licencia | NTUITIVE license, solo uso no comercial (pesos upstream Apache-2.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,0 GB |
| Pipeline | text-to-speech |
| Libreria | voxcpm (version 2.0.3) |
| Modelo base | NVVSpeech-Challenge/NVVSpeech-Challenge-Track2-Baseline (finetune) |

## Arquitectura y entrenamiento

TCG-VoxCPM2 es un ajuste fino del baseline VoxCPM2 del NVVSpeech Challenge (Track 2), un modelo de 2,29 mil millones de parámetros. La model card no detalla la arquitectura interna (tipo de transformer, mecanismo de atención o tokenizador acústico), por lo que esa información debe considerarse no disponible. El modelo se distribuye en formato safetensors y se ejecuta mediante la librería `voxcpm` en su versión 2.0.3.

La innovación técnica descrita en el artículo asociado, «Where More Than Which: Distilling Tag-Contrastive Guidance for Non-Verbal Vocalizations», consiste en destilar una guía contrastiva basada en etiquetas para controlar la emisión de vocalizaciones no verbales. El resultado es que el modelo aprende no solo qué sonido emitir, sino dónde colocarlo dentro del flujo del habla. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) en mandarín e inglés a partir de texto.
- Inserción de vocalizaciones no verbales mediante etiquetas en línea: `[breath]`, `[sniff]`, `[laugh]`, `[cry]`, `[cough]`, `[throat clearing]`, `[sneeze]`, `[sigh]`, `[gasp]`, `[snore]`, `[yawn]`, `[hum]`, `[moan]`, `[hiss]`, `[lipsmack]`, `[burp]`.
- Clonación de voz opcional mediante un clip corto de audio de referencia (`--ref_audio`).
- Control de la posición de los sonidos no verbales dentro de la frase.
- Generación de audio en formato WAV mediante el script `infer.py`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Doblaje y localización de contenido audiovisual: el modelo permite insertar suspiros, risas o carraspeos en los puntos exactos del guion, lo que produce un doblaje más natural que un TTS plano en mandarín o inglés.
- Audiolibros y narración expresiva: las etiquetas `[sigh]`, `[breath]` o `[laugh]` permiten dotar de emoción a diálogos de personajes sin necesidad de grabación humana.
- Videojuegos y personajes interactivos: la generación de vocalizaciones no verbales en tiempo de ejecución aporta realismo a NPCs, con clonación de voz para mantener la identidad sonora del personaje.
- Asistentes de voz y sistemas de atención al cliente: la inclusión de `[breath]` y `[cough]` en respuestas sintéticas reduce la sensación de artificialidad en conversaciones largas.
- Accesibilidad y comunicación aumentativa: usuarios que dependen de voz sintetizada pueden generar habla con matices expresivos (risa, suspiro) que los TTS convencionales no ofrecen.
- Investigación en habla expresiva: sirve como referencia reproducible para estudiar la destilación de guía contrastiva por etiquetas y la evaluación de vocalizaciones no verbales en el marco del NVVSpeech Challenge.
- Prototipado de contenido para redes y podcasts: generación rápida de clips con vocalizaciones naturales para pruebas de concepto, siempre dentro del ámbito no comercial que impone la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,29 mil millones de parámetros en safetensors (5,0 GB de repositorio), la inferencia en precisión completa requiere del orden de 5-6 GB solo para pesos, más memoria para activaciones y buffers de audio; en cuantización de 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar funcionamiento en GPUs de consumo con 8-12 GB de VRAM o superiores, pero el autor no lo confirma.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más de VRAM, aunque no está verificado en la información disponible.
- Opciones de despliegue: la librería oficial es `voxcpm` (versión 2.0.3) junto con `soundfile`, mediante el script `infer.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Vocalizaciones no verbales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TCG-VoxCPM2 | ~2,29 B | zh, en | Si (16 etiquetas) | NTUITIVE, no comercial | Hugging Face |
| VoxCPM2 (base) | no disponible | no disponible | No documentado | Apache-2.0 | Hugging Face |
| NVVSpeech-Challenge Track-2 Baseline | no disponible | no disponible | Parcial (baseline del reto) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- Licencia NTUITIVE: el uso comercial está prohibido; para licencia comercial es necesario contactar con el autor (guoqiang002@e.ntu.edu.sg).
- Solo admite mandarín e inglés; no hay soporte documentado para otras lenguas.
- El conjunto de etiquetas no verbales está cerrado a 16 sonidos; no se pueden generar vocalizaciones fuera de esa lista.
- Riesgo de alucinación acústica: la colocación incorrecta de etiquetas o su uso en contextos inadecuados puede producir audio poco natural, aunque no se documentan tasas de error.
- No se documentan sesgos de género, acento o hablante; la clonación de voz con audio de referencia plantea riesgos de suplantación y requiere consentimiento explícito.
- No se especifican límites de longitud de texto ni de contexto; textos largos podrían degradar la calidad o requerir segmentación manual.
- El modelo depende de la librería `voxcpm` en una versión concreta (2.0.3), lo que puede limitar la integración con otros ecosistemas de inferencia.
- No hay información sobre cuantizaciones oficiales ni sobre rendimiento en producción (latencia, throughput, estabilidad).

## Enlaces

- Hugging Face: https://huggingface.co/airguoqiang/TCG-VoxCPM2
- Repositorio de código: https://github.com/coding-sharks/TCG-VoxCPM2
- Demo de muestras de audio: https://coding-sharks.github.io/TCG-VoxCPM2-demo/
- Paper (arXiv): https://arxiv.org/abs/2611.35660
- Modelo base: https://huggingface.co/NVVSpeech-Challenge/NVVSpeech-Challenge-Track2-Baseline
