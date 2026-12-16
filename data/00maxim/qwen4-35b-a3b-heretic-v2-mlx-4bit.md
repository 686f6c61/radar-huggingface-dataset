# 00maxim/Qwen4-35B-A3B-Heretic-V2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Heretic-V2-MLX-4bit es una cuantizacion en 4 bits para MLX (Apple Silicon) del modelo Qwen4-35B-A3B en su variante Heretic V2, un derivado de la familia Qwen4 MoE (35.000 millones de parametros totales, 3.000 millones activos) al que se le ha eliminado el comportamiento de rechazo (abliterated). Lo publica el usuario 00maxim como build comunitario independiente, no oficial, a partir del modelo base `synthetic0x/Qwen4-35B-A3B-Heretic` y de su adaptador LoRA V2.

El modelo resuelve un caso de uso muy concreto: ejecutar en local, sobre Mac con Apple Silicon, un Qwen4 MoE de 35B en 4 bits sin filtros de rechazo, algo que hasta ahora solo estaba disponible en formato GGUF para llama.cpp. La relevancia actual radica en que el soporte de Qwen4 en mlx-lm aun no esta en una release estable y depende de un pull request abierto, por lo que este build es una de las primeras formas de probar la arquitectura Qwen4 MoE en el ecosistema MLX.

Es un modelo solo de texto: el codificador de vision y la cabeza MTP del modelo original se han eliminado en la conversion. El repo ocupa 31,3 GB e incluye pesos en safetensors cuantizados con `mlx_lm.convert -q` (afin 4 bits, group size 64, 4,5 bits por peso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`); transformer con mezcla de expertos |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (4,5 bits por peso), formato MLX |
| Idiomas soportados | no disponible (la model card menciona pruebas en ingles, aleman y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4 MoE, una mezcla de expertos de 35B parametros totales con 3B activos por token. Sobre el modelo base Qwen4-35B-A3B, el autor `synthetic0x` aplico tecnicas de abliteration (eliminacion de la direccion de rechazo) para producir Heretic V1, y posteriormente un adaptador LoRA V2 publicado en formato llama.cpp GGUF. Este build integra ese adaptador V2 a escala 1,5 (la recomendada por su autor) sobre los pesos BF16 de V1: el adaptador es una proyeccion sobre tres direcciones `b` por peso, aplicada como `W' = W - 1.5 b (bᵀW)` sobre 52 pesos en las capas 8 a 33.

Un detalle tecnico relevante es que el adaptador no se puede sumar directamente a los pesos de Hugging Face: llama.cpp almacena las columnas de `ssm_out` (`linear_attn.out_proj`) en otro orden. El autor del build proporciona `merge_projection_lora.py`, con una opcion `--check` que verifica la correspondencia (coseno de 0,07 sin corregir frente a 0,9997 con el orden corregido). Tras el merge, los pesos se convierten con `mlx_lm.convert -q` a 4 bits afines con group size 64, eliminando el codificador de vision y la cabeza MTP. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla Jinja estandar de Qwen.
- Modo de razonamiento (thinking) activado por defecto, con control mediante `enable_thinking` y `reasoning_effort` (por ejemplo `low`).
- Soporte de tool calling y function calling: mlx-lm selecciona automaticamente el parser de llamadas a herramientas.
- Razonamiento multi-paso y uso en agentes, con las reservas indicadas en la seccion de benchmarks.
- Capacidad multilingue parcial: la model card reporta pruebas en ingles, aleman y ruso, sin respuestas en idioma incorrecto en 30 preguntas de prueba.
- Comportamiento de rechazo eliminado (abliterated): responde a peticiones que el modelo original declina.
- Solo texto: sin vision, sin audio y sin aceleracion MTP.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.chat` o `mlx_lm.server` sobre Apple Silicon, con 29 GB en memoria tras la carga y 32-36 GB en pico, lo que permite tener un asistente de 35B MoE en un portatil o sobremesa con 64 GB de memoria unificada.
- Automatizacion de agentes con tool calling: el soporte de function calling y el modo thinking lo hacen apto para pipelines de agentes en local; en las pruebas internas del autor acerto 23 de 30 casos de tool calling, con la mayoria de fallos en casos donde se esperaba una accion directa y el modelo hacia primero una consulta.
- Generacion de codigo y scripting en local: al ser un MoE de 3B activos, el coste por token es bajo para su tamano, y la cuantizacion 4-bit permite integrarlo en flujos de desarrollo sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con rechazo eliminado, es util para estudiar el efecto de la eliminacion de la direccion de rechazo sobre el comportamiento del modelo (el autor reporta 0/15 rechazos frente a 5/15 en el modelo comparable).
- Procesamiento de documentos largos en local: aunque la longitud de contexto no esta publicada, el modelo maneja prompts de ~8k tokens con 10,5 s hasta el primer token sin cache, y respuestas de 20.000 tokens a 34-38 tok/s con el workaround de memoria aplicado.
- Evaluacion comparativa de cuantizaciones MLX: el repo documenta el proceso de merge y conversion, por lo que sirve como referencia reproducible para quien quiera construir sus propias cuantizaciones de Qwen4 MoE en MLX.
- Despliegue de servidor HTTP local: `mlx_lm.server` expone una API compatible con chat completions, con control por peticion de `chat_template_kwargs` para activar o desactivar el thinking.

## Benchmarks y rendimiento

Mediciones del autor del build en un Mac M1 Max de 64 GB con MLX 0.32.5, thinking desactivado, diciembre de 2026. No es una suite de benchmarks, sino comprobaciones pequenas frente al build Qwen3.6-35B-A3B Heretic 4-bit de Youssofal sobre el mismo mlx-lm:

| Metrica | Este build | Qwen3.6 Heretic 4-bit |
|---|---:|---:|
| Generacion | 36 tok/s | 62 tok/s |
| Primer token, prompt de ~8k sin cache (una ejecucion) | 10,5 s | 8,7 s |
| Tool calls, 30 casos internos | 23/30 | 27/30 |
| Rechazos, 15 prompts directos o adultos (en/de/ru) | 0/15 | 5/15 |
| Respuesta en idioma incorrecto, 30 preguntas en aleman/ruso | 0/30 | 0/30 |
| Caracteres chinos sueltos, mismas 30 preguntas (varia por ejecucion) | 4-6/30 | 2/30 |

Mediciones de `synthetic0x` sobre la version GGUF (V1 + V2 en llama.cpp, `SMX4_L`), no repetidas en este build:

| Metrica | V1 | V1 + V2 a 1,5 |
|---|---:|---:|
| Rechazos, juzgados por un LLM | 126/288 | 0/288 |
| Thinking sin terminar | 5/176 | 20/176 |
| GPQA-Diamond, thinking desactivado | 147/198 | 139/198 |

## Requisitos de hardware

- Memoria: 29 GB tras la carga del modelo y 32-36 GB en pico en ejecuciones largas; el autor recomienda planificar 32-36 GB, mas con contextos largos.
- Hardware objetivo: Apple Silicon con memoria unificada; el build se probo en un M1 Max de 64 GB. No se ha probado en otros chips.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX y solo funciona en Apple Silicon.
- Despliegue: `mlx_lm.chat` y `mlx_lm.server` desde la rama de `jundot/mlx-lm` en el commit `7b35ab57159442082a64f0a8282ea61b4940cd17` (MLX 0.32.5), porque Qwen4 aun no esta en una release de mlx-lm.
- Rendimiento: 36 tok/s de generacion y 10,5 s hasta el primer token con prompt de ~8k sin cache; 34-38 tok/s sostenidos en una respuesta de 20.000 tokens con el workaround de memoria.
- No requiere `--trust-remote-code`: el repo usa el tokenizer y la plantilla Jinja estandar de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-V2-MLX-4bit (este) | 35B totales / 3B activos | no disponible | 36 tok/s, 23/30 tool calls, 0/15 rechazos | Apache 2.0 | MLX 4-bit, solo Apple Silicon |
| Qwen3.6-35B-A3B-Abliterated-Heretic-MLX-4bit (Youssofal) | 35B totales / 3B activos (segun nombre) | no disponible | 62 tok/s, 27/30 tool calls, 5/15 rechazos | no disponible | MLX 4-bit |
| Qwen4-35B-A3B-Heretic-GGUF (synthetic0x) | 35B totales / 3B activos | no disponible | 0/288 rechazos, 20/176 thinking sin terminar, 139/198 GPQA-Diamond | Apache 2.0 (segun este repo) | GGUF / llama.cpp |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, incluye vision y MTP |

## Limitaciones y advertencias

- Comportamiento de rechazo eliminado: el modelo responde a peticiones que el original declina. El autor advierte explicitamente de que no debe exponerse a otras personas sin salvaguardas propias.
- Solo texto: no hay vision ni aceleracion MTP; el codificador de vision y la cabeza MTP se eliminaron en la conversion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el unico dato de razonamiento es GPQA-Diamond (139/198 con thinking desactivado en la version GGUF).
- Thinking sin terminar: V2 aumenta los casos de razonamiento que no finaliza (20/176 frente a 5/176 en V1), sobre todo en ruso con esfuerzo alto; con esfuerzo `low` o thinking desactivado el autor no observo casos.
- Caracteres chinos sueltos: 4-6 de 30 preguntas en aleman/ruso, frente a 2/30 en el modelo comparable.
- Fallo de memoria en respuestas largas: `mlx_lm.server` puede caerse con `[metal::malloc] Resource limit (499000) exceeded` tras unos 15k tokens generados; es una fuga de cache de mlx-lm, no de los pesos, y existe un workaround en el pull request ml-explore/mlx-lm#2140.
- Dependencia de una rama no fusionada: el soporte de Qwen4 en mlx-lm puede cambiar antes de que se fusione el pull request; una version nueva de mlx-lm podria dejar de cargar este build.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86.
- Licencia Apache 2.0 heredada de todo el linaje (Qwen, Heretic V1 y V2); no hay restricciones adicionales documentadas, pero el uso comercial de un modelo abliterated conlleva responsabilidad sobre el contenido generado.
- Longitud de contexto no publicada: no se puede garantizar el comportamiento mas alla de los ~8k tokens de prompt y los 20k de respuesta probados.

## Enlaces

- Repo Hugging Face: https://huggingface.co/00maxim/Qwen4-35B-A3B-Heretic-V2-MLX-4bit
- Modelo base (Heretic V1): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Adaptador V2 en GGUF (synthetic0x): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Copia en mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Heretic-V2-4bit-text
- Pull request de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm
- Proyecto Heretic (p-e-w): https://github.com/p-e-w/heretic
- Modelo comparable Qwen3.6-35B-A3B Abliterated Heretic MLX 4-bit (Youssofal): https://huggingface.co/Youssofal/Qwen3.6-35B-A3B-Abliterated-Heretic-MLX-4bit
- Script de merge incluido en el repo: `merge_projection_lora.py` (en la raiz del repositorio)
