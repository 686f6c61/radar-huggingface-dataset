# hletrd/gemma-4-31B-it-Uncensored-MLX-4bit

## Resumen

Gemma 4 31B IT Uncensored MLX 4bit es una cuantización de 4 bits en formato MLX del modelo google/gemma-4-31B-it, publicada por el usuario hletrd. El nombre indica que se ha aplicado una técnica de "abliteration" (eliminación de direcciones de rechazo en los pesos) para reducir las negativas del modelo a responder ciertas peticiones, y que está quantizado a 4 bits para su ejecución en Apple Silicon mediante la librería MLX.

El modelo base es Gemma 4 31B IT, un modelo de instrucciones de la familia Gemma de Google, con un identificador de paper asociado (arxiv:2607.02770). El objetivo de esta variante es ofrecer una versión cuantizada y menos restrictiva, orientada a generación de texto conversacional y casos de uso donde se requiere menor tasa de rechazos.

El repositorio ocupa 19,9 GB, cuenta con 285 descargas y 0 likes, y está sujeto a acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es apache-2.0, aunque el modelo base google/gemma-4-31B-it tiene sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, familia de transformers; detalles no publicados en la información disponible) |
| Parametros totales | 31B (según nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (repo); modelo base con sus propias condiciones |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Gemma 4 31B IT en la información proporcionada. El modelo pertenece a la familia Gemma 4 de Google, orientada a instrucciones, y está asociado al paper arxiv:2607.02770, que presumiblemente describe el modelo base. Los detalles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o innovaciones técnicas no están disponibles.

Esta variante concreta ha sido modificada mediante "abliteration" (según el tag "abliterated") para reducir los comportamientos de rechazo, y posteriormente cuantizada a 4 bits en formato MLX. No se especifica el proceso exacto de abliteración ni su impacto medido en el rendimiento.

## Capacidades

- Generación de texto conversacional en formato instrucciones.
- Probable soporte de razonamiento y código, dado que el modelo base es Gemma 4 IT (no detallado en la información disponible).
- Posible soporte de tool calling / function calling, herencia del modelo base (no confirmado en los datos disponibles).
- Capacidades multilingües: no disponibles.
- "Uncensored"/"abliterated": reduce la tasa de rechazos ante peticiones que el modelo base rechazaría, aunque no hay mediciones públicas de ello.
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales sin filtros excesivos: útil en entornos de desarrollo o investigación donde se requiere que el modelo responda a peticiones de análisis de contenido sensible con menor tasa de rechazos.
- Investigación en seguridad de IA: la variante abliterated permite estudiar el efecto de la eliminación de direcciones de rechazo y su relación con la utilidad del modelo.
- Ejecución local en Apple Silicon: el formato MLX y la cuantización 4-bit permiten desplegar un modelo de 31B en equipos con memoria unificada (Mac Studio, MacBook Pro con gran cantidad de RAM), sin GPU dedicada.
- Generación de texto en producción sobre macOS: pipelines de generación de contenido, resúmenes y redacción en entornos donde no hay GPU CUDA disponible.
- Prototipado rápido en investigación: al ser una cuantización de 4 bits, el coste de almacenamiento y de memoria es menor que el de los pesos completos, lo que facilita experimentos iterativos.
- Ajuste fino ligero o evaluación comparativa: comparar la variante abliterated frente al modelo base para medir el impacto de la modificación en tareas estándar (no se publican resultados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 19,9 GB; con cuantización 4-bit, la inferencia requiere aproximadamente 20-25 GB de memoria unificada, más overhead de contexto (estimación no confirmada por el autor).
- Plataforma objetivo: Apple Silicon con MLX (Mac M1/M2/M3/M4 con memoria unificada suficiente, preferiblemente 32 GB o más).
- GPU dedicadas (NVIDIA): no es el formato objetivo; el formato MLX no se ejecuta en CUDA sin conversión.
- Despliegue: librería MLX (mlx-lm). No se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-MLX-4bit | 31B (base) | no disponible | 4-bit MLX | apache-2.0 (repo) | Gated en Hugging Face |
| google/gemma-4-31B-it (base) | 31B | no disponible | Completa | Condiciones de Google | Hugging Face |
| Otras variantes abliterated de Gemma | no disponible | no disponible | variable | variable | Hugging Face |

No se dispone de más información sobre alternativas concretas en los datos proporcionados.

## Limitaciones y advertencias

- El modelo está gated: requiere aceptar condiciones en Hugging Face antes de la descarga.
- La licencia apache-2.0 del repo puede no coincidir con las condiciones del modelo base google/gemma-4-31B-it; es necesario revisar la licencia del modelo base para uso comercial.
- La cuantización a 4 bits puede degradar la calidad respecto a los pesos completos; no se publican mediciones.
- La modificación "uncensored/abliterated" puede aumentar la generación de contenido sensible y no garantiza la misma calidad que el modelo base.
- Riesgo de alucinación: no hay evaluación publicada (benchmarks no disponibles).
- Idiomas soportados y longitud de contexto no disponibles; no se debe asumir su comportamiento sin evaluación propia.
- El recuento de parámetros es sin verificar; no se deben inferir tamaños de pesos o VRAM directamente del nombre.
- Solo ejecutable en MLX (Apple Silicon); no es directamente compatible con stacks CUDA de forma nativa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- Paper asociado: https://arxiv.org/abs/2607.02770
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Librería MLX: https://github.com/ml-explore/mlx
