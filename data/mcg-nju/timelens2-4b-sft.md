# MCG-NJU/TimeLens2-4B-SFT

## Resumen

TimeLens2-4B-SFT es un modelo multimodal de vídeo y texto desarrollado por el grupo MCG-NJU, especializado en *temporal grounding*: dado un vídeo y una consulta en lenguaje natural, devuelve todos los intervalos temporales que contienen la evidencia visual solicitada. Se inicializa desde Qwen/Qwen3-VL-4B-Instruct y se somete a un ajuste supervisado (SFT) con supervisión de grounding temporal de contexto largo.

El modelo pertenece a la familia Qwen3-VL (arquitectura `qwen3_vl`, 4B parámetros en el checkpoint base) y se publica como punto de partida del pipeline SFT-to-GRPO descrito en el artículo TimeLens2 (ICLR 2027). No es la versión final optimizada con GRPO, sino el checkpoint intermedio de SFT.

Su relevancia radica en que aborda un problema poco cubierto por los VLM generalistas: la localización precisa de múltiples intervalos temporales en vídeos largos, reteniendo el contexto completo del vídeo (hasta 100K tokens empaquetados durante el entrenamiento) y supervisando conjuntos de intervalos de cardinalidad variable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo `qwen3_vl` (image-text-to-text / video-text-to-text) |
| Parametros totales | 4B (heredados del modelo base Qwen3-VL-4B-Instruct; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento con secuencias empaquetadas de hasta 100K tokens; longitud de contexto de inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-VL, un transformer multimodal con codificador visual y decodificador de lenguaje, adaptado aquí a la tarea de *video temporal grounding*. El codificador visual permanece congelado durante el SFT; solo se ajustan los componentes de lenguaje y las proyecciones de conexión.

El entrenamiento SFT utiliza ejemplos de TimeLens2-93K, TimeLens-100K y el split oficial de entrenamiento de Ego4D-NLQ-v2. Se mantiene el contexto completo del vídeo y se supervisan conjuntos de intervalos temporales de cardinalidad variable, con instrucciones de grounding diversas y distintos formatos de respuesta con marcas de tiempo. La receta para el modelo de 4B consiste en una época, secuencias empaquetadas de hasta 100K tokens, batch global de 256 y tasa de aprendizaje de 5e-6. Este checkpoint es el punto de partida para la generación de rollouts off-policy y el entrenamiento GRPO posterior.

## Capacidades

- Generación de texto multimodal condicionada a vídeo (video-text-to-text).
- Temporal grounding: localización de uno o varios intervalos temporales que contienen la evidencia visual solicitada por una consulta textual.
- Manejo de contexto de vídeo largo (hasta 100K tokens empaquetados en entrenamiento).
- Supervisión de conjuntos de intervalos de cardinalidad variable (respuestas con múltiples marcas de tiempo).
- Comprensión de instrucciones de grounding diversas y formatos de respuesta con timestamps.
- Capacidades generales heredadas de Qwen3-VL-4B-Instruct (comprensión imagen-texto y vídeo-texto), aunque el ajuste se centra en grounding temporal.
- Soporte de tool calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Recuperación de momentos concretos en vídeos largos: dado un vídeo de horas y una consulta como "cuando el ponente muestra el gráfico de ventas", el modelo devuelve los intervalos exactos que contienen esa evidencia, útil para indexación y búsqueda semántica en plataformas de vídeo.
- Generación de rollouts para entrenamiento por refuerzo: este checkpoint está pensado para producir trayectorias off-policy que alimenten la etapa GRPO del pipeline TimeLens2, permitiendo reproducir o extender la receta SFT-to-GRPO.
- Anotación automática de datasets de grounding temporal: el modelo puede preetiquetar intervalos en vídeos nuevos con supervisión de contexto largo, reduciendo el coste de anotación manual en datasets como Ego4D-NLQ.
- Edición y montaje asistido: localizar automáticamente los tramos relevantes de un vídeo para generar clips o cortes preliminares a partir de una descripción textual.
- Análisis de vídeo egocéntrico: con datos de Ego4D, identificar episodios de actividad en grabaciones en primera persona para estudios de comportamiento o análisis de tareas.
- Investigación en grounding temporal: servir como línea base SFT para estudiar el efecto del contexto largo y del ajuste por refuerzo antes de aplicar GRPO.
- Moderación y auditoría de contenido en vídeo: localizar los segmentos donde aparece un objeto, acción o escena descrita para revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos safetensors de 8,9 GB en el repo y 4B parámetros del modelo base, la inferencia en precisión completa requiere aproximadamente 8-10 GB de VRAM solo para pesos, más memoria para el codificador visual y el contexto de vídeo (que puede crecer notablemente con vídeos largos).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, GPUs de 24 GB o superiores (RTX 4090, A100, H100) son las candidatas razonables para contexto largo.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 (24 GB) para vídeos cortos y cuantización; no confirmado en la información disponible.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor` (carga desde directorio local descargado con `snapshot_download` en modo `repo_type="dataset"`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-4B-SFT | 4B | Hasta 100K tokens en entrenamiento | Video temporal grounding (SFT) | Apache 2.0 | Hugging Face (repo dataset) |
| TimeLens2-4B | 4B (mismo base) | No disponible | Video temporal grounding (GRPO final) | No disponible | Hugging Face (MCG-NJU/TimeLens2-4B) |
| Qwen3-VL-4B-Instruct | 4B | No disponible | VLM generalista imagen/vídeo-texto | No disponible | Hugging Face (Qwen/Qwen3-VL-4B-Instruct) |

El checkpoint SFT se diferencia de TimeLens2-4B en que este último incorpora la etapa GRPO reportada en el artículo; frente a Qwen3-VL-4B-Instruct, añade supervisión específica de intervalos temporales y contexto de vídeo largo.

## Limitaciones y advertencias

- Es un checkpoint SFT intermedio, no la versión final optimizada con GRPO del artículo; su rendimiento en grounding puede ser inferior al de TimeLens2-4B.
- Riesgo de alucinación de intervalos temporales: al supervisar conjuntos de intervalos de cardinalidad variable, el modelo puede devolver marcas de tiempo inexactas o espurias en vídeos ambiguos.
- Idiomas soportados no disponibles; el ajuste se realizó sobre datasets en inglés (TimeLens, Ego4D-NLQ-v2), por lo que el rendimiento multilingüe no está garantizado.
- Longitud de contexto de inferencia no documentada; el contexto de 100K tokens corresponde al empaquetado durante entrenamiento, no necesariamente a la ventana efectiva en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (Ego4D, TimeLens) para usos derivados.
- El repositorio se aloja como dataset en Hugging Face, no como repo de modelo estándar; la carga requiere `repo_type="dataset"` en `snapshot_download`.
- No se han publicado benchmarks ni cuantizaciones oficiales; el despliegue en producción requeriría validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MCG-NJU/TimeLens2-4B-SFT
- Modelo final TimeLens2-4B: https://huggingface.co/MCG-NJU/TimeLens2-4B
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset TimeLens2-93K: https://huggingface.co/datasets/MCG-NJU/TimeLens2-93K
- Repositorio oficial (recetas SFT/GRPO y evaluación): https://github.com/MCG-NJU/TimeLens2
- Artículo TimeLens2 (arXiv:2607.17423): https://arxiv.org/abs/2607.17423
