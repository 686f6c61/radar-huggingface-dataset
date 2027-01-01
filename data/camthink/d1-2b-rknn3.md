# CamThink/d1-2B-RKNN3

## Resumen

d1-2B-RKNN3 es la conversion a formato RKNN3 del modelo multimodal LiquidAI/d1-2B, realizada por CamThink con el toolkit `rknn3-toolkit 1.2.0`. El objetivo es ejecutar un modelo de 2.000 millones de parametros (texto y vision) sobre las NPU de Rockchip RK1828 (coprocesador de 8 nucleos conectado por PCIe) y RK3572 (nucleo nativo en `/dev/rknpu3`), dentro del stack `neomind-rkllm-server`.

La version recomendada (servidor v0.5.9 o superior) elimina del grafo NPU la operacion `GatherElements`, que consumia 588,95 ms (91,2 % del tiempo de Core 0) en RK1828, y la sustituye por un troceado de `slot_indices` en CPU. El resultado son ganancias de 4x a 11,6x en latencia, con buckets dinamicos de contexto `[128, 256, 512]` y vision cuantizada a W4A16 con rejilla 16x16.

Es relevante porque demuestra que un modelo de decision multimodal de 2B puede ejecutarse en hardware embebido de bajo consumo con latencias de decenas de milisegundos por consulta en RK1828, compitiendo en el mismo dispositivo con otro modelo de 1,7B residente de forma simultanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), base LiquidAI/d1-2B; exportado a RKNN3 |
| Parametros totales | 2B (segun base LiquidAI/d1-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens (buckets `S ∈ {128, 256, 512}`) |
| Tipos de cuantizacion | W4A16 (texto y vision 16x16); version legacy con vision W8A16 24x24 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (campo `license: other` con `license_name: lfm-open-1.0`) |
| Formato de pesos | RKNN3 (`.rknn`/companion assets). Artefactos: `d1-2B-text-mb512-*-w4a16.*`, `d1-2B-vision-16x16-*-w4a16.*`, `d1-2B.embed.bin`, `d1-2B-s512-rope.safetensors`, `tokenizer.json`, `calibration.json` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, modelo multimodal de 2B orientado a toma de decisiones ("decision-making") con etiquetas `lfm3_vl`, `multimodal` y `systemone`. CamThink no ha realizado un reentrenamiento completo, sino una finetune/conversion (`base_model:finetune:LiquidAI/d1-2B`) para exportar los grafos de inferencia a RKNN3.

Tecnicamente, la exportacion recomendada (v0.5.9+) usa un grafo de texto con 7 entradas, sin `GatherElements` en NPU, y multi-bucket dinamico `[128, 256, 512]` con `HIDDEN=2048`. Las entradas incluyen `inputs_embeds [1, S, 2048]` (float16), `full_attn_mask [1, 1, S, S]` y `sliding_attn_mask [1, 1, S, S]` (ambos en NCHW, float16). La vision se cuantiza a W4A16 con rejilla 16x16 (256x256 mapeado a 64 tokens visuales), reduciendo los pesos de vision un 47 % (-93 MB) y acelerando la ejecucion NPU de vision 1,29x en RK1828 y 1,57x en RK3572.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto + imagen).
- Comprension visual: procesamiento de imagenes 256x256 mapeadas a 64 tokens visuales.
- Toma de decisiones estructuradas y salidas numericas precisas (por ejemplo, `fire_risk: 0.9150`, `action=emergency`, `days=7.0`).
- Deteccion/regresion de cajas sobre imagen (`boxes`, con valores top/bottom/left/right e IoU ~0,88-0,90 frente a PyTorch).
- Soporte de consultas multi-turno empaquetadas (2-5 preguntas por bucket S=256).
- Cache de vision (warm) para reutilizar embeddings de imagen entre consultas.
- Razonamiento multi-idioma parcial: aparecen casos `S1_en_*` (ingles) y `S3_zh_iot_fire` (chino), aunque los idiomas oficiales no estan declarados.
- Ejecucion en co-residencia con otro modelo (`Spark-X2.6-1.7B 64K`) en el mismo dispositivo.
- No se menciona soporte de tool calling / function calling ni modo thinking.

## Casos de uso

- Inspeccion visual en borde con NPU: clasificacion y regresion de cajas sobre imagenes capturadas por camara en dispositivos Rockchip RK1828, con latencia de ~136 ms en caliente (cache de vision).
- Deteccion de riesgo en IoT industrial: el modelo produce probabilidades (`fire_risk ~0.915`) y acciones (`emergency`) sobre datos de sensores y texto, adecuado para alertas embebidas.
- Asistente multimodal en kiosco o panel: 2-5 preguntas empaquetadas en un bucket S=256 con ~117 ms totales en RK1828, valido para interacciones cortas guiadas.
- Extraccion numerica y primitivas externas: calculos exactos como `days=7.0` para extraer campos estructurados de consultas de negocio.
- Robotica ligera y automatizacion: toma de decisiones a partir de imagen + texto en un dispositivo con 260 MB de DDR libre al convivir con otro modelo de 1,7B.
- Coprocesamiento multimodal junto a un LLM mayor: usar d1-2B como modulo de percepcion/decision y delegar la generacion general a Spark-X2.6-1.7B en el mismo equipo.

## Benchmarks y rendimiento

Rendimiento medido (extracto de la model card, `mb512` sin gather + vision 16x16 W4A16):

| Escenario | RK1828 v0.5.8 | RK1828 v0.5.9 | Speedup | RK3572 v0.5.8 | RK3572 v0.5.9 | Speedup |
|---|---:|---:|---:|---:|---:|---:|
| S1_en_1q_noul (`S=128`, 41 tok) | 674,0 ms | 62,1 ms | 10,9x | ~1.145 ms | 234,5 ms | 4,9x |
| S2_en_3q_packed (`S=256`, 132 tok) | ~730 ms | 117,0 ms | 6,2x | ~3.114 ms | 502,4 ms | 6,2x |
| S5_long_512 (`S=512`, 397 tok, 4Q) | ~820 ms | 243,9 ms | 3,4x | ~3.100 ms | 1.022,0 ms | 3,0x |
| bus.jpg 4Q cold (`S=256`, 64 vis tok) | 935,8 ms | 221,2 ms | 4,2x | 3.675 ms | 614,3 ms | 6,0x |
| bus.jpg 4Q warm | 719,8-848,8 ms | 136,5 ms | 5,3-6,2x | 3.152 ms | 520,5 ms | 6,1x |
| bus.jpg boxes(max=3) warm | 872,2 ms | 152,8 ms | 5,7x | 2.994 ms | 543,8 ms | 5,5x |

Otros datos: pico de RAM de host en RK3572 de 1.208 MB (`VmHWM`, -107 MB frente a v0.5.8); 260,35 MB de DDR libre en RK1828 junto a Spark-X2.6-1.7B 64K; Spark-1.7B responde "OK\n\n2 + 2 = 4" a 185,96 ms y 108,3 tok/s antes de ejecutar d1, y "Paris" a 84,88 ms despues.

Equivalencia numerica: la variante sin gather en RK1828 coincide bit a bit con la version con gather sobre `bus_box` (top 0,323; bottom 0,723; left 0,197; right 0,800; IoU 0,87993 frente a PyTorch, frente a 0,89713 en RK3572). Los casos `S3_zh_iot_fire` y `S4_ext_primitives` coinciden entre RK1828 y RK3572 dentro de 0,0005.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Rockchip RK1828 (coprocesador de 8 nucleos por PCIe `0001:11:00.0`) o RK3572 (1 nucleo nativo en `/dev/rknpu3`, sin coprocesador).
- No se ha indicado VRAM porque el modelo se ejecuta sobre NPU con DDR; en RK3572 el pico de RAM de host es de 1.208 MB (`VmHWM`).
- Co-residencia validada en RK1828 con 260,35 MB de DDR libre junto a Spark-X2.6-1.7B 64K.
- No cabe en GPU de consumo (A100, RTX 4090, etc.) porque el formato de pesos es RKNN3 especifico de NPU Rockchip; no hay variante GGUF ni safetensors estandar para GPU.
- Despliegue: `neomind-rkllm-server` v0.5.9+ (recomendado) o v0.5.8 (legacy). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: RK1828 ~62 ms por 1 pregunta (S=128), ~34 ms/pregunta en caliente a 4Q, 243,9 ms para S=512; RK3572 ~234,5 ms por 1 pregunta y 1.022 ms para S=512.
- Throughput de texto: ~24,5 tok/s aproximados en RK1828 (41 tokens en 62,1 ms) y ~13 tok/s en RK3572 (41 tokens en 234,5 ms), calculados a partir de las latencias publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/target | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CamThink/d1-2B-RKNN3 | 2B | 512 | RKNN3 (RK1828/RK3572) | lfm-open-1.0 | Hugging Face, 103 descargas |
| LiquidAI/d1-2B | 2B | no disponible | Original (GPU) | no disponible en la informacion | Hugging Face (base del anterior) |
| Spark-X2.6-1.7B 64K | 1,7B | 64K | npu compatible RK1828 (co-reside) | no disponible en la informacion | Co-residencia medida en la model card |

No se proporcionan datos de otros modelos comparables de la misma categoria (decision multimodal en NPU Rockchip).

## Limitaciones y advertencias

- Contexto maximo de 512 tokens; no adecuado para documentos largos ni conversaciones largas.
- Solo ejecutable en NPU Rockchip RK1828 y RK3572 con el servidor `neomind-rkllm-server`; no hay exportacion a GPU de consumo ni a otros backends.
- Licencia `lfm-open-1.0` con `license: other`: revisar el fichero `LICENSE` antes de uso comercial, porque sus condiciones pueden restringir redistribucion o ciertos usos.
- La model card no describe sesgos, tasas de alucinacion ni calidad en idiomas distintos del ingles y chino.
- La precision numerica de algunas regresiones depende del chip (IoU 0,87993 en RK1828 frente a 0,89713 en RK3572) y de la cuantizacion W4A16, lo que limita el uso donde se requiera precision subporcentual.
- La vision 16x16 trabaja a 256x256, por lo que la resolucion efectiva es baja para objetos pequenos.
- Requiere `rknn3-toolkit 1.2.0` y, para rendimiento optimo, v0.5.9+; la version legacy v0.5.8 tiene latencias hasta 11,6x peores.
- Repo de 4,7 GB; contiene varios conjuntos alternativos que conviene descargar de forma selectiva por chip.
- Riesgo de alucinacion y comportamiento fuera de dominio no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/CamThink/d1-2B-RKNN3
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Tag de sistema: `systemone`, `neomind`, `rknn3-toolkit 1.2.0` (sin URL directa en la informacion)
- No se han proporcionado enlaces a papers, blogs, repositorios ni demos adicionales.
