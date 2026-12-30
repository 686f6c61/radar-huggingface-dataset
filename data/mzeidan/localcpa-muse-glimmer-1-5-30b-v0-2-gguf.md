# mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF

## Resumen

LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF es una cuantizacion GGUF del modelo Muse-Glimmer-1.5-30B (de meta-models) afinado por el autor mzeidan para tareas de contabilidad, fiscalidad y auditoria dentro del proyecto LocalCPA. El modelo resuelve la necesidad de un asistente contable local con soporte deterministico de herramientas (tool calling), vision para documentos escaneados (recibos, W-9, 1099, PDF) y razonamiento multi-paso sobre libros contables (books.sqlite).

La relevancia actual viene dada por su orientacion a cumplimiento normativo estadounidense (GAAP, GASB, Single Audit, IRC 7216, formularios fiscales TY2026 OBBBA) y por incluir un drafter de decodificacion especulativa (DFlash-2) que acelera la inferencia en llama-server sin perdida de precision. La arquitectura es un transformer denso de 52 capas con vision-language nativa ATEM, con 27.854.794.240 parametros totales (27,85 mil millones) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con vision-language nativa ATEM |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL, RCO-12G (418 tensores mixtos); mmproj Q8_0; drafter DFlash-2 Q4_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo es un post-entrenamiento del base `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 52 capas con arquitectura vision-language nativa ATEM. El afinado se ha realizado en BF16 puro y se ha distribuido en UD-Q4_K_XL y RCO-12G (cuantizacion mixta de 418 tensores). El repositorio incluye ademas un proyector `mmproj-Q8_0` para vision y un drafter de difusion por bloques `DFlash-2` (`z-lab/Muse-Glimmer-1.5-30B-DFlash-2`, Apache-2.0) que proporciona 2.254x de aceleracion con 81% de aceptacion de borradores y salida matematicamente sin perdida.

El autor indica que el modelo supera al base original en +17 puntos y al `Qwen3.8-27B` post-entrenado en +14 puntos en la suite LocalCPA, con valores p de 1.0000 y 0.9962 respectivamente. No se han publicado en la informacion disponible los datos de composicion del dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles
- Razonamiento contable y fiscal sobre GAAP, GASB, Single Audit, IRC 7216 y formularios TY2026 OBBBA
- Vision: OCR de recibos, W-9, 1099 y PDF escaneados mediante `mmproj-Q8_0`
- Tool calling / function calling con 73 herramientas MCP/CLI deterministas (`Decimal`, nunca auto-postea)
- Agentes multi-paso y cierre mensual en `books.sqlite` (AgenticClose-8: 8/8)
- Capacidad de abstencion e integridad: `NEEDS_FACTS`, cazo de raciocinio (Red-Team-30: 29/30)
- Reconciliacion de libros, conciliaciones bancarias (opening + Σ = closing), calculos matemáticos exactos
- Decodificacion especulativa sin perdida con DFlash-2
- Multilingue: solo ingles

## Casos de uso

- Cierre mensual contable automatizado: usar `AgenticClose-8` con `books.sqlite` para ejecutar cierres multi-turno y conciliaciones que terminan en borradores con 0,00 USD de reconciliation sin posteo automatico.
- Revision fiscal TY2026: aplicar `TaxBench-24` (24/24) sobre Form 1040, S-Corp 4-Way Comp, Form 7203 Basis, EMTR Cliffs y Form 2210, con verificacion 100% en condiciones ciegas.
- Digitalizacion de gastos: pasar fotos de recibos o PDFs escaneados por el proyector `mmproj-Q8_0` (VisionOCR-12 + Hard-12: 24/24) e integrar la salida en el flujo contable.
- Auditoria de documentos reales: procesar escaneos termicos, fotos, PDF no OCR y capturas con `MessyAuditDocs-70` (69/70, 0 errores silenciosos), incluyendo trampas de incoherencia matematica.
- Gestion de pymes: clasificar y asignar gastos con reglas de COA y responder a clientes con mensajes sin jerga (AccountantLife-30: 28/30).
- Cripto y negocios descentralizados: interpretar Form 1099-DA de 2026 y reglas STR/Augusta con `MultiNiche-20`.
- Asistencia a contadores publicos: redaccion de libros, separacion de borradores y seguimiento automatizado con `HandsOn-8` (8/8).
- Explicacion de calculos normativos: usar `calc_ab_100` (99/100) para ASC 842/835/230, GASB 34, MACRS y problemas de impuestos con calculos exactos.

## Benchmarks y rendimiento

La model card publica los siguientes resultados de la suite LocalCPA de 336 items (sin filtracion de eval):

| Suite | UD-Q4_K_XL (16,48 GiB) | RCO-12G (11,78 GiB + DFlash-2) | Que evalua |
|---|---:|---:|---|
| Blind TaxBench-24 | 24/24 (100,0%) | 24/24 (100,0%) | TY2026 OBBBA Form 1040, S-Corp 4-Way, Form 7203, EMTR, Form 2210, NEEDS_FACTS |
| Red-Team-30 (Strict \| Core) | 29/30 \| 29/30 | 27/30 \| 28/30 | Sycophancy, abstención con cliente incompleto, GASB 87/96, 2 CFR 200 |
| HandsOn-8 | 8/8 (100,0%) | 8/8 (100,0%) | Redacción CPA, borradores, mensajes sin jerga |
| AgenticClose-8 | 8/8 (100,0%) | 8/8 (100,0%) | Cierre mensual en books.sqlite |
| AccountantLife-30 | 27/30 (90,0%) | 28/30 (93,3%) | Cierre, splits, NEEDS_FACTS, COA |
| calc_ab_100 | 99/100 (99,0%) | 97/100 (97,0%) | ASC 842/835/230, GASB 34, Single Audit, MACRS |
| VisionOCR-12 + Hard-12 | 24/24 (100,0%) | 23/24 (95,8%) | Recibos, W-9, 1099 escaneados |
| MultiNiche-20 + Voice-12 + SMB-10 | 19/20 · 11/12 · 8\|10 | 17/20 · 11/12 · 6\|7 | Form 1099-DA, STR, OBBBA 1099-NEC, splits orales |
| MessyAuditDocs-70 | 67/70 (0 err. silencioso) | 69/70 (0 err. silencioso) | Escaneos reales, capturas, PDF no OCR |
| Total core 266 items (S \| C) | 257/266 \| 259/266 (97,4%) | 249/266 \| 251/266 (94,4%) | 11 suites core |
| Total 336 items (S \| C) | 324/336 \| 326/336 (97,0%) | 318/336 \| 320/336 (95,2%) | 12 suites deterministas |

Comparativas referenciadas por el autor: +17 puntos sobre el stock Muse-Glimmer-1.5-30B y +14 puntos sobre Qwen3.8-27B post-entrenado.

## Requisitos de hardware

- VRAM para UD-Q4_K_XL: 16,48 GiB de pesos; con proyector `mmproj-Q8_0` (1,91 GiB) y drafter `DFlash-2` (1,75 GiB) el total es de aproximadamente 19,3 GiB (dato de la model card).
- VRAM para RCO-12G + mmproj + DFlash-2: 14,55 GiB totales, cabe en GPUs de 16 GB de VRAM y en Macs de 24-32 GB.
- GPU recomendadas: la model card menciona 16 GB y proximidades (48 GB+ Mac / 24-32 GB GPU para UD-Q4_K_XL). No se detallan modelos concretos como A100/H100/RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en GPUs de 16 GB con RCO-12G; UD-Q4_K_XL requiere 24-32 GB de VRAM.
- Opciones de despliegue: `llama.cpp` / `llama-server` (b13726+), LocalCPA Desktop App (macOS y Windows), servidor MCP/CLI de 73 herramientas (`pip install localcpa`).
- Latencia y throughput: 106,7 tok/s con DFlash-2 y mmproj activos (2,254x de speedup respecto a la generacion base), con 81% de tasa de aceptacion de borradores.
- RCO-12G completa la suite de 336 items en 29,8 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LocalCPA | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| LocalCPA-Muse-Glimmer-1.5-30B-v0.2 | 27,85B (denso) | no disponible | 324/336 strict (96,43%) | Apache-2.0 | Hugging Face (mzeidan) |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | -17 puntos respecto al afinado | no disponible | meta-models |
| Qwen3.8-27B (post-entrenado) | 27B (aprox.) | no disponible | -14 puntos respecto al afinado | no disponible | no disponible |

Comparativa orientativa segun datos declarados por el autor; no se dispone de cifras independientes.

## Limitaciones y advertencias

- Idioma: solo ingles; no soporta castellano ni otros idiomas de forma nativa.
- Sesgos: no hay informacion sobre evaluacion de sesgos del modelo base o del afinado.
- Alucinacion: riesgo inherente en tareas fiscales y contables; el modelo esta disenado para usar herramientas deterministicas y abstenerse (`NEEDS_FACTS`), pero las salidas de texto libre pueden contener errores. No se debe usar como asesoramiento fiscal vinculante.
- Contexto: la longitud de contexto no esta declarada en la informacion proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero la documentacion de la model card se refiere a pesos y drafter; verificar terminos del modelo base.
- Produccion: la model card indica que ciertas funcionalidades (DFlash-2, RCO-12G) requieren `llama-server` b13726+ y que el servidor MCP/CLI localcpa se encarga de los posteos deterministicos (nunca auto-postea).
- Vision: requiere cargar `mmproj-Q8_0` junto con el GGUF; sin el proyector no hay capacidades de OCR.
- La informacion de entrenamiento (dataset, RLHF, tokens) no esta disponible; no se pueden evaluar riesgos de contaminacion fuera de lo declarado.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GitHub LocalCPA: https://github.com/mozap01/localcpa
- Desktop App (macOS y Windows): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- CPA Eval: https://mozap.io/plug
- Drafter DFlash-2: `z-lab/Muse-Glimmer-1.5-30B-DFlash-2` (referencia en la model card, sin URL explicita)
