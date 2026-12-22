# leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario leventct en Hugging Face, entrenado específicamente para el modelo objetivo nvidia/Nemotron-Labs-Cascade-3-30B-A3B. No es un modelo de generación autónomo, sino un componente que acelera la inferencia del modelo grande prediciendo varios tokens por adelantado que el modelo objetivo verifica después de forma matemáticamente sin pérdida.

Con 528,12 millones de parámetros en formato BF16 (1,01 GB en disco), el borrador emplea una arquitectura de 5 capas con atención GQA de ventana deslizante (32 cabezas de consulta, 2 de clave/valor, head_dim=128, ventana de 2048), convolución dinámica agrupada (k=2, g=16) y un mecanismo de selección con rango 256 y top-k 16 sobre las capas objetivo [20, 27, 34, 43, 49]. Genera bloques de 8 posiciones (7 tokens borrador más 1 de bonificación) con un token de máscara id=18.

Su relevancia radica en que ofrece una aceleración medible y sin degradación de calidad sobre el modelo objetivo: en una RTX 4090 alcanza 319,1 tok/s en BF16 (1,42×) y 353,5 tok/s en EXL3 8,0 bpw (1,57×) frente a una línea base de 225,0-225,4 tok/s, con 4,024 tokens aceptados por ronda en validación held-out sobre 205 prompts de 7 dominios. Es compatible con ExLlamaV3 1.7.5+, TabbyAPI, SGLang y SpecForge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | 5 capas GQA de ventana deslizante (32Q/2KV, head_dim=128, sliding_window=2048, intermediate_size=7168), conv dinámica agrupada (k=2, g=16), selector rank=256 top_k=16, block_size=8, target_layer_ids=[20, 27, 34, 43, 49], mask_token_id=18 |
| Parámetros totales | 528.123.648 (528,12 M) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante de 2048 por capa; depende del modelo objetivo) |
| Tipos de cuantización | BF16 (repo principal); EXL3 8,0 bpw (mul1) como checkpoint complementario |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (BF16); EXL3 para el checkpoint cuantizado |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de 5 capas con atención GQA de ventana deslizante y convolución dinámica agrupada, diseñado como `DFlash2DraftModel` estándar. Predice bloques de 8 posiciones (7 tokens borrador) condicionados por representaciones seleccionadas de 5 capas intermedias del modelo objetivo (20, 27, 34, 43 y 49), mediante un selector de rango 256 y top-k 16. El token de máscara es el id 18.

El entrenamiento se realizó con generación on-policy en BF16 puro: 37.670 prompts deduplicados (78,4 M tokens totales, 49,1 M de finalización) regenerados literalmente sobre nvidia/Nemotron-Labs-Cascade-3-30B-A3B en BF16 con enable_thinking=True, temp=1.0, top_p=0.95 y max_tokens=2048 mediante vLLM. El ajuste empleó Soft-KL online en BF16 durante 3 épocas completas (3.534 pasos, tamaño de lote efectivo 3... [dato truncado en la fuente]). La verificación especulativa es matemáticamente sin pérdida: el modelo objetivo valida cada token borrador contra sus propios logits.

## Capacidades

- Predicción de tokens borrador para decodificación especulativa sobre Nemotron-Labs-Cascade-3-30B-A3B (BF16/FP8 sin cuantizar y checkpoints EXL3 como EXL3-4.50bpw-SC-H8).
- Generación de bloques de 8 posiciones (7 tokens borrador + 1 de bonificación) con modo fijo (`fix:7`) o dinámico (`dyn:7:0.25` a `dyn:7:0.40`).
- Modo dinámico con umbral de confianza (`draft_confidence`) y límite de filas (`draft_max_rows: 16`) para reducir coste de verificación en MoE de 128 expertos.
- Compatibilidad nativa con ExLlamaV3 1.7.5+ / TabbyAPI (incluido rollback CUDA de Mamba-2) y SGLang / SpecForge.
- No es un modelo de chat, razonamiento, código ni visión por sí mismo: hereda esas capacidades del modelo objetivo que acelera.
- Soporte multilingüe: no disponible (depende del modelo objetivo).

## Casos de uso

- Servicio de inferencia de baja latencia en producción: desplegar el borrador junto al objetivo en TabbyAPI con `dynamic_draft: true` y `draft_confidence` entre 0,25 y 0,35 para elevar el throughput de 225 tok/s a 319-353 tok/s en una RTX 4090 sin alterar la distribución de salida.
- Aceleración de cargas de matemáticas y razonamiento: en el dominio `math` el borrador alcanza 468,0 tok/s (2,04×) en EXL3 8,0 bpw, lo que lo hace adecuado para pipelines de resolución simbólica o generación de soluciones paso a paso.
- Generación de código en CI/CD: en `code_instruct` y `code_reasoning` logra 1,61× y 1,74× respectivamente, útil para autocompletado y revisión de código donde la latencia por token es crítica.
- Agentes con tool calling: en el dominio `tools` consigue 393,6 tok/s (1,78×) y en `agentic` con prompts de ~3,5K tokens mantiene 1,47×, adecuado para bucles multi-paso con llamadas a funciones.
- Despliegue en GPU de 24 GB: la variante EXL3 8,0 bpw ocupa solo 0,58 GiB de VRAM (frente a 0,96 GiB en BF16) con aceptación idéntica al 100,00% (6.411/6.411 tokens, RMSE 0,000012), pensada para usuarios de ExLlamaV3/TabbyAPI en RTX 4090.
- Conversación multi-turno en chat: aunque el dominio `chat` es el de menor ganancia (1,32× en EXL3 8,0 bpw), sigue ofreciendo 300,3 tok/s frente a 227,7 tok/s de línea base, suficiente para atención al cliente automatizada.
- Evaluación y benchmarking de decodificación especulativa: el checkpoint sirve como referencia reproducible para medir aceptación por dominio y calibrar umbrales de confianza en SGLang/SpecForge.

## Benchmarks y rendimiento

Evaluación en RTX 4090 sobre 21 prompts held-out (3 por dominio, max_new_tokens=512, greedy, KV Q8 + Mamba-2 FP32). Línea base: 225,0-225,4 tok/s (4,44 ms/tok).

| Checkpoint | Modo | tok/s | Speedup | Tok/Rnd | ms/Rnd | VRAM borrador |
|---|---|---|---|---|---|---|
| BF16 (este repo) | dyn:7:0.40 | 302,2 | 1,34× | 2,90 | 9,59 ms | 0,96 GiB |
| BF16 (este repo) | dyn:7:0.35 | 319,1 | 1,42× | 3,14 | 9,84 ms | 0,96 GiB |
| BF16 (este repo) | fix:7 | 284,1 | 1,26× | 3,51 | 12,36 ms | 0,96 GiB |
| EXL3 8,0 bpw | dyn:7:0.40 | 335,3 | 1,49× | 2,93 | 8,73 ms | 0,58 GiB |
| EXL3 8,0 bpw | dyn:7:0.35 | 347,4 | 1,54× | 3,07 | 8,83 ms | 0,58 GiB |
| EXL3 8,0 bpw | dyn:7:0.25 | 353,5 | 1,57× | 3,28 | 9,27 ms | 0,58 GiB |
| EXL3 8,0 bpw | fix:7 | 315,3 | 1,40× | 3,51 | 11,14 ms | 0,58 GiB |

Rendimiento por dominio (objetivo EXL3 4,50 bpw SC H8):

| Dominio | Base tok/s | BF16 (dyn 0.35) | EXL3 8,0 bpw (dyn 0.25) | Tok/Rnd (0.25 / fix:7) |
|---|---|---|---|---|
| math | 229,3 | 428,4 (1,87×) | 468,0 (2,04×) | 4,89 / 5,05 |
| tools | 221,3 | 366,8 (1,65×) | 393,6 (1,78×) | 4,15 / 4,00 |
| code_reasoning | 226,9 | 349,7 (1,54×) | 395,8 (1,74×) | 3,85 / 3,93 |
| code_instruct | 228,4 | 342,9 (1,52×) | 368,8 (1,61×) | 3,41 / 3,92 |
| agentic (~3,5K prompt) | 172,7 | 234,1 (1,35×) | 253,2 (1,47×) | 3,86 / 4,47 |
| chat | 227,7 | 266,3 (1,17×) | 300,3 (1,32×) | 2,49 / 2,56 |
| stem | 229,2 | 253,9 (1,11×) | 291,5 (1,27×) | 2,42 / 2,71 |

Validación held-out frente al profesor BF16: 4,024 tok/round (3,024/7 tokens borrador aceptados + 1 de bonificación), slot1 = 80,0%, top16 = 80,2%, sobre 205 prompts no vistos de 7 dominios.

## Requisitos de hardware

- VRAM del borrador: 0,96 GiB en BF16 con codebooks de selector fijados en host (ExLlamaV3); 0,58 GiB en EXL3 8,0 bpw. La VRAM total depende del modelo objetivo de 30B-A3B (no incluida en estas cifras).
- GPU recomendada y medida: NVIDIA RTX 4090 (24 GB), donde se obtuvieron todos los benchmarks.
- Cabe en GPU de consumo: sí, el borrador por sí solo ocupa menos de 1 GiB; el despliegue completo depende de que el objetivo Cascade-3-30B-A3B quepa en la memoria disponible.
- Opciones de despliegue: ExLlamaV3 1.7.5+ / TabbyAPI (con rollback CUDA de Mamba-2), SGLang y SpecForge. Conversión BF16 → EXL3 8,0 bpw en ~35 s en RTX 4090 mediante `exllamav3/convert.py -b 8.0 -cb mul1`.
- Latencia y throughput: 9,84 ms/ronda en BF16 (dyn:7:0.35) y 9,27 ms/ronda en EXL3 8,0 bpw (dyn:7:0.25); 319,1 y 353,5 tok/s respectivamente.
- Configuración TabbyAPI recomendada: `draft_mode: model`, `draft_cache_mode: FP16`, `draft_num_tokens: 7`, `dynamic_draft: true`, `draft_confidence: 0.35` (0,25 para EXL3 8,0 bpw), `draft_max_rows: 16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 (BF16) | 528,12 M | no disponible (ventana 2048 por capa) | 319,1 tok/s (1,42×) en RTX 4090 | openmdw-1.1 | Hugging Face, 39 descargas, 2 likes |
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw | no disponible (572 MB, 0,58 GiB VRAM) | no disponible | 353,5 tok/s (1,57×) en RTX 4090 | openmdw-1.1 | Hugging Face (mismo autor) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos (MoE de 128 expertos) | no disponible | modelo objetivo; línea base 225,0-225,4 tok/s con el borrador | no disponible | Hugging Face |

No se dispone de datos de otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador para Nemotron-Labs-Cascade-3-30B-A3B; no genera respuestas válidas por sí solo.
- El repositorio tiene 39 descargas y 2 likes, con creación y actualización el 21 de diciembre de 2026: es un artefacto reciente y poco validado por la comunidad.
- Los idiomas soportados no están declarados; la cobertura lingüística depende íntegramente del modelo objetivo.
- La licencia openmdw-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; las condiciones concretas no se detallan en la información disponible.
- La receta de entrenamiento aparece truncada en la model card ("eff_bs=3..."), por lo que no se puede confirmar el tamaño de lote efectivo completo ni el detalle de la fase de ajuste.
- El rendimiento es sensible al dominio: las ganancias caen a 1,11×-1,32× en `stem` y `chat`, y el modo dinámico requiere calibrar `draft_confidence` (0,25-0,35) para no degradar el throughput en MoE de 128 expertos.
- Las cifras de throughput se midieron únicamente en RTX 4090 con KV Q8 y Mamba-2 FP32; no hay datos para otras GPU.
- La aceptación del 100,00% en EXL3 8,0 bpw (6.411/6.411, RMSE 0,000012) corresponde a la evaluación concreta del autor y no garantiza equivalencia en todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Checkpoint EXL3 8,0 bpw: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-EXL3-8.0bpw
- Checkpoint objetivo EXL3 4,50 bpw SC H8: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.50bpw-SC-H8
- Blog de DFlash2: https://inco.ai/blog/dflash2/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper referenciado en los tags: arxiv:2602.06036
