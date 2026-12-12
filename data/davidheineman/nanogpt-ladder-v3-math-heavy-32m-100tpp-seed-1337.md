# davidheineman/nanogpt-ladder-v3-math-heavy-32m-100tpp-seed-1337

## Resumen

NanoGPT 32M — Math heavy — 100 tokens per parameter es un modelo de lenguaje pequeño (32 millones de parámetros) entrenado con el framework NanoGPT de Andrej Karpathy. Lo publica el usuario davidheineman bajo el paraguas de la etiqueta "science-of-rl-data", un proyecto orientado al estudio sistemático de cómo la composición de los datos de entrenamiento afecta al comportamiento de los modelos. En concreto, este checkpoint forma parte de una "escalera" (ladder) de experimentos en la que se varía la mezcla de datos —en este caso, con un sesgo hacia contenido matemático— manteniendo fijo el presupuesto de cómputo a 100 tokens por parámetro.

El modelo no está pensado como un asistente de propósito general ni como un producto listo para producción: es un artefacto de investigación que sirve para aislar el efecto de una mezcla de datos "math-heavy" sobre el rendimiento en tareas de razonamiento numérico, comparándolo con otros eslabones de la misma escalera que usan mezclas distintas. Su relevancia actual reside en que alimenta estudios empíricos sobre selección y curación de datos para entrenamiento, un área activa dentro de la investigación en modelos fundacionales.

La información pública disponible es mínima: la model card se limita a indicar el tamaño, la mezcla de datos y el presupuesto de tokens, y el repositorio contiene únicamente los pesos finales (`model.pt`) y el código de arquitectura (`model.py`). No se publican resultados de benchmarks, licencia ni lista de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (implementación NanoGPT) |
| Parametros totales | 32 millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementación minimalista y reproducible de un transformer decoder-only con atención causal, pensada para entrenamiento desde cero en GPUs de consumo. No se dispone de detalles sobre el número de capas, dimensión oculta, cabezas de atención ni función de activación, ya que la model card no los especifica y el código (`model.py`) no se ha reproducido en la información proporcionada.

El entrenamiento se realizó sobre una mezcla de datos con énfasis en contenido matemático ("math-heavy") durante 100 tokens por parámetro, lo que equivale aproximadamente a 3.200 millones de tokens para un modelo de 32M de parámetros. No hay información sobre la composición exacta del dataset, el uso de RLHF/DPO, ni sobre innovaciones técnicas (atención lineal, decodificación especulativa, etc.). La etiqueta "science-of-rl-data" sugiere que el checkpoint forma parte de un estudio controlado de ablación de datos, no de un pipeline de alineamiento.

## Capacidades

- Generación de texto autoregresiva a nivel de token, limitada por el tamaño del modelo (32M) y por el dominio de entrenamiento.
- Razonamiento matemático básico y aritmético, presumiblemente reforzado por la mezcla de datos math-heavy, aunque sin benchmarks publicados que lo confirmen.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en ciencia de datos de entrenamiento: usar este checkpoint como eslabón de una escalera de ablación para medir el efecto de una mezcla math-heavy frente a otras mezclas con el mismo presupuesto de tokens (100 tokens/parámetro).
- Reproducibilidad de experimentos: al incluir `model.py` y `model.pt`, permite reentrenar o inspeccionar el modelo con el código NanoGPT original en un entorno PyTorch estándar.
- Estudio de leyes de escalado en modelos pequeños: comparar curvas de pérdida en validación entre checkpoints de 32M con distintas mezclas de datos para aislar el impacto de la composición del corpus.
- Docencia y formación: servir como ejemplo didáctico de un transformer pequeño entrenado desde cero, adecuado para cursos sobre fundamentos de LLMs y para experimentar con ajuste fino en GPUs de consumo.
- Evaluación de sesgos de dominio: analizar cómo un sesgo hacia matemáticas afecta a la generación de texto generalista y a la perplejidad en otros dominios.
- Prototipado de pipelines de evaluación: usar el modelo como sujeto de pruebas barato para validar harness de evaluación (MMLU, GSM8K, etc.) antes de escalar a modelos mayores.
- Baseline en estudios de RL sobre datos: servir como referencia pre-entrenada sobre la que aplicar métodos de selección o reweighting de datos y medir la mejora relativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (32M parámetros × 4 bytes ≈ 128 MB de pesos, más activaciones y overhead del runtime).
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo. Para entrenamiento, una única GPU de consumo (p. ej., RTX 3090/4090) es suficiente.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU para inferencia.
- Opciones de despliegue: al estar en formato PyTorch nativo (`model.pt`) con código propio (`model.py`), requiere cargarlo con el código NanoGPT; no hay conversión oficial a GGUF, por lo que llama.cpp u Ollama requerirían una conversión manual. vLLM y TGI no soportan este formato sin adaptación.
- Latencia y throughput: no disponibles; por el tamaño, se espera throughput muy alto y latencia de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 32M math-heavy (este) | ~32M | no disponible | no disponible | PyTorch (`model.pt`) | Hugging Face, 30 descargas |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | PyTorch, safetensors, GGUF | Amplia, muy extendida |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Amplia |
| Pythia 70M (EleutherAI) | 70M | 2048 | Apache 2.0 | safetensors | Amplia |

La comparación es orientativa: este checkpoint es un artefacto de investigación con documentación mínima, mientras que las alternativas son modelos publicados con licencia clara, benchmarks y ecosistema de despliegue. Para cualquier uso que no sea investigación sobre mezclas de datos, las alternativas son preferibles.

## Limitaciones y advertencias

- Tamaño muy reducido (32M): la calidad de generación y el razonamiento serán limitados en comparación con modelos de miles de millones de parámetros.
- Sesgo de dominio: la mezcla math-heavy puede degradar el rendimiento en texto generalista y en tareas no numéricas.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, propio de modelos pequeños sin alineamiento.
- Sin información sobre sesgos demográficos, sociales o culturales; no se ha realizado ninguna evaluación de seguridad publicada.
- Licencia no disponible: no se puede confirmar el uso comercial; se debe contactar con el autor antes de cualquier uso en producción.
- Idiomas no especificados: no hay garantía de soporte multilingüe.
- Contexto no documentado: se desconoce la ventana máxima; asumir valores conservadores.
- Formato propietario de facto (PyTorch nativo con código propio): requiere el `model.py` del repositorio para cargar los pesos, lo que complica la integración con herramientas estándar.
- Sin benchmarks ni evaluaciones independientes: no se puede verificar su rendimiento frente a alternativas.
- Proyecto de investigación con 30 descargas y 0 likes: soporte y mantenimiento inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-math-heavy-32m-100tpp-seed-1337
- Repositorio NanoGPT (framework base): https://github.com/karpathy/nanoGPT
- No se han encontrado en la información proporcionada papers, blogs, repos adicionales ni demos específicos de este checkpoint.
