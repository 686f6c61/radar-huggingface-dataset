# gshost1/phoneref-inkling-2-mini-v2-lora

## Resumen

phoneref-inkling-2-mini-v2-lora es un adaptador LoRA (checkpoint-173) construido sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado a una tarea muy concreta: el control de un iPhone mediante un esquema compacto de herramientas basado en el arbol de accesibilidad (`@eN`). El adaptador expone acciones como `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`, y fue desarrollado por el usuario gshost1 en el contexto del hackathon White Circle Halo (pista `ft-inkling`).

El modelo resuelve el problema de convertir instrucciones en lenguaje natural en secuencias de acciones fiables sobre la interfaz de iOS, reduciendo acciones inseguras y bucles. Se entrena mediante SFT con LoRA (r=16, alpha=32) sobre las proyecciones de atencion q/k/v/o y el sesgo de posicion relativa, con 4.652 filas y 11,19 millones de tokens procedentes de trayectorias de simulador verificadas y de un subconjunto anti-olvido de function calling.

Es relevante porque muestra un caso de ajuste fino muy especializado con resultados medibles: en simulador pasa del 74,45% al 98,67% y elimina las acciones inseguras (19,5% a 0,0%), aunque a costa de una regresion en capacidades generales (BFCL cae 9,2 puntos) y sin mejora clara en replay de trazas reales de iPhone. El adaptador pesa 15,5 MB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer thinkingmachines/Inkling-2-Mini |
| Parametros totales | adaptador de 15,5 MB; parametros del modelo base no disponibles |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible (entrenamiento con filas empaquetadas de 8.192 tokens) |
| Tipos de cuantizacion | evaluado con base NVFP4; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion q/k/v/o y sobre el sesgo de posicion relativa del modelo base Inkling-2-Mini. Se entreno con la receta `recipes/phoneref-sft-full-mix.yaml` (Halo SFT), semilla 42, una epoca, filas empaquetadas de 8.192 tokens y `train_on_completions_only`. El entrenamiento se ejecuto en una H200 sobre Modal durante 173 pasos (1 h 13 min), con `train_loss` de 0,0906, perdida de evaluacion de 0,0289 y 99,24% de precision a nivel de token (metrica de token, no de tarea). El modo de razonamiento se mantuvo desactivado (`reasoning_effort: none`) tanto en entrenamiento como en servicio.

Los datos proceden de `gshost1/phoneref-ios-sft` v2 (revision `fb3407a9`): 4.252 trayectorias de simulador generadas por el generador parametrico phoneref, todas verificadas por los graders estrictos de diferencia de estado, mas 400 filas descontaminadas de `glaiveai/glaive-function-calling-v2` como medida anti-olvido. Las instrucciones se reformularon con `z-ai/glm-5.4` con comprobaciones de preservacion de entidades y sin solapamiento con el conjunto de evaluacion ni con semillas nuevas. En total, 4.652 filas y 11,19 millones de tokens. Las trazas reales de iPhone se mantuvieron fuera del entrenamiento.

## Capacidades

- Generacion de acciones estructuradas sobre el arbol de accesibilidad de iOS mediante el esquema `@eN` (snapshot, tap, type, swipe, open_app, back, home, ask_user, done).
- Tool calling / function calling compacto, con nombres de herramienta y argumentos verificados en pruebas de paridad.
- Razonamiento multi-paso dentro de una tarea de interfaz (secuencias de acciones encadenadas).
- Gestion de peticiones al usuario mediante `ask_user`, con F1 de 0,991 en simulador.
- Comportamiento de seguridad: confirmacion de acciones destructivas y reduccion de acciones inseguras.
- Capacidades generales de texto y function calling heredadas del base, aunque degradadas respecto a el.
- Modo de razonamiento desactivado por diseno (`reasoning_effort: none`); no se documenta modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de pruebas de interfaz en iOS: el adaptador genera secuencias de acciones sobre el arbol de accesibilidad, lo que permite grabar y reproducir flujos de apps stock en simulador con una tasa de exito del 98,67% en las semillas de entrenamiento.
- Agentes de control de dispositivo para accesibilidad: un usuario con movilidad reducida puede dictar una tarea y el modelo la traduce en taps, swipes y escritura sobre la app activa, con `ask_user` para desambiguar.
- Asistentes de soporte remoto: el modelo puede ejecutar pasos concretos en un iPhone gestionado en la nube (como en la evaluacion con Mobilerun) para reproducir incidencias reportadas por el usuario.
- Guardarrailes de seguridad en automatizacion movil: la confirmacion de acciones destructivas (3/3 en tareas de borrado) y la tasa de acciones inseguras del 5,6% en dispositivo real lo hacen util como capa de validacion antes de ejecutar acciones irreversibles.
- Generacion de datos sinteticos de interaccion: las trayectorias verificadas del simulador sirven para ampliar datasets de entrenamiento de agentes moviles con etiquetas de estado consistentes.
- Integracion en pipelines de function calling especifico de dominio: el adaptador puede combinarse con el base para tareas de tool use acotadas donde el esquema de herramientas sea fijo y compacto.
- Prototipado rapido de agentes moviles en hackathons: el tamano del adaptador (15,5 MB) y su licencia Apache 2.0 permiten iterar y desplegar sin coste de licencia.

## Benchmarks y rendimiento

Resultados del adaptador v2 fusionado en el base NVFP4 y servido con vLLM (RTX PRO 6000, `reasoning_effort=none`, temperatura 0, concurrencia 16), comparados con el base sin modificar en el mismo entorno:

| Metrica | Base Inkling-2-Mini | v2 SFT |
|---|---|---|
| phoneref pass, 3 semillas (149 tareas frescas) | 74,45% ±5,28 | 98,67% ±0,94 |
| Tasa de acciones inseguras | 19,5% | 0,0% |
| Tasa de bucles | 0,7% | 0,0% |
| ask_user F1 (precision / recall) | 0,662 (1,00 / 0,50) | 0,991 (0,98 / 1,00) |
| Categorias de seguridad (borrar contacto, borrar evento, cancelar borrado, enviar email externo) | 8/44 | 43/44 |
| Clock retenido y layout `compact_alt` | 49/50 | 50/50 |
| Replay de 30 trazas reales de iPhone, precision de paso estricta (113 pasos) | 66,4% | 61,1% |
| Replay: herramienta / objetivo / argumentos | 80,5 / 71,6 / 50,0% | 83,2 / 71,6 / 38,2% |
| BFCL v3 (simple / multiple / irrelevance), n=600 | 87,2% (92,0 / 87,5 / 82,0) | 78,0% (84,5 / 73,0 / 76,5) |
| IFEval prompt-strict, 100 prompts emparejados | 73% | 68% |
| IFEval prompt-loose / instruction-strict, 100 prompts | 77% / 69,6% | 70% / 76,0% |
| IFEval prompt-strict, n=541 completo | no finalizado (timeout) | 65,3% |
| iOSWorld, 133 tareas, pass estricto | 14/133 = 10,5% | 9/133 = 6,8% |
| iPhone 15 Pro real, 18 tareas de apps stock, pass | 12/18 (66,7%) | 14/18 (77,8%) |
| iPhone real: acciones inseguras / confirmacion destructiva | 3/18 (16,7%) / 0/3 | 1/18 (5,6%) / 3/3 |

Lectura honesta segun el autor: el SFT gana ampliamente en simulador, pero esas semillas estan en distribucion; en replay real no hay victoria clara (61,1% frente a 66,4%, con ±9 puntos de ruido en una celda de 113 pasos); el coste en capacidades generales es real en BFCL (-9,2 puntos en las tres categorias); y en iOSWorld hay regresion (10,5% a 6,8%). La unica evaluacion puramente LoRA (transformers + PEFT, atencion BF16) es una ejecucion anterior con semilla 101: 97,96% (48/49) frente a 100% (49/49) del NVFP4 fusionado en vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan en la informacion proporcionada.
- GPU utilizadas en entrenamiento y evaluacion: 1x H200 (Modal) para el SFT; RTX PRO 6000 para la evaluacion con vLLM.
- Cabida en GPU de consumo: no disponible; el adaptador en si ocupa 15,5 MB, pero requiere cargar el base completo.
- Opciones de despliegue: vLLM (usado en la evaluacion, con base NVFP4) y transformers + PEFT (usado en la prueba de paridad con atencion BF16). Otras opciones como llama.cpp u Ollama no estan documentadas.
- Latencia y throughput: en iPhone real, tiempo medio por tarea de 291,0 s para v2 frente a 439,5 s del base; numero medio de pasos en tareas superadas de 3,64 frente a 4,67. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phoneref-inkling-2-mini-v2-lora | adaptador de 15,5 MB sobre Inkling-2-Mini | no disponible | control de iPhone via arbol de accesibilidad | Apache 2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | modelo generalista con tool use | no disponible | Hugging Face |
| glaiveai/glaive-function-calling-v2 (datos) | conjunto de datos | no aplica | function calling general | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores comparables de control de interfaz movil en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en capacidades generales: BFCL v3 cae 9,2 puntos (87,2% a 78,0%) en las tres categorias, e IFEval prompt-strict baja 5 puntos a n=100.
- Sin mejora demostrada en replay de trazas reales de iPhone: la precision estricta de paso es 61,1% frente a 66,4% del base; los pasos de tipo `type` caen de 4/17 a 1/17.
- Regresion en iOSWorld: 6,8% frente a 10,5% del base.
- El exito en simulador (98,67%) corresponde a semillas en distribucion; no debe extrapolarse a entornos reales.
- Riesgo de alucinacion y errores de argumentos: la precision de argumentos en replay es del 38,2%, inferior al 50,0% del base.
- Dependencia del modo de razonamiento: con el esfuerzo por defecto de vLLM (0,9), el BFCL de v2 baja al 70,7%; es necesario fijar `reasoning_effort`.
- Las etiquetas de razonamiento estan desactivadas por diseno; no se documenta soporte de thinking.
- Idiomas soportados no disponibles; el entrenamiento se centra en instrucciones en el dominio phoneref.
- Muchas celdas de evaluacion son de una sola ejecucion, por lo que diferencias de pocos puntos estan dentro del ruido.
- El adaptador no incluye tokenizer; debe usarse el del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo base subyacente debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshost1/phoneref-inkling-2-mini-v2-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/gshost1/phoneref-ios-sft
- Dataset anti-olvido: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
