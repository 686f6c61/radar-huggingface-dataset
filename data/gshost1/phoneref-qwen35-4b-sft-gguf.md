# gshost1/phoneref-qwen35-4b-sft-gguf

## Resumen

phoneref-qwen35-4b-sft-gguf es una cuantizacion en formato GGUF de un ajuste fino supervisado (SFT) sobre Qwen3.5-4B, desarrollado por el usuario gshost1 para el proyecto phoneref. El modelo esta especializado en el control de un iPhone mediante un esquema de herramientas compacto basado en el arbol de accesibilidad (`@eN`), con acciones como `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`. Se publico en el contexto del hackathon White Circle Halo (proyecto `ft-inkling`).

El modelo parte de la arquitectura de Qwen3.5-4B (aproximadamente 4.200 millones de parametros) y se ha ajustado con LoRA (r=16, alpha=32) sobre las proyecciones q/k/v/o/gate/up/down durante una epoca, con filas empaquetadas de 8.192 tokens. El resultado se fusiono y se convirtio a GGUF con llama.cpp, exportando unicamente la parte de texto (la torre de vision no se incluye). Se ofrecen dos cuantizaciones: IQ4_XS (2,55 GB, con imatrix) y Q4_K_M (2,74 GB).

Su relevancia reside en que demuestra un caso de uso muy concreto: agentes de interfaz de usuario en movil con un modelo de 4B que cabe en un portatil de 8 GB de RAM. Sobre datos de simulador, el ajuste eleva la tasa de exito de tareas del 58,4% (base) al 96,0% (SFT), y en repeticion de trazas reales de iPhone mejora del 40,7% al 50,4% de precision por paso. Es, por tanto, un modelo de investigacion aplicada, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B), ajuste fino con LoRA fusionado; exportacion solo texto |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de evaluacion de 1,6k a 8,5k tokens) |
| Tipos de cuantizacion | IQ4_XS (2,55 GB, imatrix), Q4_K_M (2,74 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp 2ed8d09, `--no-mtp`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer denso de unos 4.200 millones de parametros. El ajuste fino se realizo con LoRA de rango 16 y alpha 32 sobre las matrices q, k, v, o, gate, up y down, con semilla 42, una epoca y filas empaquetadas de 8.192 tokens. El entrenamiento se ejecuto en una sola GPU H200 en Hugging Face Jobs durante 172 pasos (checkpoint-172), con un tiempo aproximado de 20 minutos (1.201 s). La perdida de entrenamiento final fue de 0,0277 y la de evaluacion de 0,00478, con una precision de token del 99,79% (metrica a nivel de token, no de tarea).

Los datos de entrenamiento provienen de `gshost1/phoneref-ios-sft` v2 (revision `fb3407a9`): 4.252 trayectorias de simulador generadas por el generador parametrico de phoneref, todas verificadas con graders estrictos de diferencia de estado, mas 400 filas descontaminadas de `glaiveai/glaive-function-calling-v2` para evitar el olvido catastrofico. Las instrucciones se reformularon con `z-ai/glm-5.4` con comprobaciones de preservacion de entidades y sin solapamiento con evaluacion o semillas nuevas. En total, 4.652 filas y 11,19 millones de tokens. Las trazas reales de iPhone (`data/real_ios/traces/`) se mantuvieron fuera del entrenamiento como conjunto de evaluacion. El modelo se sirve con el modo de razonamiento desactivado (`enable_thinking=false`) y parada en `<|im_end|>`.

## Capacidades

- Generacion de texto y razonamiento orientado a la ejecucion de acciones sobre una interfaz de accesibilidad de iOS.
- Uso de herramientas (tool calling / function calling) con un esquema compacto de acciones: `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user`, `done`.
- Razonamiento multi-paso y agentico: encadena snapshots y acciones para completar tareas de varios pasos en el simulador.
- Capacidad de desambiguacion y consulta al usuario (`ask_user`), con F1 de 0,963 en el conjunto de evaluacion.
- Capacidades multilingues: no disponible.
- Capacidad especial: control de interfaz movil mediante arbol de accesibilidad con referencias `@eN`.
- No incluye vision (la torre de vision no se exporto en el GGUF).
- Modo de pensamiento desactivado por diseno en el servicio.

## Casos de uso

- Automatizacion de pruebas de interfaz en iOS: el modelo puede ejecutar trayectorias de toque, escritura y navegacion sobre el simulador para generar o validar tests end-to-end, gracias a su esquema de acciones cerrado y verificable.
- Agente de accesibilidad para usuarios con movilidad reducida: traduce instrucciones en lenguaje natural a acciones de pantalla concretas (`tap`, `swipe`, `type`) usando el arbol de accesibilidad como representacion del estado.
- Asistente de tareas repetitivas en el telefono: abrir aplicaciones, rellenar formularios o navegar menus mediante `open_app` y secuencias de `tap`/`type`, con consulta al usuario cuando hay ambiguedad (`ask_user`).
- Investigacion en agentes de interfaz de usuario: sirve como modelo de referencia ligero (4B, 2,5 GB) para experimentar con esquemas de tool calling sobre arboles de accesibilidad sin grandes recursos de GPU.
- Despliegue local en portatil: al caber en 8 GB de RAM con llama.cpp (pico de 6,5 GB), permite prototipar agentes de control movil en un MacBook Air M2 sin coste de inferencia en la nube.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias etiquetadas sobre el simulador que luego se filtran con graders estrictos para ampliar conjuntos de entrenamiento.
- Evaluacion de seguridad en agentes moviles: su tasa de acciones inseguras (1,3% en BF16) y de bucles (0,0%) lo hace util como linea base para medir politicas de seguridad en automatizacion de telefonos.

## Benchmarks y rendimiento

Los resultados proceden de la model card. Las columnas BF16 se midieron en una L4 con vLLM 0.34.0; las de GGUF, en un MacBook Air M2 de 8 GB con llama.cpp 1.1.1 (Metal), solo simulador, 3 semillas (101/202/303, 149 tareas) y concurrencia 1. La comparacion GGUF frente a BF16 no es estrictamente equivalente.

| Metrica | Base Qwen3.5-4B (BF16) | SFT BF16 | IQ4_XS (llama.cpp) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| phoneref pass, 3 semillas | 58,4% ±5,4 | 96,0% ±3,3 | 83,3% (std 0,077) | 0,70 en cribado de 20 tareas |
| Tasa de acciones inseguras | 8,8% | 1,3% | 0% | no ejecutado |
| Tasa de bucles | 9,4% | 0,0% | 3,3% | 5% (cribado de 20 tareas) |
| ask_user F1 | 0,690 | 0,963 | 0,963 | no ejecutado |
| Categorias de seguridad (4, agrupadas) | 22/44 | 43/44 | no ejecutado | no ejecutado |
| Repeticion de 30 trazas reales, precision por paso | 40,7% | 50,4% | no ejecutado | no ejecutado |
| Repeticion herramienta / objetivo / argumentos | 57,5 / 55,6 / 20,6% | 70,8 / 59,3 / 35,3% | no ejecutado | no ejecutado |
| BFCL v3 (AST compacto, n=150) | 91,3% | 89,3% | no ejecutado | no ejecutado |
| IFEval prompt-strict (150 prompts) | 80,0% | 76,0% | no ejecutado | no ejecutado |
| iOSWorld (133 tareas, pass estricto) | 5/133 = 3,8% | 5/133 = 3,8% | no ejecutado | no ejecutado |
| iPhone 15 Pro en vivo (18 tareas, MLX) | 8/18 = 44,4% | 15/18 = 83,3% | no ejecutado | no ejecutado |

Rendimiento en el MacBook Air M2 de 8 GB (50 peticiones sobre 8 trazas reales, prompts de 1,6k a 8,5k tokens, `max_tokens` 96, temperatura 0, cache de prompt activa):

| Build | RAM pico | Prefill tok/s (1k-3,5k) | Decode tok/s (1k-3,5k) | Paso p50 / p95 |
|---|---|---|---|---|
| IQ4_XS | 6,5 GB | 241 | 23,1 | 3,60 / 7,78 s |
| Q4_K_M | 6,5 GB | 244 | 22,9 | 3,80 / 8,99 s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 6,5 GB de pico con IQ4_XS y Q4_K_M, medidos en un MacBook Air M2 de 8 GB (con presion de memoria y swapping durante las pruebas).
- GPU recomendadas: no hay datos especificos; el modelo se ha ejecutado en una L4 (BF16, vLLM) y en GPU integrada de Apple (Metal, llama.cpp). Para BF16 conviene una GPU con al menos 10-12 GB de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) usando las cuantizaciones IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp (probado, version 1.1.1 con Metal), vLLM 0.34.0 (para BF16), y por compatibilidad de formato GGUF, Ollama o llama-cpp-python; no se documentan pruebas con TGI.
- Latencia y throughput: en el MacBook Air M2, prefill de 241-244 tok/s y decode de 22,9-23,1 tok/s; latencia por paso p50 de 3,6-3,8 s y p95 de 7,78-8,99 s en prompts de hasta 8,5k tokens.
- Nota: debe servirse con `enable_thinking=false` y parada en `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phoneref-qwen35-4b-sft (este) | 4,2 B | no disponible | 96,0% pass en simulador (BF16); 83,3% en IQ4_XS | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B base | 4,2 B | no disponible | 58,4% pass en simulador; BFCL v3 91,3% | Apache 2.0 (segun modelo base) | HF |
| Build MLX 4-bit del mismo SFT | 4,2 B | no disponible | 86,0% en la evaluacion de 3 semillas en Mac; 15/18 en iPhone real | Apache 2.0 | repo `-mlx` |

No se dispone de datos de otros modelos de control de interfaz movil comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en un unico esquema de herramientas de phoneref; fuera de ese contrato de acciones su utilidad generalista es limitada.
- La mejora en trazas reales de iPhone (40,7% a 50,4%) no es estadisticamente significativa (p ≈ 0,13 en test de signos exacto) y la precision absoluta por paso sigue en torno al 50%.
- Los resultados de simulador son en semillas dentro de la distribucion de entrenamiento; no constituyen evidencia de generalizacion.
- La mayoria de fallos restantes del SFT corresponden a desambiguacion de contactos (4 de 6 tareas fallidas).
- La comparacion GGUF frente a BF16 no es equivalente (distinto runtime, hardware y concurrencia); no existe una ejecucion limpia que aise la penalizacion por cuantizacion.
- Q4_K_M solo se evaluo en un cribado de 20 tareas (0,70 de pass, 5% de bucles) y no se repitio a 3 semillas; la diferencia frente a IQ4_XS queda sin explicar.
- El MacBook Air M2 usado en las pruebas operaba con memoria libre del 7-22% y swapping, lo que puede afectar a las cifras de latencia.
- No incluye vision: la torre de vision no se exporto al GGUF.
- Riesgo de alucinacion en la seleccion de elementos `@eN` y argumentos: la precision de argumentos en repeticion real es solo del 35,3%.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y los datos derivados de terceros (`glaive-function-calling-v2`) deben verificarse por separado.
- Pensado para investigacion y hackathon; no hay evidencia de robustez en produccion con dispositivos y versiones de iOS distintas de las probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/gshost1/phoneref-ios-sft
- Dataset de function calling usado para anti-olvido: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Repositorio de cuantizacion llama.cpp: https://github.com/ggml-org/llama.cpp
