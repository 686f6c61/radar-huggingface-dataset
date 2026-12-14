# alphaedge-ai/whisper-medium-bak-32768

## Resumen

`whisper-medium-bak-32768` es una variante podada (*trimmed*) de `openai/whisper-medium` especializada en el idioma bashkir (código ISO `ba`), publicada por el usuario `alphaedge-ai`. El modelo conserva la arquitectura encoder-decoder transformer original de Whisper (Radford et al., 2022) para reconocimiento automático del habla, pero reduce el vocabulario del tokenizador de 51.865 a 32.768 tokens mediante la técnica de *trimming*, eliminando los tokens poco relevantes para el bashkir.

La poda reduce el número de parámetros de 763.857.920 a 744.302.592 (un 2,56% menos) y el tamaño del repositorio a 1,5 GB, manteniendo la licencia Apache 2.0 del modelo base. El objetivo es obtener un modelo de ASR más ligero y con menor huella de memoria para un único idioma, a costa de degradar el rendimiento en otros idiomas cuyo vocabulario se ha visto recortado.

Es relevante para desarrolladores que necesitan desplegar ASR en bashkir en entornos con recursos limitados, aunque su adopción actual es muy baja (26 descargas, 0 likes) y no se han publicado evaluaciones de rendimiento específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 744.302.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | bashkir (`ba`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder-decoder transformer entrenado con supervisión débil a gran escala sobre pares audio-transcripción (Radford et al., 2022, arXiv:2212.04356). No se ha realizado un reentrenamiento completo; la modificación consiste en una reducción del vocabulario del tokenizador de 51.865 a 32.768 tokens (36,82% de reducción) mediante el método de *trimming* descrito en el blog de Hugging Face.

La selección de tokens a conservar se realizó minando 179.964 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en bashkir. Como consecuencia, los tokens eliminados dejan de estar disponibles, lo que degrada la capacidad del modelo en idiomas distintos del bashkir. No se documentan etapas de RLHF, DPO ni ajuste fino adicional tras la poda.

## Capacidades

- Reconocimiento automático del habla (ASR) en bashkir, con transcripción de audio a texto.
- Soporte de la tarea de transcripción y traducción heredada de Whisper (parámetro `task` en `generate_kwargs`), aunque el rendimiento en otros idiomas no está garantizado tras la poda.
- Procesamiento de audio muestreado a 16 kHz, con ventanas de 30 segundos propias de Whisper.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.

## Casos de uso

- Transcripción de audio en bashkir para archivística o documentación: el modelo convierte grabaciones en texto para digitalizar contenido oral en bashkir con un modelo de 744 M de parámetros, adecuado para entornos con memoria limitada.
- Subtitulado automático de vídeo en bashkir: integrado en un pipeline de `transformers`, genera transcripciones que pueden sincronizarse como subtítulos en plataformas de contenido regional.
- Atención al cliente en bashkir: permite transcribir llamadas o mensajes de voz de usuarios bashkir para su posterior análisis o enrutamiento, aprovechando el menor consumo de memoria frente al modelo original.
- Investigación lingüística sobre bashkir: facilita la creación de corpus orales transcritos para estudios fonéticos o léxicos, con un modelo especializado en el idioma.
- Despliegue en dispositivos con recursos limitados: al reducir el vocabulario y el tamaño del repositorio a 1,5 GB, el modelo es más viable en GPUs consumer o entornos edge que la versión completa de Whisper medium.
- Pipelines de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en bashkir, con un coste computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparativas cuantitativas frente al modelo original u otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 744 M de parámetros en fp32 se requieren aproximadamente 3 GB de VRAM, y en fp16 alrededor de 1,5 GB (estimación basada en el tamaño de parámetros, no documentada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, así como en A100 o H100 para despliegues de mayor escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM según la precisión utilizada.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-bak-32768 | 744.302.592 | no disponible (ventanas de 30 s) | bashkir | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | no disponible (ventanas de 30 s) | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo comparado más directo es `openai/whisper-medium`, del que deriva: comparte arquitectura y licencia, pero el podado reduce un 2,56% los parámetros y un 36,82% el vocabulario, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para bashkir; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens de vocabulario no relevantes para `ba`.
- No se han publicado métricas de evaluación (WER u otras), por lo que no hay evidencia cuantitativa de que el rendimiento sea equivalente al modelo original en bashkir.
- Riesgo de alucinación y errores de transcripción propio de los modelos Whisper, especialmente en audio con ruido, acentos marcados o vocabulario técnico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el método de trimming deben citarse según corresponda.
- Adopción muy baja (26 descargas, 0 likes) y sin validación comunitaria documentada; se recomienda evaluar en el caso de uso concreto antes de llevarlo a producción.
- No se documentan opciones de cuantizacion ni formatos alternativos a safetensors, lo que puede limitar el despliegue en entornos que requieran GGUF u otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-bak-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
