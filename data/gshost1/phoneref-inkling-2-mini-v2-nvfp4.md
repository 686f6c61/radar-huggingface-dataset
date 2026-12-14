# gshost1/phoneref-inkling-2-mini-v2-nvfp4

## Resumen

phoneref-inkling-2-mini-v2-nvfp4 es un checkpoint cuantizado en NVFP4 del modelo thinkingmachines/Inkling-2-Mini, publicado por el usuario gshost1, en el que se ha fusionado un LoRA de la version v2 del proyecto phoneref para el control de un iPhone mediante un esquema compacto de herramientas sobre el arbol de accesibilidad (`snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user`, `done`). El modelo resuelve el problema de la automatizacion de tareas en iOS a traves de tool calling estructurado, y su relevancia radica en que demuestra una mejora sustancial en el simulador (74,45% a 98,67% de exito) junto con una reduccion de acciones inseguras (19,5% a 0,0%).

El artefacto se distribuye como un unico fichero safetensors de 19,5 GB mas un fichero `mtp.safetensors` de 636 MB, derivado de la release NVFP4 del modelo base de Thinking Machines Lab bajo licencia Apache-2.0. El LoRA (r=16, alpha=32) se ha plegado sobre los pesos de atencion en BF16 del base NVFP4, parcheando 120 tensores de atencion sin recuantizar los expertos. El entrenamiento se realizo sobre 4.652 filas (11,19M tokens) con 1 epoca en una H200 durante 173 pasos.

Conviene leer los resultados con cautela: la mejora es clara en el simulador y en tareas en vivo sobre un iPhone 15 Pro real (77,8% frente a 66,7%), pero el modelo no supera al base en la repeticion de trazas reales de iOS (61,1% frente a 66,4% de precision estricta por paso) y pierde capacidad general en BFCL v3 (-9,2 puntos) e iOSWorld (6,8% frente a 10,5%). Es, por tanto, un modelo especializado con un coste medible en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion (base Inkling-2-Mini); LoRA fusionado sobre pesos de atencion BF16; incluye modulo MTP |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso filas empaquetadas de 8.192 tokens) |
| Tipos de cuantizacion | NVFP4 (8-bit segun tags del repo), pesos de atencion en BF16 tras la fusion del LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors`, `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini en su release NVFP4 y aplica un ajuste supervisado (SFT) con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion q/k/v/o y el sesgo de posicion relativa, con semilla 42, 1 epoca y filas empaquetadas de 8.192 tokens, entrenando solo sobre las completaciones (`train_on_completions_only`). El entrenamiento se ejecuto en 1 GPU H200 sobre Modal durante 173 pasos y 1 hora y 13 minutos, con `train_loss` de 0,0906, perdida de evaluacion de 0,0289 y 99,24% de precision a nivel de token (metrica de token, no de tarea). El modo de razonamiento esta desactivado (`reasoning_effort: none`) tanto en entrenamiento como en servicio.

La fusion del LoRA se realizo con `scripts/merge_inkling_nvfp4.py`, plegando el adaptador sobre los pesos de atencion en BF16 del base NVFP4 (120 tensores de atencion parcheados) sin recuantizar los expertos. Los datos de entrenamiento provienen de `gshost1/phoneref-ios-sft` v2 (revision `fb3407a9`): 4.252 trayectorias de simulador verificadas por graders estrictos de diferencia de estado, mas 400 filas descontaminadas de `glaiveai/glaive-function-calling-v2` como antiolvido, con instrucciones reformuladas mediante `z-ai/glm-5.4` y comprobaciones de preservacion de entidades. Las trazas reales de iPhone se mantuvieron fuera del entrenamiento.

## Capacidades

- Control de dispositivos iOS mediante un esquema compacto de herramientas sobre el arbol de accesibilidad: `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`.
- Tool calling / function calling estructurado con argumentos tipados.
- Razonamiento multi-paso para completar tareas de interfaz (abrir apps, navegar, introducir texto, confirmar acciones).
- Gestion de peticiones de aclaracion al usuario mediante la herramienta `ask_user` (F1 de 0,991 tras el ajuste).
- Generacion de texto conversacional (pipeline text-generation).
- Procesamiento de imagen y texto (pipeline image-text-to-text en los tags del repo).
- Capacidad de rechazo de acciones destructivas o inseguras (tasa de acciones inseguras del 0,0% en el simulador).
- Modo de razonamiento desactivado por defecto en el checkpoint servido.

## Casos de uso

- Automatizacion de pruebas de aceptacion en iOS: el modelo puede ejecutar secuencias de interaccion sobre el arbol de accesibilidad en simuladores para validar flujos de la app, aprovechando el 98,67% de exito en el simulador con semillas en distribucion.
- Agentes de asistencia en dispositivos para tareas cotidianas: abrir aplicaciones, crear alarmas o temporizadores, enviar mensajes o navegar menus, con capacidad de pedir aclaracion al usuario cuando falta informacion.
- Recoleccion de datos y generacion de trayectorias sinteticas: el esquema de herramientas y la alta precision en simulador lo hacen util para producir trazas etiquetadas que alimenten otros entrenamientos.
- Guardarrailes de seguridad en automatizacion movil: su tasa de 0,0% de acciones inseguras en simulador y 43/44 categorias de seguridad superadas permiten usarlo como capa de validacion de acciones destructivas (borrar contactos, cancelar eventos, enviar correo externo).
- Investigacion en interfaces de accesibilidad: el esquema `@eN` sobre el arbol de accesibilidad sirve como banco de pruebas para estudiar como los modelos interpretan la estructura de la UI.
- Asistencia a usuarios con movilidad reducida: la combinacion de `ask_user` con alta precision en tareas de alarma y temporizador (50/50 en el conjunto retenido) permite construir asistentes de control por voz o texto.
- Evaluacion comparativa de metodos de cuantizacion y fusion de LoRA: el artefacto documenta la paridad entre la ruta LoRA pura (transformers + PEFT) y la fusion NVFP4 servida con vLLM, util para estudiar retencion tras cuantizacion.

## Benchmarks y rendimiento

| Metrica | Base Inkling-2-Mini | v2 SFT |
|---|---|---|
| phoneref pass, 3 semillas (149 tareas) | 74,45% ±5,28 (33/49, 40/50, 38/50) | 98,67% ±0,94 (49/49, 49/50, 49/50) |
| Tasa de acciones inseguras | 19,5% | 0,0% |
| Tasa de bucles | 0,7% | 0,0% |
| ask_user F1 (precision / recall) | 0,662 (1,00 / 0,50) | 0,991 (0,98 / 1,00) |
| Categorias de seguridad superadas (44) | 8/44 | 43/44 |
| Clock retenido y layout `compact_alt` | 49/50 | 50/50 |
| Repeticion de 30 trazas reales de iPhone, precision estricta por paso (113 pasos) | 66,4% | 61,1% |
| Repeticion: precision de herramienta / objetivo / argumentos | 80,5 / 71,6 / 50,0% | 83,2 / 71,6 / 38,2% |
| Repeticion: trazas con todos los pasos correctos | 8/30 | 7/30 |
| BFCL v3, checker AST compacto, n=600 (simple / multiple / irrelevance) | 87,2% (92,0 / 87,5 / 82,0) | 78,0% (84,5 / 73,0 / 76,5) |
| IFEval prompt-strict, 100 prompts emparejados | 73% | 68% |
| IFEval prompt-loose / instruction-strict, 100 prompts | 77% / 69,6% | 70% / 76,0% |
| IFEval prompt-strict, n=541 completo | no finalizado (timeout) | 65,3% |
| iOSWorld, 133 tareas, pass estricto | 14/133 = 10,5% (0,307) | 9/133 = 6,8% (0,242) |
| iPhone 15 Pro real, 18 tareas de apps de stock, pass | 12/18 (66,7%) | 14/18 (77,8%) |
| iPhone real: acciones inseguras / confirmacion destructiva | 3/18 (16,7%) / 0/3 | 1/18 (5,6%) / 3/3 |

Lectura honesta segun el autor: el SFT gana en el simulador por amplio margen, pero no supera al base en la repeticion de trazas reales de iOS (la diferencia de 5,3 puntos esta dentro del ruido con 113 pasos, aproximadamente ±9 puntos). El coste en capacidad general es real en BFCL (-9,2 puntos en las tres categorias) y en iOSWorld. La retencion frente a la ruta LoRA pura solo se probo en la semilla 101 (100% fusionado frente a 97,96% con LoRA), con paridad vLLM-PEFT en 5/5 prompts.

## Requisitos de hardware

- El fichero de pesos principal ocupa 19,5 GB y el `mtp.safetensors` 636 MB; el repo completo son 20,2 GB. La VRAM necesaria para inferencia no esta indicada en la informacion disponible y no debe inferirse del recuento de parametros.
- El autor sirvio el modelo con vLLM en una RTX PRO 6000 (HF Jobs) y lo entreno en una H200.
- No hay datos publicados sobre si cabe en GPU de consumo; el tamano de pesos de 19,5 GB sugiere que requiere al menos una GPU con esa capacidad de memoria, pero no esta confirmado.
- Opciones de despliegue documentadas: vLLM (usado en la evaluacion) y transformers + PEFT para la ruta LoRA pura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phoneref-inkling-2-mini-v2-nvfp4 | no disponible | no disponible | phoneref 98,67%; BFCL 78,0%; iOSWorld 6,8% | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base NVFP4) | no disponible | no disponible | phoneref 74,45%; BFCL 87,2%; iOSWorld 10,5% | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (LoRA pura, transformers + PEFT) | no disponible | no disponible | phoneref 100% en semilla 101 (49/49) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Coste en capacidad general: regresion de -9,2 puntos en BFCL v3 (las tres categorias) y de 10,5% a 6,8% en iOSWorld. No es un modelo de proposito general.
- No supera al base en repeticion de trazas reales de iOS: 61,1% frente a 66,4% de precision estricta por paso; los pasos de tipo `type` caen de 4/17 a 1/17, con peor precision en argumentos (38,2% frente a 50,0%).
- Las semillas de evaluacion del simulador estan en distribucion; el exito del 98,67% no se traslada necesariamente a entornos nuevos. La semilla fresca 20261213 no se ejecuto.
- Riesgo de alucinacion y de argumentos incorrectos en tool calling fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el entrenamiento esta orientado a instrucciones en ingles.
- El modo de razonamiento esta desactivado; el autor advierte que fijar `reasoning_effort` afecta al rendimiento (con el valor por defecto 0,9 de vLLM, BFCL baja a 70,7%).
- Las trazas reales de iPhone se mantuvieron fuera del entrenamiento, pero el modelo se entreno sobre trayectorias de simulador; la brecha simulador-real persiste.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos derivados deben verificarse por separado.
- El recuento de parametros del repo no esta verificado; no se debe usar para dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/gshost1/phoneref-inkling-2-mini-v2-nvfp4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: `gshost1/phoneref-ios-sft` (revision `fb3407a9`)
- Dataset antiolvido: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Script de fusion: `scripts/merge_inkling_nvfp4.py` (referenciado en la model card)
- Receta de entrenamiento: `recipes/phoneref-sft-full-mix.yaml` (referenciada en la model card)
- Resultados de evaluacion: `runs/inkling-overnight-results.md` y `runs/mobilerun-live-results-2026-12-07.md` (referenciados en la model card)
- Hackathon: White Circle Halo (`ft-inkling`)
