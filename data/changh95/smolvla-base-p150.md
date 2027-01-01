# changh95/smolvla-base-p150

## Resumen

`smolvla-base-p150` es un paquete de inferencia para el modelo de visión-lenguaje-acción (VLA) SmolVLA, desarrollado originalmente por Hugging Face (`lerobot/smolvla_base`) y portado por el usuario `changh95` como megakernel persistente modular para el acelerador Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`, con grilla Tensix escalable de 11×10). El objetivo es ejecutar la política robótica completa en un único chip con latencias de bucle cerrado entre 10,6 y 15,4 ms (65-95 Hz), sin GPU.

El paquete descompone la política SmolVLA en tres etapas persistentes de `ttnn.generic_op` reproducidas desde trazas Metal selladas: codificador visual SigLIP-768 de 12 capas (`SMOL_VISION`), backbone de lenguaje SmolVLM2 Llama de 16 capas con H=960 (`SMOL_PREFIX`) y el expert de acción de 16 capas con profundidad continua 4 (`SMOL_EXPERT`). La arquitectura base combina un transformer de visión, un modelo de lenguaje compacto y un experto de acciones entrenado con flow matching, tal como se describe en el paper arXiv:2506.01844.

Es relevante ahora porque demuestra que políticas robóticas modernas de tamaño "small" (repo de 1,0 GB) pueden desplegarse sobre hardware de inferencia de bajo consumo de Tenstorrent con más de 90 Hz de frecuencia de control en simuladores estándar (LIBERO, Meta-World, RoboCasa, RoboTwin 2.0, ALOHA), con paridad numérica frente a FP32 (PCC ≥ 0,9997).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM robótica (VLA): SigLIP-768 12L (visión) + SmolVLM2 Llama 16L (lenguaje, H=960, H_Q=15, H_KV=5, HD=64) + Action Expert 16L con flow matching, compilada como 3 etapas persistentes `ttnn.generic_op` sobre Blackhole |
| Parametros totales | No disponible (el modelo base `lerobot/smolvla_base` no detalla el recuento en la información; repo de 1,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bank `bfp8` en hardware (Tensix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de megakernel compilado para Tenstorrent (`ttnn`/`tt-metal`, kernel source digest `e94fccfeb5081e42`); pesos de referencia descargados en runtime desde `lerobot/smolvla_base` |

## Arquitectura y entrenamiento

La política SmolVLA (paper arXiv:2506.01844) sigue el paradigma VLA: codifica observaciones visuales con un encoder SigLIP de 768 dimensiones y 12 capas (entrada 512×512, 8 bancos bfp8, FlashAttention con bloqueo ROW_MOP de 4 filas, pixel-shuffle 4×4 y conector lineal, 5,49 ms con 2 cámaras); proyecta el estado del robot y las instrucciones de lenguaje en un backbone SmolVLM2 tipo Llama de 16 capas (H=960, 15 cabezas de consulta y 5 de clave/valor, head dim 64, 1,81 ms); y genera futuras acciones con un Action Expert de 16 capas entrenado por flow matching (depth-4 continuo con `trid`, sin barreras globales, 4,18 ms con N=10, ancho de banda de 307,8 GB/s). La etapa de acción usa un `ctrl_buf` de 64 B en DRAM para ejecutar N=1..16 sin recaptura.

El puerto de `changh95` no reentrena el modelo: reutiliza el checkpoint base `lerobot/smolvla_base` y las versiones finas por benchmark (`smolvla_robotwin`, `smolvla_robocasa`, `smolvla_metaworld`, `smolvla_libero`, `smolvla_aloha_sim`). La innovación técnica es de sistema: megakernel persistente con tres fases reproducidas desde trazas Metal, decodificación por lotes en el encoder visual y ejecución continua del experto de acciones sin sincronización global. No se documentan en la información disponible los datos de entrenamiento originales (número de tokens, composición, uso de RLHF/DPO).

## Capacidades

- Política de visión-lenguaje-acción para robótica de manipulación: recibe imágenes de cámara, estado del robot e instrucción textual y produce acciones de control continuas.
- Generación de acciones por flow matching (multi-paso o reducido a N=1..16).
- Soporte de entrada multi-cámara (entorno de 2 cámaras y 3 cámaras en los demos).
- Ejecución bucle-cerrado de alta frecuencia: 65-95 Hz según tarea (15,4 ms a 10,6 ms por paso).
- Compatible con múltiples entornos y tareas: tareas bimanuales (RoboTwin, ALOHA), cocina fotorrealista (RoboCasa), manipulación diversa (Meta-World MT50) y LIBERO-Spatial.
- Paridad numérica frente a FP32 verificada vía PCC (≥ 0,9997) en todos los benchmarks mostrados.
- No se documentan capacidades de tool calling, agentes multi-paso ni procesamiento de audio en la información disponible.

## Casos de uso

- Manipulación robótica en investigación con LIBERO-Spatial: el puerto alcanza 18/20 (90 %) con 11,75 ms por paso, útil como baseline reproductible de políticas VLA en un solo chip.
- Control de robots bimanuales en RoboTwin 2.0: 13/16 tareas duales a 58,4× la velocidad de CPU (15,37 ms), adecuado para iteración rápida de algoritmos de manipulación.
- Prototipado en robótica de cocina (RoboCasa365): ejecuta tareas fotorrealistas con 3 cámaras a 64,9 Hz, apto para validar pipelines de percepción sin GPU.
- Evaluación de políticas en Meta-World MT50: 94,6 Hz por paso permite barridos de hiperparámetros en decenas de tareas continuas sin cuello de botella de inferencia.
- Integración en robots físicos de bajo consumo: un único chip Blackhole a 65-95 Hz cubre el bucle de control en tiempo real, evitando servidores GPU.
- Banco de pruebas de cuantización y paridad numérica: la métrica PCC frente a FP32 permite validar portes de modelos VLA a hardware especializado.
- Educación e investigación académica: licencia Apache 2.0 y pesos base accesibles facilitan reproducir experimentos de VLA en laboratorios con hardware Tenstorrent.

## Benchmarks y rendimiento

| Benchmark | Simulador | Checkpoint | Tasa de éxito | Latencia en dispositivo | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| RoboTwin 2.0 (8 tareas dual-arm) | SAPIEN 3 | `lerobot/smolvla_robotwin` | 13/16 (81,3 %) | 15,37 ms (58,4× CPU) | 0,999961 |
| RoboCasa365 (10 tareas de cocina) | MuJoCo EGL | `lerobot/smolvla_robocasa` | 6/20 (30,0 %) | 15,40 ms (64,9 Hz) | 0,999938 |
| Meta-World MT50 (10 tareas) | MuJoCo EGL | `lerobot/smolvla_metaworld` | 12/20 (60,0 %) | 10,58 ms (94,6 Hz) | 0,999758 |
| ALOHA Sim (Bimanual TransferCube) | MuJoCo EGL | `AleksanderWojsz/smolvla_aloha_sim` | 4/30 (4/4 PASS póster) | 10,57 ms (94,6 Hz) | 0,999952 |
| LIBERO-Spatial (10 tareas × 2 eps) | MuJoCo EGL | `lerobot/smolvla_libero` | 18/20 (90,0 %), Wilson CI 95 % [69,9 %, 97,2 %] | 11,75 ms (15,09 ms E2E) | ≥ 0,9999 |

Desglose de etapas (2 cámaras, Tensix): `SMOL_VISION` 5,49 ms; `SMOL_PREFIX` 1,81 ms; `SMOL_EXPERT` 4,18 ms con N=10. Latencia total de reproducción persistente entre 10,6 y 15,4 ms (65-95 Hz). No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`), grilla Tensix escalable de 11×10.
- VRAM: no aplica; utiliza memoria DRAM del acelerador (buffer de control de 64 B en DRAM; ancho de banda medido 307,8 GB/s en el experto de acciones).
- GPU recomendadas: no aplica (el paquete no es un formato de GPU); para ejecución en GPU se usaría el modelo base `lerobot/smolvla_base` con los pesos descargados en runtime.
- Capacidad consumer: el paquete requiere hardware Tenstorrent Blackhole; no está disponible para GPUs de consumo en este formato.
- Despliegue: runtime `tt-metal`/`ttnn` con megakernel persistente y `tt-dit-server`/`tt-model-container` como tags del paquete; sin soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 10,6-15,4 ms por paso (65-95 Hz) según el benchmark; repo de 1,0 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / Tamaño | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smolvla-base-p150` (este paquete) | Megakernel VLA para Blackhole | 3 etapas, repo 1,0 GB | 65-95 Hz; PCC ≥ 0,9997; hasta 90 % en LIBERO-Spatial | Apache 2.0 | Tenstorrent Blackhole (p150/p300c) |
| `lerobot/smolvla_base` | VLA SmolVLA en LeRobot (PyTorch) | Mismo modelo base; contexto no disponible | No disponible en la información | Apache 2.0 | GPU/CPU vía LeRobot |
| Otros VLA comparables (p. ej. variantes de SmolVLA finas) | VLA | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable en la información disponible es el checkpoint base `lerobot/smolvla_base`, del que este paquete es un puerto de inferencia. No se han encontrado datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de inferencia especializado: no ejecuta en GPU ni CPU; requiere hardware Tenstorrent Blackhole con `tt-metal`/`ttnn`.
- Los pesos no se empaquetan completos: se descargan en runtime desde `lerobot/smolvla_base`, por lo que la disponibilidad depende del repositorio base.
- Tasas de éxito variables y moderadas en tareas complejas: RoboCasa365 30,0 % (6/20) y ALOHA 4/30; no apto como solución de producción robusta sin ajuste fino por tarea.
- Sesgos y alucinaciones: no se documentan sesgos conocidos; en robótica el riesgo se manifiesta como acciones erróneas o fallos de manipulación, no como alucinación textual.
- Idiomas y contexto: no disponibles en la información; el soporte de instrucciones verbales depende del modelo base.
- Sin resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K); la evaluación es exclusivamente sobre simuladores robóticos.
- Licencia Apache 2.0 permite uso comercial con atribución; verificar las licencias de los checkpoints finos por benchmark (`smolvla_robotwin`, `smolvla_robocasa`, etc.) antes de reutilizarlos.
- La métrica PCC alta garantiza paridad numérica frente a FP32, pero no valida la calidad de la política fuera de los entornos simulados evaluados.
- Sin likes ni descargas registradas (0/0) y con actualización reciente: el soporte comunitario y la madurez del paquete son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/smolvla-base-p150
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper: https://arxiv.org/abs/2506.01844
- Port: https://github.com/changh95/tt-lerobot
- Checkpoint ALOHA: `AleksanderWojsz/smolvla_aloha_sim` (referenciado en la model card)
