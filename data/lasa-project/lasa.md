# LaSA-project/LaSA

## Resumen

LaSA (LLM-Anchored Semantic Alignment for Versatile Video-Text Retrieval) es un modelo de recuperación vídeo-texto desarrollado por el proyecto LaSA-project. Su propuesta es anclar el espacio semántico de un codificador de texto basado en LLM (Qwen3-Embedding) con el de un codificador de vídeo tipo ViCLIP ViT-L/14, de forma que ambos dominios queden alineados para tareas de recuperación cruzada.

El modelo resuelve la brecha de representación entre texto y vídeo en escenarios de recuperación abierta, donde los descriptores textuales no siempre coinciden con el vocabulario de los datasets de entrenamiento. Para ello combina objetivos contrastivos de consulta-vídeo y de caption-vídeo con un objetivo de consistencia KL destilado de un profesor ViCLIP congelado.

Es relevante porque reutiliza un codificador de texto LLM moderno como torre semántica, lo que permite aprovechar la calidad de representación de los modelos de lenguaje en recuperación multimodal. El checkpoint principal ocupa aproximadamente 3,4 GiB en fp32 (el repositorio completo, 3,6 GB) y está publicado bajo licencia solo para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble torre multimodal: torre de texto Qwen3-Embedding + torre de vídeo ViCLIP ViT-L/14 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en fp32) |
| Idiomas soportados | no disponible |
| Licencia | research-use-only (sujeta a los términos de Qwen3-Embedding-0.6B, ViCLIP y los datasets de origen) |
| Formato de pesos | PyTorch (fichero `weights/LaSA.pth`, ~3,4 GiB en fp32) |

## Arquitectura y entrenamiento

LaSA es un modelo de doble torre para recuperación vídeo-texto. La torre de texto emplea Qwen3-Embedding y la torre de vídeo emplea ViCLIP ViT-L/14. Ambas torres se proyectan a un espacio semántico compartido donde se calcula la similitud entre consultas o descripciones textuales y vídeos.

El entrenamiento combina tres objetivos: contrastivos consulta-vídeo, contrastivos caption-vídeo y una pérdida de consistencia KL (divergencia de Kullback-Leibler) destilada desde un profesor ViCLIP congelado. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla si existen innovaciones adicionales más allá del esquema de destilación y anclaje semántico descrito.

## Capacidades

- Recuperación vídeo-texto: dado un texto (consulta o caption), devuelve el vídeo correspondiente y viceversa.
- Alineación semántica anclada en LLM: la torre de texto aprovecha Qwen3-Embedding, lo que facilita representaciones textuales más ricas que las de codificadores de texto clásicos.
- Destilación de representaciones: la pérdida KL desde un ViCLIP congelado transfiere la estructura del espacio de vídeo al modelo entrenado.
- Evaluación integrada: la model card incluye un script de evaluación (`eval_msrvtt.sh`) específico para el benchmark MSR-VTT.
- Uso multilingüe: no disponible.
- Tool calling / function calling: no disponible (el modelo está orientado a recuperación, no a generación conversacional).
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Modo razonamiento (etiquetas think): no disponible.

## Casos de uso

- Búsqueda por lenguaje natural en un archivo de vídeo: indexar clips con la torre de vídeo y consultar mediante descripciones textuales; la alineación anclada en LLM debería mejorar la correspondencia cuando las consultas no siguen el estilo de los captions de entrenamiento.
- Evaluación de investigación en recuperación vídeo-texto: usar el checkpoint puntos de referencia en MSR-VTT y datasets relacionados para comparar instalaciones de doble torre con torre de texto LLM.
- Etiquetado y limpieza de datasets de vídeo: recuperar los clips más similares a una descripción para revisar, deduplicar o ampliar anotaciones, aprovechando las anotaciones autoconstruidas publicadas por el proyecto.
- Sistemas de recomendación basados en texto: puntuar clips frente a consultas largas describiendo preferencias, con la torre de texto Qwen3-Embedding como extractor de preferencias.
- Recuperación en aplicaciones de archivo documental o multimedia: localizar vídeos dentro de un corpus a partir de una descripción y complementar metadatos textuales.
- Investigación en alineación multimodal: usar el esquema de destilación KL desde ViCLIP como base reproducible para estudios sobre anclaje de codificadores de texto LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint en fp32 ocupa ~3,4 GiB, más el activo de las dos torres (Qwen3-Embedding y ViCLIP ViT-L/14). Las cifras exactas de VRAM simultánea no están disponibles.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con memoria suficiente para el checkpoint fp32 y activos (p. ej. 4090, 3090), aunque esta afirmación no está confirmada por documentación del proyecto.
- Opciones de despliegue: no disponible; el proyecto publica scripts de PyTorch para evaluación (`eval_msrvtt.sh`), no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Torre de texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LaSA | Doble torre vídeo-texto | Qwen3-Embedding | research-use-only | Hugging Face (`LaSA-project/LaSA`) |
| ViCLIP | Doble torre vídeo-texto | CLIP | no disponible | no disponible en la información |
| Qwen3-Embedding-0.6B | Embedding de texto | Qwen3 | no disponible | no disponible en la información |

Comparativa detallada de parámetros, contexto y rendimiento: no disponible. Los propios componentes base (Qwen3-Embedding y ViCLIP) sirven como referencias técnicas, pero no se proporcionan métricas comparativas en la ficha.

## Limitaciones y advertencias

- Licencia restrictiva: `research-use-only`, sujeta además a los términos de Qwen3-Embedding-0.6B, ViCLIP y los datasets de origen; no está autorizado el uso comercial sin revisar dichas condiciones.
- Sesgos: no disponible información sobre sesgos de vídeo, idioma o demografía.
- Alucinación: el modelo es un recuperador, no un generador; el riesgo se traslada a falsos positivos en la recuperación, no a texto generado, pero no hay métricas publicadas de precisión.
- Cobertura de idiomas: no disponible.
- Tamaño y contexto: no se documenta la longitud de contexto ni el número de parámetros de las torres.
- Estado del proyecto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta; la documentación disponible es mínima y se remite principalmente al repositorio de código.
- Caveat de producción: no hay datos publicados de latencia, throughput ni requisitos de memoria verificados, por lo que cualquier despliegue en producción requeriría mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/LaSA-project/LaSA
- Repositorio de código: https://github.com/Lasa-project/LaSA
- Dataset de anotaciones: https://huggingface.co/datasets/LaSA-project/LaSA-annotations
