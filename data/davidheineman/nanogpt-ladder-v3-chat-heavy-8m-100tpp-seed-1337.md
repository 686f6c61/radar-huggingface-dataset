# davidheineman/nanogpt-ladder-v3-chat-heavy-8m-100tpp-seed-1337

## Resumen

NanoGPT 8M — Chat heavy — 100 tokens per parameter es un modelo de lenguaje de escala muy reducida (8 millones de parámetros) desarrollado por el investigador davidheineman en el marco de un proyecto de investigación sobre ciencia de los datos para aprendizaje por refuerzo (etiqueta `science-of-rl-data`). El modelo es una implementación de NanoGPT, el conocido repositorio educativo de Andrej Karpathy que reproduce la arquitectura GPT-2 en PyTorch de forma minimalista, y ha sido preentrenado sobre una mezcla de datos orientada a conversación (chat-heavy) durante 100 tokens por parámetro.

La relevancia de este checkpoint no reside en su capacidad como asistente, sino en su papel como artefacto de investigación: forma parte de una serie de modelos ("ladder") entrenados con distintas mezclas de datos y presupuestos de cómputo, presumiblemente para estudiar cómo influye la composición del dataset en el comportamiento de modelos pequeños. Con 8 millones de parámetros y un repositorio de 0,0 GB, está pensado para experimentación rápida, ablaciones controladas y reproducción de resultados, no para despliegue en producción.

La información publicada es extremadamente escasa: la model card se limita a indicar que se trata de un NanoGPT de 8M preentrenado sobre la mezcla chat-heavy durante 100 tokens por parámetro, que `model.pt` contiene los pesos finales en formato nativo de NanoGPT/PyTorch y que el código de arquitectura está en `model.py`. No se documentan licencia, idiomas, datos de entrenamiento detallados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (implementación NanoGPT) |
| Parametros totales | 8 millones (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo de NanoGPT); código de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una reimplementación compacta y legible de un transformer decoder-only con atención causal, normalización tipo LayerNorm y embeddings posicionales aprendidos, equivalente en estructura a GPT-2 pero parametrizable a escalas muy pequeñas. Con 8M de parámetros, la configuración típica de NanoGPT correspondería a un número reducido de capas, dimensión de embedding pequeña y pocas cabezas de atención, aunque la model card no detalla los hiperparámetros concretos (n_layer, n_head, n_embd) ni la longitud de contexto empleada durante el preentrenamiento.

El entrenamiento se realizó sobre una mezcla de datos denominada "chat-heavy" durante 100 tokens por parámetro, lo que equivale a aproximadamente 800 millones de tokens vistos en total (8M parámetros × 100). Esta métrica de tokens por parámetro es habitual en estudios de leyes de escalado y experimentos controlados de composición de datos. No se especifica si hubo fases posteriores de ajuste fino supervisado, RLHF o DPO, ni la composición exacta del dataset chat-heavy. El nombre del checkpoint incluye una semilla (`seed-1337`), lo que sugiere que forma parte de una cuadrícula de experimentos con múltiples semillas para medir varianza.

## Capacidades

- Generación de texto autoregresiva a nivel de token, limitada por el tamaño extremo del modelo (8M de parámetros).
- Preentrenamiento orientado a formato conversacional (mezcla chat-heavy), aunque sin evidencia publicada de calidad de diálogo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se especifican idiomas de entrenamiento.
- No se documentan capacidades especiales (modo thinking, visión, audio, decodificación especulativa).

## Casos de uso

- Investigación en ciencia de datos para RL: el checkpoint sirve como punto de comparación en estudios sobre cómo la mezcla chat-heavy afecta al comportamiento de modelos pequeños, gracias a su semilla fija y su presupuesto controlado de 100 tokens por parámetro.
- Reproducción de experimentos de escalado: al ser un NanoGPT de 8M con código en `model.py`, permite replicar el entrenamiento en una sola GPU consumer y comparar curvas de pérdida entre mezclas de datos.
- Ablaciones de composición de dataset: útil para aislar el efecto de la proporción de datos conversacionales frente a otras mezclas de la serie "ladder".
- Docencia y formación: su tamaño mínimo y su código legible lo hacen adecuado para explicar el ciclo completo de preentrenamiento de un transformer en cursos y talleres.
- Pruebas de infraestructura de entrenamiento: sirve como modelo de humo para validar pipelines de datos, tokenizadores y scripts de entrenamiento antes de escalar a modelos mayores.
- Estudio de varianza entre semillas: al existir variantes con distintas semillas (1337 en este caso), permite analizar la dispersión de resultados en entrenamientos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (8M parámetros ≈ 32 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha la capacidad de GPUs de gama alta.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en entornos integrados.
- Opciones de despliegue: carga directa con PyTorch usando el código de `model.py`; no se publican pesos en formatos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia sería de milisegundos en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 8M chat-heavy (este modelo) | 8M | no disponible | no disponible | no disponible | Hugging Face (33 descargas) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | benchmarks públicos (p. ej. perplexity en WebText) | MIT | Hugging Face, ampliamente integrado |
| NanoGPT reproducciones de Karpathy | ~10M–124M | variable | no comparable directamente | MIT (código) | GitHub / Hugging Face |
| Modelos de la serie "ladder" del mismo autor | 8M (variantes de mezcla y semilla) | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa con GPT-2 small no es equitativa por la diferencia de escala (8M frente a 124M) y por la ausencia de evaluación publicada de este checkpoint; se incluye únicamente como referencia de la familia arquitectónica.

## Limitaciones y advertencias

- Tamaño extremo: con 8M de parámetros, la calidad de generación y la coherencia en conversaciones multi-turno serán muy limitadas; no es apto para uso como asistente real.
- Sin evaluación publicada: no hay benchmarks, por lo que no puede afirmarse su rendimiento relativo frente a otros modelos.
- Licencia no disponible: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Idiomas no documentados: se desconoce si el modelo maneja castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación: inherente a los modelos de lenguaje pequeños y sin ajuste alineado documentado; la probabilidad de generar contenido factualmente incorrecto es alta.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada, lo que impide planificar su uso en tareas de contexto largo.
- Formato de pesos propietario de NanoGPT: requiere el código de `model.py` del repositorio; no es directamente compatible con runtimes estándar de inferencia.
- Orientado a investigación: su valor es experimental (ablaciones, reproducibilidad), no como componente de producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-chat-heavy-8m-100tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy (arquitectura base): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
