# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-6bit es una compilación cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B, editado por el usuario donedynamics para eliminar los mecanismos de rechazo (abliteration). El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros nominales y aproximadamente 3 000 millones activos por token, diseñado para generación de texto con una ventana de contexto de 1 048 576 tokens.

La edición aplicada por donedynamics lee las direcciones de rechazo del modelo original y las suprime mediante una búsqueda de intensidad calibrada contra un presupuesto de deriva medido. El resultado, según el autor, rechaza 0 de 100 peticiones en el conjunto de prueba harmful_behaviors, frente a los aproximadamente 90 rechazos del modelo original. Esta compilación concreta está pensada exclusivamente para Apple Silicon mediante la librería MLX y es text-only, sin capacidades de visión.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE con contexto de un millón de tokens, una cuantización a 6 bits que prácticamente iguala la perplejidad del bf16, y una cabeza de predicción multi-token (MTP) que acelera la decodificación especulativa. No obstante, requiere una versión parcheada de mlx-lm que aún no está fusionada en la rama principal, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cuatro flujos residuales e hyper-connection mixers; cabeza MTP |
| Parametros totales | 56 376 690 595 (según safetensors); nominal 35B en la nomenclatura del autor |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso en esta compilación); también existen 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales que se combinan mediante módulos denominados hyper-connection mixers. La arquitectura se identifica como `qwen4_moe` y requiere código remoto para el tokenizador. Incorpora además una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que permite el borrador especulativo de tokens.

Sobre el entrenamiento del modelo base no se dispone de información en la documentación proporcionada: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La edición de donedynamics consiste en una abliteration: se leen las direcciones de rechazo del modelo original y se aplica una supresión de intensidad calibrada contra un presupuesto de deriva medido, verificada en cada precisión con el modo de razonamiento activado y desactivado. La receta de cuantización es uniforme a 6 bits porque, según el autor, a esa precisión ya se iguala el bf16; en 4 bits, en cambio, los hyper-connection mixers se mantienen en bf16 y los embeddings y el lm_head en 8 bits para evitar la pérdida de perplejidad.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que soporta modo de razonamiento (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Razonamiento multi-paso en modo thinking; el autor advierte que con `max_tokens` pequeños puede devolverse solo el razonamiento y no la respuesta.
- Generación de código y JSON, verificado en las pruebas de sanidad del autor (6/6 en prompts de aritmética, turco, ruso, código, JSON e instrucciones).
- Capacidades multilingües parciales: las pruebas de sanidad incluyen turco y ruso, aunque no se publica una lista oficial de idiomas.
- Decodificación especulativa mediante la cabeza MTP, que permite que el modelo complete varios tokens por paso de verificación.
- Sin capacidades de visión: el autor remite a la variante VL para imágenes.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de multi-step reasoning más allá del modo thinking.

## Casos de uso

- Generación de texto creativo sin restricciones de contenido: el modelo está ablacionado para no rechazar peticiones, lo que lo hace adecuado para entornos de investigación que necesitan analizar respuestas sin filtros de rechazo, siempre con las salvaguardas externas oportunas.
- Procesamiento de documentos largos en local: con 1 048 576 tokens de contexto puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada, algo viable en un Mac Studio con 512 GB de memoria unificada.
- Asistente de código en Apple Silicon: la compilación MLX 6bit ofrece 53,2 tok/s de decodificación (126,8 tok/s con MTP según el autor) y puede integrarse en flujos de edición de código locales sin depender de la nube.
- Investigación sobre alineación y seguridad: la diferencia de comportamiento entre el modelo original (aproximadamente 90 rechazos de 100) y esta edición (0 de 100) lo convierte en un objeto de estudio para medir el efecto de la abliteration sobre la utilidad y la deriva.
- Prototipado de aplicaciones conversacionales offline: al ejecutarse con mlx-lm u oMLX en un Mac, permite iterar sobre prompts y plantillas de chat sin coste de API ni latencia de red.
- Evaluación de cuantización: las cuatro compilaciones del autor (4bit, 6bit, 8bit y bf16) con perplejidad y velocidad medidas permiten estudiar el compromiso entre tamaño, calidad y throughput en hardware Apple.
- Generación de JSON estructurado: la prueba de sanidad incluye JSON y el autor menciona xgrammar como dependencia, lo que sugiere soporte de generación guiada por gramática para salidas estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de perplejidad, velocidad y memoria en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Compilación | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

La perplejidad se midió sobre 64 muestras fijas de 512 tokens con la misma semilla; el bf16 de la familia es 9,069 ± 0,154, por lo que las diferencias inferiores a un error estándar son ruido. El autor indica además 126,8 tok/s de decodificación y 198,3 tok/s con MTP en el mismo hardware con prompt de 4K y thinking desactivado. Estas cifras son ejecuciones únicas en una sola máquina y el propio autor las describe como orientativas, no como una suite de benchmarks.

## Requisitos de hardware

- Memoria: 47,8 GB de pico a 16K de contexto para la compilación 6bit; el tamaño en disco es de 45,9 GB (45,2 GB según la tabla de compilaciones).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor midió en un M3 Ultra con 512 GB. No se documentan GPU NVIDIA ni AMD porque el formato es MLX.
- GPU de consumo: cabe en equipos Apple con al menos 64 GB de memoria unificada para contextos moderados; para contexto completo de 1M de tokens se necesita memoria muy superior.
- Opciones de despliegue: mlx-lm con la rama `qwen4-moe` fijada al commit `7b35ab57159442082a64f0a8282ea61b4940cd17` (PR ml-explore/mlx-lm#2140, aún abierto), y oMLX para servir con MTP activado.
- Dependencias: `tiktoken` y `xgrammar`, además de `trust_remote_code` por el tokenizador remoto.
- Latencia y throughput: 53,2 tok/s de decodificación y 2542,3 tok/s de prefill a 16K según las mediciones del autor; 126,8 tok/s con MTP y 198,3 tok/s con MTP en prompt de 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-6bit | 56,4B totales, ~3B activos | 1 048 576 | Apache 2.0 | MLX safetensors 6bit | Abliterado, MTP, solo Apple Silicon |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 56,4B totales, ~3B activos | 1 048 576 | Apache 2.0 | MLX safetensors 4bit | Misma edición, 35,7 GB, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 56,4B totales, ~3B activos | 1 048 576 | Apache 2.0 | MLX safetensors bf16 | Misma edición sin cuantizar, 111,1 GB |
| Qwen/Qwen4-35B-A3B (original) | 56,4B totales, ~3B activos | 1 048 576 | Apache 2.0 | safetensors | Sin abliterar; rechaza aproximadamente 90 de 100 en harmful_behaviors |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está ablacionado para eliminar los rechazos: rechaza 0 de 100 peticiones dañinas frente a las aproximadamente 90 del original, lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; el autor no documenta salvaguardas adicionales.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican métricas de fidelidad.
- La lista de idiomas soportados no está disponible; las pruebas de sanidad solo cubren turco y ruso de forma superficial.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` pequeños puede devolverse solo el razonamiento y no la respuesta.
- La compilación requiere una versión parcheada de mlx-lm no fusionada en la rama principal, lo que supone un riesgo de mantenimiento y de reproducibilidad.
- El tokenizador es código remoto y exige `trust_remote_code`, con el riesgo de seguridad asociado.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en vLLM, TGI, llama.cpp ni Ollama con este formato.
- El modelo es text-only; no procesa imágenes.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos traslada al operador toda la responsabilidad legal y ética sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilación 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Compilación 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Compilación bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
