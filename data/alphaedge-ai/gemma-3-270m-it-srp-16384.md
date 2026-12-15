# alphaedge-ai/gemma-3-270m-it-srp-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-srp-16384` es una version reducida mediante la tecnica de *trimming* de vocabulario del modelo `google/gemma-3-270m-it` de Google, especializada en serbio (`sr`). El autor, `alphaedge-ai`, recorta el vocabulario original de 262.144 tokens hasta 16.384 tokens, lo que reduce el numero total de parametros de 268.098.176 a 110.811.776 (un 58,67% menos) y el tamano del repositorio a 0,2 GB.

La motivacion es obtener un modelo conversacional muy ligero que mantenga un comportamiento similar al original en serbio, con una huella de memoria mucho menor, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario. Es relevante para despliegues en entornos con recursos muy limitados (edge, CPU, movil) donde el modelo base de 270M resulta innecesariamente pesado por su enorme matriz de embeddings.

El modelo se publica bajo licencia Gemma, se distribuye en formato `safetensors` para `transformers` y esta etiquetado como compatible con Text Generation Inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), derivado de Gemma 3 |
| Parametros totales | 110.811.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | Serbio (`sr`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | google/gemma-3-270m-it |

## Arquitectura y entrenamiento

La arquitectura es la del modelo `gemma3_text` de Gemma 3, un transformer decoder-only con atencion por ventana deslizante y atencion global intercaladas en el modelo original. Este derivado no se reentrena desde cero: parte de los pesos de `google/gemma-3-270m-it` y aplica un proceso de *trimming* de vocabulario, eliminando los tokens poco frecuentes en serbio y conservando solo 16.384 entradas del embedding y de la capa de salida (lm_head). El resto de capas del transformer se mantiene.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, un corpus de FineWeb-2 orientado a la seleccion de vocabulario por idioma. El modelo resultante conserva el comportamiento conversacional del original (`-it`, instruction-tuned) en serbio, pero al haber eliminado tokens de otros idiomas, la tokenizacion de textos no serbios degrada notablemente. No se indica en la informacion disponible si hubo ajuste fino posterior al recorte, ni detalles sobre RLHF/DPO, numero de tokens de entrenamiento o innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en serbio, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del ajuste `-it` del modelo base.
- Generacion de codigo y matematicas limitada por el tamano (270M original, 110M tras recorte).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al serbio; otros idiomas pueden tokenizarse de forma deficiente.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta variante de texto.

## Casos de uso

- **Atencion al cliente en serbio en dispositivos locales**: el modelo cabe en menos de 1 GB de memoria en cuantizacion de 8 bits, lo que permite ejecutar un asistente conversacional en CPU o en GPUs integradas para respuestas cortas en serbio.
- **Autocompletado y generacion de texto en aplicaciones moviles**: con 110M de parametros y vocabulario reducido, la matriz de embeddings ocupa una fraccion del original, facilitando el despliegue en Android/iOS mediante runtimes ligeros.
- **Prototipado rapido de pipelines de chat**: al ser compatible con `transformers` y con Text Generation Inference, sirve para validar flujos de conversacion multi-turno antes de escalar a modelos mayores.
- **Clasificacion y etiquetado de textos serbios**: se puede usar como generador de etiquetas o resumenes cortos en corpus serbios, aprovechando su vocabulario especializado.
- **Generacion de datos sinteticos en serbio**: util para aumentar datasets de entrenamiento en ese idioma con un coste computacional minimo.
- **Educacion e investigacion sobre trimming de vocabulario**: el modelo es un caso de estudio reproducible para analizar el impacto del recorte de vocabulario en calidad y latencia.
- **Despliegue en entornos con restricciones de memoria**: escenarios edge o contenedores con limites estrictos de RAM donde el modelo base de 270M no encaja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano y vocabulario:

| Metrica | Original | Trimmed | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 262.144 tokens | 16.384 tokens | 93,75% |
| Parametros del modelo | 268.098.176 | 110.811.776 | 58,67% |

## Requisitos de hardware

- **VRAM estimada**: en `bfloat16` los pesos ocupan aproximadamente 0,22 GB; en `float32`, unos 0,44 GB. Con cuantizacion de 8 bits se situa por debajo de 0,15 GB y en 4 bits por debajo de 0,1 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs integradas y en CPU.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- **Opciones de despliegue**: `transformers`, Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente `llama.cpp`/Ollama tras conversion a GGUF (no confirmado en la informacion disponible).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-srp-16384` | 110,8M | 16.384 | No disponible | Gemma | Serbio, trimming |
| `google/gemma-3-270m-it` | 268,1M | 262.144 | No disponible | Gemma | Multilingue general |
| Otros derivados trimmed de Gemma 3 270M | No disponible | No disponible | No disponible | Gemma | Por idioma |

El modelo base de Google es la referencia directa: mismo rendimiento esperado en serbio, pero con 2,4 veces mas parametros y un vocabulario 16 veces mayor. Frente a otros derivados trimmed publicados por la comunidad, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- **Cobertura linguistica restringida**: al eliminar el 93,75% del vocabulario, los textos en idiomas distintos del serbio pueden tokenizarse de forma deficiente y producir salidas degradadas.
- **Riesgo de alucinacion**: al tratarse de un modelo de 110M de parametros, la generacion de hechos precisos es limitada; no debe usarse como fuente de verdad sin verificacion.
- **Sesgos**: hereda los sesgos del modelo base `google/gemma-3-270m-it` y del corpus de minado `lbourdois/fineweb-2-trimming`; no se han publicado analisis de sesgo especificos.
- **Contexto**: la longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del modelo base antes de usarlo en tareas de contexto largo.
- **Licencia**: sujeta a los Gemma Terms of Use; el uso comercial esta permitido con las condiciones de dichos terminos. El modelo no esta afiliado ni respaldado por Google.
- **Caveat de produccion**: el proceso de trimming puede introducir regresiones en tareas que dependian de tokens eliminados; se recomienda evaluar en el dominio concreto antes de desplegar.
- **Madurez**: el repositorio tiene 38 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-srp-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
