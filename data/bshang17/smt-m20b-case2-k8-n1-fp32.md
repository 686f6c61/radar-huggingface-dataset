# bshang17/smt-m20b-case2-k8-n1-fp32

## Resumen

`smt-m20b-case2-k8-n1-fp32` es un checkpoint de investigación publicado por el usuario `bshang17` en Hugging Face. Se trata del resultado de un experimento de meta-entrenamiento (meta mid-training) sobre el modelo base SmolLM2-1.7B, orientado a seguridad (safety) y con un presupuesto de 20.000 millones de tokens. El checkpoint parte del "meta-trunk" `bshang17/smt-meta-trunk-hq_safety` en el paso 5.000 y finaliza en el paso 9.537.

El experimento corresponde al "caso 2" de una serie: el nivel inferior (lower level) se ajusta fino sobre la primera mitad del conjunto de entrenamiento de GSM8K, con K = 8 pasos de nivel inferior por cada paso de meta-nivel, un paso de meta-nivel cada N = 1 actualizaciones y precisión fp32 en el nivel inferior. El sufijo "k8-n1-fp32" codifica exactamente esa configuración.

El interés del artefacto es fundamentalmente metodológico: no es un modelo listo para producción, sino un checkpoint intermedio de un pipeline de meta-aprendizaje que documenta la evolución del entrenamiento (incluye exportaciones bf16 en los pasos 7.500 y 9.537, además de logs y argumentos de ejecución). El repositorio ocupa 29 GB, coherente con pesos en fp32 más el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.700 millones (modelo base SmolLM2-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene fp32 y exportaciones bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 y bf16); incluye `optimizer.pt` y `state.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parámetros. Sobre esa base, el autor aplica un esquema de meta-aprendizaje de dos niveles: un nivel inferior que se ajusta fino durante K = 8 pasos sobre la primera mitad del split de entrenamiento de GSM8K, y un meta-nivel que se actualiza cada N = 1 pasos del nivel inferior. El nivel inferior opera en fp32. El entrenamiento arranca desde el checkpoint meta-trunk en el paso 5.000 y se extiende hasta el paso 9.537, dentro de un presupuesto declarado de 20.000 millones de tokens.

El checkpoint incluye el estado completo del optimizador, lo que permite reanudar el entrenamiento, y exportaciones bf16 en los pasos 7.500 y 9.537 para facilitar la inspección sin cargar los pesos fp32. La model card no detalla la composición exacta del dataset de safety ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. El nombre del repo sugiere un entorno de ejecución denominado "Blue Vela" y una variante "case2" dentro de una matriz de experimentos.

## Capacidades

- Generación de texto y razonamiento básico, heredados del modelo base SmolLM2-1.7B.
- Razonamiento matemático orientado a problemas de tipo GSM8K, dado que el nivel inferior se entrena sobre la primera mitad de ese conjunto.
- Ajuste orientado a seguridad (safety), según el meta-trunk de origen.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio esquema de meta-aprendizaje.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en meta-aprendizaje: el checkpoint permite reproducir y analizar la dinámica del esquema K = 8, N = 1 comparando los estados en los pasos 5.000, 7.500 y 9.537.
- Estudio de dinámica de ajuste fino sobre GSM8K: al entrenar el nivel inferior sobre la primera mitad del split, sirve para medir transferencia y sobreajuste en la segunda mitad.
- Análisis de sensibilidad a la precisión: la disponibilidad de pesos fp32 y bf16 permite comparar degradación numérica entre ambas representaciones.
- Reanudación de experimentos: la inclusión de `optimizer.pt` y `state.json` facilita continuar el entrenamiento desde el paso 9.537 sin reiniciar.
- Auditoría de seguridad en modelos pequeños: al partir de un meta-trunk de safety, es útil para estudiar cómo evoluciona el comportamiento seguro tras el ajuste fino matemático.
- Base para ablaciones: sirve como punto de partida para variar K, N o la precisión del nivel inferior y comparar contra esta ejecución de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,8 GB solo para pesos (1.700 M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bf16: aproximadamente 3,4 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; para fp32 se recomienda 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en bf16 en tarjetas de 8 GB o más; en fp32 en tarjetas de 12 GB o más.
- Opciones de despliegue: transformers con safetensors; llama.cpp u Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k8-n1-fp32 | 1.700 M | no disponible | no disponible | Hugging Face (repo de investigación) |
| SmolLM2-1.7B | 1.700 M | no disponible | no disponible en esta ficha | Hugging Face (modelo base público) |
| Qwen2.5-1.5B | 1.500 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio, no un modelo final optimizado para producción.
- No se documentan sesgos conocidos; al derivar de SmolLM2 y de un meta-trunk de safety, puede heredar los sesgos de ambos.
- Riesgo de alucinación inherente a modelos de 1.700 M de parámetros; no se han publicado evaluaciones al respecto.
- La licencia no está indicada, por lo que el uso comercial queda sin garantías legales hasta confirmación del autor.
- El ajuste fino sobre GSM8K puede inducir sobreajuste a ese formato y degradar el rendimiento en otras tareas.
- El repositorio incluye `optimizer.pt`, lo que incrementa el tamaño (29 GB) y no es necesario para inferencia.
- No se especifican idiomas soportados ni longitud de contexto; conviene verificar ambos antes de cualquier despliegue.

## Enlaces

- [Hugging Face: bshang17/smt-m20b-case2-k8-n1-fp32](https://huggingface.co/bshang17/smt-m20b-case2-k8-n1-fp32)
- [Meta-trunk de origen: bshang17/smt-meta-trunk-hq_safety](https://huggingface.co/bshang17/smt-meta-trunk-hq_safety)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
