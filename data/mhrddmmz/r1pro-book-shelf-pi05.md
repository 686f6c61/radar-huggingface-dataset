# mhrddmmz/r1pro-book-shelf-pi05

## Resumen

`mhrddmmz/r1pro-book-shelf-pi05` es un repositorio de investigación que agrupa diez fine-tunes completos del modelo base `lerobot/pi05_base` (π0.5) para la tarea robótica "Place the book on the upper/lower shelf" sobre el robot Galaxea R1 Pro. El autor, `mhrddmmz`, publica cada variante experimental como un checkpoint independiente de LeRobot de 16,6 GB, entrenado con la misma receta y diferenciándose únicamente en los datos de entrenamiento (demostraciones reales, simuladas o mezclas de ambas) y, en un caso, en la semilla.

El objetivo del repositorio es estudiar si las demostraciones simuladas mejoran el rendimiento en bucle cerrado frente a entrenar solo con datos reales, y si aplicar variaciones visuales aleatorias ("looks") a los renders simulados aporta robustez. Es relevante ahora porque documenta de forma explícita la brecha entre error de acción offline (joint error) y éxito real en simulación, un problema central en el despliegue de políticas robóticas.

El repositorio ocupa 298,4 GB e incluye las carpetas `arm_*` con cada checkpoint, además de informes de resultados y un índice de procedencia. No es un modelo de lenguaje: es una política de control robótico con entrada multimodal (RGB de cabeza y muñeca, estado articular e instrucción textual) y salida de acciones articulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica π0.5 (base `lerobot/pi05_base`), no disponible el detalle interno |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada: RGB cabeza + RGB muñeca 640×480, estado 20-D e instrucción textual) |
| Tipos de cuantizacion | No disponible (pesos en float32 con autocast bf16 durante entrenamiento) |
| Idiomas soportados | No disponible (instrucciones en inglés: "Place the book on the upper shelf." / "Place the book on the lower shelf.") |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoints LeRobot de 16,6 GB por brazo) |

## Arquitectura y entrenamiento

Cada brazo es un fine-tune completo de `lerobot/pi05_base` (commit `22c30e5b`) entrenado con LeRobot 0.6.1: semilla 0 (semilla 1 en `arm_Ca_s1`), 5.000 actualizaciones con batch 16, AdamW con learning rate 2,5e-5 y decaimiento coseno, pesos float32 con autocast bf16. El checkpoint principal de cada brazo es la actualización 5.000. La entrada combina RGB de cabeza y de muñeca derecha (640×480 uint8), un estado medido de 20 dimensiones y la instrucción textual; la salida es un chunk de 50×20 a 20 Hz (torso 1-4, brazo izquierdo 1-7, brazo derecho 1-7 como objetivos articulares absolutos en radianes, más las peticiones de pinza izquierda y derecha, con 1 = abierta). Los ficheros de normalización por cuantiles q01/q99 se ajustaron solo sobre `real_train` y son idénticos en todos los brazos.

Los brazos se organizan en rondas: R1 (A-E, con simulaciones de la sala original), R2 (D'p, D'a, C'p, C'a s0/s1, con simulaciones de la sala fija y variantes con "looks" aleatorios) y R3/R4 (escalado de datos simulados, 5k pasos). Los brazos simulados puros (D, E, D'p, D'a) nunca vieron datos reales; los brazos mixtos combinan 80 demostraciones reales con 100 a 720 episodios simulados en proporciones 50/50 o 20/80. Los datos simulados provienen de `Roboresearch/r1pro-sim-demonstrations` (commit `81e6bcb`), carpeta `book_to_shelf_v35_looks_200`, con episodios pares planos e impares con un look aleatorio por trayectoria.

## Capacidades

- Control robótico de manipulación bimanual para la tarea concreta de colocar un libro en la estantería superior o inferior del robot Galaxea R1 Pro.
- Condicionamiento por instrucción textual en inglés para seleccionar la estantería objetivo (superior o inferior).
- Generación de chunks de acción de 50 pasos a 20 Hz con objetivos articulares absolutos para torso, ambos brazos y pinzas.
- Política de bucle cerrado evaluada en Isaac Sim con 24 arranques (12 superior, 12 inferior; 23 de grabaciones reales de entrenamiento y 1 de validación).
- Entrada multimodal: dos cámaras RGB (cabeza y muñeca derecha) más estado articular de 20 dimensiones.
- Sin capacidades de generación de texto, razonamiento general, visión genérica, tool calling ni agentes: es exclusivamente una política de control.

## Casos de uso

- Investigación en sim-to-real para manipulación robótica: comparar brazos entrenados solo con simulación frente a mixtos permite medir cuánto aportan las demostraciones simuladas cuando se dispone de pocas reales (80 en este caso).
- Estudio de la brecha offline/online en políticas de imitación: el repositorio demuestra que dos brazos con error articular casi idéntico (0,04316 frente a 0,04317 rad) difieren en éxito en bucle cerrado (0 frente a 13 de 24), lo que sirve para calibrar metodologías de evaluación.
- Evaluación de aumento de datos visual en simulación: los pares D'p/D'a y C'p/C'a comparten fotogramas y solo difieren en el render, permitiendo aislar el efecto de los "looks" aleatorios.
- Reproducción de experimentos con trazabilidad completa: `MODEL_INDEX.md` documenta hashes, procedencia y datos por brazo, útil para auditorías de resultados en publicaciones.
- Punto de partida para fine-tuning en tareas de estantería similares: los checkpoints LeRobot incluyen config, pesos, pre/post-procesadores y `train_config.json`, listos para inferencia o reentrenamiento.
- Estudio de escalado de datos simulados: los brazos R3 y R4 (250, 500 y 720 episodios, con mezclas 50/50 y 20/80) permiten analizar la curva de rendimiento frente al volumen de simulación.

## Benchmarks y rendimiento

Los resultados publicados son de evaluación en bucle cerrado en Isaac Sim (24 arranques, un intento por arranque, éxito = libro liberado y apoyado en la balda solicitada durante 2 s en 90 s) y de error articular en 10 grabaciones reales retenidas (chunk de 50 pasos). No son benchmarks de lenguaje.

| Brazo | Datos de entrenamiento | Sala original /24 | Sala fija /24 | Looks no vistos /24 | Error articular real (rad) |
|---|---|---|---|---|---|
| arm_A (R1-real) | 80 reales | 0 | 1 | 2 | 0,04316 |
| arm_B (R1-real+sim-upper) | 80 reales + 100 sim (87/13) | 13 | 6 | 3 | 0,04317 |
| arm_C (R1-real+sim) | 80 reales + 100 sim (50/50) | 9 | 5 | 1 | 0,04317 |
| arm_D (R1-sim) | 100 sim | 9 | 8 | 3 | 0,19738 |
| arm_E (R1-sim-180) | 180 sim | 13 | 5 | 2 | 0,20043 |
| arm_Dp (R2-sim) | 100 sim, sala fija | no ejecutado | 14 | 5 | 0,19658 |
| arm_Da (R2-sim-looks) | 100 sim con looks | no ejecutado | 12 | 5 | 0,19951 |
| arm_Cp (R2-real+sim) | 80 reales + 100 sim planos | no ejecutado | 6 | 6 | 0,04362 |
| arm_Ca_s0 | 80 reales + 100 sim con looks, semilla 0 | no ejecutado | 4 | 7 | 0,04370 |
| arm_Ca_s1 | igual, semilla 1 | no ejecutado | 8 | 3 | 0,04395 |
| arm_R3_sim_plain | 250 sim planos, 5k pasos | no ejecutado | pendiente | pendiente | 0,18940 |
| arm_R3_sim | 500 sim, 5k pasos | no ejecutado | pendiente | pendiente | 0,19560 |
| arm_R3_real_sim_50 | 80 reales + 500 sim (50/50) | no ejecutado | pendiente | pendiente | 0,04370 |
| arm_R3_real_sim_80 | 80 reales + 500 sim (20/80) | no ejecutado | pendiente | pendiente | 0,04520 |
| arm_R4_sim | 720 sim, 5k pasos | no ejecutado | pendiente | pendiente | 0,19680 |
| arm_R4_real_sim_50 | 80 reales + 720 sim (50/50) | no ejecutado | pendiente | pendiente | 0,04330 |
| arm_R4_real_sim_80 | 80 reales + 720 sim (20/80) | no ejecutado | pendiente | pendiente | 0,04590 |
| arm_R4_real_sim_80_10k | 80 reales + 720 sim (20/80), 10k pasos | no ejecutado | pendiente | pendiente | 0,04350 |

El autor advierte que con 24 arranques una diferencia de unos 6 entre dos modelos puede deberse al azar; los resultados por arranque no se almacenan en el repositorio. Las tablas completas, intervalos de confianza emparejados y comprobaciones de semilla de ruido están en `offline_results_AE/RESULTS_AE.md` y `offline_results_v35/RESULTS_v35.md`.

## Requisitos de hardware

- Cada checkpoint LeRobot de inferencia ocupa 16,6 GB en float32; el repositorio completo ocupa 298,4 GB, por lo que el almacenamiento en disco es el primer cuello de botella.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (16,6 GB) se requiere al menos una GPU con más de 16 GB de memoria para cargar un brazo en float32, y previsiblemente menos con bf16.
- GPU recomendadas: no disponibles en la información del repositorio; el autor menciona que las evaluaciones en bucle cerrado se ejecutaron en su estación de trabajo con Isaac Sim.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue: checkpoints nativos de LeRobot 0.6.1 (config, pesos, pre/post-procesadores, `selection.json`, `train_config.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponibles; la salida es un chunk de 50×20 a 20 Hz.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de referencia interno es el modelo base `lerobot/pi05_base` (commit `22c30e5b`), del que derivan todos los brazos por fine-tuning completo. Los brazos del propio repositorio funcionan como comparativa controlada entre sí (real frente a simulado, plano frente a looks, distintas mezclas y semillas), con los resultados de la tabla anterior.

## Limitaciones y advertencias

- Tarea única: todos los brazos están especializados en "Place the book on the upper/lower shelf" sobre el Galaxea R1 Pro; no son modelos generales.
- Licencia no disponible: no se indica licencia en el repositorio, por lo que el uso comercial queda sin autorización explícita.
- Sesgo de evaluación: los 24 arranques de prueba incluyen 23 de grabaciones reales de entrenamiento y 1 de validación, y el autor reconoce que una diferencia de ~6 éxitos puede ser azar con esa muestra.
- Brecha offline/online: el error articular bajo no garantiza éxito en bucle cerrado (arm_A y arm_B empatan en error y difieren en 0 frente a 13 éxitos).
- Los brazos solo simulados (D, E, D'p, D'a) tienen error articular real de ~0,19-0,20 rad, casi cinco veces mayor que los mixtos (~0,043 rad), y su transferencia a hardware real no está demostrada.
- Resultados en bucle cerrado medidos en Isaac Sim, no en el robot físico; el éxito sim-to-real no está verificado en la información disponible.
- Instrucciones solo en inglés y limitadas a dos variantes de frase.
- No se incluyen checkpoints duplicados, estado del optimizador, grabaciones crudas, cachés ni logs de W&B, lo que limita la reproducibilidad completa del entrenamiento.
- El repositorio pesa 298,4 GB y el autor recomienda fijar una revisión concreta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/mhrddmmz/r1pro-book-shelf-pi05
- Modelo base: `lerobot/pi05_base` (commit `22c30e5b`)
- Dataset de simulaciones: `Roboresearch/r1pro-sim-demonstrations` (commit `81e6bcb`), carpeta `book_to_shelf_v35_looks_200`
- Informes internos del repositorio: `offline_results_AE/RESULTS_AE.md`, `offline_results_v35/RESULTS_v35.md`, `offline_results_AE/REPORT_CDE.md`, `offline_results_v35/REPORT_V35.md`, `offline_results/REPORT.md`, `MODEL_INDEX.md`, `HANDOFF_V35.md`
