# DavidSeyserHF/ripple-1

## Resumen

Ripple-1 es un modelo de accion-mundo (World-Action Model, WAM) de 1.95B parametros desarrollado por DavidSeyserHF para robotica y control de manipuladores. Combina un backbone transformer recurrente ("looped transformer") de aproximadamente 1.4B parametros denominado Droplet-1, un codificador de vision congelado nvidia/C-RADIOv4-SO400M, un world model basado en JEPA para latentes futuros y propiocepcion, y una cabeza de accion con Conditional Flow-Matching (CFM) que genera chunks de 16 pasos en SE(3).

El modelo destaca por su eficiencia de entrenamiento: 14.82 horas-GPU equivalentes a H100 (112.4 horas brutas en Quadro RTX 6000) mediante un regimen de tres fases (WAM supervisado con CoT asincrono, RL en cascada desacoplado del resultado y RL entre simuladores en SE(3) canonico). Alcanza un 80.8% de exito global en LIBERO limpio (39/40 tareas resueltas, 97.5% Pass@3), superando a OpenVLA-7B (76.5%) con 458 veces menos computo de entrenamiento.

Su rasgo mas distintivo es el computo de inferencia dinamico: con los mismos pesos, escalar el numero de loops de R=1 a R=4 mejora el rendimiento en +17.5 puntos porcentuales, pasando de 20-22 Hz a 12.9 Hz en modo asincrono. Todo ello cabe en menos de 4.8 GB de VRAM en FP16, lo que permite desplegarlo en GPUs de consumo como la RTX 4090 o en Jetson AGX Orin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Droplet-1, ~1.4B) + vision encoder congelado C-RADIOv4-SO400M + world model JEPA + cabeza CFM para acciones SE(3) |
| Parametros totales | 1.95B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos merged_fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y model.safetensors) + wam_heads.pt |

## Arquitectura y entrenamiento

Ripple-1 se construye sobre un backbone transformer recurrente ("looped transformer") Droplet-1 de ~1.4B parametros, que reutiliza el mismo bloque de capas en multiples iteraciones (loops) en lugar de apilar capas distintas. A este backbone se le acopla un codificador de vision congelado nvidia/C-RADIOv4-SO400M cuyas features se agrupan (pool) en una rejilla de 8x8 (64 tokens por camara), un world model JEPA que predice latentes futuros y propiocepcion, y una cabeza de accion con Conditional Flow-Matching que produce chunks continuos de 16 pasos en SE(3). El modelo expone ademas una proyeccion de "sorpresa" (surprise_proj) que dispara la escalada de computo en tiempo de inferencia.

El entrenamiento se realizo en 14.82 horas-GPU equivalentes a H100 (112.4 horas brutas en Quadro RTX 6000) mediante tres fases: (1) WAM supervisado con Chain-of-Thought asincrono, (2) RL en cascada desacoplado del resultado (Outcome-Decoupled Cascade RL) y (3) RL entre simuladores con alineacion canonica SE(3). Esta ultima fase permite transferir entre brazos roboticos distintos (UR5e, KUKA LBR iiwa, Kinova Gen3) en zero-shot y desplegar sobre un igus ReBeL fisico de 6 DoF mediante ROS 2 Jazzy + MoveIt Servo. La innovacion principal es el test-time compute dinamico: el mismo checkpoint opera en modo crucero (R=1, ODE=2, 20-22 Hz) o en modo refinamiento profundo (R=4, ODE=2, 12.9 Hz asincrono / 6.5 Hz sincrono) segun la senal de sorpresa.

## Capacidades

- Generacion de acciones roboticas continuas en SE(3) mediante chunks de 16 pasos con Conditional Flow-Matching.
- Control de manipuladores de 6 grados de libertad con brazos de distintas morfologias via adaptador SE(3) canonico.
- World modeling: prediccion de latentes futuros y estado propioceptivo con arquitectura JEPA.
- Computo de inferencia dinamico (test-time compute) con escalada por sorpresa entre R=1 y R=4 loops.
- Razonamiento multi-paso mediante Chain-of-Thought asincrono entrenado en la primera fase.
- Percepcion visual a partir de imagenes de camara procesadas por C-RADIOv4-SO400M a resolucion 8x8 tokens por camara.
- Capacidades de texto general, tool calling, function calling y agentes conversacionales: no disponibles (el modelo esta especializado en robotica, no en texto).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Manipulacion robotica en laboratorio con LIBERO: el modelo resuelve 39 de 40 tareas del benchmark con 80.8% de exito global usando R=4 loops, lo que lo hace adecuado para prototipado rapido de politicas de manipulacion en simulacion antes de pasar a hardware.
- Control en tiempo real de brazos colaborativos: con 20-22 Hz en modo crucero (R=1) y menos de 4.8 GB de VRAM, puede ejecutarse en un Jetson AGX Orin embarcado para tareas de pick-and-place o ensamblaje en celdas de fabricacion.
- Despliegue en robot fisico con ROS 2: la integracion documentada con ROS 2 Jazzy y MoveIt Servo sobre un igus ReBeL de 6 DoF permite usar Ripple-1 como politica de bajo nivel en un stack de robotica industrial.
- Transferencia entre morfologias (cross-embodiment): el adaptador SE(3) canonico permite evaluar zero-shot sobre brazos MuJoCo distintos (UR5e, KUKA LBR iiwa, Kinova Gen3) sin reentrenar, util para fabricantes que necesitan una politica comun para varios robots.
- Investigacion en world-action models: la combinacion de backbone recurrente, JEPA y CFM con solo 14.8 horas-H100 de entrenamiento sirve como referencia reproducible para estudiar escalado de computo en inferencia (loop gain) y eficiencia de entrenamiento en robotica.
- Refinamiento adaptativo de politicas en produccion: el mecanismo de escalada por sorpresa permite operar en modo rapido la mayor parte del tiempo y activar R=4 solo cuando el modelo detecta incertidumbre, reduciendo latencia media sin sacrificar precision en tareas criticas.
- Benchmarking de eficiencia computacional: con su tabla publicada de comparacion frente a OpenVLA-7B, SmolVLA, X-VLA, GR00T-N1.5 y pi_0/pi_0.5, es util como baseline para medir coste de entrenamiento frente a rendimiento en LIBERO.

## Benchmarks y rendimiento

Resultados en LIBERO limpio con los mismos pesos variando el numero de loops en inferencia:

| Configuracion | Frecuencia control (RTX 6000) | Spatial | Object | Goal | LIBERO-10 | Overall | Pass@3 |
|---|---|---|---|---|---|---|---|
| R=1, ODE=2 | 20.3 Hz (22.2 Hz pico) | 66.7% | 83.3% | 56.7% | 46.7% | 63.3% (76/120) | no disponible |
| R=4, ODE=2 | 12.9 Hz async (6.5 Hz sync) | 86.7% | 90.0% | 86.7% | 60.0% | 80.8% (97/120) | 39/40 (97.5%) |
| Ganancia R=1 a R=4 | no aplica | +20.0 pp | +6.7 pp | +30.0 pp | +13.3 pp | +17.5 pp | no disponible |

Comparativa de computo de entrenamiento y rendimiento en LIBERO:

| Modelo | Familia | Parametros | Computo entrenamiento (H100-eq. GPU-h) | LIBERO Overall (%) |
|---|---|---|---|---|
| Ripple-1 (R=4) | Looped WAM | 1.95B | 14.8 (112.4 RTX 6000-h) | 80.8% |
| OpenVLA-7B | VLA autorregresivo | 7.54B | 6,779 (21,500 A100-h) | 76.5% |
| SmolVLA | Flow VLA | 0.45B | 126 (~400 A100-h) | 87.3% |
| X-VLA | Flow VLA | 0.88B | 189 (~600 A100-h) | 93.0% |
| LaLa-Policy | Latent WAM | 1.74B | 350 (~350 H100-h) | 97.7% |
| GR00T-N1.5 | Flow VLA | 2.41B | 3,000 | 94.0% |
| pi_0 | Flow VLA | 3.50B | 5,000 | 94.2% |
| pi_0.5 | Flow VLA | 3.62B | 8,000 | 97.5% |

## Requisitos de hardware

- VRAM pico en FP16: menos de 4.8 GB (dato del autor), lo que permite ejecucion en GPUs de consumo.
- GPUs recomendadas: RTX 4090 (consumo), Quadro RTX 6000 (usada en los experimentos del autor), Jetson AGX Orin (embarcado), H100/A100 para entrenamiento o experimentos a mayor escala.
- Cabe en GPU de consumo: si, en RTX 4090 y en Jetson AGX Orin para inferencia en FP16.
- Opciones de despliegue: transformers con codigo remoto (modeling_ripple2.py, trust_remote_code=True), checkpoint merged_fp16 sin dependencia de PEFT, integracion con ROS 2 Jazzy + MoveIt Servo documentada por el autor. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 20.3 Hz en R=1 (22.2 Hz pico) y 12.9 Hz en R=4 asincrono (6.5 Hz sincrono) sobre Quadro RTX 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-1 | 1.95B | no disponible | 80.8% | Apache 2.0 | Hugging Face (DavidSeyserHF/ripple-1) |
| OpenVLA-7B | 7.54B | no disponible | 76.5% | no disponible | Hugging Face |
| SmolVLA | 0.45B | no disponible | 87.3% | no disponible | Hugging Face |
| X-VLA | 0.88B | no disponible | 93.0% | no disponible | Hugging Face |
| pi_0.5 | 3.62B | no disponible | 97.5% | no disponible | no disponible |

Ripple-1 es el modelo con menor coste de entrenamiento de la comparativa (14.8 H100-eq. GPU-h frente a 126 de SmolVLA o 8,000 de pi_0.5) y el unico con computo de inferencia escalable por loops sobre los mismos pesos. Su rendimiento en LIBERO (80.8%) es inferior a SmolVLA (87.3%), X-VLA (93.0%), LaLa-Policy (97.7%), GR00T-N1.5 (94.0%) y pi_0/pi_0.5 (94.2%/97.5%), pero superior a OpenVLA-7B (76.5%) con 458 veces menos computo de entrenamiento.

## Limitaciones y advertencias

- Zero-shot entre renderers y fisicas: la transferencia zero-shot a entornos con fisica o renderizador no vistos (ManiSkill3 con PhysX 5 + Vulkan, SimplerEnv con SAPIEN 2) queda en 0-2% sin entrenamiento multi-renderer.
- Resolucion visual limitada: las features de vision se agrupan en una rejilla 8x8 (64 tokens por camara), lo que prioriza VRAM reducida y velocidad (20+ Hz) sobre precision visual a nivel milimetrico.
- Riesgo de alucinacion en predicciones del world model: al ser un modelo de accion-mundo, las predicciones de latentes futuros pueden divergir en situaciones fuera de distribucion; no se documentan metricas de calibracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo personalizado (modeling_ripple2.py) y los pesos wam_heads.pt deben revisarse individualmente antes de produccion.
- Dependencia de codigo remoto: la carga requiere trust_remote_code=True y el archivo modeling_ripple2.py, lo que implica ejecutar codigo del autor.
- Compatibilidad de despliegue limitada: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; solo transformers con codigo remoto.
- Contexto e idiomas no especificados: al ser un modelo de robotica, no aplica el uso conversacional general; no se documentan capacidades de texto ni multilingues.
- Modelo con adopcion muy baja (91 descargas, 0 likes en el momento de la consulta): no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DavidSeyserHF/ripple-1
- Vision encoder: https://huggingface.co/nvidia/C-RADIOv4-SO400M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
