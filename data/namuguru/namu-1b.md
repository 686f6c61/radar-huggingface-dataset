# namuguru/namu-1b

## Resumen

Namu-1B es un modelo de lenguaje de 1.009.659.904 parámetros (aproximadamente 1,01 mil millones) desarrollado por el usuario namuguru, orientado a la investigación en dinámicas de entrenamiento (training dynamics) mediante checkpoints intermedios de preentrenamiento. El modelo emplea una arquitectura tipo Llama y se distribuye en formato safetensors con acceso restringido (gated) en Hugging Face. Su interés principal radica en que no es un modelo final ajustado para producción, sino un artefacto de investigación que expone el proceso de preentrenamiento mediante múltiples checkpoints y métricas de TensorBoard, lo que permite estudiar la evolución del aprendizaje a lo largo del entrenamiento.

El repositorio ocupa aproximadamente 4049,8 GB, un tamaño coherente con el almacenamiento de numerosos checkpoints del mismo modelo base de ~1B parámetros. El modelo está entrenado únicamente en inglés sobre el dataset namuguru/canopy, según los metadatos del Hub. La licencia es "other" y el acceso requiere aceptar condiciones, lo que condiciona su uso en entornos comerciales y de producción.

Por su tamaño, Namu-1B es relevante como caso de estudio de preentrenamiento reproducible y de análisis de checkpoints, más que como un modelo competitivo para tareas de producción frente a modelos de 1B ampliamente evaluados. No se dispone de datos de benchmarks ni de evaluación de capacidades en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tag "llama") |
| Parametros totales | 1.009.659.904 (~1,01B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | Safetensors (tag safetensors) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Llama, es decir, un transformer decoder-only, según la etiqueta "llama" del repositorio. El modelo cuenta con 1.009.659.904 parámetros totales, sin componentes MoE. Los tags indican "pretraining" y "training-dynamics", lo que sugiere que el repositorio contiene checkpoints intermedios del proceso de preentrenamiento, no únicamente un modelo final. El dataset de entrenamiento declarado es namuguru/canopy, y el modelo está orientado al idioma inglés.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se detallan hiperparámetros de entrenamiento ni la estrategia de tokenización. La presencia de TensorBoard y de múltiples checkpoints (reflejada en el tamaño de ~4 TB del repositorio) es el principal rasgo distintivo documentado.

## Capacidades

- Generación de texto en inglés, como capacidad base de un modelo de lenguaje preentrenado.
- No se documentan capacidades específicas de razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según los metadatos.
- No se documentan capacidades especiales (modo de razonamiento, visión, audio, etc.).
- Al tratarse de un modelo de preentrenamiento orientado a investigación, no se garantiza alineación ni instrucción.

## Casos de uso

- Investigación en dinámicas de entrenamiento: el repositorio incluye checkpoints intermedios y métricas de TensorBoard, lo que permite analizar cómo evolucionan las representaciones y la pérdida a lo largo del preentrenamiento, comparando checkpoints tempranos y tardíos.
- Estudio de escalado y estabilidad de entrenamiento: con ~1B parámetros y múltiples checkpoints, es útil para reproducir curvas de aprendizaje y detectar inestabilidades (picos de pérdida, colapso de gradientes) en experimentos controlados.
- Base para fine-tuning experimental: al ser un modelo Llama de ~1B, puede servir como punto de partida para experimentos de ajuste supervisado o LoRA en entornos de investigación con recursos limitados.
- Análisis de representaciones internas: los checkpoints permiten extraer activaciones y estudiar la formación de características (features) en capas concretas a lo largo del entrenamiento.
- Docencia y formación en IA: un modelo de ~1B con checkpoints intermedios es adecuado para demostrar conceptos de preentrenamiento, tokenización y evaluación en cursos técnicos.
- Evaluación comparativa de metodologías de preentrenamiento: el dataset canopy y las métricas registradas permiten comparar técnicas de entrenamiento frente a otros experimentos del mismo autor.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones comerciales sin fine-tuning y evaluación previos, dado que es un modelo de preentrenamiento sin alineación documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2 GB solo para pesos (1,01B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 2,5 y 4 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB para pesos; en 4 bits: aproximadamente 0,5 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) es suficiente para inferencia en cuantización; para entrenamiento o fine-tuning se recomienda RTX 3090/4090 (24 GB) o GPUs de datacenter como A100/H100.
- Cabe en GPU consumer: sí, en la mayoría de modelos con 4 GB o más de VRAM en cuantización de 8 o 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con arquitecturas Llama en formato safetensors (previa conversión a GGUF para llama.cpp/Ollama). No se documenta compatibilidad específica en la información proporcionada.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio completo ocupa ~4049,8 GB, por lo que la descarga de todos los checkpoints requiere almacenamiento masivo; para inferencia basta con descargar un único checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Namu-1B | ~1,01B | No disponible | Other (gated) | Hugging Face (acceso restringido) | Modelo de preentrenamiento con checkpoints y TensorBoard |
| Llama 3.2 1B | ~1,24B | 128K | Llama 3.2 Community License | Hugging Face (gated) | Modelo instruido y base, ampliamente evaluado |
| Qwen2.5 1.5B | ~1,54B | 32K | Apache 2.0 | Hugging Face (abierto) | Modelo base e instruido, multilingüe |
| SmolLM2 1.7B | ~1,7B | 8K | Apache 2.0 | Hugging Face (abierto) | Modelo base e instruido, orientado a eficiencia |

La comparativa se basa únicamente en datos públicos conocidos de los modelos alternativos; no se dispone de benchmarks de Namu-1B para comparar rendimiento. Namu-1B se distingue por su orientación a investigación de dinámicas de entrenamiento y por el acceso restringido, frente a alternativas con licencias más permisivas y evaluaciones publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo preentrenado solo en inglés sobre un dataset específico (canopy), es probable que herede sesgos del corpus; no se ha realizado evaluación de sesgos.
- Riesgo de alucinación: alto, al no estar ajustado para instrucciones ni alineado; no se garantiza factualidad.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: licencia "other" con acceso restringido (gated); es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribución.
- Caveats para producción: es un artefacto de investigación de preentrenamiento sin evaluación de capacidades ni alineación; no se recomienda su despliegue directo en producción sin fine-tuning, evaluación y revisión legal de la licencia.
- El tamaño del repositorio (~4 TB) implica costes de almacenamiento y descarga elevados si se desean todos los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-1b
- Dataset: https://huggingface.co/datasets/namuguru/canopy (referenciado en los metadatos)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
