# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo GCSA-AiLab/Qwen4-35B-A3B-Uncensored, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura "A3B" del nombre). Lo publica GCSA-AiLab como una version "uncensored", es decir, con el comportamiento de rechazo modificado respecto al modelo base.

El modelo esta orientado a generacion de texto conversacional y, segun la model card, incluye soporte de entrada de imagen mediante un proyector de vision (`mmproj` en Q8_0). El repositorio contiene exclusivamente los pesos cuantizados en Q4_K_M, divididos en 21 partes, con un tamano de descarga de aproximadamente 32,644 GiB (35,1 GB en el Hub).

Su relevancia practica reside en que permite ejecutar un modelo MoE de ~55B parametros totales con solo ~3B activos en hardware de consumo o estaciones de trabajo con 32-40 GB de VRAM o memoria unificada, gracias a la cuantizacion Q4_K_M. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; el nombre indica Qwen4 y la model card menciona soporte de runtime `qwen4exp` |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | ~3B (segun la nomenclatura "A3B" del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (este repositorio); la model card menciona PLE IQ4_NL, HC y proyector Q8_0, y existen otros repositorios GGUF del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 shards Q4_K_M) + proyector de vision `mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf`; MTP opcional en Q8_0 |
| Tamano del repositorio | 35,1 GB (descarga ~32,644 GiB) |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura es Mixture-of-Experts: el modelo tiene ~55,5B parametros totales pero solo activa aproximadamente 3B por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card indica que el runtime debe soportar `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC; no se detalla en la informacion disponible que significan exactamente estas siglas ni la composicion interna de los expertos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. La model card menciona que el modelo es una variante "uncensored" con cambios en el comportamiento de rechazo respecto al modelo base, pero no se documenta el metodo empleado para ello (fine-tuning, abliteration u otro). Existen archivos MTP (Multi-Token Prediction) opcionales en Q8_0 que, si el runtime los soporta, permiten decodificacion especulativa/multi-token; deben obtenerse del repositorio original.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible.
- Vision: soporte de entrada de imagen mediante el proyector `mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf`, que debe mantenerse junto al modelo.
- Multilingue: ingles y chino (en, zh).
- Comportamiento "uncensored": el modelo presenta un comportamiento de rechazo reducido, lo que permite respuestas a solicitudes que otros modelos rechazarian.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion multi-token (MTP) opcional si el runtime lo soporta.
- Etiquetas think / modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto conversacional en local: el modelo puede desplegarse con llama.cpp u otros runtimes GGUF en una estacion de trabajo con ~32-40 GB de memoria, ofreciendo calidad de un modelo de ~55B con coste de inferencia de ~3B activos.
- Procesamiento de imagenes con descripcion o analisis: cargando el proyector `mmproj` en Q8_0 junto al modelo, se pueden enviar imagenes para tareas de vision-lenguaje (descripcion, extraccion de informacion, preguntas sobre imagenes).
- Aplicaciones en ingles y chino: el soporte bilingue en/zh lo hace adecuado para productos o pipelines que operan en esos dos idiomas.
- Investigacion sobre comportamiento de rechazo y seguridad: al ser una variante "uncensored", es util para estudios comparativos sobre tasas de rechazo, sesgos y comportamiento de modelos alineados frente a no alineados.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en entornos controlados de investigacion donde se necesita explorar respuestas sin filtros de rechazo.
- Evaluacion de cuantizacion Q4_K_M: como referencia para medir la perdida de calidad de Q4_K_M frente a precisiones superiores (Q8_0, BF16) en un modelo MoE de ~55B.
- Despliegue en entornos con memoria unificada (Apple Silicon, GPUs con 32-48 GB): la combinacion de MoE + Q4_K_M permite inferencia local con latencia reducida gracias a los ~3B parametros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~32,644 GiB para los pesos Q4_K_M, mas el proyector de vision Q8_0 y el overhead del runtime (KV cache, buffers). En la practica se recomienda un minimo de 36-40 GB de memoria total.
- GPU recomendadas: A100 80GB, H100, RTX A6000 48GB, RTX 6000 Ada 48GB; en GPUs de consumo, no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin offload a RAM del sistema.
- Consumer GPU: no cabe en GPUs de 24 GB. Es viable en configuraciones con memoria unificada de 48-64 GB (Apple Silicon M2/M3/M4 Max o Ultra) o mediante offload parcial a RAM del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp / oMLX (la model card menciona oMLX), y cualquier runtime GGUF que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. vLLM, TGI y Ollama no se mencionan en la informacion disponible; la compatibilidad con Ollama no esta confirmada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 55B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor publica el modelo base `GCSA-AiLab/Qwen4-35B-A3B-Uncensored` (formato original, sin cuantizar) y el repositorio GGUF `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF` con otras precisiones.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M (este) | ~55,5B totales / ~3B activos | no disponible | GGUF Q4_K_M | Apache-2.0 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | ~55,5B totales / ~3B activos | no disponible | no disponible | Apache-2.0 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF | ~55,5B totales / ~3B activos | no disponible | GGUF (varias precisiones) | Apache-2.0 |

## Limitaciones y advertencias

- El modelo es una variante "uncensored": la model card advierte explicitamente de que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas. Debe revisarse la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como cualquier LLM, es esperable, pero no hay datos especificos.
- Idiomas: solo ingles y chino. El rendimiento en castellano no esta documentado y no se garantiza.
- Longitud de contexto: no disponible; no debe asumirse un contexto largo sin verificarlo en la configuracion del runtime.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir. El software de runtime tiene sus propios terminos.
- Dependencia del runtime: requiere un build que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. Un backend GGUF generico puede no cargar el modelo correctamente.
- Descarga fragmentada: son 21 shards que deben mantenerse juntos y cargarse desde la parte `00001`. El proyector de vision es un archivo separado que debe acompanar al modelo para entrada de imagen.
- Los archivos MTP opcionales no estan en este repositorio y deben obtenerse del repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion.
- Uso legal: la model card indica no usar el modelo para causar dano o infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Guia original (README): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Archivos fuente (commit 6584eacf): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/6584eacf216cd04ff6a232e527df991f7140a60b
- Archivo MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/6584eacf216cd04ff6a232e527df991f7140a60b/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
