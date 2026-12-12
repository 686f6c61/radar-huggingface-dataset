# davidheineman/nanogpt-ladder-v3-web-heavy-8m-100tpp-seed-1337

## Resumen

NanoGPT 8M — Web heavy — 100 tokens per parameter es un modelo de lenguaje de escala reducida (8 millones de parámetros) entrenado con la arquitectura NanoGPT, una implementación minimalista de un transformer decoder-only en PyTorch. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada a estudiar experimentalmente el efecto de la composición de los datos de entrenamiento sobre el comportamiento de modelos pequeños. Este checkpoint concreto corresponde a la variante de mezcla "web-heavy" (mayor proporción de datos web) entrenada durante 100 tokens por parámetro, con semilla 1337.

El modelo no está pensado como un asistente de propósito general, sino como una pieza de un conjunto de experimentos controlados: distintos tamaños, mezclas de datos, presupuestos de cómputo y semillas, para poder aislar variables. Su relevancia es por tanto metodológica más que de producto: permite reproducir y comparar curvas de escalado y efectos de mezcla de datos a un coste de cómputo mínimo.

El repositorio es de tamaño prácticamente nulo (0.0 GB según Hugging Face), contiene los pesos finales en `model.pt` (formato nativo de PyTorch/NanoGPT) y el código de arquitectura en `model.py`. No se declara licencia ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, PyTorch) |
| Parametros totales | 8 millones (8M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`), codigo en `model.py` |

## Arquitectura y entrenamiento

La arquitectura es la de NanoGPT: un transformer decoder-only con atención causal estándar, implementado en PyTorch en un único fichero (`model.py`). No se especifican en la información disponible el número de capas, dimensiones ocultas, cabezas de atención, tamaño de vocabulario ni longitud de contexto; dado el tamaño de 8M parámetros, se trata de una configuración muy compacta, adecuada para entrenamiento en una sola GPU consumer.

El entrenamiento se realizó sobre una mezcla de datos denominada "web-heavy" durante 100 tokens por parámetro, lo que equivale a unos 800 millones de tokens vistos. La semilla utilizada es 1337. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el tokenizador, la presencia de fases de ajuste fino (SFT, RLHF o DPO) ni innovaciones técnicas adicionales. El tag "science-of-rl-data" sugiere que el checkpoint forma parte de un estudio sobre datos para aprendizaje por refuerzo, pero no se aporta evidencia técnica de que este modelo concreto haya pasado por RL.

## Capacidades

- Generación de texto autoregresiva básica, limitada por su escala de 8M parámetros.
- Modelado de lenguaje a nivel de token para experimentación y análisis de curvas de escalado.
- Reproducción de experimentos controlados de mezcla de datos ("web-heavy") y presupuesto de entrenamiento (100 tokens por parámetro).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación sobre mezclas de datos: usar este checkpoint como punto de comparación frente a otras variantes de mezcla (por ejemplo, dominantes en código o en texto académico) para medir el efecto de la composición del corpus en la pérdida de validación.
- Reproducción de estudios de escalado: al estar entrenado a 100 tokens por parámetro con 8M de parámetros, sirve como punto de la curva para validar leyes de escalado a escalas pequeñas con coste de cómputo mínimo.
- Ablaciones de semilla: la semilla 1337 permite comparar contra otros checkpoints de la misma familia y estimar la varianza entre ejecuciones.
- Docencia y formación: el par `model.py` + `model.pt` es un ejemplo autocontenido de entrenamiento e inferencia de un transformer en PyTorch, útil para cursos prácticos.
- Pruebas de infraestructura: su tamaño permite validar pipelines de entrenamiento, logging, checkpoints y evaluación en una sola GPU antes de escalar a modelos mayores.
- Generación de texto de juguete: útil para demostraciones cualitativas de lo que produce un modelo de 8M parámetros y para ilustrar sus limitaciones frente a modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (8M parámetros ocupan unos 32 MB de pesos); el cuello de botella será el contexto y el tamaño de lote, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o una Jetson.
- Opciones de despliegue: al no publicarse pesos en GGUF ni integración con vLLM, TGI u Ollama, el uso previsto es cargar `model.pt` con el código de `model.py` en PyTorch. Se podría convertir a GGUF manualmente, pero no se ofrece dicha conversión.
- Latencia y throughput: no disponibles; con 8M parámetros se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NanoGPT 8M web-heavy 100 TPP (este) | 8M | no disponible | no disponible | PyTorch (`model.pt`) | Checkpoint experimental de una familia de ablaciones |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | PyTorch, TF, GGUF (comunidad) | Referencia clásica de modelo pequeño; ~15x más parámetros |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | PyTorch, GGUF | Modelo pequeño de uso general, muy superior en escala |
| Pythia-70M (EleutherAI) | 70M | 2048 | Apache 2.0 | PyTorch, safetensors | Suite de ablaciones reproducibles con checkpoints intermedios |

La comparación es asimétrica: este modelo pertenece a una familia de experimentos de ciencia de datos de RL y no compite en capacidad con modelos de uso general. Su valor está en la reproducibilidad y el bajo coste, no en el rendimiento absoluto.

## Limitaciones y advertencias

- Escala muy reducida (8M parámetros): la calidad del texto generado será muy limitada, con alta probabilidad de incoherencias y repeticiones.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos web es probable que herede sesgos presentes en ese corpus.
- Idiomas soportados no disponibles; no se garantiza un comportamiento correcto en castellano.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- No hay pesos cuantizados publicados ni integración con runtimes de inferencia estándar (llama.cpp, vLLM, TGI, Ollama).
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- El repositorio figura con tamaño 0.0 GB en Hugging Face, lo que puede indicar que los pesos no están efectivamente alojados o que el redondeo los oculta; verificar antes de depender del checkpoint.
- No apto para producción: es un artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-8m-100tpp-seed-1337
- Repositorio NanoGPT (referencia de la arquitectura): https://github.com/karpathy/nanoGPT
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales asociados a este checkpoint concreto.
