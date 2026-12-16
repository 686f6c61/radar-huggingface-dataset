# LiamCarter/Llama-3-8B-BlockPruner-20pct-20261212

## Resumen

Llama-3-8B-BlockPruner-20pct-20261212 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada mediante el método BlockPruner con una ratio nominal del 20 %. Lo publica el usuario LiamCarter en Hugging Face y se distribuye en safetensors fragmentados, con un total de 6.427.959.296 parámetros en los pesos (frente a los aproximadamente 8.030 millones del Llama 3 8B original), lo que refleja la eliminación de bloques completos de atención o MLP y sus layer norms asociadas.

El interés de este checkpoint es experimental: sirve como línea base reproducible para estudiar el compromiso entre reducción de parámetros y degradación de calidad en un transformer decoder de 8B con arquitectura Llama 3. No es un modelo listo para producción: la propia model card advierte de que no se puede cargar con AutoModel estándar, sino que hay que reconstruir primero el decoder enmascarado aplicando la lista `del_block_list` de `blockpruner_config.json` y saltando las ramas eliminadas en la ruta residual antes de cargar los pesos.

No hay información publicada sobre idiomas soportados, benchmarks ni evaluación de calidad tras la poda. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama 3 con poda estructurada de bloques (BlockPruner), checkpoint enmascarado |
| Parametros totales | 6.427.959.296 (pesos del checkpoint podado; el base tiene ~8.030 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible; solo se distribuyen pesos safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors fragmentados (sharded safetensors), checkpoint BlockPruner masked decoder |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder denso con atención de múltiples cabezas agrupadas (GQA) y capas MLP con activación SwiGLU. Sobre esa base se ha aplicado BlockPruner, una técnica de poda estructurada que elimina bloques completos de las ramas de atención o de MLP junto con sus layer norms correspondientes, en lugar de podar pesos individuales. La ratio nominal solicitada es del 20 %, aunque la model card aclara que ese porcentaje es el ajuste pedido al método y puede diferir de la fracción real de parámetros eliminados.

No se indica que haya habido fine-tuning posterior a la poda, ni datos sobre el dataset de calibración, ni procesos de RLHF o DPO. El registro de la ejecución de poda indica que se inició el 2026-12-12 a las 20:30:37 (hora de Pekín) y terminó a las 20:46:23, con una duración de 946 segundos. La procedencia (revisión del modelo base y marcas de tiempo) está documentada en `provenance.json`. No se describe ninguna innovación adicional como decodificación especulativa o atención lineal; la única técnica destacable es la propia poda estructurada por bloques.

## Capacidades

Las capacidades heredadas del modelo base no están verificadas tras la poda en la información disponible. A partir del base Llama 3 8B y del formato del checkpoint, cabe esperar:

- Generación de texto autoregresiva en inglés principalmente, aunque no hay confirmación de idiomas soportados tras la poda.
- Razonamiento y matemáticas básicas, con degradación potencial por la eliminación de bloques.
- Generación de código, sujeta a la misma incertidumbre de calidad.
- No hay evidencia de soporte de tool calling o function calling tras la poda.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- No hay capacidades de visión ni audio (el base Llama 3 8B es solo texto).
- No hay modo thinking ni etiquetas think.

La única capacidad verificable es la de servir como checkpoint experimental para estudiar el efecto de la poda estructurada en Llama 3 8B.

## Casos de uso

- Investigación sobre poda estructurada: usar el checkpoint como línea base reproducible para comparar métodos de poda (BlockPruner frente a alternativas) midiendo perplejidad y benchmarks antes y después de eliminar bloques.
- Estudio de compresión de modelos: analizar qué ramas (atención o MLP) y qué capas se eliminan según `del_block_list` y correlacionarlo con la degradación observada en tareas concretas.
- Reproducción de experimentos: al incluir `provenance.json` con la revisión del base y las marcas de tiempo, permite reproducir la ejecución de poda de 946 segundos en un entorno controlado.
- Desarrollo de pipelines de carga personalizados: el checkpoint obliga a implementar la reconstrucción del decoder enmascarado, lo que sirve como caso de prueba para herramientas de carga de modelos podados.
- Evaluación de viabilidad de despliegue en hardware limitado: con 6.428 millones de parámetros en pesos, se puede medir si la reducción de tamaño compensa la pérdida de calidad en un escenario de inferencia con VRAM restringida.
- Benchmarking de robustez: comparar el comportamiento del modelo podado frente al Llama 3 8B original en tareas de generación de texto y código para cuantificar el coste de la poda al 20 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 12,9 GB solo para pesos (6.428 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se necesitan del orden de 14-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 6,5-7 GB de pesos; en 4 bits, alrededor de 3,5-4 GB, aunque el repo no distribuye versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) es suficiente para fp16 con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en fp16; en GPUs de 16 GB como RTX 4080 o 4060 Ti 16 GB requeriría cuantización a 8 bits o inferior.
- Opciones de despliegue: no hay soporte directo documentado en vLLM, TGI, llama.cpp u Ollama, porque el checkpoint requiere reconstruir el decoder enmascarado aplicando `del_block_list` antes de cargar los pesos; AutoModel estándar inicializaría parámetros ausentes. Cualquier despliegue exige un script de carga personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-BlockPruner-20pct-20261212 | 6.428 M en pesos (poda nominal 20 %) | No disponible (base: 8.192) | Sin benchmarks publicados | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B | ~8.030 M | 8.192 tokens | Benchmarks públicos de Meta | llama3 | Hugging Face, ampliamente usado |
| Llama-3.1-8B | ~8.030 M | 131.072 tokens | Benchmarks públicos de Meta | llama3.1 | Hugging Face |
| Mistral-7B-v0.3 | ~7.250 M | 32.768 tokens | Benchmarks públicos | Apache 2.0 | Hugging Face |

La comparativa directa en rendimiento no es posible porque el checkpoint podado no publica métricas; frente al Llama 3 8B original reduce parámetros en aproximadamente un 20 % nominal, pero a costa de una calidad no cuantificada y de una carga más compleja. Mistral-7B-v0.3 ofrece un tamaño similar con licencia Apache 2.0 y contexto mayor, pero es un modelo distinto no derivado de Llama 3.

## Limitaciones y advertencias

- La poda estructurada de bloques puede degradar de forma significativa la calidad en razonamiento, matemáticas y código; no hay evaluación publicada que lo cuantifique.
- La ratio del 20 % es nominal y puede no corresponder a la fracción real de parámetros eliminados, según advierte la propia model card.
- No se puede cargar con AutoModel estándar: hay que reconstruir el decoder enmascarado con `del_block_list` de `blockpruner_config.json` y saltar las ramas eliminadas en la ruta residual; de lo contrario se inicializan parámetros ausentes y el modelo produce resultados inválidos.
- Riesgo de alucinación: no evaluado tras la poda; se hereda el del base Llama 3 8B, potencialmente agravado por la eliminación de bloques.
- Sesgos conocidos: no documentados para este checkpoint; se heredan los del base Llama 3 8B.
- Idiomas soportados: no disponibles; el base está orientado principalmente al inglés.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con política de uso aceptable en `USE_POLICY.md`; el uso comercial está sujeto a los términos de Meta, incluida la cláusula de atribución "Built with Meta Llama 3".
- Repositorio con 0 descargas y 0 likes y sin pipeline declarado: es un artefacto experimental, no un modelo validado para producción.
- El checkpoint se publica en safetensors fragmentados de 12,9 GB; no hay versiones GGUF ni cuantizadas listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-BlockPruner-20pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros de procedencia y configuración en el repo: `provenance.json`, `blockpruner_config.json`, `LICENSE`, `Notice`, `USE_POLICY.md` (dentro del repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
