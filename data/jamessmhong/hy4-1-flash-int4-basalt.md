# jamessmhong/Hy4.1-flash-INT4-Basalt

## Resumen
Hy4.1-flash-INT4-Basalt es un pack single-file en formato Basalt (`hy4flash`, v0.11+) derivado directamente de `tencent/Hy4.1-flash-INT4`, un modelo multimodal MoE de la familia Hunyuan. El pack contiene los pesos en stock del modelo original sin modificar (convertidos a Q4_K/Q8_0/F8_E4M3), junto con scripts de conversión reproducibles, un perfil de routing de expertos (`hy41-42x512.prof`) y vectores opcionales de ablación de la dirección de rechazo para desactivar el behave de rechazo en runtime.

La relevancia práctica está en que permite ejecutar un MoE multimodal de gran tamaño (512 expertos × 42 capas, top-16, con encoder de visión ViT de 27 capas y memoria Engram de 4 capas) en configuraciones de consumo dual-GPU con RTX 5070 Ti 16 GB + RTX 3090 Ti 24 GB y expertos en RAM, manteniendo 262K tokens de contexto por slot. El modelo base es de Tencent; este repo lo reempaqueta y añade utilidades opcionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (512 expertos × 42 capas, top-16) con 4-stream Hyper-Connections, Engram memory (4 capas: [1, 11, 21, 31], 660.006.416 filas) y ViT de 27 capas para visión |
| Parametros totales | no disponible (repo: 156,0 GB; pack `.basalt` 145,30 GiB) |
| Parametros activos | no disponible (routing top-16 sobre 512 expertos) |
| Longitud de contexto | 262K × 2 slots (según config de benchmark) |
| Tipos de cuantizacion | Q4_K (expertos), Q8_0 (dense), F8_E4M3_RAW (Engram), BF16 (lm_head y mmproj de visión), F32 (norms, routers, HC) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license-1.0 (other) |
| Formato de pesos | Basalt `.basalt` single-file (v0.11+, `hy4flash`), con mmproj BF16 embebido |

## Arquitectura y entrenamiento
El modelo base `tencent/Hy4.1-flash-INT4` es un MoE multimodal de Tencent con 512 expertos enrutados por capa a lo largo de 42 capas y selección top-16. Incorpora 4 streams de Hyper-Connections, `post_attention_norm` y `post_ffw_norm`, además de una memoria Engram en 4 capas concretas (1, 11, 21 y 31). La visión se resuelve con un ViT de 27 capas que este pack integra como `mmproj` BF16 embebido. El base viene en `compressed-tensors` INT4 simétrico (`group_size=128`) para los expertos y FP8/BF16 para las proyecciones densas.

La conversión a Basalt es sin re-cuantización sustantiva: los expertos INT4 se repackean de forma lossless a Q4_K (verificado en capa 14 experto 0 con `rel_L2=0.00376` y `zero_max=0.0`), los densos FP8/BF16 pasan a Q8_0 manteniendo `lm_head` en BF16, y los norms/routers/HC en F32. El modelo base emplea un drafter especulativo DFly2.1 (`dfly_block_size=8`, `fuse012`, `logit_correction`, `lm_head` FP8 dedicado), pero Basalt v0.11.0 apunta a Hy4.0 DFly2, por lo que este pack se distribuye con `"dfly2": null` y opera con `--spec 0`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto, razonamiento matemático y modo thinking (smoke QA con Math + Thinking).
- Generación de código (verificado con implementación de `is_prime` en Python).
- Tool calling / function calling (verificado con `get_weather`).
- Capacidad multimodal de imagen a texto: el pack incluye `mmproj` ViT BF16; smoke QA con imagen color-split.
- Razonamiento multi-turno con ventana de 262K tokens por slot.
- Multilingüe: QA en coreano verificado junto con inglés; resto de idiomas no disponibles.
- Perfil de routing de expertos (`hy41-42x512.prof`) para planificación de offload.
- Ablación opcional en runtime de la dirección de rechazo (`HY4F_ABLATE`) mediante patch de Basalt v0.11.0, opt-in, con escala recomendada `HY4F_ABLATE_SCALE=0.55` y vector alternativo de muy bajo KLD (`mean_kl=0.056` @ scale 1.0).

## Casos de uso
- Atención al cliente multimodal multi-turno: el modelo puede procesar capturas o fotos enviadas por el usuario (gracias al encoder ViT embebido) y mantener contexto largo con 262K tokens por slot en una única máquina de consumo.
- Asistente de código en IDE o pipeline de revisión: soporta generación de código y tool calling; se puede servir en local con Basalt `v0.11+` y `--kv fp8` sobre dual-GPU.
- Agente de automatización con herramientas externas: el soporte de tool calling y contexto largo permite cadenas multi-paso con consultas a APIs (clima, calendario, etc.) sin perder el hilo histórico.
- Procesamiento de documentos extensos con imágenes: combinación de ventana 262K y visión para analizar informes, manuales o contratos con figuras incrustadas.
- Entorno de investigación sin filtros comerciales: la versión con ablación opcional permite estudiar comportamiento del modelo y evaluación de safety sin reentrenar; útil para laboratorios que analizan refusal behavior.
- Despliegue en estación de trabajo con offload a RAM: la configuración de routing de expertos y el formato single-file facilitan ejecutar un MoE grande en un host con poca VRAM (16 + 24 GB) y 192 GB de RAM.
- Evaluación de rendimiento de inferencia MoE en hardware consumer: el pack sirve de base para reproducir benchmarks (`basalt-bench`) y medir pp/tg con y sin drafter.

## Benchmarks y rendimiento
Rendimiento medido en el repositorio (Threadripper 3970X, 192 GiB RAM, RTX 5070 Ti 16 GB + RTX 3090 Ti 24 GB, `--kv fp8 --vision dynamic --spec 0`):

| Metrica | Valor |
|---|---|
| Load time (cold / warm) | 30,3 s / 8 s |
| VRAM cuda0 (RTX 5070 Ti) | 14,0 GiB (6,6 GiB dense + KV y hot experts) |
| VRAM cuda1 (RTX 3090 Ti) | 23,6 GiB (22,5 GiB peer experts) |
| RAM experts | 55,7 GiB |
| pp16384 | 2.206 tok/s |
| tg conv | 47 tok/s |
| tg struct | 55 tok/s |
| tg prose | 49 tok/s |
| Smoke QA funcional | 6/6 PASS (stock y uncensored) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Pack de 145,30 GiB en disco (repo total 156,0 GB); se recomienda NVMe y al menos 192 GiB de RAM para el offload completo.
- Configuración medida: RTX 5070 Ti 16 GB (dense + KV + hot experts, 14,0 GiB) + RTX 3090 Ti 24 GB (peer experts, 23,6 GiB) + 55,7 GiB de expertos en RAM.
- Inferencia solo en consumer GPU de gama alta con offload a RAM; no cabe íntegramente en una única consumer GPU actual.
- Opciones de despliegue: Basalt `v0.11+` (`basalt serve`, `basalt-bench`, `basalt doctor`), con `--kv fp8`, `--vision dynamic`, `--expert-profile hy41-42x512.prof` y `--spec 0`.
- Sin drafter especulativo activo en este pack (v0.11.0 no soporta DFly2.1).
- Throughput medido sin drafter: ~47-55 tok/s de generación y 2.206 tok/s de prefill sobre 16.384 tokens; el drafter podría mejorar tg cuando Basalt añada soporte.

## Comparativa con modelos similares
| Modelo | Relation | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tencent/Hy4.1-flash-INT4 (base) | Modelo original | no disponible | tencent-hy-license-1.0 | compressed-tensors INT4 + FP8/BF16 | Incluye drafter DFly2.1, requiere stack Tencent |
| jamessmhong/Hy4.1-flash-INT4-Basalt | Este repo | 262K × 2 slots | tencent-hy-license-1.0 | Basalt `.basalt` single-file | Añade routing profile y ablación opcional en runtime |
| Alternativas MoE multimodal de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparables en la información |

## Limitaciones y advertencias
- La licencia `tencent-hy-license-1.0` no es estándar; revisar el archivo `LICENSE` antes de uso comercial.
- El pack no incluye drafter especulativo: `--spec 0` obligatorio en Basalt v0.11.0, lo que limita el throughput de generación.
- El reemplazo lossless de expertos se verificó en una capa concreta (capa 14, experto 0); no se detalla verificación exhaustiva de todos los expertos.
- Los vectores de ablación (`HY4F_ABLATE`) modifican el comportamiento del modelo en runtime; su uso puede producir outputs fuera de las distribuciones seguras y requiere supervisión y evaluación propios.
- El pipeline `image-text-to-text` y el encoder ViT verifican schema, pero no se han publicado métricas de calidad de visión (solo smoke test de imagen color-split).
- Idiomas soportados no documentados; verificación funcional limitada a inglés y coreano.
- Tamaño y requisitos (145 GiB + 55 GiB en RAM) hacen inviable el despliegue en una sola consumer GPU; el offload a RAM introduce dependencia de ancho de banda de memoria del host.
- Riesgo de alucinación no evaluado en la información disponible; los benchmarks publicados son de rendimiento, no de calidad.
- El campo `library_name: basalt` y la necesidad de aplicar el patch para ablación implican acoplamiento fuerte a esa versión concreta del runtime (v0.11.0).

## Enlaces
- Repositorio del modelo: https://huggingface.co/jamessmhong/Hy4.1-flash-INT4-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Pull request del perfil de expertos: https://github.com/jesdga95/basalt/pull/4579
- Licencia Tencent Hy 1.0: archivo `LICENSE` del repositorio
- Script de conversión: `scripts/convert_hy41_int4_to_basalt.py` (en el repo)
- Script de mmproj: `scripts/build_mmproj.py` (en el repo)
- Patch de ablación: `ablation/hy4f-ablate-v0.11.patch` (en el repo)
