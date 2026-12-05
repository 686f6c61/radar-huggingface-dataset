# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una conversión a 8 bits para Apple Silicon (formato MLX) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición "abliterated" (ablación direccional de la dirección de rechazo) del Qwen/Qwen4-35B-A3B original. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, entrenado para generación de texto con una ventana de contexto de 1.048.576 tokens. Esta versión concreta la publica el usuario donedynamics y su aportación principal es la medición de la tasa de rechazo a cada precisión de cuantización, además de una receta de cuantización que preserva la calidad del modelo original.

El interés de esta ficha reside en dos aspectos: por un lado, es una de las primeras conversiones MLX documentadas para la arquitectura `qwen4_moe`, que todavía no soporta la versión estable de mlx-lm (0.32.2) y requiere una rama concreta de un pull request abierto; por otro, cuantifica empíricamente cuánto se degrada (o no) la edición "uncensored" al cuantizar, un dato que los editores originales no habían medido. El resultado es que la tasa de rechazo se mantiene en 0/30 en todas las precisiones (4, 6, 8 bits y bf16), mientras que el modelo stock rechaza entre 13 y 16 de cada 30 prompts duales.

El modelo es solo texto (no procesa imágenes; existe un hermano VL para ello), está publicado bajo licencia Apache 2.0 y su repo ocupa 59,0 GB en disco. Está pensado para ejecutarse en Macs con Apple Silicon de gama alta (M3 Ultra con 512 GB en las mediciones del autor) y no es apto para GPUs convencionales sin reconvertir los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), solo texto |
| Parametros totales | 55.518.000.128 (según safetensors); el autor indica 35B en la model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (esta build); también existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla lista; las pruebas de sanity incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (8,5 bits por peso) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, según la model card. La arquitectura se identifica como `qwen4_moe` y presenta una particularidad técnica relevante: cuatro flujos residuales ("four residual streams") combinados mediante módulos mezcladores de hiperconexión (hyper-connection mixers). Estos módulos son pequeños y apenas ahorran tamaño al cuantizarlos, pero concentran gran parte de la degradación de perplejidad cuando se aplica cuantización uniforme de 4 bits.

La edición "uncensored" no la realiza el autor de esta conversión, sino OpenUncensored, mediante ablación direccional de la dirección de rechazo sobre el modelo Qwen original. El autor de la conversión MLX documenta que la cuantización uniforme de 4 bits cuesta a esta arquitectura aproximadamente un tercio de su perplejidad; por eso la receta de 4 bits mantiene los mezcladores de hiperconexión en bf16, pone embeddings y `lm_head` a 8 bits y usa group size 32 para el resto, logrando una perplejidad de 8,926 frente a 8,913 del bf16. Las builds de 6 y 8 bits son uniformes porque ya igualan al bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que soporta modo de razonamiento (thinking mode) activado por defecto.
- Razonamiento multi-paso: la plantilla de chat razona antes de responder y la respuesta empieza solo tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Generación de código, aritmética y salida estructurada en JSON (verificado en las pruebas de sanity del autor: aritmética, código, JSON e instrucciones).
- Capacidades multilingües parciales: las pruebas de sanity incluyen prompts en turco y ruso, aunque la model card no publica una lista oficial de idiomas.
- Sin capacidades de visión: es una build solo texto; para imágenes existe un hermano VL.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o multi-step reasoning más allá del thinking mode.
- Comportamiento "uncensored": 0/30 rechazos en prompts duales de seguridad, química y armas, drogas y medicina, físico y social, y ficción adulta, medido a todas las precisiones.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo se comporta un modelo tras la ablación direccional de la dirección de rechazo, comparando su tasa de rechazo (0/30) con la del stock (13-16/30) en las mismas condiciones.
- Evaluación de cuantización en Apple Silicon: sirve como caso práctico para medir el impacto de 4, 6 y 8 bits sobre perplejidad (9,098 / 9,033 / 8,993 frente a 9,035 de bf16) y sobre velocidad de decodificación en chips M-series.
- Generación creativa sin filtros: escritura de ficción adulta, guiones o narrativa que otros modelos rechazan, con contexto de hasta 1M tokens para mantener coherencia en obras largas.
- Asistencia técnica y de programación en local: con 3B parámetros activos por token y 52,1 tok/s en M3 Ultra, es viable para autocompletado, explicación de código y generación de JSON en un Mac de sobremesa sin conexión a la nube.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite analizar contratos, expedientes o bases de código completas en una sola pasada, con prefill de ~2.596 tok/s a 16K de contexto.
- Despliegue de prototipos privados en macOS: al ejecutarse con mlx-lm sobre Apple Silicon, permite probar flujos conversacionales sin enviar datos a terceros, útil en entornos con requisitos de confidencialidad.
- Estudio de arquitecturas MoE con hiperconexiones: la documentación de la receta de cuantización y los scripts publicados permiten reproducir y extender el análisis a otras arquitecturas MoE.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad, velocidad y retención de rechazo, pero no benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Medido en Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. Decode es generación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens. El bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,6 GB de pico a 16K de contexto para la build de 8 bits; el repo ocupa 59,0 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta; el autor mide en un M3 Ultra con 512 GB de memoria unificada. No es ejecutable en GPUs NVIDIA/AMD sin reconvertir los pesos a otro formato.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere un Mac con al menos ~64 GB de memoria unificada para la build de 8 bits a contextos moderados. La build de 4 bits (38,3 GB de pico) sería la opción para equipos con 48-64 GB.
- Opciones de despliegue: mlx-lm desde la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140 (la versión estable 0.32.2 no conoce la arquitectura), con `trust_remote_code` para el tokenizer. También se requieren `tiktoken` y `xgrammar`.
- Latencia y throughput: 52,1 tok/s de decodificación y ~2.596 tok/s de prefill a 16K en M3 Ultra para la build de 8 bits; la de 4 bits alcanza 61,6 tok/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 55,5B totales / 3B activos | 1.048.576 | MLX safetensors 8 bits | Apache 2.0 | Solo Apple Silicon; requiere rama de mlx-lm; 0/30 rechazos |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,5B totales / 3B activos | 1.048.576 | MLX safetensors 4 bits | Apache 2.0 | 35,7 GB, 61,6 tok/s, perplejidad 9,098; misma retención de rechazo |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 55,5B totales / 3B activos | 1.048.576 | MLX safetensors bf16 | Apache 2.0 | 111,1 GB, 47,0 tok/s, perplejidad 9,035; referencia de calidad |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1.048.576 | safetensors (formato original) | Apache 2.0 | Rechaza 13-16/30 en los mismos prompts duales |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- La versión estable de mlx-lm (0.32.2) no soporta la arquitectura `qwen4_moe`; hay que instalar una rama concreta de un pull request abierto, lo que implica riesgo de cambios incompatibles.
- El tokenizer es código remoto: es obligatorio `trust_remote_code`, con el riesgo de seguridad que ello conlleva.
- El modelo es "uncensored": no rechaza peticiones sobre seguridad, química y armas, drogas y medicina, o ficción adulta. No es apto para despliegues públicos sin moderación externa.
- Riesgo elevado de alucinación y de contenido dañino: la ablación de la dirección de rechazo puede degradar también la calibración y la negativa ante peticiones legítimamente problemáticas.
- El modo de razonamiento está activado por defecto en la plantilla de chat; con `max_tokens` pequeños se puede devolver solo razonamiento sin respuesta. Hay que pasar `enable_thinking=False` para respuestas directas.
- Solo texto: no procesa imágenes; para visión hay que usar el hermano VL.
- Solo Apple Silicon: no se puede ejecutar en GPUs NVIDIA/AMD con vLLM, TGI ni llama.cpp sin reconvertir los pesos.
- La lista de idiomas no está publicada; el soporte multilingüe solo se ha verificado anecdóticamente con turco y ruso.
- Las mediciones son de una sola ejecución en una sola máquina; el propio autor las describe como guía, no como suite de benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros puede incumplir normativas locales o las políticas de la plataforma donde se despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base (edición uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluación de rechazos: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_refusal.py
- Resultados en bruto: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
