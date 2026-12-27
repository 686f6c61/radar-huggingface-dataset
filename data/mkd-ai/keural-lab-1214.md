# mkd-ai/Keural-Lab-1214

## Resumen

Keural-Lab-1214 es un checkpoint experimental de la familia Keural, publicado por el usuario mkd-ai en Hugging Face. Se trata de un modelo de generación de texto con pipeline `text-generation` y etiquetas de conversación, con aproximadamente 15.517 millones de parámetros (15,5B) según los metadatos del Hub, y un tamaño de repositorio de 62,1 GB en formato safetensors.

Es un lanzamiento de tipo "lab preview": la propia model card lo describe como una instantánea de trabajo en progreso que será sustituida por una versión posterior. La información técnica publicada es mínima (no se detallan arquitectura, contexto, datos de entrenamiento ni código de inferencia), y la evaluación se limita a tres benchmarks del `lm-evaluation-harness`: MMLU (0,666), ARC-Challenge (0,515) y KMMLU (0,463).

Su relevancia es limitada: publicada bajo licencia Apache 2.0, puede servir como referencia para quienes siguen el desarrollo de Keural o quieren evaluar el checkpoint de forma temprana, pero no está presentada como un modelo listo para producción y carece de documentación operativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | ~15,5B (15.517.116.736 según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño de repo: 62,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible: ni tipo de transformer, ni uso de MoE, ni mecanismos de atención. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único documentado es el protocolo de evaluación: se usó `lm-evaluation-harness` con los conjuntos de test completos para obtener las métricas de MMLU, ARC-Challenge y KMMLU. La model card indica que el código de inferencia se publicará con el lanzamiento oficial, lo que confirma el carácter preliminar del checkpoint.

## Capacidades

- Generación de texto autoregresiva, según el pipeline declarado (`text-generation`).
- Orientación conversacional, según las etiquetas del Hub (`conversational`).
- Capacidad multilingüe: no confirmada; el idioma no está declarado en la model card, aunque se evalúa KMMLU, un benchmark de conocimiento en coreano.
- Razonamiento y conocimiento general: medido con MMLU (0,666) y ARC-Challenge (0,515).
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de checkpoints de la familia Keural: el modelo está pensado como instantánea de laboratorio, por lo que su uso natural es medir la evolución del entrenamiento entre versiones usando los tres benchmarks publicados.
- Investigación en probes de conocimiento: MMLU y ARC-Challenge permiten analizar el rendimiento en conocimiento general y razonamiento científico a escala de 15,5B de parámetros.
- Experimentación con evaluación multilingüe en coreano mediante KMMLU, complementando las métricas en inglés.
- Prototipado de aplicaciones conversacionales en entornos internos de I+D, siempre que el equipo asuma la falta de documentación de contexto y limpieza de datos.
- Fine-tuning exploratorio sobre dominios concretos: al ser Apache 2.0 y safetensors, es susceptible de ajuste posterior si el equipo necesita una base experimental.
- Referencia para estudiar el empaquetado y el tamaño de repositorio de checkpoints de 15,5B en safetensors (62,1 GB, coherente con precisión de 32 bits o múltiples variantes de pesos).

## Benchmarks y rendimiento

| Benchmark | Keural-Lab-1214 | Modelos comparables |
|---|---|---|
| MMLU | 0,666 | no disponible |
| ARC-Challenge | 0,515 | no disponible |
| KMMLU | 0,463 | no disponible |

No se han publicado resultados adicionales (HumanEval, GSM8K, etc.) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por tamaño (15,5B parámetros), la estimación orientativa es de ~31 GB en FP16/BF16, ~16 GB en cuantización de 8 bits y ~8-9 GB en cuantización de 4 bits.
- GPU recomendadas: no especificadas. Para precisión completa serían necesarias GPUs de 40-80 GB (A100 40/80 GB, H100); para cuantización 8 bits, GPUs de 24 GB (RTX 4090, A10, L4).
- Cabe en consumer GPU: previsiblemente sí en cuantización de 4 bits (RTX 4090, 3090 y similares con 24 GB), aunque no está verificado ni documentado.
- Opciones de despliegue: no listadas en la model card; los pesos en safetensors son compatibles con frameworks estándar (por ejemplo vLLM o TGI) siempre que la arquitectura sea estándar, algo no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha facilitado información sobre modelos comparables de 15,5B o de la familia Keural. La tabla siguiente refleja únicamente los datos disponibles del propio modelo:

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keural-Lab-1214 | ~15,5B | no disponible | 0,666 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental de laboratorio: la model card advierte explícitamente de que es un trabajo en progreso y que habrá una versión posterior, lo que desaconseja su uso en producción.
- Ausencia de documentación técnica: no se informa de arquitectura, contexto, idiomas ni datos de entrenamiento, por lo que no puede evaluarse el riesgo de alucinación ni los sesgos con rigor.
- Idiomas: no declarados; el único indicio multilingüe es la evaluación en KMMLU (coreano), sin garantías de calidad en castellano.
- Código de inferencia no publicado todavía, lo que dificulta la reproducibilidad de la evaluación.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero al no existir información sobre los datos de entrenamiento no puede descartarse que haya problemas de procedencia o sesgos heredados del corpus.
- Evaluación limitada a tres benchmarks y sin intervalos de confianza ni comparativa con modelos de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkd-ai/Keural-Lab-1214
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
