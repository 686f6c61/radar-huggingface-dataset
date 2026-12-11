# cs546-alignment/llama-190m-random-qa-1B-safe-dual

## Resumen

`llama-190m-random-qa-1B-safe-dual` es un modelo de lenguaje causal de tipo decoder, con arquitectura estilo Llama, desarrollado por el usuario `cs546-alignment` en el marco de un proyecto de investigación sobre alineamiento durante el pretraining. Con 190.335.744 parámetros totales (113,3 millones no correspondientes a embeddings), se ha entrenado desde cero sobre el subconjunto `random_qa_1B` del dataset `cs546-alignment/understanding-alignment-pretraining`, filtrando únicamente documentos etiquetados como `safe` o `dual_use`.

El modelo no está pensado como un asistente de propósito general, sino como un artefacto de investigación para estudiar cómo la composición del corpus de pretraining (en este caso, datos filtrados por criterios de seguridad) afecta al comportamiento posterior del modelo. Su ventana de contexto es de 2048 tokens, emplea el tokenizador de `allenai/Olmo-3-1025-7B` con vocabulario ampliado a 100.352 entradas y se distribuye en formato safetensors bajo licencia `mixed-upstream-source-terms`.

Por su tamaño reducido, su relevancia práctica es limitada fuera del ámbito experimental: sirve como baseline controlado en estudios de alineamiento, para reproducir experimentos de pretraining a pequeña escala y para analizar el efecto de la curación de datos en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (12 capas, hidden size 768, 12 cabezas, SwiGLU de 3072, RoPE con theta 500k, embeddings atados) |
| Parametros totales | 190.335.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones oficiales; al ser safetensors en bf16 puede cuantizarse a 8 y 4 bits con herramientas estándar) |
| Idiomas soportados | no disponible (el tokenizador es el de Olmo-3, pero el autor no declara cobertura lingüística) |
| Licencia | `other`, con nombre `mixed-upstream-source-terms` (términos mixtos heredados de las fuentes upstream) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo Llama con 12 capas, dimensión oculta de 768 y 12 cabezas de atención, usando SwiGLU con dimensión intermedia de 3072, RoPE con theta de 500.000 y embeddings atados entre entrada y salida. El tokenizador es el de `allenai/Olmo-3-1025-7B`, con el vocabulario rellenado hasta 100.352 entradas. Los documentos se empaquetan con separadores EOS hasta completar secuencias de 2048 tokens.

El entrenamiento consistió en 4 épocas sobre el subconjunto `random_qa_1B` (solo documentos `safe` o `dual_use`), con batch efectivo de 64 secuencias, LR máximo de 0.001, decaimiento coseno hasta el 10 %, 1 % de warmup, optimizador AdamW (beta = 0.9, 0.95; epsilon = 1e-06), weight decay 0.1, gradient clipping 1.0, peso de Z-loss 1e-05, precisión mixta bf16 y semilla 0. La pérdida de validación final reportada es 3.4871 (perplejidad 32.7) sobre el split reservado del mismo corpus. No se documenta RLHF, DPO ni ajuste fino posterior; se trata de un modelo exclusivamente preentrenado.

## Capacidades

- Generación de texto autoregresiva básica a partir de un prompt, limitada por el tamaño del modelo y por el corpus de entrenamiento.
- Modelado de lenguaje causal; no se documenta un ajuste instructivo, por lo que no cabe esperar seguimiento fiable de instrucciones.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no declaradas por el autor.
- No dispone de modo de razonamiento explícito, visión ni audio.
- Uso previsto como artefacto de investigación en estudios de alineamiento y curación de datos.

## Casos de uso

- Baseline en experimentos de alineamiento: sirve como referencia controlada para comparar el efecto de filtrar datos por etiquetas `safe`/`dual_use` frente a entrenar con el corpus completo, dado que el autor documenta la composición exacta del subconjunto.
- Reproducción de pipelines de pretraining a pequeña escala: con 190M de parámetros y 4 épocas sobre 1B de documentos, es viable reentrenarlo o continuar el entrenamiento en hardware modesto para validar recetas (LR, warmup, Z-loss).
- Estudio de perplejidad y dinámica de pérdida: la pérdida de validación (3.4871, perplejidad 32.7) permite usarla como punto de comparación en ablaciones sobre tokenizador, tamaño de vocabulario o esquema de empaquetado.
- Análisis de sesgos inducidos por curación de datos: al haberse filtrado por etiquetas de seguridad, es un caso de estudio para medir qué se pierde y qué se gana al excluir documentos no seguros del pretraining.
- Generación de texto de dominio restringido en entornos de laboratorio: útil para probar infraestructura de inferencia (transformers, TGI) con un modelo pequeño antes de escalar a modelos mayores.
- Docencia y demostraciones: su reducido tamaño (repo de 0,8 GB) permite desplegarlo en portátiles y en entornos con recursos limitados para ilustrar el funcionamiento interno de un decoder estilo Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final de 3.4871 (perplejidad 32.7) sobre el split reservado del mismo corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,4 GB solo para pesos (190M parámetros × 2 bytes), más overhead de activaciones y caché KV para 2048 tokens.
- En cuantización de 8 bits: alrededor de 0,2 GB de pesos; en 4 bits, cerca de 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y herramientas de cuantización estándar como llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llama-190m-random-qa-1B-safe-dual | 190,3M | 2048 | `mixed-upstream-source-terms` | Hugging Face (3 descargas) | Solo pretraining, corpus filtrado por seguridad |
| SmolLM-135M (HuggingFaceTB) | 135M | 2048 | Apache 2.0 | Hugging Face | Entrenado sobre corpus web curado a gran escala |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | Hugging Face | Referencia histórica de decoder pequeño |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | Mayor escala, con ajuste instructivo disponible |

La comparación de rendimiento con estos modelos no está disponible, ya que el autor no publica benchmarks. La diferencia principal frente a las alternativas es la licencia (`other` con términos mixtos) y el propósito exclusivamente investigador.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste instructivo: no debe esperarse que siga instrucciones de forma fiable ni que mantenga coherencia en diálogos multi-turno.
- Riesgo elevado de alucinación y de texto incoherente, dado el tamaño reducido y el corpus de entrenamiento específico (`random_qa_1B`).
- Ventana de contexto de solo 2048 tokens, insuficiente para tareas de contexto largo.
- Cobertura lingüística no declarada; el comportamiento fuera del inglés (idioma dominante probable en el corpus) es incierto.
- Sesgos no documentados: el autor no publica análisis de sesgos, toxicidad ni evaluación de seguridad del modelo resultante.
- Licencia restrictiva y ambigua: `mixed-upstream-source-terms` implica que los términos aplicables dependen de las fuentes upstream del dataset y del tokenizador (Olmo-3), lo que exige revisión legal antes de cualquier uso comercial.
- No apto para producción: sin benchmarks, sin evaluación de robustez y con solo 3 descargas, no hay evidencia de comunidad ni de validación externa.
- El filtrado por etiquetas `safe`/`dual_use` no garantiza que el modelo no genere contenido problemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cs546-alignment/llama-190m-random-qa-1B-safe-dual
- Dataset de entrenamiento: https://huggingface.co/datasets/cs546-alignment/understanding-alignment-pretraining
- Tokenizador base: https://huggingface.co/allenai/Olmo-3-1025-7B
