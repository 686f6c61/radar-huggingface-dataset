# dima1992/pi05-so101-grip-works

## Resumen

pi05-so101-grip-works es un ajuste fino completo del modelo vision-lenguaje-accion (VLA) pi0.5, en su implementacion de LeRobot, partiendo del checkpoint base `lerobot/pi05_base`. Lo publica el usuario dima1992 en Hugging Face y esta especializado en una tarea muy concreta de robotica manipulativa: recoger cubos de colores y depositarlos en platos de colores con un brazo robotico SO-101. El modelo resuelve el problema de traducir instrucciones en lenguaje natural e imagenes de dos camaras en secuencias de acciones articulares para un robot de bajo coste.

El entrenamiento se ha realizado sobre 230 episodios teleoperados (69.555 fotogramas a 30 fps) con seis consignas distintas que combinan colores de cubo y de plato. El checkpoint publicado corresponde al paso 12.000 de una ejecucion de 50.000 pasos, con un error absoluto medio (MAE) de validacion de 0,668 en las acciones, por lo que es un artefacto intermedio y no un modelo final.

Es relevante como ejemplo practico de fine-tuning de un VLA sobre hardware accesible (SO-101) y como referencia para quien quiera reproducir pipelines de imitacion con LeRobot. No obstante, su alcance es acotado: solo funciona con esa tarea, ese robot y esa configuracion de camaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (implementacion LeRobot, `PI05Policy`); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (existe `model_report.json` con el recuento, pero no se incluye el dato) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las consignas de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `checkpoint.pt` (pickle de PyTorch con `model`, `config` y `stats`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) del VLA pi0.5 de LeRobot. Toma como entrada dos vistas de camara (`base_0_rgb` superior y `left_wrist_0_rgb` de muneca, a 224x224 con letterbox) mas una consigna textual, y produce un chunk de acciones de horizonte 50. Las acciones son relativas al estado actual para las cinco articulaciones y absolutas para la pinza; el orden es `shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper`, con articulaciones en grados y pinza en escala 0-100.

El entrenamiento usa batch global de 80 sobre 2 GPU B200 en BF16, optimizador AdamW (betas 0.9 y 0.95, weight decay 0.01), learning rate 2,5e-5 con decaimiento coseno y calentamiento de 1.000 pasos, y recorte de gradiente de 1.0. El dataset son 230 episodios teleoperados de SO-101 (69.555 fotogramas a 30 fps) con seis consignas: recoger cubo rojo, verde o amarillo para inspeccion, y dejar el cubo en plato verde, naranja o morado. La aumentacion es solo geometrica (recorte al 95 % y rotacion de mas menos 5 grados en la camara superior), sin jitter de color para no romper la asociacion entre colores y consignas. La normalizacion usa percentiles q01/q99 guardados en `norm_stats.json`. No se emplea RTC ni se mencionan fases de RLHF o DPO.

## Capacidades

- Control robotico por instruccion en lenguaje natural: genera trayectorias de 50 acciones a partir de una consigna y de las imagenes de las dos camaras.
- Manipulacion pick-and-place: recoger cubos de tres colores y depositarlos en platos de tres colores.
- Percepcion visual multimodal con dos vistas simultaneas (superior y de muneca).
- Seguimiento de consignas con vocabulario cerrado de seis frases; no se ha entrenado para instrucciones libres.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso mas alla del chunk de acciones.
- Capacidades multilingues: no disponibles; las consignas de entrenamiento estan en ingles.

## Casos de uso

- Recogida y clasificacion de piezas por color en una celula de montaje: el modelo puede ejecutar la secuencia de pick-and-place sobre cubos y platos de colores concretos, que es exactamente la distribucion de entrenamiento.
- Banco de pruebas para investigacion en VLA: sirve como punto de partida reproducible para estudiar el efecto del numero de episodios, la aumentacion o el horizonte de acciones en un brazo SO-101.
- Prototipado de automatizacion de bajo coste: al estar entrenado para SO-101, permite validar tareas de manipulacion con hardware economico antes de invertir en brazos industriales.
- Generacion de datos sinteticos o aumento de datasets: las trayectorias generadas pueden filtrarse y anadirse a un dataset de imitacion para iterar el entrenamiento.
- Demostraciones educativas de robotica: util para mostrar en cursos como un modelo VLA traduce lenguaje e imagen en acciones articulares.
- Evaluacion de pipelines LeRobot: sirve para comprobar la integracion de `PI05Policy`, la normalizacion q01/q99 y el formato de checkpoint en un flujo real.
- No es adecuado para tareas fuera de la distribucion (otros objetos, otros colores, otras posiciones) sin un nuevo ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es el error absoluto medio de las acciones en validacion: 0,668 (grados para articulaciones, escala 0-100 para la pinza) sobre 23 episodios reservados, en el paso 12.000 de 50.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 28,1 GB y el checkpoint es un state dict completo de PyTorch, por lo que la carga en BF16 requiere previsiblemente decenas de GB de memoria, aunque el dato exacto no se especifica.
- GPU recomendadas: el autor entreno en 2x B200; para inferencia se necesita una GPU con memoria suficiente para el modelo completo, sin que se indique el minimo.
- Cabe en GPU de consumo: no disponible; no hay datos que lo confirmen.
- Opciones de despliegue: LeRobot (libreria declarada) con `torch.load(..., weights_only=False)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-so101-grip-works | no disponible | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face (33 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA general base | no disponible en la informacion | Hugging Face |
| Otros VLA (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | Manipulacion general | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 12.000 de 50.000 pasos; el autor advierte que puede ser sustituido por versiones mas nuevas.
- Dominio muy estrecho: seis consignas, tres colores de cubo y tres de plato; cualquier variacion de objeto, color o posicion queda fuera de distribucion.
- Dependencia del hardware: disenado para SO-101 con dos camaras concretas; no es portable a otro robot sin reentrenamiento.
- El checkpoint es un pickle de PyTorch; cargarlo con `weights_only=False` ejecuta codigo arbitrario, por lo que solo debe hacerse desde un repositorio de confianza.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas o incoherentes, especialmente fuera de la distribucion de entrenamiento.
- Sin datos sobre sesgos, idiomas o robustez ante cambios de iluminacion; la ausencia de jitter de color puede reducir la generalizacion a condiciones de luz distintas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` puede tener condiciones adicionales que no se detallan en la informacion disponible.
- No hay garantias de seguridad fisica: debe validarse en entorno controlado antes de operar cerca de personas.

## Enlaces

- Hugging Face: https://huggingface.co/dima1992/pi05-so101-grip-works
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (libreria): no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
