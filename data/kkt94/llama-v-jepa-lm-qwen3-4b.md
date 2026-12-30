# kkt94/Llama-V-JEPA-LM-Qwen3-4B

## Resumen

Llama-V-JEPA-LM-Qwen3-4B es un modelo de lenguaje de video (video-language model) desarrollado por el usuario kkt94 y publicado en Hugging Face el 11 de noviembre de 2026. Combina un codificador de video congelado basado en V-JEPA con el modelo de lenguaje Qwen3-4B-Instruct-2507 (fine-tune), dando lugar a un sistema multimodal de unos 5.057 millones de parámetros cuyo objetivo es resolver tareas de pregunta-respuesta sobre video (video question answering) con énfasis en razonamiento temporal y modelado del mundo.

El modelo pertenece a la familia Llama-V-JEPA-LM, que incluye otras variantes como Llama3.1-8B y Qwen3-30B-A3B, y se distribuye con licencia Apache-2.0. Su relevancia actual radica en que, según el autor, alcanza resultados estado del arte en varios benchmarks de video (MVP, TempCompass en formato MCQ y Vinoground en puntuación de texto y de video) pese a su tamaño compacto de 4B parámetros en la parte de lenguaje, lo que facilita su despliegue en infraestructura moderada.

La ficha se basa exclusivamente en la información publicada en el Hub, la model card y los benchmarks declarados por el autor; todos los datos ausentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal video-language (codificador de video congelado basado en V-JEPA + modelo de lenguaje Qwen3-4B-Instruct-2507); tipo exacto de fusion no disponible |
| Parametros totales | 5.057.113.088 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo adopta un enfoque multimodal híbrido: un codificador de video congelado basado en V-JEPA, que extrae representaciones latentes del video (coherente con las etiquetas v-jepa y world-model), conectado a un modelo de lenguaje Qwen3-4B-Instruct-2507 que se ha ajustado (finetune) para tareas video-text-to-text. La librería indicada es transformers y el repositorio requiere código personalizado (custom_code), lo que implica que la arquitectura exacta del conector o del pipeline de fusión no está detallada en la información disponible.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Sí se indica que los datos de entrenamiento incluyen la partición FGQA de PLM-Video-Human (un derivado de Llama 3.2), motivo por el cual el nombre del modelo comienza por "Llama" para cumplir los requisitos de licencia de dicha fuente. El autor publica además un artículo en arXiv (2611.17831) y un informe técnico con código en GitHub, donde se documentan la arquitectura y el procedimiento de entrenamiento; en la información proporcionada no se detallan más innovaciones técnicas como decodificación especulativa o attention lineal.

## Capacidades

- Generación de respuestas a preguntas sobre video (video question answering) con entrada de video y texto.
- Razonamiento temporal sobre secuencias de video (evaluado en benchmarks como TempCompass, TVBench, TemporalBench y TOMATO).
- Reconocimiento de acciones y comprensión de escenas de video (evaluado en SSv2 y PerceptionTest).
- Comprensión de relaciones de movimiento y diferencias sutiles entre clips (MotionBench, MVP, Vinoground).
- Extracción de características (tag feature-extraction) y uso como modelo de lenguaje de video (video-language model) integrado con el ecosistema transformers.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: limitadas al inglés (en).
- Capacidad especial: integración con un codificador tipo world-model V-JEPA, orientada a la comprensión de video más que a generación de video.
- Modo de pensamiento (thinking): no disponible (no declarado).

## Casos de uso

- Análisis de grabaciones de vigilancia y seguridad: el modelo puede recibir fragmentos de video y responder preguntas sobre secuencias de eventos, acciones y relaciones temporales, gracias a su entrenamiento en benchmarks temporales como TempCompass y TVBench.
- Comprensión de video en plataformas de contenido: generación de descripciones y respuesta a consultas sobre clips (por ejemplo, "¿qué hizo el personaje primero?"), aprovechando su precisión en NExT-QA (79,3) y SSv2 (92,2).
- Moderación y verificación de contenido audiovisual: detección de discrepancias entre el video y su texto asociado, un caso directamente respaldado por los resultados en Vinoground (76,0 en texto y 66,8 en video).
- Robots y sistemas de percepción: combinado con un codificador V-JEPA, puede integrarse como módulo de razonamiento semántico sobre secuencias de cámara en tareas de comprensión del entorno.
- Educación y e-learning: sistemas que respondan preguntas de estudiantes sobre vídeos explicativos en inglés, usando la ventana de contexto del modelo de lenguaje (longitud exacta no disponible).
- Automatización de etiquetado de datasets de video: generación de preguntas y respuestas o descripciones para anotación asistida, gracias a la licencia Apache-2.0 y al tamaño manejable del modelo.
- Sistemas de búsqueda y recuperación basada en contenido temporal: indexación semántica de archivos de video mediante las capacidades de feature-extraction del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tareas de video question answering:

| Benchmark | Metrica | Valor |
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

El autor señala en la model card haber alcanzado estado del arte en MVP, TempCompass (MCQ) y Vinoground (texto y video), y la tercera posición en MotionBench, según insignias de Papers with Code. No se han publicado en la información disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: no disponible en la información proporcionada; con 5.057 millones de parámetros en safetensors (repositorio de 10,1 GB), la inferencia en BF16 requiere aproximadamente 10 GB solo para pesos, más el coste del procesamiento de video y de la caché de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño de pesos, resultan adecuadas GPU de 24 GB o más (RTX 4090, A100 40/80 GB, H100).
- Encaje en GPU de consumo: plausible en RTX 4090 (24 GB) en BF16; en tarjetas de 16 GB sería necesario cuantizar, pero no se documentan tipos de cuantización disponibles.
- Opciones de despliegue: transformers con FlashAttention 2, vLLM, SGLang y TokenSpeed (según la actualización del autor de diciembre de 2026); la tarjeta también enlaza una demo en Hugging Face Spaces (ZeroGPU).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento comparables de otros modelos de la misma categoría para elaborar una tabla numérica. Únicamente se conocen otras variantes de la propia familia Llama-V-JEPA-LM:

| Modelo | Parametros (parte LM) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-4B | 4B (Qwen3-4B-Instruct-2507) | no disponible | Ver tabla de benchmarks anterior | apache-2.0 | Hugging Face, GitHub, demo en Spaces |
| Llama-V-JEPA-LM-Llama3.1-8B | 8B | no disponible | no disponible | no disponible | demo en Spaces |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | 30B (MoE, 3B activos según nombre) | no disponible | no disponible | no disponible | demo en Spaces |

No se han aportado datos de modelos comparables externos (por ejemplo, otros video-language models de tamaño similar); por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre datos de video y texto en inglés, es previsible un sesgo hacia contenidos y contextos anglosajones, aunque el autor no lo detalla.
- Riesgo de alucinación: un modelo de lenguaje de 4B usado como responsable de la respuesta puede generar descripciones no sustentadas en el video, especialmente en preguntas ambiguas; no hay datos publicados sobre tasas de alucinación.
- Limitaciones de idioma: el modelo está declarado solo para inglés (en); no se garantiza un funcionamiento correcto en castellano.
- Limitación de contexto: la longitud de contexto no está publicada, lo que dificulta planificar el despliegue con videos largos.
- Licencia: Apache-2.0, por lo que el uso comercial está permitido, pero debe cumplirse la condición derivada de PLM-Video-Human (Llama 3.2) que exige el prefijo "Llama" en el nombre del modelo; conviene revisar los términos exactos.
- Requiere código personalizado (custom_code) para cargarse en transformers, lo que puede suponer incompatibilidades con版本的 de transformers o pipelines no actualizados.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados (verified: false); no han sido reproducidos de forma independiente.
- No hay datos publicados sobre cuantizaciones disponibles ni sobre requisitos de memoria para entrada de video larga, que puede dominar el consumo de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-4B
- Artículo (arXiv): https://arxiv.org/abs/2611.17831
- Código y informe técnico en GitHub: https://github.com/kkt94/Llama-V-JEPA-LM
- Carpeta de inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo variante Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo variante Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
