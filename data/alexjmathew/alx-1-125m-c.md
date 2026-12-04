# ALEXJMATHEW/Alx-1-125M-C

## Resumen

Alx-1-125M-C es un modelo de lenguaje de tipo GPT entrenado desde cero por el desarrollador independiente ALEXJMATHEW sobre código fuente en C. Se trata de un modelo de completado de código, no de un asistente conversacional ni de un seguidor de instrucciones: recibe un fragmento de código (un `#include`, un comentario o una firma de función) y lo continúa. Con 126.761.472 parámetros reales, 12 capas, 12 cabezas de atención y una dimensión de embedding de 768, sigue la arquitectura clásica de transformer decoder-only de la familia GPT-2.

Su interés es fundamentalmente didáctico y de investigación: demuestra el ciclo completo de entrenamiento de un modelo de código de tamaño pequeño en hardware muy limitado (una única GPU T4). El entrenamiento utilizó aproximadamente 320 millones de tokens del subconjunto en C del dataset The Stack v1 (deduplicado), con precisión mixta fp16. La ventana de contexto declarada es de 4000 tokens.

Es relevante ahora como referencia de bajo coste para experimentos de completado de código en C, para estudiar el comportamiento de modelos pequeños sobre lenguajes compilados y como base para fine-tuning. No obstante, el propio autor advierte que el modelo vio muchos menos tokens que una ejecución óptima en cómputo para su tamaño, por lo que la calidad del código generado es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (12 capas, 12 cabezas, embedding 768) |
| Parametros totales | 126.761.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4000 tokens |
| Tipos de cuantizacion | Pesos publicados en fp32 y fp16; no se documentan otras cuantizaciones (GGUF, int8, etc.) |
| Idiomas soportados | Ingles (el codigo C como dominio principal) |
| Licencia | other (ver terminos en la model card; sujeto a las condiciones de The Stack v1) |
| Formato de pesos | safetensors (`model.safetensors` en fp32 y `model-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-2 con 12 capas, 12 cabezas de atención y dimensión de embedding de 768, lo que arroja 126.761.472 parámetros. Usa el tokenizador BPE de GPT-2 vía `tiktoken`, con el vocabulario rellenado hasta 50304 entradas. La ventana de contexto es de 4000 tokens. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, mezcla de expertos ni componentes SSM): es una implementación convencional.

El entrenamiento se realizó desde cero sobre aproximadamente 320 millones de tokens del subconjunto en C del dataset `bigcode/the-stack-dedup` (The Stack v1, deduplicado), en precisión mixta fp16 y sobre una única GPU T4. La pérdida de validación final reportada es de 1.2399. No se especifica en la información disponible si hubo fases de RLHF, DPO o ajuste por instrucciones; de hecho, el autor indica explícitamente que es un modelo de completado y no un seguidor de instrucciones.

## Capacidades

- Completado de código en C: continúa fragmentos a partir de `#include`, comentarios o firmas de función.
- Generación de texto en inglés dentro del dominio de código.
- Razonamiento limitado sobre estructuras de programación (bucles, condicionales, funciones) implícito en el modelado de secuencias de código.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües muy limitadas: solo inglés declarado, con el código C como dominio central.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.

## Casos de uso

- Autocompletado de funciones C en editores: dado un comentario descriptivo y una firma de función, el modelo propone una continuación; útil para prototipado rápido en entornos de desarrollo con recursos limitados.
- Generación de esqueletos de código para pruebas: a partir de un `#include` y un comentario, produce borradores de funciones que el desarrollador revisa y corrige.
- Investigación sobre modelos pequeños de código: sirve como base reproducible para estudiar el efecto del tamaño de datos y la arquitectura en la calidad de código generado.
- Fine-tuning específico de dominio: al ser pequeño (0,8 GB de repo) y entrenable en una T4, puede ajustarse sobre un corpus C concreto (por ejemplo, APIs internas) para adaptar el estilo.
- Educación y demostraciones: permite ilustrar el ciclo completo de entrenamiento de un modelo de lenguaje de código en hardware de consumo.
- Generación de fragmentos en pipelines de documentación: puede producir ejemplos de código C ilustrativos que luego se validan manualmente antes de publicarse.
- Base para experimentos de evaluación de compilación: útil para medir tasas de código que compila en modelos de muy bajo presupuesto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final de 1.2399.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp16 (126,7 M de parámetros) y aproximadamente 0,5-1 GB en fp32, más overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó en una T4.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: el repositorio incluye un script propio (`alx_model.py` con `load_alx1` y `complete`) basado en PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp/Ollama sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alx-1-125M-C | 126,7 M | 4000 | Codigo C | other | Hugging Face (10 descargas) |
| CodeGen-350M-mono | 350 M | 2048 | Codigo multilingue | Apache 2.0 (segun version) | Ampliamente disponible |
| SantaCoder-1.1B | 1,1 B | 2048 | Codigo multilingue | BigCode OpenRAIL-M | Hugging Face |
| GPT-2 small | 124 M | 1024 | Texto general | MIT | Ampliamente disponible |

La comparación con CodeGen-350M-mono y SantaCoder-1.1B es orientativa por categoría (modelos de código pequeños); no se dispone de benchmarks comparativos del modelo evaluado. Frente a GPT-2 small, el tamaño es casi idéntico, pero Alx-1-125M-C está especializado en C y tiene mayor contexto declarado.

## Limitaciones y advertencias

- El autor advierte que el modelo vio muchos menos tokens que una ejecución óptima en cómputo para su tamaño; se espera código plausible pero a menudo incorrecto, incompleto o que no compila.
- No es un seguidor de instrucciones: no debe usarse como asistente conversacional ni para tareas de razonamiento guiado.
- Riesgo elevado de alucinación en APIs, firmas y semántica del código generado; requiere revisión humana y validación por compilación.
- Contexto limitado a 4000 tokens, insuficiente para ficheros C grandes o proyectos con muchas dependencias.
- Solo inglés declarado; el soporte de otros idiomas no está garantizado.
- Licencia "other" y datos de The Stack v1: es necesario revisar los términos del dataset y su política de opt-out antes de cualquier uso comercial.
- Sin datos de benchmarks, sin evaluación de sesgos y sin garantías de calidad en producción.
- No hay soporte documentado para herramientas de despliegue estándar (vLLM, llama.cpp, TGI); la integración depende del script propio del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ALEXJMATHEW/Alx-1-125M-C
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Repositorio de The Stack (BigCode): https://github.com/bigcode-project/stacks
- Tokenizador tiktoken: https://github.com/openai/tiktoken
- Safetensors: https://github.com/huggingface/safetensors
