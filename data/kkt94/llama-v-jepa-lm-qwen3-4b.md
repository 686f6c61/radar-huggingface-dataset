# kkt94/Llama-V-JEPA-LM-Qwen3-4B

## Resumen

Llama-V-JEPA-LM-Qwen3-4B es un modelo de lenguaje y vídeo (video-language model) desarrollado por el autor kkt94, que combina un codificador visual congelado basado en V-JEPA (world model) con el modelo de lenguaje Qwen3-4B-Instruct-2507 como base. El modelo resuelve tareas de comprensión de vídeo, principalmente respuesta a preguntas sobre vídeo (video question answering), mediante la integración de representaciones espacio-temporales de V-JEPA con las capacidades de razonamiento textual de Qwen3.

Con aproximadamente 5.057 millones de parámetros totales (incluyendo el codificador visual congelado) y un tamaño de repositorio de 10,1 GB, el modelo se distribuye en formato safetensors bajo licencia Apache-2.0. Su relevancia actual radica en que el autor declara resultados SOTA en varios benchmarks de vídeo como MVP, TempCompass (MCQ) y Vinoground, y dispone de soporte de inferencia optimizada con vLLM, SGLang y TokenSpeed.

La familia Llama-V-JEPA-LM incluye otras variantes basadas en Llama3.1-8B y Qwen3-30B-A3B, lo que permite escalar según las necesidades de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador V-JEPA congelado + LM Qwen3-4B) |
| Parámetros totales | 5.057.113.088 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un codificador visual congelado basado en V-JEPA (un enfoque de world model que aprende representaciones predictivas en el espacio latente) con el modelo de lenguaje Qwen3-4B-Instruct-2507, que actúa como decodificador textual. El nombre "Llama-V-JEPA-LM" hace referencia a que los datos de entrenamiento incluyen la partición FGQA de PLM-Video-Human, un conjunto de datos generado por Llama 3.2 cuya licencia exige que los modelos entrenados con él lleven el prefijo "Llama".

El modelo se presenta como un fine-tuning de Qwen3-4B-Instruct-2507 y requiere código personalizado (custom_code) para su carga con transformers. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es la integración de V-JEPA como codificador de vídeo congelado, lo que permite aprovechar representaciones espacio-temporales preentrenadas sin necesidad de reentrenar el codificador visual.

## Capacidades

- Generación de texto y razonamiento basado en contenido de vídeo.
- Respuesta a preguntas sobre vídeo (video question answering) en tareas de percepción, temporalidad y movimiento.
- Comprensión de relaciones temporales y de movimiento en secuencias de vídeo.
- Capacidades multilingües limitadas al inglés.
- Soporte de inferencia optimizada con FlashAttention 2, vLLM, SGLang y TokenSpeed.
- No se dispone de información sobre tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Análisis automatizado de vídeo para moderación de contenido: el modelo puede responder preguntas sobre acciones y objetos en secuencias de vídeo, lo que permite clasificar y filtrar contenido en plataformas.
- Sistemas de vigilancia inteligente: integración en pipelines que procesan grabaciones de cámaras para detectar eventos temporales concretos (caídas, intrusiones, movimientos anómalos) mediante preguntas en lenguaje natural.
- Asistentes para revisión de material audiovisual: generación de resúmenes y respuestas sobre el contenido de vídeos educativos o corporativos para facilitar la búsqueda y el acceso a información.
- Investigación en robótica y world models: uso de las representaciones V-JEPA para tareas de planificación y comprensión del entorno en agentes embebidos.
- Evaluación de calidad de vídeo generado: comparación de secuencias sintéticas frente a reales mediante preguntas sobre coherencia temporal y física del movimiento.
- Accesibilidad y descripción de vídeo: generación de descripciones y respuestas que ayuden a personas con discapacidad visual a comprender el contenido de secuencias.
- Análisis deportivo: respuesta a preguntas sobre jugadas, trayectorias y eventos temporales en grabaciones de partidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 72,1 |
| PerceptionTest | accuracy | 78,2 |
| TVBench | accuracy | 74,8 |
| TempCompass | accuracy | 79,9 |
| TOMATO | accuracy | 53,5 |
| MotionBench | accuracy | 59,1 |
| NExT-QA | accuracy | 79,3 |
| MVP | pair accuracy | 58,1 |
| TemporalBench (binary) | accuracy | 75,7 |
| SSv2 (multiple choice) | accuracy | 92,2 |
| Vinoground text | text pair accuracy | 76,0 |
| Vinoground video | video pair accuracy | 66,8 |

El autor declara SOTA en MVP, TempCompass (MCQ) y Vinoground (text score y video score), y tercera posición en MotionBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.057 millones de parámetros en fp16 se estiman aproximadamente 10-12 GB, más el coste del procesamiento de vídeo.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs con 16 GB o más en precisión reducida.
- Compatibilidad con GPU de consumo: probable en RTX 4090 (24 GB) y posible en GPUs de 16 GB con cuantización, aunque no se proporcionan datos oficiales.
- Opciones de despliegue: transformers con FlashAttention 2, vLLM, SGLang y TokenSpeed (según el repositorio de inferencia del autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos directos con otros modelos de la misma categoría en la información proporcionada. El autor menciona variantes de la misma familia (Llama3.1-8B y Qwen3-30B-A3B), pero no se incluyen métricas comparativas entre ellas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-4B | 5.057 M | No disponible | Apache-2.0 | Hugging Face |
| Llama-V-JEPA-LM-Llama3.1-8B | No disponible | No disponible | No disponible | Hugging Face |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Limitaciones de idioma: el modelo solo soporta inglés, lo que restringe su uso en entornos hispanohablantes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el nombre "Llama" implica obligaciones derivadas de la licencia de PLM-Video-Human, cuyos términos exactos no se detallan.
- Requiere código personalizado (custom_code) para su carga, lo que puede complicar la integración en producción.
- Los resultados de benchmarks no están verificados (verified: false) y provienen del propio autor.
- El modelo está orientado a vídeo; no se documentan capacidades de imagen estática ni de audio.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-4B
- Paper: https://arxiv.org/abs/2611.17831
- Código y reporte técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Demo en vivo: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo variante 8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo variante 30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Directorio de inferencia: https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
