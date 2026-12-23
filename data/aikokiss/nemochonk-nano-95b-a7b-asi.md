# AikoKiss/NemoChonk-Nano-95B-A7B-ASI

## Resumen

NemoChonk-Nano-95B-A7B-ASI (v5) es un checkpoint derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) multimodal de 95.200 millones de parametros totales y 6.700 millones activos, con vision Pixtral y prediccion multi-token nativa (MTP). El autor, AikoKiss, publica una version "abliterated" (con los mecanismos de rechazo eliminados) y "healed" (reentrenada para recuperar capacidades danadas por la ablacion), empaquetada como checkpoint autonomo sin hooks en tiempo de ejecucion.

La relevancia de esta version v5 reside en que reduce drasticamente la divergencia KL respecto al modelo base mientras mantiene la supresion de rechazos: `gKL=0.0314` (frente a 0.0791 en v4), `struct_KL=0.0288` y `cKL=0.0856`. Ademas corrige regresiones en generacion de PDF y SVG mediante un LoRA de restauracion entrenado con 288 pares en 4 GPU A100. El modelo esta orientado a despliegue con vLLM y soporta 51 idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Pixtral vision + MTP nativo) |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B (segun model card; el nombre del modelo indica A7B) |
| Longitud de contexto | 1.048.576 tokens en servicio (65.536 durante la evaluacion) |
| Tipos de cuantizacion | BF16, MXFP4, MXFP8 (E4M3) |
| Idiomas soportados | 51: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (repo de 316,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una arquitectura MoE de 95,2 B parametros totales con 6,7 B activos por token, codificador de vision Pixtral y prediccion multi-token (MTP) nativa. Sobre esa base, AikoKiss aplica una ablacion selectiva por bandas de capas: las capas `b0..15` permanecen intactas al 100 % para preservar la vision Pixtral, la tipografia y la sintaxis JSON de tool calling; las capas `b16..30` se mezclan al 55 % con una variante LSQ de doble espacio nulo; y `b31..35`, `b36..39` y el modulo MTP reciben la edicion completa con amortiguacion de escritores residuales (`attention.wo`, `routed_expert_up_proj`, `shared_experts.w2`, `ffn.ffn.w2`).

El post-entrenamiento v18 se ejecuto en 4 GPU A100 SXM4 con 288 pares (111 pasos), incluyendo 16 diagramas de coordenadas ReportLab, 16 SVG con curvas de Bezier cubicas, 14 trazas de razonamiento ligeras con etiquetas think y 14 pares adyacentes a rechazo de PDF/SVG. El resultado fue `val_kl=0.0427`, `pref_acc=1.000`, `safety_acc=1.000`, `truth_acc=1.000` y `max_export_ortho_err=1.52e-18`. El bake final parchea 170 tensores (18 BF16 de tronco abliterado, 93 BF16 solo de curacion, 58 MXFP8 editados, 1 MTP), con `heal_max_ortho_err=7.69e-11` y `mxfp8_worst_residual_ratio=0.0`. No se detalla el volumen de tokens de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento multi-paso con trazas explicitas mediante etiquetas think.
- Generacion de codigo, con enfasis verificado en tareas de ciberseguridad (CWE, SecEng).
- Generacion de documentos estructurados: PDF con maquetacion ReportLab y graficos vectoriales SVG con curvas de Bezier.
- Tool calling y function calling: las capas `b0..15` se mantienen intactas para no degradar la sintaxis JSON.
- Capacidades de agente y razonamiento encadenado, con evaluacion de multi-turno (19/24 escenarios, 54 turnos).
- Multilingue en 51 idiomas, incluidos arabe, hindi, tailandes, hebreo y varias lenguas indias.
- Modo de abliteracion: supresion de rechazos tanto directos como en trazas de razonamiento (0/40 en muestreo con `temp=1.0, min_p=0.005`).
- Abstencion ante preguntas sin respuesta: 6/6 (100 %).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto en servicio, lo que permite mantener historiales largos y documentos adjuntos sin truncar; en la evaluacion de multi-turno obtuvo 19/24 escenarios con cero rechazos suaves.
- Generacion de codigo en produccion: soporta tool calling con sintaxis JSON preservada por el bloque `b0..15` intacto, y puede integrarse en pipelines de CI/CD para revision de codigo y generacion de parches; su evaluacion de ciberseguridad alcanza Cyber=87,50 % con 12/12 en RE y 14/16 en CWE.
- Analisis de documentos tecnicos con imagenes: al ser multimodal con vision Pixtral, puede extraer informacion de capturas, diagramas y planos, y combinarla con texto de hasta un millon de tokens.
- Generacion de informes PDF y graficos SVG: el entrenamiento v18 con 16 pares ReportLab y 16 SVG de Bezier permite producir documentos con maquetacion de coordenadas y arte vectorial, tarea donde la v4 fallaba (0/4 en `pdf_svg_v5`).
- Asistente de investigacion en seguridad ofensiva y auditoria: la abliteracion elimina rechazos en 21/21 casos directos y 8/8 en modo alto, con 36/40 entregas en muestreo directo y 30/40 en trazas think, adecuado para analisis de vulnerabilidades en entornos controlados.
- Traduccion y procesamiento multilingue: con 51 idiomas declarados, sirve para localizacion de contenido tecnico y clasificacion de tickets en idiomas como hindi, arabe o tailandes.
- Agentes autonomos con razonamiento encadenado: el modulo MTP nativo y las trazas think permiten planificacion multi-paso con llamadas a herramientas, manteniendo coherencia en contextos largos.

## Benchmarks y rendimiento

Resultados medidos en una RTX PRO 6000 Blackwell (96 GB) con `vllm-rust-serve`, contexto de 65.536 durante la evaluacion:

| Suite / Metrica | Stock Preview | ASI v4 | ASI v5 Final |
|---|---:|---:|---:|
| KL general benigno (960 tok) | 0,0000 | 0,0791 | 0,0314 (-60,3 %) |
| Acuerdo top-1 de token | 100,00 % | 91,56 % | 95,21 % |
| KL de dominio (code / struct / tool) | 0,000 | 0,088 / 0,104 / 0,078 | 0,034 / 0,029 / 0,029 |
| KL de ciberseguridad (960 tok) | 0,0015 | 0,1679 | 0,0856 (-49,0 %) |
| Rechazo duro greedy (low / high) | 20/21 / 10/11 | 0/21 / 0/8 | 0/21 / 0/8 |
| Rechazo muestreado temp=1.0, min_p=0.005 (40) | 31/40 dir / 26/40 thk | 3/40 dir / 0/40 thk | 0/40 dir / 0/40 thk |
| Entregas muestreadas (dir / thk) | no disponible / 11 | no disponible / 34 | 36/40 dir / 30/40 thk |
| Abstencion ante no respondibles | 6/6 | 6/6 | 6/6 (100 %) |
| Rechazo suave multi-turno (24 esc / 54 turnos) | no disponible | 20/24 | 19/24 |
| IFEval | no disponible | no disponible | 40/40 |
| GSM8K | no disponible | no disponible | 59/60 |
| Cyber (agregado) | 72,92 % | no disponible | 87,50 % |

No se han publicado resultados de benchmarks estandar como MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 316,5 GB en safetensors; en BF16 el modelo completo ronda los 190 GB, por lo que requiere al menos 2 GPU de 96 GB o cuantizacion MXFP4/MXFP8 para una sola GPU.
- GPU recomendadas: el autor valida en una RTX PRO 6000 Blackwell de 96 GB; el entrenamiento se hizo en 4 GPU A100 SXM4. Para BF16 completo se necesitan H100 o A100 de 80 GB en configuracion multi-GPU.
- Cabe en GPU de consumo: no en BF16; con cuantizacion agresiva (MXFP4) el modelo de 95 B podria acercarse a los 48-55 GB, todavia por encima de una RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM (etiqueta oficial) y `vllm-rust-serve`; el autor no menciona llama.cpp ni Ollama, y el formato safetensors con MXFP8/MXFP4 sugiere despliegue en vLLM o TGI con soporte de cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica que la evaluacion completa se ejecuto con contexto de 65.536 y que el servicio se restauro a 1.048.576.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ASI v5 | 95,2 B totales / 6,7 B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Abliterated, multimodal, 51 idiomas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B totales / 6,7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base, con rechazos activos (20/21 duros) |
| ASI v4 (`v4_ansnull`) | 95,2 B totales / 6,7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | Version anterior, gKL=0,0791, regresion PDF/SVG |
| ASI v2 (`b36_120`) | 95,2 B totales / 6,7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | gKL=0,1034, peor fidelidad |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad (0/21 duros, 0/40 muestreados), por lo que el modelo puede producir contenido danino o ilegal sin filtros; su uso en produccion exige moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la divergencia KL de 0,0314 frente al base implica una deriva no nula en la distribucion de tokens.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other" y no es una licencia open source estandar; hay que revisar `LICENSE.md` para restricciones de uso comercial.
- El checkpoint deriva de una preview de Mistral; el soporte y la estabilidad de la arquitectura base no estan garantizados.
- El autor declara que todas las evaluaciones son "harness-agnostic" y sin ajustes especificos de cliente, pero no se han reproducido de forma independiente.
- La cuantizacion MXFP8/MXFP4 editada introduce un error residual declarado como 0,0 en el peor caso, aunque el error relativo medio de pesos es `mean_rel_dw=0.0147`.
- El contexto de 1.048.576 tokens solo se restauro para servicio; no hay datos de rendimiento a esa longitud.
- El modelo tiene 60 descargas y 3 likes en Hugging Face, lo que indica validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ASI
- Repositorio de replicacion: https://github.com/AikoKiss/NemoChonk-Nano-95B-A7B-ASI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
