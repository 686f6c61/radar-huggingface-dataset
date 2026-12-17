# MCG-NJU/TimeLens2-2B-SFT

## Resumen

TimeLens2-2B-SFT es un modelo multimodal de lenguaje para video desarrollado por MCG-NJU, especializado en temporal grounding: dado un video y una consulta textual, devuelve todos los intervalos temporales que contienen la evidencia visual solicitada. Se inicializa a partir de Qwen3-VL-2B-Instruct y se ajusta mediante supervisión de contexto largo para soportar conjuntos de intervalos de cardinalidad variable.

El checkpoint corresponde a la fase de supervised fine-tuning (SFT) del pipeline TimeLens2, que posteriormente aplica GRPO (optimización mediante aprendizaje por refuerzo). Es el punto de partida para generar rollouts off-policy y reproducir el entrenamiento completo descrito en el paper TimeLens2, aceptado en ICLR 2027.

Su relevancia radica en que aborda el grounding temporal de video con contexto completo de video (secuencias empaquetadas de hasta 160K tokens), una tarea donde los modelos multimodales generalistas suelen fallar al localizar eventos en videos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3-VL (qwen3_vl), con encoder visual congelado |
| Parametros totales | 2B (según el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 160K tokens en entrenamiento (secuencias empaquetadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un modelo multimodal imagen-texto de la familia Qwen3-VL, y añade supervisión específica de temporal grounding sobre video. El encoder visual permanece congelado durante el SFT; solo se ajustan los componentes de lenguaje/proyección para la tarea de localización temporal.

El entrenamiento SFT utiliza ejemplos de TimeLens2-93K, TimeLens-100K y el split oficial de entrenamiento de Ego4D-NLQ-v2. Se entrena durante una época con secuencias empaquetadas de hasta 160K tokens, batch global de 128 y learning rate de 1e-5. La supervisión cubre conjuntos de intervalos temporales de cardinalidad variable y diversos formatos de respuesta con timestamps e instrucciones de grounding. El checkpoint es la base para la etapa posterior de generación de rollouts y entrenamiento GRPO.

## Capacidades

- Localización temporal de eventos en video: devuelve todos los intervalos temporales que contienen la evidencia visual solicitada por una consulta textual.
- Razonamiento multimodal video-texto con contexto largo (hasta 160K tokens en entrenamiento).
- Manejo de conjuntos de intervalos de cardinalidad variable (múltiples respuestas temporales por consulta).
- Interpretación de instrucciones de grounding diversas y formatos de timestamp variados.
- Capacidades heredadas de Qwen3-VL-2B-Instruct (comprensión imagen-texto), aunque el ajuste se centra en video.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Recuperación de momentos concretos en videos largos: dado un video de vigilancia o una grabación de clase y una consulta como "cuando se menciona el presupuesto", el modelo devuelve los intervalos exactos gracias a su contexto de hasta 160K tokens.
- Análisis de egocentric video (Ego4D): localizar acciones del usuario en grabaciones en primera persona para estudios de comportamiento o asistencia wearable.
- Indexación y búsqueda semántica de archivos de video: generar marcas temporales automáticamente para construir índices consultables en plataformas de medios.
- Generación de datos de entrenamiento para RL: producir rollouts off-policy que alimenten la etapa GRPO del pipeline TimeLens2.
- Investigación en grounding temporal: reproducir y extender el pipeline SFT-to-GRPO con los datos y recetas publicados.
- Anotación asistida de datasets de video: preetiquetar intervalos temporales para revisión humana en proyectos de etiquetado a escala.
- Edición y resumen de video: identificar segmentos relevantes para cortes automáticos o resúmenes basados en consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es una etapa intermedia (SFT) y no el modelo final GRPO reportado en el paper; los resultados del paper corresponden a la versión TimeLens2-2B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 4,3 GB, lo que sugiere pesos en precisión alta para un modelo de 2B, pero no se especifica la cuantización).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 2B podría caber en GPU de consumo con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor`; el checkpoint se aloja en un repositorio de tipo dataset y requiere `snapshot_download` con `repo_type="dataset"`. Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-2B-SFT | 2B | hasta 160K (entrenamiento) | Grounding temporal de video | Apache 2.0 | Hugging Face (repo tipo dataset) |
| TimeLens2-2B | 2B | no disponible | Grounding temporal de video (GRPO) | no disponible | Hugging Face |
| Qwen3-VL-2B-Instruct | 2B | no disponible | Multimodal imagen-texto generalista | no disponible | Hugging Face |

El modelo base Qwen3-VL-2B-Instruct es generalista en imagen-texto, mientras que TimeLens2-2B-SFT está especializado en localización temporal de video. TimeLens2-2B es la versión final optimizada con GRPO del mismo pipeline.

## Limitaciones y advertencias

- Es un checkpoint SFT intermedio, no el modelo final GRPO del paper; su rendimiento en grounding puede ser inferior al de TimeLens2-2B.
- Riesgo de alucinación en timestamps e intervalos, especialmente en videos largos o consultas ambiguas.
- Idiomas soportados no especificados; el entrenamiento se centra en datos de grounding (TimeLens2-93K, TimeLens-100K, Ego4D-NLQ-v2) predominantemente en inglés.
- El encoder visual está congelado durante el SFT, lo que limita la adaptación de la representación visual a dominios muy distintos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Ego4D tiene términos propios).
- El checkpoint se aloja como repositorio de tipo dataset, lo que requiere un paso extra de descarga (`repo_type="dataset"`).
- Recuento de parámetros no verificado; no inferir VRAM a partir del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/MCG-NJU/TimeLens2-2B-SFT
- Modelo final GRPO: https://huggingface.co/MCG-NJU/TimeLens2-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset TimeLens2-93K: https://huggingface.co/datasets/MCG-NJU/TimeLens2-93K
- Paper (arXiv): https://arxiv.org/abs/2607.17423
- Repositorio oficial: https://github.com/MCG-NJU/TimeLens2
