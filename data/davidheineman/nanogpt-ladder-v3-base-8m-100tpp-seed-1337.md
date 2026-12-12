# davidheineman/nanogpt-ladder-v3-base-8m-100tpp-seed-1337

## Resumen

NanoGPT 8M — Base — 100 tokens per parameter es un checkpoint de investigación publicado por el usuario davidheineman dentro de una serie de experimentos etiquetada como "nanogpt-ladder-v3". Se trata de un modelo de lenguaje de tipo decoder-only basado en la arquitectura NanoGPT (la implementación minimalista de GPT-2 de Andrej Karpathy), con aproximadamente 8 millones de parámetros y entrenado durante 100 tokens por parámetro sobre una mezcla de datos denominada "base mixture".

El propósito del modelo no es el despliegue en producción, sino servir como punto de control en un estudio sobre ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data). La nomenclatura del repositorio (ladder, seed-1337, 100tpp) sugiere una escalera de modelos de tamaños crecientes entrenados con presupuestos de cómputo controlados y semillas fijas para permitir comparaciones reproducibles.

Es relevante ahora porque este tipo de checkpoints pequeños y controlados permiten estudiar fenómenos de escalado, dinámicas de entrenamiento y efectos de la composición de datos con coste mínimo, algo cada vez más demandado por la comunidad de investigación en IA open source. No obstante, la información pública disponible es muy escasa: no hay model card extendida, ni datos de benchmarks, ni especificación de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, implementación de GPT-2 en PyTorch) |
| Parametros totales | ~8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo); código de arquitectura en `model.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde a NanoGPT, una implementación compacta y de referencia de un transformer decoder-only estilo GPT-2. Con unos 8 millones de parámetros, el modelo se sitúa muy por debajo de los modelos de producción habituales y está pensado para ejecutarse y entrenarse en hardware modesto. El repositorio incluye `model.py`, que contiene el código de definición de la arquitectura, y `model.pt`, con los pesos finales en formato nativo de PyTorch.

El entrenamiento se realizó sobre la "base mixture" durante 100 tokens por parámetro, lo que equivale a aproximadamente 800 millones de tokens procesados. La semilla fijada (1337) y la nomenclatura de la serie indican que forma parte de un experimento controlado y reproducible orientado al estudio de datos para aprendizaje por refuerzo. No se dispone de información sobre la composición exacta del dataset, el uso de RLHF/DPO, técnicas de decodificación especulativa ni otras innovaciones técnicas.

## Capacidades

- Generación de texto autorregresiva básica, limitada por el tamaño del modelo (8M de parámetros).
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo card no especifica idiomas.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.
- Uso previsto como objeto de estudio experimental, no como asistente conversacional.

## Casos de uso

- Investigación en escalado de modelos: sirve como punto de control de 8M de parámetros dentro de una escalera de tamaños para estudiar leyes de escalado con presupuestos de cómputo controlados.
- Reproducibilidad de experimentos: la semilla fija (1337) y el presupuesto de 100 tokens por parámetro permiten replicar exactamente el entrenamiento y comparar variantes.
- Estudio de composición de datos: al entrenarse sobre una "base mixture" concreta, permite analizar el efecto de distintas mezclas de datos en modelos pequeños.
- Docencia y formación: su tamaño reducido y su código en `model.py` lo hacen adecuado para explicar el funcionamiento interno de un transformer en cursos y talleres.
- Pruebas de infraestructura de entrenamiento: útil como modelo de juguete para validar pipelines de PyTorch, checkpoints y monitorización antes de escalar a modelos mayores.
- Experimentos de ciencia de RL data: base sobre la que comparar variantes de datos de refuerzo en un entorno de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (8M de parámetros, ~32 MB en FP32); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 4090, A100 o H100 están sobradamente dimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU para inferencia.
- Opciones de despliegue: al estar en formato PyTorch nativo con código propio en `model.py`, requiere cargar los pesos con dicho código; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT 8M (este modelo) | ~8M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| NanoGPT de referencia (Karpathy) | variable (~10M-124M) | configurable | MIT | GitHub |
| Modelos comparables de la misma serie | no disponible | no disponible | no disponible | no disponible |

La comparación con GPT-2 small es la más directa por familia arquitectónica, aunque este modelo es aproximadamente 15 veces menor. No se dispone de datos de rendimiento para comparar resultados.

## Limitaciones y advertencias

- Tamaño muy reducido (8M de parámetros): la calidad de generación será muy limitada y no apta para tareas de producción.
- Riesgo elevado de alucinación y de texto incoherente en generaciones largas.
- Licencia no especificada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Idiomas soportados no documentados: no hay garantía de buen rendimiento en castellano ni en ningún otro idioma.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.
- Formato de pesos propietario de la serie (PyTorch nativo con código propio): requiere el `model.py` del repositorio y no es directamente compatible con runtimes estándar de inferencia.
- Sesgos conocidos: no documentados, pero al ser un modelo pequeño entrenado sobre una mezcla no especificada, es probable que herede sesgos de sus datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-base-8m-100tpp-seed-1337
- NanoGPT (implementación de referencia de Andrej Karpathy): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
