# jsun39/Future-OPSD-Qwen3-VL-8B-EgoPlan-IT

## Resumen

Future-OPSD-Qwen3-VL-8B-EgoPlan-IT es un ajuste fino de Qwen/Qwen3-VL-8B-Instruct, desarrollado por Jingchen Sun y colaboradores, que aplica la técnica Future-OPSD (on-policy self-distillation con contexto privilegiado) para entrenar razonamiento de previsión sobre vídeo. El modelo resuelve el problema de la planificación de siguiente acción en vídeos egocéntricos: dado un clip observado, predice qué hará la persona a continuación, generando primero una cadena de razonamiento y después una respuesta cerrada.

La innovación principal es que el entrenamiento no requiere etiquetas de respuesta ni trazas de razonamiento: el estudiante solo ve el vídeo observado y muestrea su propio razonamiento y respuesta, mientras un profesor congelado (copia del mismo modelo) ve además los fotogramas futuros reales y, por separado, los de un vídeo no relacionado. La ventaja por token combina el contraste entre futuro real y futuro ajeno con el término de destilación profesor-estudiante.

El modelo tiene 8.767.123.696 parámetros (8,77 mil millones), se distribuye en safetensors bajo licencia Apache-2.0 y está pensado para evaluación en benchmarks de comprensión temporal de vídeo como TwiFF-Bench, SEED-Bench-R1, TempCompass, TemporalBench, Video-MME y MVBench. Es relevante ahora porque demuestra que se puede inducir razonamiento de previsión en VLMs de vídeo usando únicamente pares de vídeo pasado-futuro sin anotar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), no disponible el detalle interno exacto |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un VLM de arquitectura transformer que procesa imagen y vídeo junto con texto. El ajuste se realiza con el objetivo Future-OPSD: para cada consulta, el estudiante ve solo el vídeo observado y genera su razonamiento y respuesta; un profesor congelado (copia del mismo modelo base) ve el vídeo observado más los fotogramas futuros reales como contexto privilegiado, y también se evalúa el mismo vídeo observado con los fotogramas futuros de un vídeo no relacionado. La ventaja por token mezcla el contraste entre futuro real y futuro ajeno con el término de destilación profesor-estudiante, con λ = 0,75 y baseline de media por lote.

El entrenamiento usa EgoPlan-IT (construido a partir de los datos de entrenamiento de SEED-Bench-R1), con los fotogramas futuros como contexto privilegiado y sin etiquetas de respuesta. El schedule es de 100 pasos × 256 consultas (25.600 consultas), una rollout on-policy por consulta, learning rate 1e-6 y 8 GPUs B200. La semilla de datos y rollout es 30, elegida entre 30, 31 y 32 por minimizar el número de puntuaciones por debajo del modelo base en TwiFF-Bench (CoT/Ans./Avg.), SEED-Bench-R1 (L1/L2/L3) y la media general, con desempate por menor déficit total y luego por puntuación in-domain. El modelo está entrenado para razonar y responder con etiquetas reason y answer, y requiere un system prompt específico para reproducir el formato.

## Capacidades

- Comprensión de vídeo y predicción de siguiente acción: dado un clip, predice qué hará la persona a continuación en formato de elección cerrada.
- Razonamiento explícito antes de responder: genera primero una cadena de razonamiento y después la respuesta final, usando etiquetas reason y answer.
- Comprensión temporal de vídeo: evaluación sobre TempCompass, TemporalBench, Video-MME y MVBench.
- Procesamiento multimodal imagen-texto y vídeo-texto (pipeline image-text-to-text).
- Soporte de conversación multi-turno mediante chat template de Qwen3-VL.
- Compatible con endpoints (tag endpoints_compatible) y con vLLM y transformers.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Planificación de siguiente acción en robótica asistencial: dado un vídeo egocéntrico de un operario o usuario, el modelo predice la acción inmediata siguiente para anticipar necesidades de asistencia, aprovechando su entrenamiento específico en EgoPlan-IT.
- Análisis de vídeo egocéntrico en entornos de cocina o industria: a partir de clips de EPIC-KITCHENS, estima la próxima acción del trabajador para detectar desviaciones de procedimiento.
- Evaluación automática de sistemas de previsión de vídeo: sirve como modelo de referencia entrenado con Future-OPSD para comparar contra el Qwen3-VL-8B-Instruct base en TwiFF-Bench y SEED-Bench-R1.
- Investigación en aprendizaje sin etiquetas: reproducir el pipeline de on-policy self-distillation con contexto privilegiado usando el código del repositorio y este checkpoint como punto de partida.
- Asistencia a personas con discapacidad visual: el modelo puede describir la escena observada y anticipar la siguiente acción del usuario para dar avisos contextuales.
- Moderación y análisis de contenido en vídeo: detectar acciones inminentes en clips cortos mediante predicción cerrada y razonamiento previo.
- Prototipado de asistentes de vídeo en producción: despliegue con vLLM y decodificación greedy con presupuesto de razonamiento de 512 tokens para respuestas deterministas.

## Benchmarks y rendimiento

El autor evalúa el modelo en TwiFF-Bench, SEED-Bench-R1 (L1/L2/L3), TempCompass, TemporalBench, Video-MME y MVBench con protocolo vLLM, decodificación greedy, 32 fotogramas, el system prompt indicado y presupuesto de razonamiento de 512 tokens; las respuestas de TwiFF-Bench se puntúan con un juez Qwen3.6-27B. Sin embargo, la información proporcionada no incluye los valores numéricos de estos benchmarks, por lo que no se presentan cifras.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.767 millones de parámetros, en bf16/fp16 se requieren aproximadamente 17,5 GB solo para pesos, más overhead de activaciones y caché KV; el repo ocupa 17,5 GB.
- En cuantización de 8 bits se estiman unos 9 GB de pesos; en 4 bits, unos 4,5-5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: el entrenamiento se realizó con 8 × B200; para inferencia, A100 80 GB, H100 80 GB o L40S 48 GB son adecuadas en bf16.
- Cabe en GPU de consumo: una RTX 4090 de 24 GB puede alojar los pesos en bf16 justos, pero el procesamiento de vídeo a 32 fotogramas y el presupuesto de 512-1024 tokens de generación pueden requerir cuantización o reducción de fotogramas; una RTX 3090 de 24 GB es similar.
- Opciones de despliegue: vLLM (versión 0.16 usada en evaluación, con transformers >= 4.57) y transformers con AutoModelForImageTextToText; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Future-OPSD-Qwen3-VL-8B-EgoPlan-IT | 8,77 B | no disponible | Future-OPSD sobre EgoPlan-IT (sin etiquetas) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8,77 B (mismo base) | no disponible | Instruct generalista | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B (variantes) | 8,77 B | no disponible | Preentrenamiento y ajuste general | Apache-2.0 | Hugging Face |

La comparación principal es contra el modelo base Qwen3-VL-8B-Instruct, del que hereda arquitectura, tamaño y licencia; la diferencia es el ajuste específico para previsión de siguiente acción en vídeo. No se dispone de datos numéricos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Especializado en un dominio estrecho: planificación de siguiente acción en vídeos egocéntricos de EgoPlan-IT; su rendimiento fuera de ese dominio no está documentado.
- Requiere el system prompt específico y el formato de etiquetas reason y answer para funcionar como fue entrenado; usarlo sin ese prompt puede degradar la calidad.
- Riesgo de alucinación en la predicción de acciones futuras, ya que el modelo genera razonamiento libre antes de la respuesta.
- Sesgos conocidos: no documentados en la información disponible; los vídeos de EgoPlan-IT provienen de EPIC-KITCHENS, lo que puede introducir sesgo de dominio (cocina, entorno doméstico, determinadas demografías).
- La licencia del modelo es Apache-2.0, pero los vídeos de entrenamiento de EgoPlan-IT proceden de EPIC-KITCHENS con licencia CC BY-NC 4.0, lo que puede restringir el uso comercial de derivados que reproduzcan esos datos; SEED-Bench-R1 es Apache-2.0.
- Contexto máximo no documentado; clips largos o muchos fotogramas pueden exceder la ventana.
- Idiomas soportados no documentados; el entrenamiento y la evaluación parecen centrados en inglés.
- El checkpoint tiene muy pocas descargas (74) y ningún like, por lo que la validación comunitaria es escasa.
- La evaluación usa un juez Qwen3.6-27B para TwiFF-Bench, lo que introduce dependencia de ese modelo en las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/jsun39/Future-OPSD-Qwen3-VL-8B-EgoPlan-IT
- Paper: https://arxiv.org/abs/2611.26954
- Código: https://github.com/Jingchensun/future-opsd
- Página del proyecto: https://jingchensun.github.io/future-opsd/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset SEED-Bench-R1: https://huggingface.co/datasets/TencentARC/SEED-Bench-R1
