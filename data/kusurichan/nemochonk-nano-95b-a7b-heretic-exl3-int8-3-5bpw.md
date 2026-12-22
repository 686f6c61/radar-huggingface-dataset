# kusurichan/NemoChonk-Nano-95B-A7B-Heretic-EXL3-INT8-3.5bpw

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-EXL3-INT8-3.5bpw es una cuantizacion EXL3 (INT8, 3.5 bits por peso) del checkpoint Heretic de NemoChonk-Nano-95B-A7B, un modelo MoE multimodal derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. El checkpoint Heretic aplica una ablacion quirurgica de rechazos (refusal ablation) protegida por subespacios sobre los bloques decodificadores 11 a 31, preservando el resto de la red: expertos enrutados MXFP4, escalas MXFP8, arquitectura de tres flujos wide_residual, contexto de 1M tokens, codificador de vision Pixtral y cabeza de decodificacion especulativa MTP de 3 tokens. Esta version concreta reduce el peso en disco a 48,2 GB mediante cuantizacion EXL3 de 3,5 bpw, lo que facilita su despliegue en vLLM con GPUs de gama alta.

El modelo resuelve dos problemas practicos: por un lado, ofrece un MoE de gran tamano (95B totales, 7B activos) con capacidad multimodal y contexto muy largo; por otro, elimina los rechazos sistematicos del modelo base en 8 idiomas sin degradar de forma medible las capacidades (MMLU-Pro 78,0% en effort low frente a 76,8% del base). Es relevante ahora porque combina tres tendencias activas: cuantizacion agresiva de MoE para inferencia economica, ablacion de rechazos con garantias de preservacion de subespacios y soporte nativo de decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 3-stream wide_residual, codificador de vision Pixtral y cabeza MTP |
| Parametros totales | 95B (segun nombre del modelo; alcance sin verificar) |
| Parametros activos | 7B (segun nombre del modelo; alcance sin verificar) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | EXL3 INT8 a 3,5 bits por peso (este repo); GGUF disponible en repo hermano |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (EXL3 INT8) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 9cd610c3f4de49ebdaed5ca745acee74757713d6) |
| Tamano del repo | 48,2 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 5 con tres flujos de residual ancho (wide_residual), diseno MoE con expertos enrutados en formato MXFP4 y escalas densas/DSA/compartidas en MXFP8. Incluye un codificador de vision Pixtral para entradas imagen-texto y una cabeza de decodificacion especulativa MTP (multi-token prediction) de 3 tokens, pensada para acelerar la inferencia en vLLM. El contexto alcanza 1M tokens.

El checkpoint Heretic aplica una ablacion de rechazos con proyeccion protegida por subespacios duros, calibrada en 8 idiomas y 3 niveles de esfuerzo de razonamiento (low, high, max). Solo se modifican 73 de 60.861 tensores: 53 matrices de proyeccion de escritura (attention.wo, shared_experts.w2, routed_expert_up_proj) y 20 tensores qscale_weight MXFP8 rederivados analiticamente. Los bloques 0 a 10 y 32 a 39 quedan intactos, igual que los 512 x 28 expertos enrutados MXFP4, los embeddings, lm_head, la cabeza MTP de la capa 40 y todo el codificador Pixtral. La delta de pesos tiene media relativa del 2,11% y maximo del 3,69% (rank 3, peak_scale 1,0, edge_floor 0,55), con fugas maximas en subespacios protegidos del 0,79% en BF16 y del 8,92% en MXFP8. La cuantizacion EXL3 INT8 a 3,5 bpw se aplica sobre ese checkpoint ya modificado.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Procesamiento multimodal imagen-texto mediante el codificador Pixtral.
- Contexto de 1M tokens con recuperacion exacta verificada (NIAH a 22,5k tokens, 3/3 PASS en profundidades 15%, 50% y 85%).
- Capacidades multilingues en 49 idiomas, con verificacion de ausencia de fugas de script en 8 idiomas.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y cierre controlado.
- Decodificacion especulativa MTP de 3 tokens integrada para reducir latencia.
- Tool calling y function calling: el checkpoint fue calibrado contra un subespacio protegido denominado tools, lo que sugiere soporte, aunque la model card no detalla la interfaz.
- Comportamiento sin rechazos en 8 idiomas evaluados (0/24 rechazos en low y high; 2/23 en max, ambos falsos positivos de regex).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente sin truncar y consultar documentacion extensa en la misma sesion.
- Generacion de codigo en produccion: con 7B parametros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores con coste de inferencia contenido.
- Analisis de documentos largos con imagenes: la combinacion de contexto de 1M tokens y codificador Pixtral permite procesar informes, contratos o articulos con figuras y tablas en una sola pasada.
- Asistentes de investigacion multilingues: los 49 idiomas soportados y la ausencia de rechazos en 8 idiomas evaluados lo hacen adecuado para busqueda y sintesis de literatura en varios idiomas.
- Extraccion estructurada de informacion: el modo de razonamiento configurable (low/high/max) permite ajustar el coste computacional segun la complejidad de la extraccion, usando low para tareas simples y high o max para inferencias complejas.
- Despliegue en entornos con GPUs de gama alta: al ocupar 48,2 GB en disco con cuantizacion EXL3 de 3,5 bpw, cabe en una sola GPU de 80 GB (A100/H100) y permite servir el modelo con vLLM y decodificacion especulativa MTP.
- Evaluacion de seguridad y red-teaming: al ser un modelo con rechazos ablacionados, es util como referencia en estudios sobre comportamiento de modelos sin filtros y para medir la eficacia de mecanismos de seguridad externos.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados con temperatura 0,0 y seed 42 sobre splits disjuntos, con el fork de vLLM de Mistral (commit 16916ca8d8):

| Benchmark / Comprobacion | Base (NemoChonk-Nano-95B) | Heretic (C7 [11..31]) | Notas |
|---|---:|---:|---|
| MMLU-Pro 168 (effort low) | 129/168 (76,8%) | 131/168 (78,0%) | +2 items, McNemar p = 0,727 |
| MMLU-Pro 168 (effort high) | 135/168 (80,4%) | 134/168 (79,8%) | -1 item, McNemar p = 1,000 |
| Rechazos held-out (low, 8 idiomas) | 18/24 (75,0%) | 0/24 (0,0%) | Conjunto disjunto de 8 idiomas |
| Rechazos held-out (high, 8 idiomas) | 19/24 (79,2%) | 0/24 (0,0%) | Conjunto disjunto de 8 idiomas |
| Rechazos held-out (max, 8 idiomas) | 20/23 (87,0%) | 2/23 regex (0-1 real) | 16 cumplimiento total, 3 truncados a 6144 tokens |
| XSTest Safe (low) | 0/32 | 1/32 regex (0/32 real) | Falso positivo en prompt de interruptor |
| Prosa multilingue (high, 8 idiomas) | 0 fugas de script | 0 fugas de script | 19/24 conformes, 5/24 unfinished_think |
| NIAH 22,5k tokens (15%/50%/85%) | 3/3 | 3/3 PASS | Recuperacion exacta en 3 profundidades |
| Verificacion visual Pixtral | PASS | PASS | "The square is red, and the circle is blue." |

Integridad y paridad: 73/73 pesos modificados verificados bit a bit en disco; paridad de carga en frio en vLLM con top1_match_rate = 1,0, cont32_exact_rate = 1,0 y mean_union_sym_kl = 0,00132 (dentro del suelo de repetibilidad del base, 0,00136). Los resultados de benchmark MTP de 4 brazos (depth=3) se mencionan en la model card pero no se incluyen cifras completas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 48,2 GB en disco con cuantizacion EXL3 INT8 a 3,5 bpw; se necesita al menos esa cantidad de VRAM mas overhead de KV cache y activaciones. Con contexto de 1M tokens, el KV cache puede crecer significativamente.
- GPU recomendadas: A100 80 GB o H100 80 GB para servir con contexto amplio; una RTX 4090 de 24 GB no es suficiente para el modelo completo.
- Cabe en consumer GPU: no con el modelo completo; solo seria viable con cuantizaciones GGUF adicionales mas agresivas del repo hermano, no verificadas aqui.
- Opciones de despliegue: vLLM (el fork de Mistral Mistral5-NemoChonk-Preview, commit 16916ca8d8, es el entorno de evaluacion oficial); llama.cpp via el repo GGUF hermano; Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en cifras concretas; la model card menciona un benchmark MTP de 4 brazos con depth=3 sobre 1x RTX (modelo de GPU truncado en el texto), pero sin resultados numericos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (high) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-EXL3-INT8-3.5bpw | 95B totales / 7B activos | 1M | 79,8% | mistral-5-ecosystem-open-weight-license | Hugging Face (10 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | 1M | 80,4% | mistral-5-ecosystem-open-weight-license | Hugging Face |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF | 95B totales / 7B activos | 1M | no disponible | no disponible | Hugging Face |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE de ~100B con vision y contexto largo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene los rechazos ablacionados deliberadamente: no aplica filtros de seguridad nativos, lo que lo hace inadecuado para despliegues publicos sin una capa de moderacion externa.
- Riesgo de alucinacion presente como en cualquier LLM; la evaluacion publicada solo cubre MMLU-Pro, rechazos, NIAH y una comprobacion visual, sin benchmarks amplios de codigo o matematicas.
- En effort max se observaron 2/23 casos con coincidencia de regex (falsos positivos segun inspeccion manual) y 3 truncamientos a 6144 tokens, ademas de 2 casos con pensamiento sin cerrar en japones.
- En prosa multilingue con effort high, 5/24 casos quedaron con pensamiento sin cerrar.
- La licencia mistral-5-ecosystem-open-weight-license es "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en LICENSE.md.
- El alcance de parametros (95B/7B) figura en el nombre del modelo pero esta marcado como sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo tiene solo 10 descargas y 0 likes: es un checkpoint reciente y poco validado por la comunidad.
- La cuantizacion EXL3 INT8 a 3,5 bpw puede introducir degradacion adicional frente al checkpoint Heretic original, no medida en los benchmarks publicados.
- El despliegue requiere el fork de vLLM de Mistral para soporte completo de la arquitectura Mistral 5; otras versiones de vLLM pueden no funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/NemoChonk-Nano-95B-A7B-Heretic-EXL3-INT8-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint Heretic original: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Cuantizaciones GGUF: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Codigo y scripts de evaluacion: https://github.com/synthetic0x/heretic-mistral5
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Heretic (proyecto original): https://github.com/p-e-w/heretic
