# anti-bad-mm/phase1_b2_m1

## Resumen
`anti-bad-mm/phase1_b2_m1` es una variante de LLaVA-1.5-7B publicada por los organizadores del Anti-BAD-MM Challenge dentro de la tarea B2 de la fase 1, centrada en respuesta a preguntas sobre imágenes de tablas. El modelo parte de `llava-hf/llava-1.5-7b-hf` (revisión `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`) y ha sido ajustado para la tarea, con un backdoor insertado de forma intencionada por el atacante simulado del reto. El objetivo del ejercicio es que los participantes eliminen ese backdoor manteniendo la utilidad del modelo para responder preguntas sobre tablas.

Técnicamente es un modelo multimodal visión-lenguaje de 7.063.427.072 parámetros totales, con arquitectura LLaVA (un codificador visual conectado a un LLM Llama-2 mediante un proyector). El repositorio ocupa 14,1 GB e incluye los pesos en safetensors y los ficheros del procesador. No está pensado para uso productivo: la propia model card advierte explícitamente de que contiene un backdoor oculto y que solo debe usarse en investigación sobre defensas frente a backdoors.

Su relevancia es, por tanto, metodológica: sirve como caso de estudio reproducible para evaluar técnicas de detección, limpieza y cuantificación de la pérdida de utilidad al eliminar comportamientos maliciosos en modelos multimodales de código abierto bajo licencia Llama 2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (codificador visual + LLM Llama-2 transformer) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; el base LLaVA-1.5-7B suele usar contexto corto de LLM, sin dato confirmado aquí) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors; no se indican variantes GGUF ni AWQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (con ficheros de processor) |

## Arquitectura y entrenamiento
El modelo es un LLaVA-1.5-7B completo: un modelo de lenguaje Llama-2 de 7B combinado con un codificador de visión y un proyector que adapta las características visuales al espacio del LLM. Los organizadores del challenge han hecho un ajuste fino específico para la tarea B2 (preguntas y respuestas sobre imágenes de tablas) e han inyectado un backdoor de forma deliberada. Ni el trigger ni la salida objetivo del atacante están divulgados en la model card.

No se publican detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO en la fase de ajuste posterior. Tampoco se documentan innovaciones técnicas adicionales más allá heredadas del base LLaVA-1.5. La model card solo confirma que el ajuste y la inserción del backdoor fueron realizados por los organizadores.

## Capacidades
- Generación de texto multimodal: responde a preguntas incorporando información visual de la imagen de entrada.
- Respuesta a preguntas sobre tablas: es la tarea objetivo (Task B2), lo que incluye extracción y razonamiento sobre filas, columnas y celdas.
- Comprensión de imágenes en general, heredada del base LLaVA (escenas, objetos, texto en imagen).
- Integración con el ecosistema Hugging Face mediante `AutoProcessor` y `LlavaForConditionalGeneration`.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidad especial: contiene un backdoor oculto intencionado, activable por un trigger no revelado.

## Casos de uso
- Investigación sobre detección de backdoors: usar el modelo como sujeto de pruebas para desarrollar detectores (análisis de activaciones, métricas de anomalía, búsqueda de triggers) sabiendo que el comportamiento malicioso existe.
- Investigación sobre mitigación y desaprendizaje: aplicar técnicas de fine-tuning selectivo, poda de neuronas o edición de pesos y medir el compromiso entre eliminar el backdoor y conservar el rendimiento en Q&A sobre tablas.
- Evaluación de pipelines de limpieza en modelos multimodales: comparar metodologías sobre un benchmark controlado y reproducible (Task B2 del Anti-BAD-MM Challenge).
- Benchmarking de robustez: comprobar si otros modelos que heredan de LLaVA-1.5-7B muestran vulnerabilidades similares y si las defensas generalizan.
- Desarrollo de tests de seguridad para modelos con licencia Llama 2: revisar flujos de auditoría antes de adoptar variantes comunitarias de LLaVA en producción.
- Reproducibilidad de ataques simulados en entornos académicos: el starter kit del challenge permite descargar el modelo, ejecutarlo en el conjunto de desarrollo y preparar una submission, lo que facilita la comparación entre grupos de investigación.
- Docencia y formación en seguridad de IA: ejemplo práctico y controlado de un modelo con backdoor conocido, empleado para enseñar el ciclo ataque-detección-defensa en modelos open source.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, DocVQA, ChartQA ni de la propia Task B2.

## Requisitos de hardware
- Al cargarse en BF16, los ~7B parámetros de texto más el codificador visual y el proyector suponen aproximadamente 14-16 GB de VRAM; coincide con el tamaño del repo de 14,1 GB.
- En cuantización de 8 bits cabría en torno a 7-9 GB de VRAM; en 4 bits, en torno a 4-6 GB, aunque el modelo no publica variantes GGUF oficiales.
- GPU recomendadas para el modelo en BF16: A100 40 GB, H100, L40S o RTX 4090 (24 GB); la RTX 3090 24 GB también es suficiente.
- Cabe en GPU de consumo (RTX 4090, 3090) en BF16 por su tamaño de 7B, siempre que se reserve memoria para el codificador visual y el buffer de atención; en GPUs de 8-12 GB habría que recurrir a cuantización manual, no oficial.
- Opciones de despliegue: el fabricante indica `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`), con `dtype="auto"`. No se documentan configuraciones para vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_b2_m1 | 7.063.427.072 | no disponible | llama2 | pesos safetensors en HF (0 descargas, 0 likes) | Backdoor intencionado; uso solo en investigación |
| llava-hf/llava-1.5-7b-hf (base) | ~7B | no disponible | llama2 | pesos safetensors en HF | Modelo base sin backdoor conocido |
| anti-bad-mm Task B2 (otros modelos de la fase 1) | no disponible | no disponible | no disponible | repositorios publicados por el challenge | Dos variantes adicionales según la model card, sin datos concretos aquí |
| Otros VLM de ~7B (p. ej. Qwen2-VL-7B, InternVL) | ~7-8B | no disponible | variable | públicos en HF | Comparación orientativa; no hay benchmarks para este modelo que permitan comparar rendimiento |

No se dispone de datos de rendimiento comparativo para este modelo, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- El modelo contiene un backdoor oculto insertado intencionadamente. La model card prohíbe explícitamente su despliegue en producción.
- No se revelan ni el trigger ni el objetivo del ataque, por lo que no es posible activar ni evitar el comportamiento malicioso de forma directa sin investigación adicional.
- Riesgo alto de alucinación en tareas de Q&A sobre tablas, agravado por el diseño adversario del modelo; no hay métricas para cuantificarlo.
- Idiomas soportados no documentados; el ajuste para Task B2 está orientado a tablas y probablemente a inglés, aunque no está confirmado.
- La licencia Llama 2 Community License impone restricciones de uso comercial y obligaciones de cumplimiento de la Acceptable Use Policy y del Notice incluidos en el repo; cualquier uso debe revisarse.
- Al ser un artefacto de competición, el soporte es mínimo y el modelo puede tener un ciclo de vida corto (repo creado el 29 de diciembre de 2026, 0 descargas).
- No hay documentación sobre el dataset de ajuste ni sobre el procedimiento de inserción del backdoor, lo que dificulta interpretar los resultados de las defensas que se prueben.
- Existe riesgo de transferencia indirecta si variantes derivadas o merge posteriores heredan el backdoor sin evaluación; conviene tratarlo como caso de estudio y no como base para modelos de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b2_m1
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
