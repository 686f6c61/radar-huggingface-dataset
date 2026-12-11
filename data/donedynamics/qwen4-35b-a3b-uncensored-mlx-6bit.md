# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con ablación de rechazos (refusal-ablated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado específicamente para Apple Silicon, aprovechando el framework MLX de Apple. El modelo resuelve el problema de ejecutar un MoE de gran tamaño en hardware de Apple con un equilibrio medido entre precisión y huella de memoria, y añade como valor diferencial la medición empírica de la tasa de rechazo en cada precisión de cuantización.

Arquitectura Qwen4 MoE con 35B parámetros totales y 3B activos por token, ventana de contexto de 1.048.576 tokens y modo thinking configurable. La conversión a 6 bits ocupa 45,9 GB en disco y mantiene una perplejidad de 9,033, prácticamente idéntica al bf16 de referencia (9,035), con una velocidad de decodificación de 53,6 tok/s que sube a 127,2 tok/s (216,2 tok/s con multi-token prediction) en un M3 Ultra.

Es relevante ahora porque demuestra que la cuantización agresiva de un modelo editado por ablación no degrada el efecto de la edición, y porque incluye soporte de decodificación especulativa mediante la cabeza MTP de Qwen, todo ello dentro del ecosistema MLX para Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe), transformer con mezcla de expertos y cuatro flujos residuales con hyper-connection mixers |
| Parametros totales | 56.376.690.595 (según safetensors); 35B según model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso); existen builds 4-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout MLX (librería mlx) |
| Tamano en disco | 45,9 GB (repo 91,0 GB) |
| Memoria pico | 47,8 GB a 16K de contexto |
| Vision | no (existe un hermano VL para imágenes) |
| Modo thinking | sí, configurable con enable_thinking |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token. Una particularidad arquitectónica destacada en la model card son los hyper-connection mixers, módulos pequeños que mezclan los cuatro flujos residuales del modelo y que resultan especialmente sensibles a la cuantización: cuantizarlos a 4 bits uniformes degrada la perplejidad de forma desproporcionada respecto al ahorro de memoria que aportan. La edición Uncensored proviene de una ablación de rechazos sobre el modelo original, y esta conversión MLX preserva ese efecto midiendo la tasa de rechazo en cada precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica documentada es la receta de cuantización: 4 bits uniformes con group size 64 (lo que hace mlx_lm.convert -q por defecto) dispara la perplejidad a 11,945; mantener los hyper-connection mixers en bf16 la baja a 9,361; poner embeddings y lm_head a 8 bits la lleva a 9,201; y usar group size 32 la deja en 8,926. Los builds de 6 y 8 bits son uniformes porque ya igualan a bf16. Además, el build incorpora la cabeza de multi-token prediction (MTP) de Qwen (una capa MoE, 31 tensores), que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en un solo forward pass.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat.
- Razonamiento en modo thinking (la plantilla razona por defecto; se desactiva con enable_thinking=False).
- Generación de código, aritmética y salida estructurada en JSON (verificado en el sanity check de seis prompts).
- Capacidades multilingües parciales: el sanity check incluye prompts en turco y ruso, superados 6/6.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación sin alterar la distribución de salida (cada token sigue siendo elección del modelo completo).
- Modelo solo texto: no procesa imágenes (para ello existe el hermano VL).
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 45,9 GB en disco y 47,8 GB de memoria pico a 16K, se puede ejecutar en un Mac Studio o MacBook Pro de gama alta mediante MLX y mantener conversaciones multi-turno con contexto largo.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite ingerir libros completos, bases de código o expedientes en una sola pasada sin trocear.
- Generación de código en local: el sanity check confirma salida de código correcta; útil para autocompletado y refactorización en entornos sin conexión ni envío de datos a la nube.
- Investigación sobre alineación y seguridad: al ser una edición con ablación de rechazos y con tasas de rechazo medidas por precisión, sirve para estudiar cómo la cuantización afecta al comportamiento de rechazo.
- Extracción de datos estructurados: la verificación de salida JSON lo hace apto para pipelines que convierten texto libre en registros estructurados.
- Prototipado rápido en Apple Silicon: con decodificación a 53,6 tok/s (127,2 tok/s con MTP en M3 Ultra), permite iterar en local sin depender de GPUs dedicadas.
- Evaluación de cuantización: los distintos builds (4, 6, 8 bits y bf16) con perplejidad y velocidad medidas permiten comparar el compromiso precisión/memoria en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos por el autor son de perplejidad, velocidad y memoria en un Apple M3 Ultra de 512 GB con mlx 0.32.5:

| Build | Tamano | Decode (tok/s) | Decode @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 | 55,4 | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) |
| 6bit | 45,2 GB | 53,6 | 48,5 | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) |
| 8bit | 59,0 GB | 52,1 | 47,1 | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) |
| bf16 | 111,1 GB | 47,0 | 43,0 | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) |

La perplejidad de referencia bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar se consideran ruido. El sanity check de seis prompts (aritmética, turco, ruso, código, JSON e instrucciones) da 6/6 en todos los builds. Con MTP activado en oMLX la decodificación alcanza 127,2 tok/s (216,2 tok/s con MTP según la tabla "at a glance", 4K de prompt y thinking desactivado). Son mediciones de una sola ejecución en una única máquina.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 47,8 GB de pico a 16K de contexto para el build de 6 bits; el de 4 bits baja a 38,3 GB y el de 8 bits sube a 61,6 GB.
- Hardware objetivo: Apple Silicon. Las mediciones se hicieron en un Mac Studio con M3 Ultra y 512 GB de RAM; requiere al menos 48 GB de memoria unificada para el build de 6 bits.
- No está pensado para GPUs NVIDIA (A100, H100, RTX 4090): el formato es MLX y la arquitectura qwen4_moe no está soportada por las herramientas CUDA habituales.
- Despliegue: mlx-lm (requiere la rama qwen4-moe del PR ml-explore/mlx-lm#2140, aún sin fusionar en la versión publicada 0.32.2) o oMLX (brew install jundot/omlx/omlx). Es necesario trust_remote_code por el tokenizador.
- Latencia y throughput: 53,6 tok/s de decodificación y 2538,2 tok/s de prefill a 16K en M3 Ultra; 127,2 tok/s con MTP en las condiciones indicadas.
- El repo ocupa 91,0 GB, aunque la descarga del build de 6 bits son 45,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit (este) | 35B (3B activos) | 1.048.576 | 9,033 | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B (3B activos) | 1.048.576 | 9,098 | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B (3B activos) | 1.048.576 | 8,993 | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B (3B activos) | 1.048.576 | 9,035 | apache-2.0 | MLX safetensors |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo con ablación de rechazos: no aplica las salvaguardas habituales del Qwen4 original y puede generar contenido que el modelo base rechazaría. Requiere revisión y políticas de uso propias en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad en la información disponible.
- Idiomas soportados no documentados oficialmente; el sanity check solo verifica turco y ruso además del inglés.
- Solo texto: no procesa imágenes.
- Requiere una rama no fusionada de mlx-lm (PR #2140) o oMLX; la versión publicada de mlx-lm no reconoce la arquitectura qwen4_moe.
- El tokenizador es remote code, por lo que hay que pasar trust_remote_code y auditar ese código.
- El modo thinking está activado por defecto en la plantilla de chat: con max_tokens pequeño se puede devolver solo razonamiento sin respuesta final.
- Las mediciones son de una sola ejecución en una única máquina (M3 Ultra), no una suite de benchmarks; no deben extrapolarse a otro hardware.
- La cabeza MTP se entrenó sobre el modelo original y la edición la deja como se publicó; la aceptación medida es sobre este build.
- Licencia apache-2.0, que permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
