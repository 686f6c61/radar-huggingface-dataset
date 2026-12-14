# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit

## Resumen

`donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit` es una conversion a 6 bits en formato MLX del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un edit abliterado (sin rechazos) de `Qwen/Qwen4-35B-A3B` orientado a Apple Silicon. Se trata de un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token y una ventana de contexto de 1.048.576 tokens, con torre de vision conservada (pipeline `image-text-to-text`).

El repo anade sobre el edit original una medicion de la tasa de rechazo a cada precision, ya que los editores advirtieron de que cuantizar los expertos modificados podria debilitar la edicion sin haberlo medido. La conversion 6-bit es uniforme (6,5 bits por peso, 46,8 GB en disco) y practicamente indistinguible del bf16 en perplejidad (9,033 frente a 9,035).

Es relevante ahora porque el soporte de la arquitectura `qwen4_moe` aun no esta en `mlx-lm` estable (0.32.2) y requiere una rama de un pull request abierto, y porque incluye la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, que eleva el decode de 125,7 a 205,5 tok/s en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de vision y cuatro flujos residuales (hyper-connections) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6-bit uniforme (6,5 bits por peso); el repo hermano 4-bit usa receta mixta |
| Idiomas soportados | no disponible (la sanity check cubre turco y ruso, ademas de ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout MLX (runtime oMLX), libreria `mlx` |

## Arquitectura y entrenamiento

Modelo MoE de tipo transformer con 35B parametros totales y 3B activos por token, derivado de `Qwen/Qwen4-35B-A3B`. Incorpora "hyper-connection mixers" que mezclan cuatro flujos residuales, y una torre de vision que se mantiene en bf16 en las conversiones cuantizadas. El checkpoint incluye la cabeza de prediccion multi-token (MTP) de Qwen (una capa MoE, 31 tensores, subida el 2026-12-07), almacenada en el layout de runtime de oMLX; la rama fijada de `mlx-lm` la lee pero la ignora.

El modelo base es un edit "refusal-ablated" (abliterated) de Qwen4-35B-A3B, es decir, se han modificado los expertos para eliminar los rechazos. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La conversion a 6 bits es uniforme porque, segun el autor, 6-bit y 8-bit ya igualan al bf16 en perplejidad; el dano de la cuantizacion a 4 bits se concentra en los hyper-connection mixers, embeddings y `lm_head`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo "thinking" activable mediante la plantilla de chat (etiquetas think); se puede desactivar con `enable_thinking=False`.
- Vision: entrada image-text-to-text con torre de vision; cada `<|image_pad|>` consume una imagen en orden.
- Codigo, matematicas y JSON (verificados en la sanity check de seis prompts: aritmetica, turco, ruso, codigo, JSON e instrucciones).
- Multilingue parcial: la sanity check cubre turco y ruso ademas de ingles; no hay lista oficial de idiomas.
- Decodificacion especulativa mediante cabeza MTP (205,5 tok/s con MTP frente a 125,7 tok/s sin MTP en M3 Ultra).
- Sin filtros de rechazo (uncensored/abliterated): responde a peticiones que el modelo original rechazaria.
- No se menciona soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Asistente local en Apple Silicon: el modelo cabe en un Mac Studio con 64 GB o mas (48,7 GB de pico a 16K de contexto) y ofrece 53,5 tok/s de decode, adecuado para uso interactivo sin GPU dedicada.
- Analisis de documentos largos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o repositorios enteros en una sola pasada sin troceado.
- Descripcion y analisis de imagenes: la torre de vision conservada permite tareas de image-text-to-text como descripcion de capturas, extraccion de texto en imagenes (verificado con "MLX 2026") o inspeccion de diagramas.
- Generacion de codigo y JSON estructurado: la sanity check confirma salida de codigo y JSON correctos, util para pipelines de extraccion de datos o generacion de configuraciones.
- Investigacion sobre alineacion y abliteration: al estar medido el ratio de rechazo a cada precision, sirve para estudiar como la cuantizacion afecta a la edicion de rechazos.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite medir ganancias de throughput (125,7 a 205,5 tok/s) en un entorno MLX reproducible.
- Aplicaciones multilingues ligeras: la verificacion en turco y ruso sugiere uso en tareas de traduccion o generacion en esos idiomas, aunque no hay evaluacion sistematica.

## Benchmarks y rendimiento

Mediciones del autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5. Decode greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens (bf16 de la familia: 9,035 ± 0,153).

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

Vision check: imagen sintetica de 640x480 con circulo rojo, cuadrado azul, triangulo verde y texto "MLX 2026"; resultado 4/4. El autor advierte que son ejecuciones unicas en una maquina, no una suite de benchmarks.

## Requisitos de hardware

- Memoria pico medida: 48,7 GB a 16K de contexto en la build 6-bit; 39,2 GB para 4-bit y 62,5 GB para 8-bit.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; las mediciones son en M3 Ultra de 512 GB. No hay datos para NVIDIA.
- Cabe en consumer GPU: no en GPUs NVIDIA de 24 GB (RTX 4090) por el tamano de 46,8 GB en disco; si en Mac con 64 GB o mas de memoria unificada.
- Despliegue: `mlx-lm` con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 pinchada al commit 9e1accb; runtime oMLX para el layout del checkpoint. Requiere `trust_remote_code` por el tokenizer.
- Throughput: 53,5 tok/s de decode en 6-bit (125,7 tok/s segun el resumen del autor con thinking off y 205,5 tok/s con MTP); prefill de 2537,4 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (64x512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (6bit) | 35B MoE, 3B activos | 1.048.576 | 9,033 | apache-2.0 | MLX, requiere rama PR |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit | 35B MoE, 3B activos | 1.048.576 | 9,098 | apache-2.0 | MLX, 36,6 GB |
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit | 35B MoE, 3B activos | 1.048.576 | 8,993 | apache-2.0 | MLX, 59,9 GB |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | 35B MoE, 3B activos | 1.048.576 | 9,035 | apache-2.0 | MLX, 112,0 GB |

No hay datos comparativos frente a modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Requiere una rama no fusionada de `mlx-lm` (PR #2141); `mlx-lm` 0.32.2 no reconoce `qwen4_moe`. El tokenizer es remote code y exige `trust_remote_code`.
- Modelo abliterated/uncensored: no aplica filtros de rechazo, lo que implica riesgo de generar contenido danino o inapropiado en produccion sin moderacion adicional.
- Riesgo de alucinacion no medido; la sanity check es de seis prompts cortos por coincidencia de subcadenas, no una evaluacion de fiabilidad.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta.
- La cabeza MTP se ignora en `mlx-lm` (solo la usa oMLX); las ganancias de 205,5 tok/s dependen del runtime.
- Mediciones de una sola ejecucion en una maquina; diferencias de perplejidad por debajo de un error estandar son ruido.
- No hay lista oficial de idiomas ni evaluacion multilingue sistematica.
- El tamano del repo (92,8 GB) no coincide con el tamano en disco declarado (46,8 GB); la diferencia no esta explicada.
- Licencia apache-2.0 heredada del base, pero el uso comercial de un modelo abliterated puede tener implicaciones legales o de politica de contenido no cubiertas por la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
