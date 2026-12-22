# multilingual-tts/CosyVoice-OpenBible-HaitianCreole

## Resumen

CosyVoice-OpenBible-HaitianCreole es un derivado de la familia CosyVoice, un sistema de síntesis de voz (text-to-speech) basado en modelos de lenguaje de gran escala desarrollado originalmente por FunAudioLLM. El repositorio, publicado por el usuario multilingual-tts, ofrece pesos en formato safetensors y ONNX con pipeline `text-to-speech`, orientado a la síntesis multilingüe con clonación de voz zero-shot. El nombre sugiere un ajuste o adaptación sobre datos del proyecto OpenBible para criollo haitiano, aunque la model card no documenta dicho ajuste ni incluye el criollo haitiano en la lista de idiomas declarada.

La relevancia de este repositorio radica en que hereda las capacidades de la arquitectura CosyVoice (cobertura de nueve idiomas, clonación de voz zero-shot, streaming bidireccional con latencias de hasta 150 ms e instrucciones de control de emoción, velocidad y dialecto), pero empaquetadas en un repositorio de 13 GB con formatos de exportación (ONNX) que facilitan el despliegue en entornos de producción sin depender exclusivamente de PyTorch. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Al tratarse de un repositorio con cero descargas y cero likes, y sin métricas propias publicadas, debe considerarse un artefacto experimental o derivado cuya calidad real no está validada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (familia CosyVoice, arquitectura autoregresiva con flow matching; detalles exactos de la variante no disponibles) |
| Parametros totales | No disponible (la variante base CosyVoice 2.0 / Fun-CosyVoice3 declara 0.5B; el tamano exacto de este derivado no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se ofrecen pesos safetensors y ONNX; no se documentan cuantizaciones especificas) |
| Idiomas soportados | zh, en, fr, es, ja, ko, it, ru, de (segun metadatos del repo); el criollo haitiano no aparece en la lista declarada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La familia CosyVoice emplea un enfoque de síntesis de voz basado en modelos de lenguaje: un LLM autoregresivo genera tokens de audio discretos que posteriormente se convierten en forma de onda mediante un módulo de flow matching y un vocoder. Las versiones documentadas en la model card (CosyVoice 1.0 de 300M, CosyVoice 2.0 de 0.5B y Fun-CosyVoice3 de 0.5B) incorporan innovaciones como Repetition Aware Sampling (RAS) para estabilidad en la generación, streaming bidireccional con caché KV y SDPA para optimización del factor de tiempo real, soporte de flow matching en entrenamiento y normalización de texto sin frontend tradicional.

La model card no documenta el proceso de entrenamiento específico de este derivado: no se indica el número de tokens, la composición del dataset, si hubo ajuste fino supervisado, RLHF/DPO o GRPO (aunque la familia sí soporta entrenamiento GRPO según el roadmap). Tampoco se detalla el papel de los datos OpenBible ni por qué el repositorio lleva "HaitianCreole" en el nombre mientras los metadatos declaran nueve idiomas sin incluir el criollo haitiano. Esta discrepancia es una laguna documental relevante.

## Capacidades

- Síntesis de voz multilingüe en nueve idiomas declarados (chino, inglés, francés, español, japonés, coreano, italiano, ruso y alemán).
- Clonación de voz zero-shot, tanto multilingüe como cross-lingual, a partir de audio de referencia.
- Control mediante instrucciones: idioma, dialecto, emoción, velocidad y volumen.
- Streaming bidireccional (texto de entrada y audio de salida) con latencia declarada de hasta 150 ms en la familia CosyVoice 3.0.
- Pronunciación inpainting sobre pinyin chino y fonemas CMU ingleses (capacidad heredada de Fun-CosyVoice 3.0).
- Normalización de texto para números, símbolos especiales y formatos diversos sin frontend tradicional.
- Conversión de voz (voice conversion) en variantes de la familia CosyVoice.
- No se documentan capacidades de visión, audio de entrada distinto de la referencia de voz, ni tool calling.

## Casos de uso

- Audiolibros y narración multilingüe: el modelo puede generar narración en nueve idiomas con control de velocidad y emoción mediante instrucciones, adecuado para catálogos de contenido donde se requiere consistencia de voz entre capítulos.
- Clonación de voz para doblaje: con audio de referencia de un hablante, permite generar versiones en otros idiomas manteniendo el timbre, útil en localización de vídeo y pódcast.
- Asistentes de voz en tiempo real: el soporte de streaming bidireccional con latencia de hasta 150 ms lo hace apto para interfaces conversacionales donde la respuesta hablada debe iniciarse antes de completar el texto.
- Accesibilidad y lectura de contenido: síntesis de documentos, artículos y notificaciones en varios idiomas para usuarios con discapacidad visual, con normalización integrada de números y símbolos.
- Generación de voces para vídeo y publicidad: producción de locuciones con control de emoción y volumen sin necesidad de estudio de grabación.
- Integración en pipelines de datos (posible ajuste a criollo haitiano): dado el nombre del repositorio, podría emplearse en proyectos de acceso a la Biblia o material educativo en criollo haitiano, aunque la ausencia de documentación y de métricas en ese idioma obliga a validar la calidad antes de usarlo en producción.
- Despliegue en entornos con ONNX: la presencia de pesos ONNX facilita la inferencia en runtimes no PyTorch (por ejemplo, servidores ligeros o edge), útil cuando no se dispone de GPU con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para este repositorio en la información disponible. La model card incluye la tabla comparativa de la familia Fun-CosyVoice3-0.5B-2512, que se reproduce a continuación como referencia de la arquitectura base (no de este derivado):

| Modelo | Open-Source | Tamano | test-zh CER (%) ↓ | test-zh SS (%) ↑ | test-en WER (%) ↓ | test-en SS (%) ↑ | test-hard CER (%) ↓ | test-hard SS (%) ↑ |
|---|---|---|---|---|---|---|---|---|
| Human | - | - | 1.26 | 75.5 | 2.14 | 73.4 | - | - |
| Seed-TTS | No | - | 1.12 | 79.6 | 2.25 | 76.2 | 7.59 | 77.6 |
| F5-TTS | Si | 0.3B | 1.52 | 74.1 | 2.00 | 64.7 | 8.67 | 71.3 |
| Spark TTS | Si | 0.5B | 1.2 | 66.0 | 1.98 | 57.3 | - | - |
| CosyVoice2 | Si | 0.5B | 1.45 | 75.7 | 2.57 | 65.9 | 6.83 | 72.4 |
| FireRedTTS2 | Si | 1.5B | 1.14 | 73.2 | 1.95 | 66.5 | - | - |
| Index-TTS2 | Si | 1.5B | 1.03 | 76.5 | 2.23 | 70.6 | 7.12 | 75.5 |
| VibeVoice-1.5B | Si | 1.5B | 1.16 | 74.4 | 3.04 | 68.9 | - | - |
| HiggsAudio-v2 | Si | 3B | 1.50 | 74.0 | 2.44 | 67.7 | - | - |
| VoxCPM | Si | 0.5B | 0.93 | 77.2 | 1.85 | 72.9 | 8.87 | 73.0 |
| Fun-CosyVoice3-0.5B-2512 | Si | 0.5B | 1.21 | 78.0 | 2.24 | 71.8 | 6.71 | 75.8 |
| Fun-CosyVoice3-0.5B-2512_RL | Si | 0.5B | 0.81 | 77.4 | 1.68 | 69.5 | 5.44 | 75.0 |

## Requisitos de hardware

- VRAM estimada: no disponible para este derivado concreto. Como referencia, la variante base de 0.5B en precisión completa requiere aproximadamente 2-4 GB de VRAM para inferencia, y menos con cuantización o exportación ONNX.
- GPU recomendadas: no especificadas en la información disponible. La familia CosyVoice se ejecuta en GPUs NVIDIA con CUDA; la model card menciona soporte de runtime Triton TRT-LLM y vLLM para CosyVoice2, lo que indica compatibilidad con GPUs de datacenter (A100, H100) y consumer de gama alta.
- Cabe en GPU consumer: previsiblemente sí en RTX 3060/4060 o superiores dado el tamaño de la variante base, aunque no hay confirmación para este repositorio.
- Opciones de despliegue: el repositorio incluye pesos ONNX, lo que permite inferencia con ONNX Runtime; la familia ofrece scripts de despliegue con FastAPI, soporte vLLM, Triton TRT-LLM y servidor Gradio en ModelScope. No se documenta soporte de llama.cpp ni Ollama (no aplica a TTS).
- Latencia y throughput: la familia declara latencia de hasta 150 ms en modo streaming; no hay mediciones específicas para este derivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test-zh CER / test-en WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyVoice-OpenBible-HaitianCreole (este) | No disponible (base 0.5B) | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| CosyVoice2-0.5B | 0.5B | No disponible | 1.45% / 2.57% | Apache 2.0 | Hugging Face, ModelScope |
| Fun-CosyVoice3-0.5B-2512 | 0.5B | No disponible | 1.21% / 2.24% | Apache 2.0 | Hugging Face, ModelScope |
| F5-TTS | 0.3B | No disponible | 1.52% / 2.00% | Apache 2.0 (open-source) | Hugging Face |
| VoxCPM | 0.5B | No disponible | 0.93% / 1.85% | No disponible | Hugging Face |

La comparativa se basa en los datos de la tabla de evaluación de la model card; este derivado no aporta métricas propias, por lo que su rendimiento relativo es desconocido.

## Limitaciones y advertencias

- Discrepancia documental: el nombre del repositorio indica criollo haitiano, pero los metadatos de idioma no lo incluyen y la model card no describe ningún ajuste ni evaluación en ese idioma. No debe asumirse calidad en criollo haitiano sin validación.
- Sin métricas propias: no hay benchmarks, evaluaciones ni demos específicas de este derivado; el rendimiento real es desconocido.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que sugiere un artefacto no revisado por la comunidad.
- Riesgo de alucinación y artefactos de audio: como todo TTS generativo, puede producir pronunciaciones incorrectas, prosodia antinatural o artefactos, especialmente en idiomas o dominios poco representados en el entrenamiento.
- Sesgos: los modelos TTS heredan sesgos de los datos de voz (acentos, géneros, edades) y pueden reproducir estereotipos en la clonación; no se documentan medidas de mitigación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la clonación de voz plantea riesgos legales y éticos (suplantación, deepfakes) que deben gestionarse con consentimiento explícito del hablante.
- Dependencias de despliegue: la instalación de la familia CosyVoice requiere clonar el repositorio con submódulos, entorno Conda con Python 3.10 y dependencias como sox; los pesos ONNX pueden simplificar la inferencia pero no se documenta el flujo exacto para este derivado.
- Tamaño del repositorio: 13 GB, lo que implica costes de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/multilingual-tts/CosyVoice-OpenBible-HaitianCreole
- Repositorio CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- Paper Fun-CosyVoice 3.0: https://arxiv.org/abs/2505.17589
- Paper CosyVoice 2.0: https://arxiv.org/abs/2412.10117
- Paper CosyVoice 1.0: https://arxiv.org/abs/2407.05407
- Demos Fun-CosyVoice 3.0: https://funaudiollm.github.io/cosyvoice3/
- Demos CosyVoice 2.0: https://funaudiollm.github.io/cosyvoice2/
- Demos CosyVoice 1.0: https://fun-audio-llm.github.io
- Modelo base Fun-CosyVoice3-0.5B-2512 (Hugging Face): https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Modelo base CosyVoice2-0.5B (Hugging Face): https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- Modelo base CosyVoice-300M (Hugging Face): https://huggingface.co/FunAudioLLM/CosyVoice-300M
- ModelScope Fun-CosyVoice3-0.5B-2512: https://www.modelscope.cn/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- ModelScope CosyVoice2-0.5B: https://www.modelscope.cn/models/iic/CosyVoice2-0.5B
- ModelScope CosyVoice-300M: https://www.modelscope.cn/models/iic/CosyVoice-300M
- Conjunto de evaluación CV3-Eval: https://github.com/FunAudioLLM/CV3-Eval
