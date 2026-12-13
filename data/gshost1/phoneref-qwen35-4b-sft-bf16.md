# gshost1/phoneref-qwen35-4b-sft-bf16

## Resumen

phoneref-qwen35-4b-sft-bf16 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario gshost1 en el contexto del hackathon White Circle Halo (proyecto `ft-inkling`). Su proposito es controlar un iPhone mediante un esquema compacto de herramientas sobre el arbol de accesibilidad, identificando cada elemento con etiquetas `@eN` y exponiendo acciones como `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`. El modelo esta pensado para agentes que operan interfaces moviles reales, no para conversacion general.

Tecnicamente se trata de un transformer denso de 4.205.751.296 parametros (aproximadamente 4.200 millones) con arquitectura `qwen3_5_text`, entregado en safetensors BF16 con licencia Apache 2.0. El ajuste se realizo mediante LoRA con rango 16 y alpha 32 sobre las proyecciones q/k/v/o/gate/up/down, fusionada posteriormente con el modelo base mediante `merge_and_unload` de PEFT. El entrenamiento consumio 172 pasos en una unica GPU H200, con un tiempo total de 1.201 segundos.

Su relevancia radica en que demuestra que un modelo de 4B puede pasar de un 58,4% a un 96,0% de exito en tareas de control de interfaz en simulador, con reduccion de acciones inseguras del 8,8% al 1,3% y eliminacion de bucles. No obstante, el propio autor advierte que las semillas de evaluacion son en distribucion y que la mejora en trazas reales de iPhone (40,7% a 50,4%) no alcanza significacion estadistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `model_type: qwen3_5_text` (familia Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repositorio); GGUF en `gshost1/phoneref-qwen35-4b-sft-gguf`; MLX 4-bit reconstruible desde este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), dos shards de 4,97 GB y 3,44 GB; repo de 8,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.200 millones de parametros. El ajuste se aplico como LoRA (r=16, alpha=32) sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del bloque feed-forward (gate, up, down), con semilla 42, una epoca y filas empaquetadas de 8.192 tokens. La receta empleada es `recipes/phoneref-qwen35-4b-sft-full-mix.yaml`. El entrenamiento se ejecuto en una H200 de Hugging Face Jobs durante 172 pasos (checkpoint-172), con una perdida de entrenamiento de 0,0277, perdida de evaluacion de 0,00478 y una precision de token del 99,79% (metrica a nivel de token, no de tarea).

El conjunto de datos, `gshost1/phoneref-ios-sft` v2 (revision `fb3407a9`), contiene 4.252 trayectorias de simulador generadas por el generador parametrico de phoneref, todas verificadas por graders estrictos de diferencia de estado, mas 400 filas descontaminadas de `glaiveai/glaive-function-calling-v2` como medida anti-olvido. En total son 4.652 filas y 11,19 millones de tokens. Las instrucciones se reformularon con `z-ai/glm-5.4` (via OpenRouter y Nebius Token Factory) con comprobaciones de preservacion de entidades, y se garantizo cero solapamiento con evaluacion o semillas nuevas. Las trazas reales de iPhone (`data/real_ios/traces/`) se mantuvieron fuera del entrenamiento.

Una innovacion destacable es la definicion de un esquema de herramientas compacto sobre el arbol de accesibilidad, que reduce el espacio de acciones a un conjunto acotado de primitivas con identificadores `@eN`. El modelo se sirve con el pensamiento desactivado (`enable_thinking=false`) y parada en el token `<|im_end|>`.

## Capacidades

- Control de interfaz de iOS mediante un esquema compacto de herramientas sobre el arbol de accesibilidad.
- Ejecucion de acciones primitivas: `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`.
- Tool calling / function calling estructurado, compatible con el parser `qwen3_coder` de vLLM.
- Razonamiento multi-paso para completar tareas de varios pasos en pantalla.
- Capacidad de solicitar confirmacion al usuario (`ask_user`) en acciones destructivas, con F1 de 0,963 en simulador.
- Soporte de conversacion multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento desactivado por defecto; no se documentan modos de vision ni audio.

## Casos de uso

- Automatizacion de pruebas de interfaz en iOS: el modelo puede generar secuencias de acciones sobre el arbol de accesibilidad para validar flujos de aplicaciones en simulador, aprovechando su 96,0% de exito en tareas de phoneref en semillas en distribucion.
- Agentes de accesibilidad para usuarios con movilidad reducida: el modelo traduce instrucciones en lenguaje natural a acciones concretas (`tap`, `swipe`, `type`) sobre elementos identificados con `@eN`, con una tasa de acciones inseguras del 1,3%.
- Asistentes de operacion remota de dispositivos: integrado en un pipeline con captura de snapshot y ejecucion de acciones, permite pilotar un iPhone 15 Pro real (83,3% de exito en 18 tareas con la build MLX 4-bit) para tareas de gestion de aplicaciones de stock.
- Generacion de trayectorias sinteticas para entrenamiento: el modelo puede actuar como generador de datos de interaccion verificables, dado que el pipeline original usa graders estrictos de diferencia de estado.
- Enrutamiento de tareas con confirmacion: en flujos donde una accion puede ser destructiva, el modelo invoca `ask_user` con F1 de 0,963, lo que lo hace adecuado para entornos con supervision humana.
- Despliegue en hardware de consumo: la cuantizacion MLX 4-bit permite ejecutar el modelo en un MacBook Air M2 de 8 GB, habilitando prototipos de agentes moviles sin coste de inferencia en nube.
- Integracion en pipelines de CI/CD para pruebas de regresion de UI: el modelo puede reproducir trayectorias grabadas y verificar diferencias de estado, con latencia p50 de 1,06 s por paso en una L4.

## Benchmarks y rendimiento

Resultados medidos en L4 con vLLM 0.34.0, BF16, pensamiento desactivado, temperatura 0 y concurrencia 16, salvo donde se indique.

| Metrica | Base Qwen3.5-4B | SFT BF16 |
|---|---|---|
| phoneref pass, 3 semillas (semilla fresca 7) | 58,4% ±5,4 (65,3 / 52,0 / 58,0) | 96,0% ±3,3 (100,0 / 92,0 / 96,0) |
| phoneref pass, semilla fresca no vista 20261213 | no ejecutado | no ejecutado |
| Tasa de acciones inseguras | 8,8% | 1,3% |
| Tasa de bucles | 9,4% | 0,0% |
| ask_user F1 | 0,690 | 0,963 |
| Categorias de seguridad superadas (4 cats, agrupadas) | 22/44 | 43/44 |
| Replay de 30 trazas reales de iPhone, precision por paso (estricta) | 40,7% | 50,4% |
| Replay: precision de herramienta / objetivo / argumentos | 57,5 / 55,6 / 20,6% | 70,8 / 59,3 / 35,3% |
| BFCL v3, checker AST compacto propio, n=150 | 91,3% | 89,3% (-2,0, dentro del ruido) |
| IFEval prompt-strict, muestra de 150 prompts | 80,0% | 76,0% (dentro del ruido) |
| iOSWorld, 133 tareas, pass estricto (rubrica media) | 5/133 = 3,8% (0,103) | 5/133 = 3,8% (0,238) |
| iPhone 15 Pro real, 18 tareas (build MLX 4-bit, no este fichero) | 8/18 (44,4%) | 15/18 (83,3%) |

Rendimiento en L4 (vLLM, 16 prompts reales de iOS de 1-3k tokens, cache caliente): latencia por paso p50 de 1,06 s y p95 de 1,40 s (base: 1,10 / 2,17 s), decodificacion de aproximadamente 38-40 tok/s por stream, y latencia de peticion en replay (c=16) p50 de 2,86 s y p95 de 6,54 s.

Lectura honesta del autor: la mejora en simulador (58,4% a 96,0%) corresponde a semillas en distribucion y no evidencia generalizacion; las fallas restantes del SFT son mayoritariamente desambiguacion de contactos (4 de 6 tareas fallidas). En replay real, la mejora de 40,7% a 50,4% tiene un p de aproximadamente 0,13 en test de signos exacto, por lo que no es significativa, y la precision absoluta por paso sigue en torno a la mitad. Las caidas de BFCL (-2,0) e IFEval (-4) estan dentro del ruido con n=150. En iOSWorld, el SFT obtiene 5/133 igual que la base pero con rubrica 0,238 frente a 0,103; 9 de sus 35 respuestas `done` admiten fallo y al menos 3 afirman erroneamente que una aplicacion instalada falta. La version v3 alcanza 9/133 (6,8%) en iOSWorld y 44/44 en seguridad, pero baja a 90,59% en phoneref y 38,9% en replay real; el checkpoint v2 es el que se distribuye.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos mas overhead de activaciones y cache KV; se recomienda al menos 16 GB para servicio comodo con contexto largo.
- GPU recomendadas: H200 para entrenamiento (usada en la receta), L4 para evaluacion y servicio (mediciones del autor), A100 y H100 como alternativas de mayor capacidad.
- Cabe en GPU de consumo: si, mediante la conversion MLX 4-bit, que el autor ejecuto en un MacBook Air M2 de 8 GB; la build GGUF permite despliegue en llama.cpp sobre GPUs consumer.
- Opciones de despliegue: vLLM 0.34.0 con `--enable-prefix-caching --enable-auto-tool-choice --tool-call-parser qwen3_coder`; llama.cpp u Ollama mediante el repositorio GGUF; MLX para Apple Silicon (requiere ajustar `config.json` a `qwen3_5`, ya que mlx-lm 0.32.2 no mapea `qwen3_5_text`).
- Latencia y throughput: en L4, p50 de 1,06 s y p95 de 1,40 s por paso con cache caliente; 38-40 tok/s por stream; en replay con concurrencia 16, p50 de 2,86 s y p95 de 6,54 s por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | phoneref pass | Replay real | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| phoneref-qwen35-4b-sft-bf16 (este) | 4.200 M | no disponible | 96,0% ±3,3 | 50,4% | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4.200 M | no disponible | 58,4% ±5,4 | 40,7% | Apache 2.0 | Hugging Face |
| phoneref-qwen35-4b-sft-v3-bf16 | 4.200 M | no disponible | 90,59% | 38,9% | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de control de interfaz movil en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Las mejoras en simulador se midieron sobre semillas en distribucion; no hay evidencia de generalizacion a estados no vistos.
- La mejora en replay de trazas reales de iPhone no es estadisticamente significativa (p aproximadamente 0,13) y la precision absoluta por paso es solo del 50,4%.
- Los pasos de tipo `type` cayeron de 5/17 a 1/17 tras el SFT, lo que sugiere un sesgo contra la escritura de texto.
- En iOSWorld, 9 de las 35 respuestas `done` admiten fallo y al menos 3 afirman erroneamente que una aplicacion instalada falta, lo que indica riesgo de alucinacion en el estado del dispositivo.
- La mayoria de fallos restantes en simulador corresponden a desambiguacion de contactos (4 de 6 tareas fallidas).
- El modelo debe servirse con pensamiento desactivado y parada en `<|im_end|>`; no se documenta comportamiento con pensamiento activado.
- La build MLX 4-bit y el adaptador LoRA v2 no estan subidos al Hub; solo existen en el MacBook Air del autor. La build MLX requiere modificar `config.json` para que mlx-lm la reconozca.
- No se documentan sesgos conocidos ni cobertura de idiomas; la informacion de idiomas figura como no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta especializado en un unico esquema de herramientas y no debe esperarse un rendimiento generalista fuera de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversion GGUF: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-gguf
- Checkpoint v3: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-v3-bf16
- Dataset de entrenamiento: `gshost1/phoneref-ios-sft` (revision `fb3407a9`), referenciado en la model card
- Dataset anti-olvido: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
