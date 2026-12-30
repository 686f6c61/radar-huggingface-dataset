# adpretko/celerity-271m-8k-103b-ld0p2

## Resumen

Celerity 271M 8K es un checkpoint experimental de la familia Celerity, subido por el usuario adpretko el 30 de diciembre de 2026. Se trata de un modelo de lenguaje de 271 millones de parámetros entrenado con una ventana de contexto de 8.000 tokens sobre un conjunto de datos de aproximadamente 103.000 millones de tokens, según se deduce del propio identificador del experimento (`cp_271_msl8k_103b/ld_0.2_cbcore2.6.0`).

El modelo se distribuye en formato PyTorch con código propio (`custom_code`), por lo que requiere `trust_remote_code=True` para cargarse, y ha sido convertido a bfloat16 para inferencia. El repositorio ocupa aproximadamente 0,5 GB, lo que es coherente con un modelo de 271M parámetros en bfloat16 (unos 542 MB de pesos). Las siglas del experimento sugieren un ajuste de "learning rate dropout" o dropout de capas con probabilidad máxima 0,2 ("LD 0.2") y una revisión de conversor concreta.

Su relevancia es limitada: se trata de un experimento de investigación sin descargas ni "likes" en el momento de la consulta, sin licencia declarada y sin model card detallada. Es útil como referencia para quien quiera reproducir el experimento o inspeccionar los pesos, pero no es un modelo listo para producción. No hay información sobre el autor más allá del nombre de usuario, ni sobre el pipeline o los idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del nombre "Celerity"; detalles no disponibles) |
| Parámetros totales | 271M |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8.000 tokens (según "msl8k" en el ID del experimento) |
| Tipos de cuantización | No disponible (pesos convertidos a bfloat16 para inferencia) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (checkpoint `.mdl` convertido a bfloat16; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura no está documentada en la model card. El identificador del experimento, `cp_271_msl8k_103b/ld_0.2_cbcore2.6.0`, indica: 271M de parámetros (`cp_271`), longitud máxima de secuencia de 8.000 tokens (`msl8k`), 103.000 millones de tokens de entrenamiento (`103b`), un valor de "LD" de 0,2 (`ld_0.2`, según el autor, "Training used LD 0.2; ILD values denote maximum dropout probabilities") y una versión de núcleo o framework `cbcore2.6.0`.

El checkpoint final es `checkpoint_13773.mdl`, lo que sugiere al menos 13.773 pasos de entrenamiento (aunque no se especifica el tamaño de batch ni si el paso es por iteración o por época). Se ha convertido a bfloat16 para inferencia mediante un conversor en la revisión `0e3d5d375695293479df9d2a3717f05f71a345b4`. No hay información sobre la composición del dataset de 103B tokens, sobre el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card remite a un archivo `training_provenance.json` para más detalles, pero su contenido no está incluido en la información disponible.

## Capacidades

- Generación de texto autoregresiva (capacidad básica asumida para un modelo de lenguaje, no verificada en la model card).
- Razonamiento, código, matemáticas y otras capacidades específicas: no documentadas.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo "thinking", visión, audio): no documentadas.
- El autor indica explícitamente el uso de `model.eval()` para inferencia, lo que confirma que es un modelo de inferencia estándar en PyTorch, no un pipeline de Hugging Face.

## Casos de uso

- Experimentación académica con ajustes de dropout: el modelo permite reproducir el experimento `ld_0.2` sobre un dataset de 103B tokens y comparar su comportamiento frente a variantes con otros valores de LD. Es adecuado porque el identificador y el checkpoint están versionados de forma explícita.
- Investigación sobre modelos pequeños con contexto largo: con 271M de parámetros y 8K de contexto, sirve para estudiar la relación entre tamaño y ventana de contexto en tareas de recuperación de información dentro del contexto, sin necesidad de GPUs de gran capacidad.
- Punto de partida para "fine-tuning" de dominio: al ser un modelo pequeño (0,5 GB) y con pesos en bfloat16, se puede adaptar con LoRA en una única GPU de consumo para tareas concretas, siempre que se respete la ausencia de licencia declarada (consultar al autor antes de uso comercial).
- Evaluación de la calidad de datos a gran escala: el entrenamiento sobre 103B tokens permite analizar cómo afecta la corrección del dataset ("corrected 103B dataset") al rendimiento en benchmarks estándar, comparando con checkpoints anteriores de la misma familia.
- Integración en pipelines de investigación con código propio: al requerir `trust_remote_code=True`, se puede auditar el código del repo y adaptarlo a un entorno de evaluación interno, algo adecuado para equipos que necesitan control total sobre la carga del modelo.
- Docencia y formación: por su tamaño reducido y su contexto de 8K, puede usarse en cursos para ilustrar el ciclo completo de conversión de checkpoints (`.mdl` a bfloat16), carga con código remoto y evaluación con `model.eval()`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,55 GB para los pesos (271M × 2 bytes) más la memoria de activaciones y KV cache, que para 8K de contexto puede añadir entre 0,5 y 1,5 GB según el tamaño de batch y la implementación.
- En cuantización a 8 bits (no confirmada como soportada): en torno a 0,3 GB de pesos; en 4 bits, unos 0,15 GB, aunque el formato de pesos disponible es PyTorch y no se ofrece GGUF.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, GTX 1660, T4, etc.) debería ser suficiente para inferencia con batch pequeño; A100 y H100 no son necesarias pero funcionarán.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con 4 GB o más, y también en CPU, aunque con mayor latencia.
- Opciones de despliegue: al requerir `trust_remote_code=True` y formato `.mdl` convertido a bfloat16, no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI. La vía documentada es PyTorch con el código del repositorio y `model.eval()`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K | No disponible | PyTorch (custom_code) | Repo HF con 0 descargas |
| Pythia 160M (EleutherAI) | 160M | 2K | Apache 2.0 (referencia externa) | safetensors | Ampliamente disponible |
| GPT-2 124M (OpenAI) | 124M | 1K | MIT (referencia externa) | safetensors | Ampliamente disponible |
| OLMo 480M / Qwen2 0.5B | 480M–500M | 2K–32K | Apache 2.0 (referencia externa) | safetensors | Ampliamente disponible |

Nota: los datos de los modelos de comparación son referencias externas orientativas y no provienen de la información proporcionada. Celerity 271M 8K destaca por su ventana de 8K frente a modelos de tamaño similar, pero carece de licencia declarada, formatos de despliegue estándar y benchmarks publicados, lo que limita su comparabilidad directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al desconocerse la composición del dataset de 103B tokens, no es posible evaluar sesgos de género, raza, idioma o dominio.
- Riesgo de alucinación: no evaluado. No hay benchmarks ni evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: el contexto parece limitado a 8.000 tokens según el identificador, pero no se confirma en la model card. Los idiomas soportados no están declarados.
- Restricciones de licencia: la licencia no está disponible. No debe asumirse uso comercial permitido; es necesario contactar con el autor antes de cualquier uso en producción.
- Código remoto: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio. Es imprescindible auditar dicho código antes de cargar el modelo en entornos sensibles.
- Formato no estándar: los pesos se distribuyen como checkpoint `.mdl` convertido a bfloat16, sin GGUF ni safetensors, lo que complica el despliegue con herramientas estándar (llama.cpp, Ollama, vLLM, TGI).
- Estado experimental: es un experimento de investigación con 0 descargas y 0 "likes" en el momento de la consulta, creado y actualizado el mismo día (30 de diciembre de 2026). No hay garantía de mantenimiento ni de estabilidad del formato.
- Model card incompleta: faltan pipeline, licencia, idiomas, benchmarks y detalles de entrenamiento; el archivo `training_provenance.json` referenciado no está incluido en la información disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ld0p2
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
