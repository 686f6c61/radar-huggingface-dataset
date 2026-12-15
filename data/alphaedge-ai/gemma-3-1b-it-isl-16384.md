# alphaedge-ai/gemma-3-1b-it-isl-16384

## Resumen

`gemma-3-1b-it-isl-16384` es una version reducida del modelo instructivo `google/gemma-3-1b-it` de Google, publicada por el usuario `alphaedge-ai`. Se ha obtenido mediante la tecnica de *trimming* de vocabulario, que recorta el vocabulario original de 262.144 tokens hasta 16.384 tokens, seleccionados especificamente para islandes a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 28,31% mas pequeno en numero de parametros (716.770.432 frente a 999.885.952) y con una huella de memoria notablemente inferior.

El modelo conserva la arquitectura y el comportamiento conversacional del Gemma 3 1B original, pero su vocabulario esta optimizado para islandes. Es relevante para despliegues en entornos con recursos limitados que necesiten generacion de texto en islandes, aunque pierde cobertura para otros idiomas al haberse eliminado los tokens poco frecuentes en la seleccion. La licencia es la Gemma Terms of Use, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | Islandes (`is`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado por *trimming* de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3. No se ha reentrenado desde cero: se ha reducido el vocabulario de 262.144 a 16.384 tokens (una reduccion del 93,75%) y se han ajustado las matrices de embedding y de proyeccion de salida en consecuencia. La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al islandes.

La reduccion de vocabulario implica una disminucion del 28,31% en parametros totales y un menor uso de memoria, manteniendo presumiblemente el resto de la arquitectura del modelo base. No se documentan en la informacion disponible detalles sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas propias mas alla del procedimiento de trimming descrito en el blog de Hugging Face referenciado.

## Capacidades

- Generacion de texto conversacional en islandes, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredadas del modelo instructivo base Gemma 3 1B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente tras el trimming).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al islandes; el autor advierte que puede no funcionar bien en otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada para esta variante de texto.

## Casos de uso

- Generacion de texto en islandes en entornos con poca memoria: el modelo ocupa aproximadamente 1,4 GB en el repositorio y 716M de parametros, lo que permite ejecutarlo en GPUs de consumo y en CPU con cuantizacion, siendo adecuado para aplicaciones islandesas con presupuesto de hardware reducido.
- Chatbots y asistentes conversacionales en islandes: la plantilla de chat y el formato instructivo permiten integrarlo en interfaces conversacionales multi-turno para usuarios islandeses.
- Procesamiento de texto islandes en pipelines de transformers: al usar la libreria `transformers` y pesos safetensors, se integra directamente en flujos existentes de generacion de texto.
- Prototipado rapido de aplicaciones NLP en islandes: su tamano reducido y su compatibilidad con `text-generation-inference` y endpoints compatibles facilitan el despliegue en entornos de prueba.
- Traduccion o resumen de documentos islandeses: aunque no es su tarea declarada, el modelo puede emplearse para tareas generativas en islandes con prompts adecuados, siempre validando la calidad.
- Despliegue en dispositivos perifericos o edge: la reduccion del 28,31% en parametros y del 93,75% en vocabulario disminuye el coste de memoria, lo que lo hace candidato para inferencia local en islandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16/bf16 (716M parametros); menos de 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, entre otras.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna y en CPU.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama tras conversion a GGUF (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-isl-16384` | 716.770.432 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed para islandes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Al eliminar tokens del vocabulario, el modelo puede degradarse notablemente en idiomas distintos del islandes.
- El autor advierte explicitamente que el rendimiento puede no ser bueno para otros idiomas.
- Riesgo de alucinacion inherente a modelos de 1B parametros; no se han publicado evaluaciones especificas tras el trimming.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y condiciones de atribucion; es obligatorio revisarlas antes de usar en produccion.
- El modelo no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre contexto maximo, cuantizaciones oficiales ni benchmarks comparativos.
- La fecha de creacion y actualizacion en el Hub (2026) y el bajo numero de descargas (66) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-isl-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
