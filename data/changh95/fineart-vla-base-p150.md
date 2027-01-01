# changh95/fineart-vla-base-p150

## Resumen

Fineart-vla-base-p150 es un paquete de despliegue en formato megakernel persistente para el modelo FineART-VLA (un VLA jerárquico bimanual construido sobre PaliGemma-3B), preparado para ejecutarse en un único chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`, con rejilla Tensix escalable de 11×10). Lo publica el usuario `changh95` sobre el modelo base `lerobot/FineART-VLA-subtask-midtrained` y combina en un solo dispositivo un planificador de subtareas autorregresivo (System 2) y una política de acción bimanual continua (System 1).

La relevancia del paquete es de infraestructura: demuestra la inferencia completa de un VLA de robótica con tres cámaras ALOHA, prefijo PaliGemma y un experto de acción de 18 capas con flow matching en un chip sin GPU, con latencias de 44,82 ms por paso de acción (`N=10`, 50×14 acciones bimanuales) y 6,10 ms por token en la decodificación de subtareas sobre un vocabulario de 257.152 tokens. Todo el sistema se ejecuta como cuatro etapas persistentes `ttnn.generic_op` en un megakernel con anillos de 5 RISC.

El modelo resuelve el problema de llevar un VLA de manipulación robótica bimanual a hardware de inferencia dedicado con latencias deterministas y sin recaptura de traza al variar el número de pasos Euler (1..16), lo que lo hace adecuado para control en bucle abierto evaluado sobre el dataset real `lerobot/FineART` y para integración en un servicio HTTP local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA jerárquico dual-system: System 2 de planificación de subtareas autoregresiva sobre PaliGemma-3B (transformer, 18 capas) + System 1 de política bimanual con prefijo PaliGemma-3B y experto de acción Flow-Matching de 18 capas (50×14 acciones bimanuales) |
| Parametros totales | No disponible (el paquete no declara el recuento; el backbone es PaliGemma-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; el vocabulario del `lm_head` es de 257.152 tokens y los buckets de prompt compilados son `(32, 64, 128)` |
| Tipos de cuantizacion | `bfp8` con 8 bancos y reparto por anchura (`WIDTH_SHARDED`) en el `lm_head`; no se detallan otras cuantizaciones |
| Idiomas soportados | No disponibles (salida de subtareas en texto; la model card no declara cobertura lingüística) |
| Licencia | Gemma (`https://ai.google.dev/gemma/terms`) |
| Formato de pesos | Paquete OCI `tt-model/fineart-vla-base-p150:18b70887eced` con pesos descargados desde Hugging Face Hub; artefactos de kernel y manifiestos JSON; no se indica formato GGUF ni safetensors |

## Arquitectura y entrenamiento

El paquete implementa dos sistemas sobre un mismo chip Blackhole con rejilla Tensix de 11×10. System 1 ejecuta tres etapas persistentes: `VISION`, que procesa tres cámaras ALOHA (`cam_high`, `cam_left_wrist`, `cam_right_wrist`); `PREFIX`, que construye el prefijo con PaliGemma-3B (reportado en 21,03 ms dentro del preset `c3_l128_s64`); y `FINEART_EXPERT`, un experto de acción de 18 capas con flow matching que produce acciones bimanuales de 50×14 con `N` pasos Euler configurables en tiempo de ejecución entre 1 y 16 sin recaptura de traza. System 2 (`SUBTASK_DECODE`) realiza decodificación greedy autorregresiva sobre el `lm_head` completo de 257.152 tokens en `bfp8`, con prefill de 18 capas y `prefill_bucket=32`.

El entrenamiento no se describe en la información proporcionada: el paquete es un artefacto de compilación y despliegue derivado de `lerobot/FineART-VLA-subtask-midtrained`, y no se detallan tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. La innovación técnica destacable es el megakernel persistente: cuatro etapas `ttnn.generic_op` en un chip, anillos ELF de 5 RISC con tamaños de 87,0 / 81,0 / 78,5 KiB (por debajo de 128 KiB), digest de código de kernel `360c443d762d0d76` y parámetros compilados (`worker_grid`, `num_cameras`, `prompt_buckets`) frente a parámetros en tiempo de ejecución (`num_steps` en `ctrl_buf`).

## Capacidades

- Planificación de subtareas en lenguaje de forma autorregresiva (System 2) con decodificación greedy sobre un vocabulario de 257.152 tokens.
- Política de acción bimanual continua (System 1) con salida de 50×14 y control del número de pasos Euler (1..16).
- Procesamiento conjunto de tres cámaras ALOHA (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) como entrada visual.
- Control jerárquico: System 2 genera la subtarea textual y System 1 ejecuta el seguimiento continuo de acciones.
- Inferencia determinista: la model card reporta determinismo 0,0 en las trazas evaluadas.
- Soporte de servicio HTTP local con endpoints `/health`, `/info` y contrato `/predict` documentado en `SERVING.md`.
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, visión general fuera del pipeline robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación en bucle abierto sobre el dataset real `lerobot/FineART`: el paquete reproduce 384 llamadas a System 1 y 24 llamadas a System 2 sobre episodios bimanuales ALOHA reales, con coincidencia exacta de 255/255 tokens frente a PyTorch FP32, lo que permite validar la fidelidad numérica del port antes de desplegarlo.
- Control de robots bimanuales ALOHA en laboratorio: System 1 entrega acciones 50×14 cada 44,82 ms con `N=10`, una cadencia compatible con bucles de control de decenas de hercios sobre hardware dedicado sin GPU.
- Servicio de inferencia robótica local en el borde: el contenedor OCI expone un servidor FastAPI en el puerto 20000 con arranque en frío y captura de traza en 89,12 s y 54,82 ms de RTT HTTP, adecuado para integrar el VLA en una estación de trabajo con un chip Blackhole.
- Análisis de subtareas para anotación de episodios: System 2 decodifica texto de subtarea a 6,10 ms/token, útil para etiquetar automáticamente segmentos de episodios bimanuales y comparar con anotaciones humanas (22/24 coincidencias exactas palabra por palabra en la evaluación reportada).
- Ajuste del coste computacional en producción: al permitir `num_steps` entre 1 y 16 sin recaptura, se puede reducir la latencia del experto de acción en tareas de menor exigencia dinámica sin recompilar el megakernel.
- Investigación en portabilidad de VLAs a aceleradores no GPU: el paquete sirve como referencia reproducible de compilación de PaliGemma y un experto de flow matching a `ttnn.generic_op` sobre rejilla Tensix 11×10.
- Validación de determinismo y regresión numérica: la combinación de digest de kernel, manifiestos JSON y `smoke_result.json` permite ejecutar pruebas de regresión tras cambios en `tt-metal` o en los pesos.

## Benchmarks y rendimiento

| Modo / preset (3 cámaras ALOHA) | Latencia mediana | p10 | p90 | Notas |
|---|---|---|---|---|
| System 1 `c3_l32_s64` (`N=10`) | 44,82–44,89 ms | 44,75 ms | 45,02 ms | 196,6× frente a CPU FP32 |
| System 1 `c3_l64_s64` (`N=10`) | 44,95 ms | 44,90 ms | 45,15 ms | Traza unificada |
| System 1 `c3_l128_s64` (`N=10`) | 45,06 ms | 44,96 ms | 45,19 ms | `VISION 11,40 / PREFIX 21,03 / EXPERT 13,27 ms` |
| System 2 prefill (`VISION + 18L`) | 44,07 ms | 43,95 ms | 44,29 ms | `prefill_bucket=32` |
| System 2 `SUBTASK_DECODE` (por token) | 6,096 ms/tok | — | — | 437,6 GB/s sobre `lm_head` completo de 257.152 tokens |

| Métrica de fidelidad | Resultado |
|---|---|
| Precisión de texto de subtarea (System 2) | 24/24 exactas |
| Coincidencia exacta de tokens (System 2) | 255/255 (100,0 %) frente a PyTorch FP32 |
| Coincidencia palabra a palabra con GT humano | 22/24 |
| Correlación de acciones (`PCC_14`) | 0,999654 |
| MAE frente a 14-DoF GT | 0,0523 rad |
| Determinismo | 0,0 |
| Aceleración System 1 (`N=10`) | 196,6× frente a CPU FP32 (8.808,6 ms) |
| Aceleración System 2 decode | 113,0× frente a CPU FP32 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores corresponden a la evaluación robótica y de rendimiento del propio paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el paquete requiere un chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`) con rejilla Tensix de 11×10. No se indica memoria on-chip ni DRAM necesaria.
- GPU recomendadas: no aplica; el artefacto está compilado para `ttnn`/`tt-metal` sobre Blackhole y no se documenta despliegue en GPU.
- Compatibilidad con GPU de consumo: no disponible; el sistema no está pensado para GPU.
- Opciones de despliegue: contenedor OCI `tt-model/fineart-vla-base-p150:18b70887eced` con `docker run` sobre `/dev/tenstorrent/0`, o servidor FastAPI directo mediante `tt_lerobot.megakernel.fineart_vla.server:app`; también `tt-model serve changh95/fineart-vla-base-p150` a través de `tt-model-manager`.
- Requisitos de entorno: `--ipc host`, montaje de `/dev/hugepages-1G`, volúmenes de caché de Hugging Face y `tt-metal`, y variables `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`, `PI05_DISPATCH=tensix` y `HF_MODEL`.
- Latencia y throughput: 44,82 ms medianos por paso de System 1 con `N=10` (196,6× frente a CPU FP32); 6,096 ms/token en System 2 a 437,6 GB/s; prefill de System 2 en 44,07 ms; arranque en frío más captura de traza en 89,12 s y 54,82 ms de RTT HTTP.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fineart-vla-base-p150 (este paquete) | VLA jerárquico bimanual sobre PaliGemma-3B, port a Blackhole | No disponible (backbone 3B) | No disponible; buckets de prompt 32/64/128 | 44,82 ms System 1 `N=10`; 6,096 ms/tok System 2; PCC 0,999654 | Gemma | Hugging Face + OCI + repo `tt-lerobot` |
| `lerobot/FineART-VLA-subtask-midtrained` | VLA jerárquico bimanual sobre PaliGemma-3B, referencia PyTorch | No disponible (backbone 3B) | No disponible; mismo esquema de buckets | Referencia FP32 en CPU: 8.808,6 ms para System 1; precisión de referencia en System 2 | No disponible en la información | Hugging Face (`lerobot`) |
| Otros VLA de la familia PaliGemma (p. ej. Pi0/OpenVLA) | Políticas robóticas de visión-lenguaje-acción | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

La única comparación con datos numéricos disponible es frente al propio modelo base en PyTorch FP32, con aceleraciones de 196,6× en System 1 y 113,0× en System 2 y fidelidad casi exacta en las salidas.

## Limitaciones y advertencias

- La evaluación reportada es en bucle abierto sobre el dataset real `lerobot/FineART`, no en bucle cerrado en simulación ni en robot físico; el rendimiento en control cerrado no está verificado en la información disponible.
- El artefacto solo está compilado para Tenstorrent Blackhole con rejilla Tensix 11×10 y tres cámaras ALOHA; cambiar el número de cámaras o la rejilla exige recompilación.
- La licencia Gemma impone sus términos de uso (incluidas condiciones y restricciones de uso comercial y de redistribución); es obligatorio revisar `https://ai.google.dev/gemma/terms` antes de desplegar en producción.
- No se declaran idiomas soportados ni cobertura multilingüe; la salida textual se limita a subtareas de planificación y no hay garantías de generalización lingüística.
- No se documentan sesgos conocidos del modelo, pero al derivar de PaliGemma-3B y de datos de manipulación robótica cabe esperar sesgos heredados del backbone y del dataset de entrenamiento; no hay información específica disponible.
- Riesgo de alucinación en la generación de subtareas: la decodificación greedy puede producir etiquetas plausibles pero incorrectas cuando la escena se aparta de la distribución de entrenamiento; la model card solo reporta 22/24 coincidencias exactas con el GT humano en la evaluación realizada.
- El paquete incluye `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0` y requiere páginas enormes de 1 GiB (`/dev/hugepages-1G`) y `--ipc host`, lo que restringe el entorno de despliegue.
- No se especifican requisitos de memoria, número de parámetros totales ni formato de pesos, lo que dificulta dimensionar despliegues fuera del entorno documentado.
- El contenedor está fijado a un digest concreto (`18b70887eced`) y a un digest de kernel (`360c443d762d0d76`); cualquier actualización de `tt-metal` o de pesos puede invalidar la traza capturada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/fineart-vla-base-p150
- Modelo base: https://huggingface.co/lerobot/FineART-VLA-subtask-midtrained
- Dataset de evaluación: https://huggingface.co/datasets/lerobot/FineART
- Paper: https://arxiv.org/abs/2609.36416
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Demo (vídeo): https://huggingface.co/changh95/fineart-vla-base-p150/resolve/main/demo/fineart_vla_benchmark.mp4
- Póster de la demo: https://huggingface.co/changh95/fineart-vla-base-p150/resolve/main/demo/fineart_vla_benchmark_poster.png
