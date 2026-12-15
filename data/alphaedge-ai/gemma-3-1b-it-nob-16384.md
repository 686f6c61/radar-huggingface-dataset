# alphaedge-ai/gemma-3-1b-it-nob-16384

## Resumen

`gemma-3-1b-it-nob-16384` es una variante "trimmed" (podada en vocabulario) del modelo `google/gemma-3-1b-it` de Google, publicada por el usuario `alphaedge-ai` en Hugging Face. La poda se ha realizado mediante la tecnica de *trimming* documentada por Loïck Bourdois y colaboradores en el blog de Hugging Face, que reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, conservando aquellos mas relevantes para el noruego bokmal (`nb`).

El resultado es un modelo un 28,31 % mas pequeno en numero de parametros (716.770.432 frente a 999.885.952 del original) y con una huella de memoria notablemente inferior, pensado para despliegues en entornos con recursos limitados y uso en noruego bokmal. Al eliminar tokens poco frecuentes en ese idioma, el rendimiento en otras lenguas puede degradarse de forma significativa.

Es relevante porque demuestra una via practica de especializacion linguistica de modelos pequenos sin reentrenamiento completo: se parte de un modelo instruct ya alineado (Gemma 3 1B IT) y se recorta el vocabulario usando un corpus de minado de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. La licencia heredada es la de Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo `-16384` hace referencia al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | Noruego bokmal (`nb`) como idioma objetivo; otros idiomas degradados por la poda de vocabulario |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales del repositorio: tamano del repo 1,4 GB, 62 descargas, 0 likes, creado el 2026-03-04 y actualizado el 2026-12-15. Modelo base: `google/gemma-3-1b-it` con relacion `quantized`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B IT: un transformer decoder-only denso de aproximadamente mil millones de parametros en su version original, con atencion por ventanas deslizantes y atencion global alternada segun la documentacion tecnica de Gemma 3 (arXiv:2503.19786). No se ha realizado un reentrenamiento completo: la intervencion consiste en reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens (una reduccion del 93,75 %) y recortar en consecuencia las matrices de embedding y de proyeccion de salida, lo que explica la reduccion del 28,31 % en parametros totales.

El proceso de seleccion de tokens se apoya en el minado de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al noruego bokmal. Al conservar solo los tokens mas frecuentes en ese idioma, el modelo mantiene (segun el autor) un comportamiento similar al original en bokmal, pero pierde cobertura para otros idiomas cuyos tokens han sido eliminados. No se dispone de informacion sobre datos de alineacion adicionales (RLHF/DPO) especificos de esta variante; se asumen los del modelo base `gemma-3-1b-it`.

## Capacidades

- Generacion de texto conversacional en noruego bokmal, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 IT.
- Razonamiento y respuesta a instrucciones en el idioma objetivo, al partir de un modelo instruct ya alineado.
- Generacion de codigo y matematicas de forma limitada, condicionada a que los tokens necesarios sobrevivan a la poda del vocabulario (no garantizado).
- Soporte de conversaciones multi-turno mediante la plantilla de chat del tokenizador.
- Capacidades multilingues muy restringidas: el vocabulario podado esta optimizado para `nb`, por lo que el uso en otros idiomas puede degradarse.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible para esta variante.

## Casos de uso

- Asistentes conversacionales en noruego bokmal con presupuesto de memoria reducido: el modelo pesa un 28,31 % menos que el original, lo que permite desplegarlo en dispositivos con poca RAM o VRAM manteniendo la plantilla de chat de Gemma 3 IT.
- Procesamiento de texto en edge o en contenedores ligeros: al ocupar menos memoria, encaja en entornos donde el Gemma 3 1B IT completo no cabria junto con otros servicios.
- Clasificacion y etiquetado de textos en bokmal: se puede usar como generador de respuestas cortas para tareas de extraccion o resumen en ese idioma.
- Generacion de respuestas FAQ o soporte de primer nivel en noruego: el modelo puede gestionar turnos conversacionales simples con la plantilla de chat incluida.
- Prototipado rapido de aplicaciones NLP en bokmal: sirve para validar pipelines de `transformers` antes de escalar a modelos mayores, con menor coste de carga.
- Fine-tuning ligero especifico de dominio en noruego: al tener menos parametros en embedding y cabeza de salida, el ajuste fino en tareas concretas (por ejemplo, atencion al cliente o resumen) requiere menos recursos.
- Experimentacion academica sobre trimming de vocabulario: el modelo sirve como referencia reproducible del metodo descrito en el blog de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y numero de parametros) y afirma que el modelo "deberia rendir de forma similar al original" en el idioma objetivo, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5-2 GB para los 716 M de parametros mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 0,8-1 GB; en 4 bits: en torno a 0,5-0,7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU: si, tanto en GPUs de gama media como en inferencia en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y en general herramientas que carguen safetensors; no se documentan conversiones a GGUF ni a Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-nob-16384` | 716.770.432 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | No disponible en la informacion | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 1B IT | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |

La comparativa directa es con el modelo base: esta variante reduce parametros un 28,31 % y vocabulario un 93,75 %, a cambio de especializarse en noruego bokmal y perder cobertura multilingue.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en noruego bokmal, por lo que el rendimiento en otros idiomas (incluido el castellano) puede degradarse de forma notable.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo original.
- Riesgo de alucinacion inherente a los modelos de ~700 M de parametros, especialmente en tareas de conocimiento factual.
- Sesgos heredados del modelo base `google/gemma-3-1b-it` y de los datos de entrenamiento originales; el minado de 200.000 textos de fineweb-2 puede introducir sesgos propios del corpus noruego.
- El sufijo `-16384` del nombre indica el tamano del vocabulario, no la ventana de contexto; no confundir con la longitud de contexto del modelo.
- Restricciones de uso comercial: sujeto a Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- La model card advierte explicitamente de que el rendimiento puede no ser bueno para otros idiomas distintos del seleccionado.
- No se documenta soporte de tool calling, function calling ni modo thinking en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-nob-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
