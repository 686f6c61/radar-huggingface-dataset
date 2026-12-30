# kkt94/Llama-V-JEPA-LM-Qwen3-30B-A3B

## Resumen
Llama-V-JEPA-LM-Qwen3-30B-A3B es el modelo de lenguaje y vídeo de mayor tamaño de la familia Llama-V-JEPA-LM, desarrollada por el usuario kkt94. Combina un codificador de vídeo congelado de tipo world model (V-JEPA 2.1, ViT-G) con el modelo de lenguaje MoE Qwen3-30B-A3B (30,5B parámetros totales y aproximadamente 3,3B activos por token) mediante un puente espectral que convierte cada clip de 32 fotogramas en 1.024 tokens visuales.

El modelo está entrenado con supervisión contrafactual: a partir de vídeos públicos se generan transformaciones a nivel de píxel que producen variantes con respuestas equilibradas, de modo que el LLM aprende a leer la dinámica de la escena (dirección, velocidad, orden temporal, estado) codificada por el encoder. Se entrenó con 4,50M de muestras públicas y alcanza una media de 69,49 en 12 métricas sobre 11 benchmarks de vídeo, frente a 63,33 de Qwen3-VL-30B-A3B, el modelo abierto de vídeo-lenguaje construido sobre el mismo backbone.

Su relevancia actual radica en que demuestra que un encoder de vídeo basado en world models, acoplado a un LLM MoE de acceso abierto bajo licencia Apache-2.0, puede superar a modelos de vídeo-lenguaje de su misma categoría en 9 de las 12 métricas evaluadas, manteniendo además las capacidades matemáticas y de lenguaje del backbone original (GSM8K 88,7). El prefijo "Llama" del nombre se debe a que los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, cuya licencia exige ese prefijo a los modelos entrenados con él.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (LLM Qwen3-30B-A3B + encoder de vídeo V-JEPA 2.1 ViT-G congelado + puente espectral) |
| Parámetros totales | 32.399.687.680 (32,4B según metadatos del Hub; 30,5B en el LLM según la model card) |
| Parámetros activos | Aproximadamente 3,3B por token (MoE, 8 expertos activados por token, según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se distribuyen pesos safetensors; no se indican cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento
El modelo acopla un codificador de vídeo congelado V-JEPA 2.1 (ViT-G) que actúa como world model, con el LLM Qwen3-30B-A3B de arquitectura mixture-of-experts (8 de los expertos activados por token, con unos 3,3B parámetros activos de un total de 30,5B). Un puente espectral proyecta las representaciones del encoder de vídeo a 1.024 tokens visuales por cada clip de 32 fotogramas, que el LLM consume junto con el texto de la pregunta.

El entrenamiento se basa en supervisión contrafactual sobre 4,50M de muestras públicas: transformaciones de píxel sobre vídeos públicos generan variantes equilibradas en respuestas fijadas por construcción y que solo difieren en la dinámica de la escena, lo que fuerza al LLM a interpretar dirección, velocidad, orden y estado. El modelo hereda las capacidades de lenguaje y matemáticas del backbone Qwen3-30B-A3B. La model card menciona que el entrenamiento incluyó el split FGQA del dataset PLM-Video-Human (salida de Llama 3.2). No se especifica en la información disponible si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Respuesta a preguntas sobre vídeo (video question answering) con clips de 32 fotogramas convertidos en 1.024 tokens visuales.
- Razonamiento temporal y de dinámica: dirección, velocidad, orden de eventos y cambio de estado.
- Extracción de características de vídeo y modelado de mundo (pipeline feature-extraction, tags video-language-model y world-model).
- Capacidades de lenguaje general y matemáticas heredadas del backbone Qwen3-30B-A3B (GSM8K 88,7; MATH-hard 60,0 según la model card).
- Procesamiento multimodal vídeo-texto (pipeline video-text-to-text).
- Inferencia optimizada con FlashAttention 2 en modo batch y despliegue con vLLM, SGLang y TokenSpeed (actualización de diciembre de 2026).
- Soporte de etiquetas think heredado de Qwen3: no disponible en la información proporcionada sobre si se preserva en el ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte multilingüe: limitado a inglés según los metadatos.

## Casos de uso
- Análisis de contenido audiovisual automatizado: catalogar y describir clips de vídeo de 32 fotogramas respondiendo a preguntas sobre lo que ocurre, el orden de los eventos y la dirección del movimiento, gracias al encoder de world model que captura dinámicas.
- Moderación y verificación de vídeo: comprobar si una secuencia muestra una acción concreta (por ejemplo, un objeto que se mueve en cierta dirección) explotando la sensibilidad al tiempo y a la dinámica demostrada en benchmarks como SSv2 (93,1) y NExT-QA (82,2).
- Sistemas de vigilancia y monitorización industrial: detectar cambios de estado y transiciones temporales en grabaciones cortas, aprovechando el rendimiento en PerceptionTest (78,0) y TemporalBench binario (75,8).
- Investigación en world models y representación de vídeo: usar el modelo como base para estudiar cómo un encoder de vídeo congelado basado en JEPA transmite información dinámica a un LLM MoE.
- Asistentes para análisis de vídeos de laboratorio o didácticos: responder preguntas sobre procedimientos, orden de pasos y velocidad de cambios en clips breves, con la ventaja de que el modelo conserva el razonamiento matemático del backbone.
- Pipelines de datos de vídeo a gran escala: integrar el modelo sobre vLLM o SGLang para generar anotaciones y preguntas-respuestas en lote con FlashAttention 2 (actualización de diciembre de 2026).
- Evaluación comparativa de modelos de vídeo-lenguaje: reproducir los resultados publicados en los 11 benchmarks para comparar contra Qwen3-VL, MiniCPM-V e InternVL.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Benchmark | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 73,9 |
| PerceptionTest | accuracy | 78,0 |
| TVBench | accuracy | 75,0 |
| TempCompass | accuracy | 79,1 |
| TOMATO | accuracy | 57,5 |
| MotionBench | accuracy | 59,7 |
| NExT-QA | accuracy | 82,2 |
| MVP | pair accuracy | 58,2 |
| TemporalBench (binary) | accuracy | 75,8 |
| SSv2 (multiple choice) | accuracy | 93,1 |
| Vinoground text | text pair accuracy | 72,8 |
| Vinoground video | video pair accuracy | 28,6 |

Resumen comparativo declarado por el autor:

| Modelo | Media 12 puntuaciones |
|---|---|
| Llama-V-JEPA-LM-Qwen3-30B-A3B | 69,49 |
| MiniCPM-V-4.7-35B-A3B | 66,41 |
| Qwen3-VL-32B-Instruct | 65,87 |
| Qwen3-VL-30B-A3B | 63,33 |
| InternVL3.5-30B-A3B | 62,55 |

En los seis conjuntos de evaluación retenidos (ratios de velocidad no vistos, corpus fuente no visto, combinaciones no vistas, simulador no visto; chance 33,3), la model card declara 95,65 de media frente a 47,57–58,31 de los cuatro modelos anteriores. En capacidad de lenguaje, la model card cita GSM8K 88,7 (vs. 88,8 de Qwen3-30B-A3B) y MATH-hard 60,0 (vs. 57,6). Otros números destacados de la model card: SSv2 93,1 vs. 70,9, Vinoground text 72,8 vs. 51,2, TOMATO 57,5 vs. 40,2 y TVBench 75,0 vs. 61,9 respecto a Qwen3-VL-30B-A3B.

## Requisitos de hardware
- VRAM estimada: con 32,4B parámetros en safetensors (repo de 64,8 GB), la inferencia en precisión completa necesita alrededor de 65 GB de VRAM más overhead de activaciones y vídeo; no se indican cuantizaciones oficiales en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del repo, el modelo no cabe en GPU de consumo en precisión completa.
- Cabe en GPU de consumo: no disponible (no se confirma ni se ofrece soporte de cuantización para consumer GPU).
- Opciones de despliegue: transformers con FlashAttention 2 en modo batch, vLLM, SGLang y TokenSpeed según la actualización de diciembre de 2026; también hay demo en Spaces con ZeroGPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Media 12 puntuaciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-30B-A3B | ~30,5B totales / ~3,3B activos (32,4B en Hub) | 69,49 | Apache-2.0 | Hugging Face, demo ZeroGPU |
| Qwen3-VL-30B-A3B | 30B clase MoE | 63,33 | No disponible | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B clase densa | 65,87 | No disponible | Hugging Face |
| MiniCPM-V-4.7-35B-A3B | 35B clase MoE | 66,41 | No disponible | Hugging Face |
| InternVL3.5-30B-A3B | 30B clase | 62,55 | No disponible | Hugging Face |

Los datos de la media de 12 puntuaciones y de los modelos comparados proceden de la model card del autor; no se dispone de datos comparativos propios del resto de modelos en esta ficha.

## Limitaciones y advertencias
- El rendimiento en Vinoground video es bajo (28,6 en video pair accuracy), con una caída notable respecto a Vinoground text (72,8): el modelo tiene dificultades específicas con comparaciones video-video.
- La evaluación de MotionBench (59,7) y TOMATO (57,5) indica margen de mejora en razonamiento de movimiento y temporal complejo.
- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- La longitud de contexto no está especificada en la información disponible; cada clip se procesa en ventanas de 32 fotogramas y 1.024 tokens visuales.
- Los resultados declarados en el model-index están marcados como no verificados (verified: false): conviene reproducirlos antes de tomar decisiones de producción.
- Riesgo de alucinación inherente a modelos de lenguaje generativos no cuantificado en la información proporcionada.
- La licencia es Apache-2.0, pero el nombre del modelo está condicionado por la licencia de PLM-Video-Human (split FGQA), que exige el prefijo "Llama": verificar los términos de dicha licencia antes de redistribuir o renombrar.
- No se dispone de opciones oficiales de cuantización ni de soporte documentado para GPU de consumo, lo que complica el despliegue en entornos sin GPUs de datacenter.
- Sesgos conocidos no documentados en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-30B-A3B
- Paper: https://arxiv.org/abs/2611.17831
- Código y reporte técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Carpeta de inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo ZeroGPU: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Demo Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
