# Anadilorg/Anadil_Laz_TTS

## Resumen

Anadil_Laz_TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por Anadilorg para el idioma laz (ISO 639-3: `lzz`), una lengua de la familia kartveliana o suroccidental caucásica hablada principalmente en el noreste de Turquía. El modelo se ha obtenido mediante un ajuste fino completo (full fine-tune) del modelo base openbmb/VoxCPM2, con 2.290.004.544 parámetros, sobre 51.601 segmentos de audio de un único hablante procedentes del corpus Mozilla Common Voice Laz 27.0. Es el primer modelo de la familia Anadil que distribuye los pesos completos en lugar de un adaptador LoRA.

El modelo resuelve un problema de baja disponibilidad de recursos: el laz es una lengua de bajos recursos con escasa presencia en sistemas TTS comerciales o de código abierto. Anadil_Laz_TTS ofrece síntesis de voz con clonación de hablante por referencia de audio, salida a 48 kHz y licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque sustituye a MozilLaz (adaptador LoRA sobre VoxCPM2, ~21.071 segmentos y 2.000 pasos) con aproximadamente 2,5 veces más datos de entrenamiento, 5 veces más pasos (10.000) y un ajuste completo del modelo. El paquete es autocontenido: no requiere descargar el modelo base ni pesos LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (modelo base openbmb/VoxCPM2); detalles internos de la arquitectura no disponibles |
| Parametros totales | 2.290.004.544 (~2,29 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en F32 |
| Idiomas soportados | laz (`lzz`) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, F32, 577 tensores, ~8,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/VoxCPM2, un sistema TTS de 2,29 mil millones de parámetros, y se somete a un ajuste fino completo de todos los pesos (full fine-tune), no a un adaptador LoRA. La model card no detalla la arquitectura interna del base (tipo de encoder de texto, decoder acústico, vocoder o mecanismo de clonación), por lo que no se puede especificar si emplea transformer, difusión o arquitectura híbrida. La salida de audio se genera a 48 kHz.

El entrenamiento utiliza 51.601 segmentos de un único hablante (`spk_tmp_001`) procedentes de Mozilla Common Voice Laz 27.0, durante 10.000 pasos hasta el checkpoint final. No se documenta el número de tokens de audio, la composición exacta del dataset, ni si hubo etapas de RLHF, DPO u optimización perceptual adicional. El modelo realiza clonación de voz condicionada a un clip de referencia WAV: para el hablante de entrenamiento se puede usar `samples/1.wav`, y para otras voces se aporta una grabación propia. La innovación principal respecto al predecesor es el paso de LoRA a ajuste completo con un volumen de datos y pasos notablemente mayor.

## Capacidades

- Síntesis de voz (text-to-speech) en laz a partir de texto escrito en caracteres latinos con diacríticos propios de la ortografía laz.
- Clonación de hablante mediante audio de referencia (reference WAV), incluyendo la voz del hablante de entrenamiento.
- Salida de audio a 48 kHz.
- Generación por lotes de las frases de ejemplo incluidas en el repositorio mediante `--list-samples`.
- Interfaz de línea de comandos (`inference.py`) y API de Python.
- Modelo autocontenido: no requiere el modelo base ni pesos LoRA adicionales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de la referencia ni modo thinking.
- Capacidad multilingüe: limitada al laz; no se declaran otros idiomas.

## Casos de uso

- Preservación y revitalización lingüística: generar audiolibros, material didáctico y grabaciones de vocabulario en laz para escuelas y comunidades, aprovechando que el modelo cubre una lengua con pocos recursos digitales.
- Accesibilidad para hablantes de laz: convertir textos administrativos, noticias o documentación en audio para personas con discapacidad visual o dificultades lectoras, con una voz consistente gracias al hablante único.
- Locución para medios locales: producir narraciones para radios comunitarias o vídeos divulgativos en laz sin necesidad de un estudio de grabación, usando un clip de referencia del locutor deseado.
- Investigación en TTS de bajos recursos: servir como punto de partida o línea base para experimentos de ajuste fino, evaluación de inteligibilidad y comparación con MozilLaz u otros sistemas en una lengua kartveliana.
- Desarrollo de asistentes de voz específicos: integrar el modelo en prototipos de lectura de textos, avisos o interfaces habladas en laz dentro de aplicaciones comunitarias o educativas.
- Documentación y archivado sonoro: sintetizar transcripciones del corpus Common Voice u otros textos laz para generar versiones de audio normalizadas y comparables con grabaciones originales.
- Evaluación de clonación de voz: emplear la referencia WAV para estudiar la fidelidad de la clonación en una lengua con fonología y prosodia poco representadas en modelos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas automáticas de calidad (WER, UTMOS y similares) aún no se han calculado, y que los cinco ejemplos de audio incluidos son frases vistas durante el entrenamiento y sintetizadas usando su propia grabación original como referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en F32 (~8,5 GB) se necesita al menos ~9-10 GB de VRAM solo para los pesos; con overhead de activaciones y audio, se recomienda 12-16 GB o más.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para mayor throughput; una RTX 3090 o 4080 de 16 GB podría ser suficiente en F32 con margen ajustado.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, 3090, 4090 Mobile de 16 GB). En GPUs de 8-12 GB requeriría cuantización, que no se documenta.
- Opciones de despliegue: la librería `voxcpm` junto con PyTorch y torchaudio; el repositorio incluye `inference.py` para CLI y API Python. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son entornos orientados a LLM, no a este TTS).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto/datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anadil_Laz_TTS | ~2,29 B (full fine-tune) | laz (`lzz`) | 51.601 segmentos, 10.000 pasos | MIT | Hugging Face, pesos completos |
| MozilLaz (Anadilorg) | Adaptador LoRA sobre VoxCPM2 | laz (`lzz`) | ~21.071 segmentos, 2.000 pasos | MIT | Hugging Face, requiere base VoxCPM2 |
| openbmb/VoxCPM2 | ~2,29 B (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de información sobre otros sistemas TTS específicos para laz ni sobre resultados comparativos de calidad entre Anadil_Laz_TTS, MozilLaz y VoxCPM2. Los datos de la comparativa proceden únicamente de la model card y de los metadatos del repositorio.

## Limitaciones y advertencias

- Entrenado con un único hablante (`spk_tmp_001`); la variedad de voces y estilos prosódicos es limitada y la clonación de otras voces depende de la calidad del clip de referencia.
- No se han calculado métricas objetivas de calidad (WER, UTMOS); los ejemplos publicados son frases vistas en entrenamiento y con referencia de la propia grabación, por lo que no constituyen una evaluación fuera de muestra.
- Riesgo de alucinación o artefactos acústicos en textos con ortografía laz poco frecuente, préstamos, números o puntuación atípica; no hay datos sobre robustez en esos casos.
- Cobertura limitada al laz; no debe esperarse un rendimiento fiable en turco, georgiano u otras lenguas aunque compartan alfabeto o fonemas.
- El corpus de origen (Mozilla Common Voice) puede introducir sesgos de edad, género, acento o registro del hablante y de los voluntarios que grabaron.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de Mozilla Common Voice para los datos de entrenamiento y citar adecuadamente el corpus.
- Para producción, verificar la inteligibilidad con hablantes nativos y considerar la falta de soporte documentado de cuantización o de servidores de inferencia escalables.
- El repositorio tiene un tamaño de 9,6 GB y pocas descargas (43) y likes (0) en el momento de la consulta; la madurez y el mantenimiento del proyecto son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Laz_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Predecesor MozilLaz: https://huggingface.co/Anadilorg/MozilLaz
- Dataset Mozilla Common Voice Laz 27.0: https://mozilladatacollective.com/datasets/cmu5wdvdc00csnq07kziz5tgq
- Muestras de audio originales y sintetizadas: https://huggingface.co/Anadilorg/Anadil_Laz_TTS/tree/main/samples
