# kkt94/Llama-V-JEPA-LM-Llama3.2-1B

## Resumen

Llama-V-JEPA-LM-Llama3.2-1B es un modelo multimodal de video y lenguaje desarrollado por kkt94 que combina un codificador de video congelado basado en el modelo de mundo V-JEPA 2.1 (ViT-L) con el modelo de lenguaje Llama-3.2-1B-Instruct de Meta. El modelo resuelve la tarea de respuesta a preguntas sobre video (video question answering), convirtiendo cada clip de 32 fotogramas en 1.024 tokens visuales mediante un puente espectral que conecta ambos componentes.

El entrenamiento se basa en supervisión contrafactual: transformaciones a nivel de píxel sobre videos públicos generan variantes equilibradas en respuestas cuyas respuestas quedan fijadas por construcción y difieren únicamente en cómo cambia la escena. Así, el modelo de lenguaje aprende a leer la dinámica (dirección, velocidad, orden, estado) que el codificador de mundo captura. Se entrenó con 4,60 millones de muestras públicas.

Es relevante porque, con solo 1B de parámetros, alcanza una media de 62,21 en 12 métricas sobre 11 benchmarks de video, superando a modelos abiertos de su clase de tamaño. Está disponible en Hugging Face bajo licencia Llama 3.2, con soporte de transformers y despliegue mediante vLLM, SGLang y TokenSpeed desde diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal video-lenguaje: codificador V-JEPA 2.1 (ViT-L, congelado) + puente espectral + Llama-3.2-1B-Instruct |
| Parametros totales | 1.548.154.880 (1,55B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (repo de 3,1 GB) |
| Pipeline | video-text-to-text |
| Entrada visual | Clips de 32 fotogramas convertidos en 1.024 tokens visuales |
| Requiere codigo personalizado | Si (custom_code) |

## Arquitectura y entrenamiento

El modelo acopla un codificador de video congelado V-JEPA 2.1 (ViT-L) a Llama-3.2-1B-Instruct mediante un puente espectral que transforma cada clip de 32 fotogramas en 1.024 tokens visuales. El codificador actúa como modelo de mundo: extrae representaciones de cómo evoluciona la escena, no solo del contenido estático de cada fotograma. El puente espectral proyecta esas representaciones al espacio de embeddings del modelo de lenguaje, que las procesa junto con el texto de la pregunta.

El entrenamiento emplea supervisión contrafactual. A partir de videos públicos se aplican transformaciones a nivel de píxel que generan variantes equilibradas en respuestas, con la respuesta fijada por construcción y diferencial únicamente en la dinámica de la escena (dirección, velocidad, orden, estado). De este modo el modelo de lenguaje aprende a explotar la información dinámica que porta el codificador de mundo. El conjunto de entrenamiento suma 4,60 millones de muestras públicas. No se detalla en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación posteriores.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) en modalidad texto a texto a partir de video: el modelo recibe un clip y una pregunta y genera la respuesta.
- Comprensión de dinámica temporal: dirección, velocidad, orden de eventos y cambio de estado en la escena, gracias a la supervisión contrafactual y al codificador V-JEPA.
- Razonamiento sobre relaciones temporales y pares de video (evaluado en Vinoground y TemporalBench).
- Comprensión de acciones y movimiento (evaluado en SSv2, MotionBench y TOMATO).
- Capacidades de lenguaje heredadas de Llama-3.2-1B-Instruct (generación de texto y seguimiento de instrucciones), si bien no se documentan específicamente en la ficha.
- Soporte multilingüe: no disponible; el modelo está etiquetado únicamente para inglés.
- Tool calling, function calling, agentes y modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Análisis automático de vigilancia y videovigilancia: el modelo puede responder preguntas sobre la dirección, la velocidad y el orden de eventos en clips de 32 fotogramas, lo que resulta adecuado para resúmenes de incidentes con preguntas en lenguaje natural.
- Moderación de contenido en video: evaluar si una acción ocurre, cambia o se invierte en la secuencia, aprovechando la supervisión contrafactual sobre cambios de estado.
- Anotación y control de calidad de datasets de video: generar respuestas de referencia para preguntas de opción múltiple en benchmarks y conjuntos propios, reduciendo el trabajo manual en la construcción de anotaciones.
- Asistentes de accesibilidad para contenido audiovisual: responder preguntas concretas de usuarios sobre lo que ocurre y cómo evoluciona en un fragmento de video, con respuestas en inglés.
- Búsqueda y recuperación sobre archivos de video: usar las respuestas a preguntas como señal de indexación semántica para localizar clips por dinámica y trayectoria, no solo por apariencia.
- Investigación en modelos de mundo: emplear el modelo como sonda para estudiar qué información dinámica captura V-JEPA y cómo se transfiere al modelo de lenguaje, dado que el codificador permanece congelado.
- Validación en pipelines de robótica o conducción simulada: evaluar el entendimiento de orden y estado en clips cortos como paso previo a integrar el modelo en sistemas de percepción más complejos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 66,3 |
| PerceptionTest | accuracy | 71,9 |
| TVBench | accuracy | 67,9 |
| TempCompass | accuracy | 71,6 |
| TOMATO | accuracy | 48,2 |
| MotionBench | accuracy | 49,5 |
| NExT-QA | accuracy | 70,2 |
| MVP | pair accuracy | 48,5 |
| TemporalBench (binary) | accuracy | 57,8 |
| SSv2 (multiple choice) | accuracy | 89,6 |
| Vinoground (text) | text pair accuracy | 51,2 |
| Vinoground (video) | video pair accuracy | 53,8 |

Media declarada por el autor: 62,21 sobre las 12 puntuaciones en 11 benchmarks de video. El autor indica que es el mejor modelo abierto de su clase de tamaño en 8 de las 12 puntuaciones, comparándolo con Qwen3-VL-2B (media de 52,45). No se han publicado en la información disponible más resultados de benchmarks que los listados arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,1 GB en safetensors; en una estimación orientativa por tamaño de pesos (1,55B en fp16 ≈ 3,1 GB, más 1.024 tokens visuales por clip), el modelo cabe en GPUs de gama alta para consumidor.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño, debería ejecutarse con holgura en RTX 4090/RX 7900 XT (24-32 GB VRAM) y en GPUs de centro de datos como A100 o H100, aunque la información no confirma estas cifras.
- Inferencia en GPU de consumidor: plausible por tamaño, pero no confirmada en la documentación disponible.
- Opciones de despliegue: transformers con FlashAttention 2 (inferencia por lotes), vLLM, SGLang y TokenSpeed, según la actualización de diciembre de 2026 del autor. También hay demos en navegador con ZeroGPU (Llama-V-JEPA-LM-Llama3.1-8B, Qwen3-4B y Qwen3-30B-A3B).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.2-1B | 1,55B | No disponible | 62,21 (12 puntuaciones) | Llama 3.2 | Hugging Face |
| Qwen3-VL-2B | No disponible | No disponible | 52,45 (12 puntuaciones) | No disponible | No disponible |
| Modelos abiertos de clase 2B | No disponible | No disponible | Hasta 52,45 segun el autor | No disponible | No disponible |

El autor únicamente compara con Qwen3-VL-2B (mejor modelo abierto de clase 2B según su medición, 52,45). No hay en la información proporcionada más comparativas con modelos equivalentes de video-lenguaje. Los datos de contexto, licencia y disponibilidad de Qwen3-VL-2B no están en la fuente consultada, por lo que se marcan como no disponibles.

## Limitaciones y advertencias

- Idiomas: el modelo solo está etiquetado para inglés; no se garantiza rendimiento en castellano u otros idiomas.
- Longitud de contexto: no disponible; cada clip se convierte en 1.024 tokens visuales y no se documenta cuántos clips o qué ventana de texto caben en una secuencia.
- Riesgo de alucinación: propio de un modelo de lenguaje de 1B; no se publica evaluación de fidelidad ni tasas de alucinación.
- Sesgos: no se documentan análisis de sesgo. Entrenado con 4,60 millones de muestras de videos públicos, cuyo sesgo se traslada al modelo.
- Licencia: Llama 3.2 Community License (uso comercial permitido con condiciones) y cumple la Acceptable Use Policy de Llama 3.2; requiere revisión de obligaciones de atribución y tamaño de audiencia.
- Código personalizado: el modelo necesita `custom_code` en transformers, lo que añade una dependencia mantenida por el autor fuera de la librería estándar.
- Benchmarks no verificados: todos los valores del model-index están marcados como no verificados en la model card.
- Métricas bajas conocidas: TOMATO (48,2), MVP (48,5), MotionBench (49,5) y Vinoground (51,2 / 53,8), sensiblemente por debajo de los mejores resultados en otras tareas.
- Riesgo de dependencia del codificador congelado: al permanecer V-JEPA congelado, el rendimiento en dominios alejados del entrenamiento puede degradarse sin posibilidad de adaptación del codificador.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B
- Paper (arXiv): https://arxiv.org/abs/2611.17831
- Código y informe técnico (GitHub): https://github.com/kkt94/Llama-V-JEPA-LM
- Directorio de inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable Llama 3.2: https://www.llama.com/llama3_2/use-policy/
