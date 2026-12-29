# mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM

## Resumen

Qwen3.8-Flash-Next-LiteRT-LM es una conversión al formato LiteRT-LM de Qwen3.8-Flash-Next, el modelo de lenguaje de 180 000 millones de parámetros publicado por Qwen (Alibaba). La conversión la realiza el usuario mlboydaisuke y empaqueta los pesos en ficheros `.litertlm` cuantizados en int4 para ejecutarse en la GPU local de un Apple Mac con chip M4 Max y 128 GB de memoria unificada, o en una GPU NVIDIA de gran tamaño bajo Linux. El modelo resuelve el problema de ejecutar un MoE de escala frontera en hardware de consumo sin servidor, mediante cuantización a 4 bits y un runtime específico de Google.

El repositorio, de 380,7 GB, contiene dos ficheros principales: `Qwen3.8-Flash-Next_int4_gpu_v0210.litertlm` (98,0 GB, para Mac, con plantilla de chat y contexto por defecto de 4 096 tokens ampliable hasta 32 764) y `Qwen3.8-Flash-Next-int4.litertlm` (92,3 GB, para NVIDIA Linux, sin plantilla y contexto de 2 048 tokens). Es relevante ahora porque demuestra latencias de decodificación de 37 a 51 tokens por segundo en un M4 Max, con lectura de prompt a 638,8 tokens por segundo, con un único comando reproducible.

El modelo es solo de texto, soporta modo de razonamiento (etiquetas think) configurable mediante `reasoning_effort` y `--thinking=false`, y está publicado bajo la licencia `qwen-community-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun tags del repo; detalles internos no disponibles |
| Parametros totales | ~180 000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 4 096 tokens por defecto (Mac, ampliable con `--max-num-tokens 16384`, maximo probado 32 764); 2 048 tokens en la variante NVIDIA |
| Tipos de cuantizacion | Solo int4 (pesos); activaciones cuantizadas en CPU segun LiteRT-LM |
| Idiomas soportados | no disponible (la model card no detalla; hereda los del modelo base Qwen3.8-Flash-Next) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM), ficheros de 98,0 GB y 92,3 GB |
| Modalidad | Solo texto |
| Tamano del repo | 380,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE de aproximadamente 180 000 millones de parámetros desarrollado por Qwen. La conversión LiteRT-LM mantiene los pesos en int4 y, segun la model card, los dos ficheros contienen las mismas matrices grandes salvo la capa de salida. Un fichero interno de 26 GB se lee de disco por bloques durante la ejecución, por lo que se recomienda almacenarlo en SSD.

No se proporciona información sobre el dataset de entrenamiento, número de tokens, composición del corpus ni técnicas de alineación (RLHF, DPO) del modelo base. Lo que sí se detalla es el modo de razonamiento: el modelo imprime primero su "thought" (bloque de razonamiento con etiquetas think) y luego la respuesta; por defecto razona a esfuerzo máximo, ajustable con `reasoning_effort: "low"` o desactivable con `--thinking=false`. La conversión añade una plantilla de chat al fichero de Mac (no así al de NVIDIA).

## Capacidades

- Generación de texto en modo chat y completado con razonamiento extendido.
- Modo de razonamiento configurable (etiquetas think, niveles `low` y desactivado).
- Tool calling: probado en Python con una pregunta que requirió llamada a herramienta, con resultado correcto segun el autor.
- Preguntas de respuesta corta y de una sola respuesta correcta: 36 de 36 correctas en 12 preguntas repetidas tres veces.
- Manejo de prompts largos: probado con textos de 1 476 a 10 105 tokens (con razonamiento desactivado) y reproducción de números de 48 dígitos.
- Conversaciones multiturno: chat de tres turnos verificado con resultado correcto.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Visión y audio: no soportados (el modelo es explícitamente solo texto).

## Casos de uso

- Asistente local de razonamiento y matemáticas: el modelo resuelve operaciones y preguntas con cadena de pensamiento (por ejemplo, 17 + 25 = 42 verificable), útil como copiloto personal sin conexión a servidores.
- Generación de código en local: probado generando un programa de lista de tareas; con `reasoning_effort: "low"` el razonamiento se acorta y produce el código en menos de 4 096 tokens.
- Procesamiento de documentos largos (hasta ~10 000 tokens): resumen o preguntas sobre contratos e informes técnicos con el razonamiento desactivado para evitar agotar el contexto.
- Prototipado de agentes con tool calling: la model card documenta que una pregunta que requiere llamada a herramienta se resolvió correctamente, lo que sirve para validar flujos agenticos en local.
- Evaluación comparativa de cuantización int4: el fichero permite medir el impacto de la cuantización en calidad y velocidad sin depender de nubes, con latencias reproducibles (37-51 tok/s en M4 Max).
- Laboratorio de investigación en Mac: desarrolladores con M4 Max pueden experimentar con un MoE de 180 000 millones en hardware de escritorio para estudiar el comportamiento de razonamiento variable (`reasoning_effort`).
- Transcripción/reformulación de textos largos: reproducción exacta de cadenas de 48 dígitos y de textos de hasta 10 000 tokens, adecuada para tareas de copia estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de latencia y validación funcional:

| Metrica | Valor |
|---|---|
| Decodificacion (M4 Max, fichero Mac, contexto 2048) | 50,51 tok/s |
| Decodificacion (M4 Max, fichero NVIDIA) | 36,78 tok/s |
| Lectura de prompt (M4 Max, fichero Mac) | 638,8 tok/s |
| Lectura de prompt (M4 Max, fichero NVIDIA) | 334,9 tok/s |
| Decodificacion (RTX PRO 6000, Linux) | 51,3 tok/s |
| Verificacion funcional | 36/36 respuestas cortas correctas; 1 respuesta vacia en 30 turnos de diez chats |
| Tiempo de arranque | 114 s en el primer uso; 9 s con cache en memoria; 21-24 s adicionales sin cache |

## Requisitos de hardware

- Memoria unificada: ~77 GB de los 128 GB disponibles en un Apple M4 Max; el sistema debe liberar espacio previo (otros procesos ocupaban hasta 37 GB en las pruebas).
- Disco: 167 GB libres (98-92 GB del modelo + 68,2 GB de cache generada en el primer arranque; `--max-num-tokens 16384` añade otros 68,2 GB).
- GPU recomendadas: Apple M4 Max (40 núcleos GPU, 128 GB) y NVIDIA RTX PRO 6000 (97 887 MiB) en Linux.
- No cabe en GPU de consumo: el tamaño del fichero (92-98 GB) impide ejecutarlo en RTX 4090 (24 GB) u otras tarjetas de 24-48 GB; la model card indica además que no cabe en memoria de un móvil.
- Despliegue: LiteRT-LM 0.21.0 (repositorio google-ai-edge/LiteRT-LM) con `uvx --from litert-lm==0.21.0 litert-lm run`; también vía Python `pip install litert-lm==0.21.0`. No probado: `litert-lm serve`, agentes, otras versiones.
- Latencia y throughput: ver tabla de benchmarks; en pruebas Python 196 respuestas oscilaron entre 37 y 49 tok/s (mediana 45 tok/s). No se descompone la actividad de disco en esos valores.
- El fichero NVIDIA requiere un script Python facilitado en `NVIDIA_LINUX.md` y para Linux; no tiene plantilla de chat.
- No se ha probado en CPU (donde LiteRT-LM cuantiza activaciones) ni con otros programas usando la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-LiteRT-LM (este) | ~180B MoE | 4K-32K segun config | 37-51 tok/s en M4 Max; 51,3 tok/s en RTX PRO 6000 | qwen-community-1.0 | LiteRT-LM 0.21.0, Mac M4 Max 128 GB y NVIDIA Linux |
| Qwen/Qwen3.8-Flash-Next (base) | ~180B MoE | no disponible | no disponible | qwen-community-1.0 | Peso original; requiere infraestructura de servidor |
| Otros modelos 180B en int4 | ~180B | variable | no disponible en la información | variable | no disponible en la información |

Nota: no se han identificado en la fuente otros modelos convertidos a LiteRT-LM de este tamaño, ni cifras públicas de benchmarks del modelo base. La comparación disponible es únicamente con el modelo original.

## Limitaciones y advertencias

- Razonamiento excesivo: prompt, pensamiento y respuesta comparten 4 096 tokens; el modelo razona por defecto a esfuerzo máximo y en una prueba generó ~12 000 tokens de razonamiento antes de escribir código (agotando anteriormente incluso 16 384 tokens). Mitigable con `reasoning_effort: "low"` o `--thinking=false`.
- Respuestas vacías: 1 de 30 respuestas en diez chats terminó tras el bloque de pensamiento sin respuesta; se recomienda reformular. No ocurrió en 120 preguntas individuales.
- Efecto de muestreo: si se usa `--temperature`, `--top-p` o `--seed` sin `--top-k`, LiteRT-LM 0.21.0 elige siempre el token más probable (comportamiento leído en código, no ejecutado); añadir `--top-k 20`.
- Copia de conversaciones en Python: `clone()` comparte estado con la conversación original (issue #3165); iniciar conversaciones nuevas.
- Determinismo: dos arranques del mismo comando produjeron exactamente la misma respuesta.
- Idiomas: no hay información detallada; la cobertura multilingüe depende del modelo base y no está verificada en esta conversión.
- No apto para móviles (no cabe en su memoria) y coherente con la política de cuantización int4: la degradación frente al modelo en bf16 no se midió en la información disponible.
- Licencia `qwen-community-1.0`: revisar `LICENSE` del repo antes de uso comercial; está etiquetada como "other", no como Apache/MIT.
- Solo texto: no hay soporte de visión, audio ni multimodalidad.
- No verificado: `litert-lm serve`, uso en agentes, otras versiones de LiteRT-LM y macOS, CPU, otros equipos.
- Descarga: se reinicia desde cero si se interrumpe; los restos quedan en `~/.litert-lm/downloading/` y el cache en `~/.litert-lm/cache/...`.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.8-Flash-Next-LiteRT-LM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Issue #3165 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Script de despliegue NVIDIA Linux: NVIDIA_LINUX.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
