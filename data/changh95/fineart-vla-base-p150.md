# changh95/fineart-vla-base-p150

## Resumen

fineart-vla-base-p150 es un paquete de megakernel persistente y modular para Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`) que implementa el modelo FineART-VLA, una arquitectura jerárquica de vision-language-action (VLA) con dos sistemas: System 1 (política de acciones basada en PaliGemma-3B más un expert de flow-matching de 18 capas) y System 2 (planificador de subtareas autorregresivo sobre el `lm_head` completo de 257 152 tokens de PaliGemma). Lo publica el usuario `changh95` como puerto de `lerobot/FineART-VLA-subtask-midtrained` sobre el stack `ttnn`/`tt-metal` de Tenstorrent.

El modelo resuelve la inferencia de robótica de extremo a extremo (tres cámaras ALOHA: `cam_high`, `cam_left_wrist`, `cam_right_wrist`) fusionando visión, prefijo multimodal y decodificación de acciones y subtareas en un único megakernel persistente sobre una rejilla escalable de workers `tensix` de 11 × 10. Los pesos no se empaquetan en el repositorio: se descargan en tiempo de ejecución desde el modelo base en Hugging Face.

Es relevante ahora porque demuestra una alternativa de hardware no-GPU (Blackhole) para VLA con latencias y determinismo medidos: 44,89–45,06 ms para System 1 con `N=10`, 44,07 ms de prefill y 6,096 ms por token en la decodificación de subtareas (437,6 GB/s de ancho de banda efectivo de DRAM), con paridad casi exacta frente a la referencia en PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA jerárquica (System 1: PaliGemma-3B + action expert de flow-matching de 18 capas; System 2: decodificación autorregresiva sobre PaliGemma) implementada como megakernel persistente en Tenstorrent Blackhole |
| Parámetros totales | No disponible (el prefijo se describe como PaliGemma-3B; no se detalla el total del conjunto) |
| Parámetros activos | No disponible (no es MoE; se describe un expert de flow-matching de 18 capas) |
| Longitud de contexto | No disponible en tokens, aunque System 2 decodifica sobre un `lm_head` de 257 152 tokens; `prefill_bucket=32` |
| Tipos de cuantización | `bfp8` con 8 bancos en `WIDTH_SHARDED` para el `lm_head`; no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | `gemma` (enlace a los términos de Google en la model card) |
| Formato de pesos | Pesos referenciados en Hugging Face (`lerobot/FineART-VLA-subtask-midtrained`), descargados en runtime; no se empaquetan en este repo |

## Arquitectura y entrenamiento

El modelo es un VLA jerárquico con dos subsistemas ejecutados dentro de un único megakernel persistente de doble sistema (`VISION` + `PREFIX` + `FINEART_EXPERT` + `SUBTASK_DECODE`). System 1, o política de acción, consume las imágenes de las tres cámaras ALOHA, construye un prefijo con PaliGemma-3B y ejecuta un expert de flow-matching de 18 capas para muestrear acciones (`50 × 14`, con `N` configurable entre 1 y 16 sin recaptura en tiempo de ejecución). System 2, o planificador de subtareas, realiza decodificación autorregresiva greedy sobre el `lm_head` completo de PaliGemma (257 152 tokens) y produce la subtarea a ejecutar.

La innovación técnica es el empaquetado en anillos ELF de 5 RISC por debajo de 128 KiB (`VISION/PREFIX` 87,0 KiB, `FINEART_EXPERT` 81,0 KiB, `SUBTASK_DECODE` 78,5 KiB) con digest de kernel `360c443d762d0d76`, lo que permite un grafo persistente sobre la rejilla escalable de workers `tensix` de 11 × 10 en Blackhole. El modelo base se describe como fino-tuneado a partir de `lerobot/FineART-VLA-subtask-midtrained`; la model card no detalla volúmenes de datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Política de acción robótica sobre tres cámaras ALOHA (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Decodificación de subtareas planificadas de forma autorregresiva y greedy sobre el vocabulario completo de 257 152 tokens de PaliGemma.
- Inferencia multi-paso para manipulación de horizonte largo (18 capas de flow-matching, muestreo `N=1..16`).
- Determinismo bit-exacto en System 1 (máxima diferencia 0,0) y paridad casi exacta con la referencia de PyTorch (PCC mínimo de 0,99945 en 14 dimensiones).
- Ejecución persistente sobre hardware Tenstorrent Blackhole sin recarga de kernel entre pasos.
- Capacidad de planificación jerárquica: descomposición en subtareas y generación de acciones por separado.
- No se documentan capacidades de diálogo, tool calling, agentes de texto ni multilingüismo.

## Casos de uso

- Manipulación robótica en laboratorio con brazos ALOHA: el modelo consume las tres cámaras a 44,89–45,06 ms por bloque de `N=10` acciones, lo que permite bucles de control de 20 Hz aproximadamente con muestreo de acciones en un solo chip.
- Estaciones de cocina automática y tareas de montaje de horizonte largo: la jerarquía System 2 (subtareas) + System 1 (acciones) reduce el coste de replanificar cada paso, decodificando sólo cuando se agota la subtarea.
- Servicio de inferencia de política en producción: el repositorio incluye un servidor HTTP con endpoint `/predict` (`code/server/app.py --port 20000`) para integrar el modelo en un middleware de control de robots.
- Prototipado en grupos de investigación sin GPU: el puerto `tt-lerobot` permite evaluar un VLA completo sobre hardware Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`), lo que amplía las opciones de despliegue fuera de CUDA.
- Verificación de reproducción científica: la paridad reportada (100 % de tokens exactos en System 2, PCC de 0,99945 en System 1) facilita comparaciones repetibles entre ejecuciones en Blackhole y en PyTorch.
- Evaluación de megakernels y anillos ELF: sirve como caso de referencia para medir uso de `tensix` y ancho de banda de DRAM (437,6 GB/s efectivos) en tareas de inferencia multimodal.

## Benchmarks y rendimiento

| Modo / preset (3 cámaras ALOHA) | Mediana | p10 | p90 | Notas |
|---|---:|---:|---:|---|
| System 1 `c3_l32_s64` (`N=10`) | 44,89 ms | 44,75 ms | 45,02 ms | Traza unificada |
| System 1 `c3_l64_s64` (`N=10`) | 44,95 ms | 44,90 ms | 45,15 ms | Traza unificada |
| System 1 `c3_l128_s64` (`N=10`) | 45,06 ms | 44,96 ms | 45,19 ms | `VISION 11,40 / PREFIX 21,03 / EXPERT 13,27 ms` |
| System 2 prefill (`VISION + 18L`) | 44,07 ms | 43,95 ms | 44,29 ms | `prefill_bucket=32` |
| System 2 `SUBTASK_DECODE` (por token) | 6,096 ms/tok | — | — | 437,6 GB/s efectivos; `18L 4,857` + `lm_head 257k 1,239 ms` |

Paridad: PCC mínimo de 0,99945 en 14 dimensiones para System 1 (`N=1/5/10`) con diferencia máxima 0,0; 5 de 5 cadenas de subtareas exactas (50 de 50 tokens, 100,0 %) en System 2 frente a la referencia en PyTorch.

No se han publicado resultados de benchmarks en la información disponible para métricas estándar de texto (MMLU, HumanEval, GSM8K) ni de manipulación (tasas de éxito por tarea).

## Requisitos de hardware

- Hardware objetivo: una única Blackhole de Tenstorrent (`p150`) o QuietBox 2 (`p300c`) con rejilla escalable de workers `tensix` de 11 × 10.
- VRAM/DRAM: los pesos se cargan desde Hugging Face en tiempo de ejecución; no se proporciona la huella de memoria total. El rendimiento de `lm_head` indica 437,6 GB/s de ancho de banda efectivo de DRAM durante la decodificación.
- GPU: no aplica; el paquete no se ejecuta en CUDA según la documentación disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: stack Tenstorrent `ttnn`/`tt-metal`, repositorio `changh95/tt-lerobot`, servidor HTTP `/predict` (`code/server/app.py`) y scripts de entorno `scripts/tt_env.sh 1chip 0`.
- Latencia y throughput: 44,89–45,06 ms por bloque de acciones (`N=10`), 44,07 ms de prefill y 6,096 ms por token en System 2 sobre un chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| fineart-vla-base-p150 | No disponible (prefijo PaliGemma-3B) | No disponible (vocabulario 257 152 tokens) | 45,06 ms por bloque (`N=10`); 6,096 ms/token en subtarea; PCC ≥ 0,99945 | Gemma | Hugging Face (`changh95/fineart-vla-base-p150`) | Megakernel para Blackhole |
| lerobot/FineART-VLA-subtask-midtrained | No disponible | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que deriva este puerto |
| PaliGemma-3B | 3 000 millones aproximados (según descripción del prefijo) | No disponible | No disponible | Gemma | Hugging Face | Componente de prefijo de visión-lenguaje |

No se han documentado comparaciones frente a otros VLA (por ejemplo, políticas basadas en ALOHA) en la información disponible.

## Limitaciones y advertencias

- Dependencia de hardware exclusiva: el paquete está escrito para Tenstorrent Blackhole (`ttnn`/`tt-metal`); no se documenta ejecución en GPU o CPU.
- Los pesos no están incluidos en el repositorio: requieren descarga en runtime desde `lerobot/FineART-VLA-subtask-midtrained`, con la disponibilidad y los términos de ese repositorio.
- Licencia Gemma: cualquier uso comercial queda sujeto a los términos de Google enlazados en la model card; conviene revisarlos antes de producción.
- Repositorio muy reciente y sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia independiente de robustez.
- No se detallan datasets de entrenamiento, sesgos conocidos ni tasas de éxito en tareas de manipulación reales.
- No se documentan idiomas soportados; el modelo es de robótica y no se describe un uso conversacional.
- La decodificación de System 2 es greedy, lo que limita la diversidad de planes de subtareas.
- Riesgo de alucinación no evaluado en la información disponible; el modelo no está orientado a generación de texto abierto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/fineart-vla-base-p150
- Modelo base: https://huggingface.co/lerobot/FineART-VLA-subtask-midtrained
- Puerto LeRobot para Blackhole: https://github.com/changh95/tt-lerobot
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Documentación de servicio y presets (referenciada en la model card): `SERVING.md` y `PERF_PRESETS.md` dentro del repositorio `tt-lerobot`.
