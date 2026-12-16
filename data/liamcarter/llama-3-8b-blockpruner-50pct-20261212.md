# LiamCarter/Llama-3-8B-BlockPruner-50pct-20261212

## Resumen

Llama-3-8B-BlockPruner-50pct-20261212 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 50 % mediante la técnica BlockPruner. Lo publica el usuario LiamCarter en Hugging Face y conserva la licencia original llama3. El modelo base es un transformer decoder-only de 8.030 millones de parámetros; tras la poda, los metadatos del Hub registran 3.936.456.704 parámetros en los pesos, lo que confirma que se han eliminado bloques completos de las ramas de atención o MLP y sus layer norms asociadas.

La relevancia de este checkpoint es metodológica: sirve como línea base reproducible para estudiar el impacto de la poda estructurada en modelos Llama 3, con marcas de tiempo del proceso de poda (1315 segundos, del 12 de diciembre de 2026) y ficheros de procedencia que documentan la ejecución. No es un modelo listo para uso directo con AutoModel: requiere reconstruir primero el decoder enmascarado aplicando la lista `del_block_list` de `blockpruner_config.json` y después cargar los pesos sharded en safetensors.

El repositorio ocupa 7,9 GB y no incluye pipeline declarado, idiomas ni resultados de evaluación. Su interés práctico es limitado fuera de experimentos de compresión, pero resulta útil como referencia para comparar estrategias de pruning y para validar pipelines de carga de modelos podados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con poda estructurada por bloques en ramas de atención/MLP y layer norms asociadas |
| Parametros totales | 3.936.456.704 (metadatos del Hub tras la poda); base original: 8.030 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible; pesos en safetensors sharded (precisión original del base, presumiblemente bf16/fp16, no confirmada) |
| Idiomas soportados | No disponible |
| Licencia | llama3 |
| Formato de pesos | Safetensors sharded (BlockPruner masked decoder) |

## Arquitectura y entrenamiento

El checkpoint parte de Meta-Llama-3-8B, un transformer decoder-only con atención causal, RoPE, SwiGLU en las MLP y normalización RMSNorm. Sobre esa arquitectura se aplica BlockPruner, una poda estructurada que elimina bloques completos de las ramas de atención o MLP junto con sus layer norms correspondientes, en lugar de podar pesos individuales. La tasa nominal solicitada es del 50 %, y el resultado son 3.936 millones de parámetros en los pesos, aproximadamente la mitad del modelo original.

No se ha realizado ningún reentrenamiento ni ajuste posterior a la poda según la información disponible: el proceso documentado es únicamente la poda (inicio 2026-12-12 20:23:59 +08:00, fin 2026-12-12 20:45:54 +08:00, 1315 segundos de duración). No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones adicionales como decodificación especulativa. El modelo se distribuye como decoder enmascarado: para cargarlo hay que reconstruir la arquitectura aplicando `del_block_list` de `blockpruner_config.json` a las ramas de atención o MLP y sus layer norms, omitir esas ramas en el camino residual y después cargar los pesos sharded. Una carga estándar con AutoModel inicializaría los parámetros ausentes en lugar de reflejar la poda.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 3 8B, sujeta a la degradación introducida por la poda del 50 %.
- Razonamiento y matemáticas: capacidades del base, sin evaluación publicada tras la poda.
- Generación de código: capacidades del base, sin evaluación publicada tras la poda.
- Soporte de tool calling / function calling: no confirmado en este checkpoint; el base Llama 3 8B no lo incluía de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base es solo texto.
- Carga condicionada: requiere reconstrucción del decoder enmascarado antes de la inferencia.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como línea base reproducible de poda estructurada al 50 % con BlockPruner para comparar frente a otras técnicas (magnitude pruning, Wanda, SparseGPT) sobre Llama 3 8B, gracias a los ficheros de procedencia y marcas de tiempo del proceso.
- Validación de pipelines de carga de modelos podados: permite probar utilidades que reconstruyan decoders enmascarados a partir de `del_block_list` y verifiquen que los pesos sharded se cargan sin inicializar parámetros ausentes.
- Estudio de degradación por bloque: al conocerse qué bloques se eliminan, se puede analizar cómo afecta la poda a capas concretas midiendo perplejidad o tareas específicas antes y después.
- Experimentos de destilación o recuperación: el checkpoint podado puede usarse como inicialización para fine-tuning de recuperación y medir cuánto rendimiento se recupera con presupuesto de cómputo reducido.
- Benchmarking de eficiencia en inferencia: al tener la mitad de parámetros, permite medir latencia y throughput en GPU consumer frente al Llama 3 8B completo, aunque sin datos publicados de rendimiento.
- Docencia y reproducción de métodos: útil en cursos o talleres sobre pruning para ilustrar el flujo completo (configuración de bloques, poda, guardado sharded y carga personalizada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3.936 millones de parámetros en bf16/fp16 requiere aproximadamente 8 GB de VRAM solo para pesos, más overhead de contexto y KV cache; en cuantización de 8 bits rondaría 4-5 GB y en 4 bits 2,5-3 GB, aunque no se han publicado cuantizaciones de este checkpoint.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en precisión reducida, y en GPUs de datacenter como A100 o H100 con holgura; no hay datos de despliegue verificados.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 8 GB o más en cuantización, pero no confirmado por el autor.
- Opciones de despliegue: no hay soporte estándar de vLLM, llama.cpp, Ollama o TGI documentado. La carga requiere reconstruir el decoder enmascarado con `del_block_list` antes de usar AutoModel o frameworks compatibles; no se ha publicado conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiamCarter/Llama-3-8B-BlockPruner-50pct-20261212 | 3.936 millones (pesos) | No disponible | llama3 | Hugging Face, 0 descargas | Poda estructurada 50 % con BlockPruner; requiere carga personalizada |
| meta-llama/Meta-Llama-3-8B | 8.030 millones | 8.192 tokens | llama3 | Hugging Face, ampliamente usado | Modelo base sin poda; carga estándar con AutoModel |
| Llama-3-8B podado por magnitud (referencia genérica) | Variable según tasa | 8.192 tokens | llama3 | Depende del autor | Poda no estructurada; no comparable directamente con BlockPruner |
| Mistral-7B-v0.3 | 7.240 millones | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia más permisiva, sin poda |

La comparativa se limita a estos datos porque no se dispone de evaluaciones del checkpoint podado ni de otros modelos BlockPruner publicados con los que contrastar rendimiento.

## Limitaciones y advertencias

- Degradación esperada por la poda: eliminar el 50 % de bloques de atención o MLP sin reentrenamiento suele reducir de forma notable la calidad en razonamiento, código y matemáticas; no hay evaluaciones que cuantifiquen la caída.
- Carga no estándar: AutoModel por sí solo inicializaría parámetros ausentes; es obligatorio aplicar `del_block_list` de `blockpruner_config.json` y omitir las ramas eliminadas en el camino residual.
- Sin datos de idiomas, contexto ni benchmarks: no se puede verificar el comportamiento multilingüe ni la longitud de contexto efectiva tras la poda.
- Licencia llama3: impone restricciones de uso comercial y obligaciones de atribución y política de uso aceptable; hay que revisar LICENSE, Notice y USE_POLICY.md del repositorio.
- Riesgo de alucinación: heredado del modelo base y potencialmente amplificado por la pérdida de capacidad; sin evaluación no cuantificable.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Llama 3.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado; el autor no ofrece pipeline ni guía de producción.
- Fecha de creación en 2026 y proceso de poda documentado solo con marcas de tiempo; no hay informe de calidad ni comparación con el base.
- No se han publicado cuantizaciones (GGUF, AWQ, GPTQ) ni integración con motores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-BlockPruner-50pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros del repositorio citados en la model card: `blockpruner_config.json`, `provenance.json`, `LICENSE`, `Notice`, `USE_POLICY.md` (disponibles en la raíz del repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
