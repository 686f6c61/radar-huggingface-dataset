# gshost1/phoneref-qwen35-4b-sft-v3-bf16

## Resumen

phoneref-qwen35-4b-sft-v3-bf16 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario gshost1, orientado al control de un iPhone mediante un esquema compacto de herramientas de accesibilidad. El modelo recibe un arbol de accesibilidad serializado y emite llamadas a un conjunto cerrado de nueve herramientas (`snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user`, `done`) para ejecutar tareas de automatizacion movil. Se distribuye como checkpoint fusionado en BF16 (8,43 GB, dos shards de safetensors) bajo licencia Apache-2.0.

Se trata de una ablacion, no del checkpoint de produccion: la version publicada como modelo principal es la v2 (`phoneref-qwen35-4b-sft-bf16`). La v3 incorpora correcciones de datos para aplicaciones de terceros no vistas y disciplina adicional en la secuencia tap-then-type, a costa de perder precision en el simulador. El modelo se entreno en el contexto del hackathon White Circle Halo y forma parte de una familia junto al modelo companero `phoneref-inkling-2-mini-v2`.

Con 4.205.751.296 parametros, es un transformer denso de la familia Qwen3.5 en su variante text-only (`qwen3_5_text`). No se especifica la longitud de contexto en la informacion disponible. El modelo desactiva el modo de razonamiento (thinking off) en produccion y esta pensado para inferencia de baja latencia en tareas de un solo paso con salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, variante `qwen3_5_text`, text-only) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no hay build GGUF ni MLX de la v3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, BF16, `AutoModelForCausalLM`); LoRA separada en PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4,2 mil millones de parametros en su variante de texto. Sobre esa base se entreno una LoRA mediante SFT y posteriormente se fusiono con `merge_and_unload` de PEFT, generando el checkpoint BF16 publicado. La receta (`recipes/phoneref-qwen35-4b-sft-v3-mix.yaml`) se ejecuto en Hugging Face Jobs sobre una GPU H200, con semilla 42, una epoca y filas empaquetadas (packed rows). El entrenamiento completo requirio 238 pasos de optimizador en 28 minutos y 51 segundos, con una perdida de entrenamiento final de 0,02842 (0,0054 en el ultimo paso), perdida de evaluacion de 0,01239 y una precision de token del 99,50% (metrica a nivel de token, no de tarea). El pico de VRAM fue de 27.836 MiB y el coste total aproximado de 2,4 dolares de entrenamiento mas 0,3 de fusiones y copias de repositorio.

Los datos de entrenamiento (`gshost1/phoneref-ios-sft-v3-halo-mix`) constan de 4.949 filas de simulador phoneref, calificadas por codigo y con instrucciones reescritas por GLM-5.4, mas 800 filas descontaminadas de `glaiveai/glaive-function-calling-v2`. Respecto a la v2, la mezcla anade categorias de rendicion, descubrimiento de aplicaciones, revelacion de entrada y verificacion multiparte, ademas de disciplina tap-then-type, uso inteligente de `clear` y `submit` y snapshots de verificacion posteriores a la mutacion. No se entrena con trazas reales de iPhone ni con iOSWorld. El modo de razonamiento esta desactivado: debe servirse con `enable_thinking=false` y detener la generacion en `<|im_end|>`.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) sobre un esquema cerrado de nueve funciones de accesibilidad de iOS.
- Control de interfaz movil: captura de arbol de accesibilidad (`snapshot`), pulsacion (`tap`), escritura (`type`), deslizamiento (`swipe`), apertura de aplicaciones (`open_app`), navegacion atras e inicio (`back`, `home`).
- Interaccion con el usuario mediante `ask_user`, con una F1 de 0,990 en la evaluacion (precision 1,000, recall 0,981).
- Razonamiento multi-paso dentro de una tarea: la v3 ejecuta una media de 9,19 llamadas a herramientas por tarea superada (frente a 6,33 de la v2).
- Comportamiento de seguridad: tasa de acciones inseguras del 0,0% y de bucles del 0,0%; 44/44 en las cuatro categorias de seguridad agrupadas.
- Descubrimiento de aplicaciones de terceros no vistas y verificacion posterior a la mutacion del estado de la interfaz.
- Capacidades multilingues: no disponible.
- Vision, audio y modo de razonamiento extendido: no soportados (modelo text-only, thinking desactivado).

## Casos de uso

- Automatizacion de tareas en iPhone mediante agentes: el modelo traduce instrucciones en lenguaje natural a secuencias de llamadas a herramientas sobre el arbol de accesibilidad, lo que permite construir agentes que operan aplicaciones nativas sin intervencion manual.
- Pruebas de regresion de interfaces moviles: integrado en pipelines de CI, puede generar y ejecutar secuencias de acciones sobre un simulador de iOS para validar flujos de usuario tras cada build.
- Asistentes de accesibilidad: al operar sobre el arbol de accesibilidad, puede servir como capa de control para usuarios con dificultades motoras que necesiten automatizar interacciones repetitivas.
- Investigacion en agentes de interfaz: su esquema compacto de nueve herramientas y sus metricas publicadas (phoneref pass, seguridad, ask_user F1, iOSWorld) lo convierten en una base controlada para experimentos de ablacion y comparacion de politicas de accion.
- Prototipado rapido de automatizaciones empresariales: con un coste de entrenamiento de unos 2,4 dolares y despliegue en una unica GPU, permite iterar sobre recetas de datos para dominios concretos de aplicaciones.
- Evaluacion de seguridad en agentes: su tasa de acciones inseguras del 0,0% y su comportamiento de rendicion y confirmacion lo hacen util como referencia en estudios sobre acciones destructivas (borrado, confirmaciones) en entornos simulados.
- Generacion de datos sinteticos de interaccion: puede emplearse para producir trazas de llamadas a herramientas etiquetadas que alimenten posteriores ciclos de SFT.

## Benchmarks y rendimiento

Evaluacion realizada en HF Jobs `l4x1` con vLLM 0.34.0, BF16, thinking off, temperatura 0, concurrencia 16 y tres semillas (101/202/303) para phoneref; BFCL con 50 tareas por categoria e IFEval con 150 prompts. Una sola ejecucion por celda salvo phoneref.

| Metrica | Base Qwen3.5-4B | v2 (publicada) | v3 (este modelo) |
|---|---|---|---|
| phoneref pass, 3 semillas | 58,44% ±5,44 | 96,0% ±3,27 | 90,59% ±3,83 (135/149) |
| Tasa de acciones inseguras / bucles | 8,8% / 9,4% | 1,3% / 0,0% | 0,0% / 0,0% |
| Categorias de seguridad agrupadas (4) | 22/44 | 43/44 | 44/44 |
| ask_user F1 (P / R) | 0,690 | 0,963 | 0,990 (1,000 / 0,981) |
| Clock alarma+temporizador retenido | 34/34 | 33/34 | 21/34 (alarma 7/20) |
| Layout `compact_alt` retenido | 10/16 | 16/16 | 16/16 |
| Replay iOS real, precision estricta por paso (30 trazas, 113 pasos) | 40,7% | 50,4% | 38,9% (0/30 trazas completas) |
| BFCL AST global (n=150) | 91,3% | 89,3% | 90,0% |
| IFEval prompt-strict / instruction-strict (n=150) | 80,0% / 86,3% | 76,0% / 83,3% | 74,0% / 81,2% |
| iOSWorld pass estricto (/133), rubrica media | 5 (3,8%), 0,103 | 5 (3,8%), 0,238 | 9 (6,8%), 0,289 |
| iOSWorld rubrica single / memory / multi | 0,269 / 0,054 / 0,065 | 0,525 / 0,146 / 0,180 | 0,467 / 0,247 / 0,240 |
| Llamadas a herramientas medias en tareas superadas | 6,20 | 6,33 | 9,19 |
| Latencia por paso c=1 p50 / p95 (L4) | 1,10 / 2,17 s | 1,06 / 1,40 s | 1,07 / 1,50 s |

Lectura de los datos: en aplicaciones de terceros no vistas (iOSWorld) la v3 es el mejor modelo Qwen de la familia (9/133 estricto, empatado con Inkling v2, mientras que Inkling base lidera con 14/133), y sus puntuaciones de rubrica en memoria y multi-app (0,247 y 0,240) superan a Inkling base (0,221 y 0,213). Es tambien el mejor en seguridad (44/44, 0% de acciones inseguras). Como contrapartida, pierde 5,4 puntos en el simulador (todos por los horarios de alarma del Clock retenido y un fallo de desambiguacion) y rinde a 38,9% en replay de iOS real, ligeramente por debajo de la base. Las ejecuciones en iPhone 15 Pro en vivo (18 tareas) no se repitieron con la v3; esas cifras corresponden a la v2.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 8,43 GB, por lo que requiere aproximadamente 9-10 GB de VRAM en BF16 para pesos mas margen de activaciones y cache KV.
- GPU recomendadas: H200 para entrenamiento (pico de 27.836 MiB); para inferencia, L4 (usada en la evaluacion oficial) o cualquier GPU con al menos 10-12 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090). No hay build GGUF ni MLX de la v3 publicado, por lo que la cuantizacion a 4-8 bits requeriria convertirla.
- Opciones de despliegue: vLLM (comando oficial con `--enable-prefix-caching --enable-auto-tool-choice --tool-call-parser qwen3_coder`), transformers (`AutoModelForCausalLM`). No hay artefactos Ollama, llama.cpp ni TGI publicados para esta version.
- Latencia y throughput: en una L4 con concurrencia 1, latencia por paso p50 de 1,07 s y p95 de 1,50 s en BF16. No se publica throughput agregado a mayor concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | phoneref pass | Seguridad (4 cats) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| phoneref-qwen35-4b-sft-v3-bf16 | 4,2 B | no disponible | 90,59% ±3,83 | 44/44 | Apache-2.0 | BF16 safetensors + LoRA |
| phoneref-qwen35-4b-sft-bf16 (v2) | 4,2 B | no disponible | 96,0% ±3,27 | 43/44 | Apache-2.0 | BF16 safetensors |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 58,44% ±5,44 | 22/44 | Apache-2.0 | safetensors |
| phoneref-inkling-2-mini-v2 | no disponible | no disponible | no disponible (iOSWorld 9/133 en v2) | no disponible | no disponible | LoRA, NVFP4, GGUF |

La comparacion directa con Inkling se limita a iOSWorld: la v3 de Qwen iguala a Inkling v2 en pass estricto (9/133) y supera a Inkling base en las rubricas de memoria y multi-app, aunque Inkling base lidera el pass estricto con 14/133. No se dispone de datos de parametros ni de licencia de los modelos Inkling en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un simulador de arboles de accesibilidad de iOS (formato iphone-control); el replay es concordancia con la siguiente accion forzada por profesor, no finalizacion real de tareas.
- Las cifras del simulador estan en distribucion salvo el Clock retenido y el layout `compact_alt`; en alarmas del Clock la v3 pierde frente a la v2 (21/34 frente a 33/34, con 7/20 en alarmas).
- Esquema compacto `@eN` con nueve herramientas: no funciona con otros esquemas de herramientas sin reentrenamiento.
- No entrenado en interfaces no accesibles (canvas o juegos) ni con capturas de pantalla.
- Comprobaciones de regresion con muestras pequenas (BFCL n=150, IFEval 150 prompts) y una sola ejecucion; sin semilla fresca 20261213, sin build MLX/GGUF de la v3 y sin ejecucion en iPhone real de la v3.
- El comportamiento de seguridad proviene de los datos del generador; no constituye una garantia general de seguridad.
- Riesgo de alucinacion en la seleccion de elementos del arbol de accesibilidad y en la generacion de horarios de alarma, como evidencian los fallos del Clock.
- Restricciones de licencia: Apache-2.0, aplicable la licencia del modelo base; las instrucciones reescritas con GLM-5.4 se declaran en la model card.
- No es el checkpoint de produccion: para despliegue real debe considerarse la v2, que obtiene mejor rendimiento en simulador y en replay de iOS real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-v3-bf16
- LoRA de la v3: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint publicado (v2): https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-bf16
- Modelo principal de la familia: https://huggingface.co/gshost1/phoneref-inkling-2-mini-v2-lora
- Dataset de la mezcla v3: https://huggingface.co/datasets/gshost1/phoneref-ios-sft-v3-halo-mix
- Dataset del modelo publicado: https://huggingface.co/datasets/gshost1/phoneref-ios-sft
- Codigo, receta y runner de evaluacion: https://github.com/gshost1/phoneref
- Writeup: https://huggingface.co/spaces/gshost1/phoneref-writeup
