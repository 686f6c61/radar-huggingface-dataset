# namuguru/namu-400m-skew

## Resumen

Namu-400m-skew es un modelo de lenguaje de tipo transformer con arquitectura Llama, desarrollado por el usuario namuguru, con 402.168.832 parámetros totales (aproximadamente 400 millones). Se trata de un modelo de preentrenamiento (pretraining) orientado explícitamente al estudio de la dinámica de entrenamiento (training dynamics), publicado como una colección de checkpoints intermedios más que como un modelo final listo para producción. Los tags del repositorio (tensorboard, training-dynamics, checkpoints) confirman este enfoque experimental: su interés principal reside en analizar cómo evolucionan los pesos y las métricas a lo largo del entrenamiento, no en ofrecer un asistente conversacional afinado.

El modelo está entrenado únicamente en inglés (idioma declarado: en) sobre el dataset namuguru/canopy, y se distribuye bajo licencia "other" con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 1.625,2 GB, un tamaño desproporcionado para 400 millones de parámetros que sugiere la presencia de múltiples checkpoints intermedios en formato safetensors, cada uno con los pesos completos.

Su relevancia actual es acotada y muy específica: sirve como material de investigación para quienes estudian curvas de aprendizaje, estabilidad del entrenamiento y comportamiento de checkpoints tempranos en modelos pequeños. No es un modelo pensado para despliegue en aplicaciones, sino una pieza de laboratorio reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Dataset de entrenamiento | namuguru/canopy |
| Tamano del repositorio | 1.625,2 GB |
| Descargas / likes | 6 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con configuración tipo Llama, según los tags del repositorio. Con 402 millones de parámetros, se sitúa en la gama de modelos pequeños (por debajo de la familia de 1B), adecuada para experimentación con recursos limitados. No se dispone de información sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni la longitud de contexto máxima en la información proporcionada.

El modelo se ha sometido únicamente a preentrenamiento sobre el dataset namuguru/canopy, en inglés. No hay evidencia de fases posteriores de ajuste fino supervisado, RLHF ni DPO. La innovación declarada no es arquitectónica sino metodológica: el repositorio se publica como una colección de checkpoints para el estudio de la dinámica de entrenamiento, con registros de TensorBoard asociados. No se documentan técnicas como decodificación especulativa, atención lineal ni mezclas de expertos.

## Capacidades

- Generación de texto en inglés a partir de preentrenamiento puro, sin ajuste instructivo declarado.
- Razonamiento básico y continuación de texto derivados del preentrenamiento; no se documenta un modo de razonamiento explícito ni etiquetas think.
- Capacidad de código y matemáticas: no disponible (no se documenta evaluación ni ajuste específico).
- Tool calling / function calling: no disponible; no se declara soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, thinking mode): no disponible.
- Uso principal como objeto de estudio: inspección de checkpoints intermedios y curvas de entrenamiento.

## Casos de uso

- Investigación en dinámica de entrenamiento: cargar distintos checkpoints del repositorio y comparar la evolución de la perplejidad, la norma de los pesos o la distribución de activaciones a lo largo del entrenamiento, aprovechando los registros de TensorBoard incluidos.
- Reproducción de experimentos a pequeña escala: usar el modelo como referencia para validar pipelines de preentrenamiento con arquitectura Llama en entornos con una sola GPU, dado su tamaño de 400M.
- Estudio de checkpoints tempranos: analizar qué capacidades emergen y en qué punto del entrenamiento lo hacen, comparando generaciones de texto entre checkpoints iniciales e intermedios.
- Docencia y formación: emplear el modelo como ejemplo didáctico de cómo se estructura un repositorio de preentrenamiento con múltiples checkpoints y métricas asociadas.
- Baseline para comparativas de eficiencia: medir throughput y consumo de memoria de un transformer de 400M en distintas configuraciones de hardware y frameworks de inferencia.
- Análisis de sesgos en modelos preentrenados en inglés: examinar las salidas del modelo para detectar sesgos heredados del corpus canopy antes de cualquier ajuste posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB solo para pesos (402M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 1,5 y 3 GB según longitud de secuencia y batch.
- VRAM estimada en fp32: aproximadamente 1,6 GB solo para pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 (12 GB), RTX 4060 Ti o RTX 4090 permiten ejecutar el modelo con holgura. Para entrenamiento o carga de múltiples checkpoints simultáneos, se recomienda A100 o H100 por memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (carga directa de safetensors), llama.cpp u Ollama si se convierte a GGUF (no se distribuye conversión oficial), vLLM para servir con throughput alto una vez verificada la compatibilidad de la arquitectura.
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un modelo de 400M, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.
- Advertencia de almacenamiento: el repositorio completo ocupa 1.625,2 GB, por lo que conviene descargar checkpoints individuales en lugar del repositorio entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| namu-400m-skew | 402M | no disponible | other (gated) | Hugging Face, acceso restringido | Enfoque en dinámica de entrenamiento; solo inglés; sin benchmarks |
| TinyLlama-1.1B | 1.100M | 2.048 tokens (versión base) | Apache 2.0 | Hugging Face, abierto | Preentrenado en 3 billones de tokens; checkpoints y variantes chat |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, abierto | Multilingüe, con variantes instruct y base; benchmarks publicados |
| SmolLM2-360M | 362M | 8.192 tokens (según variante) | Apache 2.0 | Hugging Face, abierto | Entrenado en varios billones de tokens; orientado a dispositivos |

La comparación es aproximada: los datos de los modelos alternativos provienen de conocimiento general y no de la información proporcionada en esta búsqueda. Namu-400m-skew se diferencia por su carácter experimental y su licencia restrictiva, frente a alternativas abiertas con documentación de entrenamiento y evaluación mucho más completa.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin ajuste instructivo: no está diseñado para seguir instrucciones ni para conversación; las salidas pueden ser incoherentes o divagantes.
- Solo inglés: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Sin benchmarks publicados: no es posible evaluar su calidad objetiva frente a alternativas.
- Riesgo de alucinación y de reproducir sesgos del corpus canopy, no documentados ni mitigados.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia en producción.
- Licencia "other" con acceso gated: es imprescindible revisar los términos antes de cualquier uso, incluido el comercial, que puede estar restringido o no permitido.
- Repositorio de 1.625,2 GB: el almacenamiento y la descarga son costosos; conviene seleccionar checkpoints concretos.
- Sin métricas de estabilidad del entrenamiento publicadas más allá de los logs de TensorBoard: la calidad de los checkpoints intermedios puede variar notablemente.
- No hay pipeline declarado en el Hub, lo que dificulta el uso directo con la API de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuguru/namu-400m-skew
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
- Perfil del autor: https://huggingface.co/namuguru
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
