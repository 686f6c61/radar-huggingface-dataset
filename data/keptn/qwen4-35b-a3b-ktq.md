# keptn/qwen4-35b-a3b-ktq

## Resumen
Qwen4-35B-A3B KTQ es un conjunto de contenedores cuantizados de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario keptn bajo licencia Apache 2.0. Se trata de una cuantización de tipo KTQ-v1 (Knapsack Trellis Quant) en formato EXL3-V3 con asignación de precisión por capas mediante programación dinámica (algoritmo de knapsack), pensada para ejecutarse con el motor Radiance (2.9.0+) y el plugin radiance-ktq.

La arquitectura subyacente es un modelo MoE multimodal de 35.000 millones de parámetros totales con 3.000 millones activos, que conserva íntegras en BF16 las torres de visión y vídeo. El repositorio ofrece 15 variantes con distintos compromisos de tamaño y fidelidad, desde 29,92 GiB (apta para una GPU de 24 GB) hasta 69,32 GiB (trunk y PLE en BF16). Incluye cabezales de decodificación especulativa (MTP nativo y DFlash2) y configuración para GPU AMD ROCm/RDNA4.

Es relevante porque permite desplegar el modelo base cuantizado con pérdidas medidas y controladas: la variante recomendada para 32 GB de VRAM logra un 95,38 % de Top-1 respecto a BF16 y un KLD medio de 0,01540 en el conjunto eval160_v2, manteniendo soporte multimodular y de razonamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer) con capas GDN (recurrent state update referenciado), torres de vision y video en BF16 |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | 3B (según el identificador A3B) |
| Longitud de contexto | Hasta 1M según config TP2; 256k en 1x32 GB con vision-tower-placement: ram |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`), BF16lite, i8 PLE, BF16 trunk, BF16 PLE, w4nlple |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance, librería radiance) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal con 35B de parámetros totales y 3B activos. Sobre él, keptn aplica cuantización KTQ-v1 de precisión mixta usando una asignación por capas de tipo knapsack DP (`c1-blend50`), con proyecciones `down_proj > gate_up` asimétricas por capa, PLE en `i8` por fila (salvo variantes específicas) y torres de visión y vídeo mantenidas en BF16 sin pérdida. Las capas recurrentes GDN aparecen referenciadas en los flags de estado (`state-cache-dtype`), indicando un componente híbrido con estados recurrentes.

No se detallan datos de entrenamiento del modelo base (volumen de tokens, composición del dataset, RLHF/DPO) en la información disponible. Las innovaciones destacables de esta distribución son la decodificación especulativa integrada mediante dos alternativas (cabezal MTP nativo actualizado `1207` con `k=6`, y drafter DFlash2 `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` con `n=7`), la cuantización de la comunicación entre ranks TP (`wht6`), el flag `RADIANCE_HC_QUANT_E4M3` y la gestión de colocación de memoria (embedding/vision tower en VRAM o RAM).

## Capacidades
- Generación de texto y razonamiento, con soporte de modo pensamiento (thinking on/off verificado en los gates de release).
- Capacidades multimodales: visión con imágenes y vídeo multifotograma (torres en BF16 conservadas).
- Tool calling y function calling (verificado en los gates de release).
- Agentes y razonamiento multietapa.
- Recuperación en contexto largo: prueba needle retrieval de 34,5k al 10/50/90 % superada.
- Decodificación especulativa con MTP nativo o DFlash2, según edición.
- Soporte de KV cache cuantizado en i8 y estado recurrente GDN en f32/f16.
- Multilingüismo: no disponible.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio (hasta 1M en TP2) gracias a su ventana de contexto, manteniendo capacidades de tool calling para consultar sistemas internos.
- Generación de código en producción: con tool calling y razonamiento multietapa, puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código, ejecutando sobre 1x o 2x GPU R9700.
- Análisis de imágenes y vídeo en local: las torres de visión y vídeo en BF16 permiten inspeccionar imágenes y vídeo multifotograma sin enviar datos a la nube, usando 32 GB de VRAM con la torre de visión en RAM.
- Asistente RAG sobre documentación extensa: los 256k–1M tokens de contexto soportan recuperación sobre manuales o bases documentales largas, con KV cache i8 para reducir memoria.
- Servicio con decodificación especulativa de alta tasa: las ediciones `-mtp` y `-dflash2` permiten hasta 404,5 t/s combinados en TP2 con 300 W, adecuadas para servidores de inferencia con concurrencia moderada.
- Evaluación y experimentación en hardware AMD: pensado para ROCm/RDNA4, permite probar cuantizaciones agresivas con métricas de fidelidad (KLD y Top-1 frente a BF16) antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas internas de fidelidad y velocidad:

| Variante | Top-1 vs BF16 (eval160_v2) | KLD medio | Decode (b=1) |
|---|---:|---:|---:|
| `m365-w4nlple` | 93,32 % (-2,33 pp) | 0,03306 | 224,8 t/s (TP1, 230 W) |
| `m575-bf16lite` | 95,38 % (-0,27 pp) | 0,01540 | 198,0 t/s (TP1, 230 W) |
| `m650-bf16lite-i8ple` | 95,48 % (-0,17 pp) | 0,01461 | 266,1 t/s (TP2, 230 W) |
| `m650-bf16trunk-bf16ple` | 95,55 % (-0,10 pp) | 0,01412 | TP2, 64 GB+ RAM |

## Requisitos de hardware
- VRAM mínima: 29,92 GiB para la variante `m365-w4nlple` en una GPU de 24 GB con 16 GB de RAM.
- VRAM estándar: 32 GB para `m575-bf16lite` (TP1, R9700), con `vision-tower-placement: ram` para liberar 852 MiB y alcanzar contexto 256k.
- VRAM alta: 2x32 GB (TP2) para `m650-bf16lite-i8ple` y `m650-bf16trunk-bf16ple`.
- RAM de host: desde ~20,3 GiB (PLE i8) hasta ~39,1 GiB (PLE BF16) según variante.
- GPU objetivo indicadas: AMD Radeon R9700 (ROCm, RDNA4); soporte en GPU NVIDIA no está documentado en la información disponible.
- Despliegues: motor Radiance con plugin radiance-ktq; configuraciones TP1 y TP2 proporcionadas. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 224,8–266,1 t/s en decodificación a b=1; hasta 404,5 t/s combinados en TP2 (300 W) y 991,8 t/s a c=8 en `m464` TP2 300 W con flags afinados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B KTQ (este) | 35B MoE (3B activos) | 256k–1M según config | Apache 2.0 | Contenedores `.rad` en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Apache 2.0 | Pesos originales en HF |
| `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` | 35B MoE (3B activos) | no disponible | no disponible en la información | En HF, usado como drafter |

La principal diferencia frente al modelo base es la reducción de tamaño (de BF16 completo a 29,92–69,32 GiB) a cambio de una pérdida de 0,10 a 2,33 puntos porcentuales en Top-1. El modelo DFlash2 se emplea como cabezal drafter para decodificación especulativa. No hay datos de otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias
- La cuantización introduce degradación medible: la variante de 24 GB pierde 2,33 puntos porcentuales de Top-1 y presenta KLD medio de 0,03306, frente a 0,01412 en la variante BF16.
- Los benchmarks propios (eval160_v2) no están acompañados de resultados MMLU, HumanEval ni GSM8K, lo que limita la comparación con otros modelos.
- Requiere el motor Radiance 2.9.0+ y el plugin radiance-ktq; no funciona con runtimes estándar como llama.cpp o vLLM sin adaptación.
- El soporte está orientado a ROCm/RDNA4 y configuración TP; el comportamiento en GPU NVIDIA no está documentado.
- Algunas configuraciones son lossy: `state-cache-dtype: f16` reduce precisión frente a f32; `RADIANCE_HC_QUANT_E4M3=1` añade 0,00078 nats de KLD.
- Idiomas soportados no disponibles, por lo que el soporte multilingüe no está verificado.
- Riesgo de alucinación no cuantificado en la información disponible.
- El tamaño total del repositorio (1585,5 GB) exige espacio de disco considerable y gestión cuidadosa de variantes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Config TP2 pérdida por defecto: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2.yaml
- Config TP2 máxima velocidad: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2-fast.yaml
- Config TP1 32 GiB: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp1.yaml
- Drafter DFlash2: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
