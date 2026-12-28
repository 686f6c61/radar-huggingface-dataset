# mzeidan/LocalCPA-Qwen3.5-4B-v0.1-GGUF

## Resumen

LocalCPA-Qwen3.5-4B-v0.1-GGUF es un ajuste fino (fine-tuning) en cuantizacion GGUF del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario mzeidan y orientado a tareas de contabilidad profesional, contabilidad de pequenas empresas, planificacion fiscal federal estadounidense, cumplimiento GAAP/GASB/Single Audit y OCR de recibos. El repositorio incluye el peso principal cuantizado con una receta denominada Tacita-SeqGPTQ-d10 (2,64 GiB) y un proyector de vision opcional (mmproj, 0,34 GiB) para procesar documentos escaneados.

El modelo esta disenado para ejecutarse en equipos modestos: portatiles de oficina con 8-12 GB de RAM, escritorios ligeros Windows/macOS y GPU de gama de entrada con 4-6 GB de VRAM (4,28 GiB con Q8_0 en el proyector de vision y cache KV de 32K). Su relevancia radica en ofrecer una alternativa local y sin conexion para flujos contables que deben cumplir con la seccion 7216 del IRC estadounidense (proteccion de informacion fiscal), evitando el envio de datos financieros sensibles a servicios en la nube.

La ficha de modelo reporta un rendimiento de 295/336 (87,80%) en su suite de evaluacion interna LocalCPA de 336 elementos, con 98/100 en calculadoras tecnicas de contabilidad, impuestos y GASB, y 8/8 en cierre contable mensual multi-turno sobre bases SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (familia Qwen, con atencion V-head-permuted y componentes SSM segun la receta de cuantizacion); detalles completos no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada, cache KV Q8_0) |
| Tipos de cuantizacion | GGUF: Q8_0 (attn_v, ssm_out, proyector de vision), Q6_K (attn_qkv_gate, output.weight), Q4_K-SeqGPTQ (bulk) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como base y fue ajustado en precision pura bfloat16 por el autor del repositorio. La cuantizacion GGUF emplea una receta propietaria del autor, Tacita-SeqGPTQ-d10, que combina Q8_0 en las proyecciones attn_v y ssm_out, Q6_K en attn_qkv_gate y output.weight, y Q4_K-SeqGPTQ en el bloque mayoritario. Los metadatos del repositorio describen la variante como "dynamic-d_mid (D=2560, d_mid=4096) V-head-permuted", es decir, una configuracion con dimensiones internas dinamicas y permutacion de cabezas V.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras preferencias. La model card tampoco detalla si el ajuste fino incluyo etapas de instruction tuning o solo SFT. La libreria declarada es gguf y el pipeline es text-generation, con etiquetas que indican capacidades de tool calling y vision, lo que sugiere que el modelo base Qwen3.5-4B incorpora ya soporte multimodal y de llamadas a herramientas.

## Capacidades

- Generacion de texto en ingles, orientada a dominios contables, fiscales y de auditoria.
- Razonamiento sobre calculos contables tecnicos: evaluacion de estado de resultados, ganancias/pérdidas, GASB y calculadoras de impuestos federales.
- Soporte de tool calling y function calling, con enfasis en ejecucion determinista de calculos mediante herramientas Decimal.
- Capacidades de agente y razonamiento multi-paso: cierre contable mensual en conversaciones multi-turno sobre bases de datos SQLite, segun la suite AgenticClose-8.
- Vision: procesamiento de recibos, formularios W-9, 1099 y PDF escaneados mediante proyector mmproj Q8_0.
- OCR offline para documentos con calidad degradada (escaneos termicos, fotos y PDF sin capa de texto).
- Capacidad de OCR con manejo de trampas de auditoria: documentos ilegibles y discrepancias matematicas detectadas.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Contabilidad de pequenas empresas (write-up): el modelo genera asientos contables, hojas de trabajo y conciliaciones bancarias apoyandose en herramientas Decimal, evitando el autocontabilizado sin revision humana y garantizando coherencia con GAAP.
- Planificacion fiscal federal: genera hipotesis y hojas de trabajo para Schedule C, 1120-S, 1065 y Schedule E, asi como calculos de compensacion de S-Corp, bases de Form 7203 y umbrales EMTR.
- OCR offline de recibos y documentos fiscales: con el proyector mmproj Q8_0, procesa escaneos termicos, fotos y PDF sin texto, extrayendo campos relevantes para conciliacion sin enviar datos a la nube.
- Cierre contable mensual automatizado: integrado en un flujo agente sobre books.sqlite, ejecuta cierres multi-turno con verificacion `opening + Σ = closing` y hojas de trabajo IRS/GAAP/GASB deterministas.
- Deteccion de trampas en documentos de auditoria: detecta documentos ilegibles y discrepancias matematicas, reportando al humano en lugar de inventar cifras.
- Asistente para auditores y contadores publicos: ofrece borradores, hojas de trabajo y respuestas con `NEEDS_FACTS` cuando falta informacion, reduciendo el riesgo de alucinacion en contextos regulados.
- Cumplimiento de privacidad bajo IRC § 7216: al ejecutarse 100% en local en portatiles de oficina con 8-12 GB de RAM, permite gestionar informacion fiscal de contribuyentes sin exponerla a servicios en linea.

## Benchmarks y rendimiento

Los datos proceden de la suite interna LocalCPA de 336 elementos (266 core en 11 suites + 70 MessyAuditDocs-70), con fuga de evaluacion nula segun el autor. Los resultados comparan con variantes de Gemma-4.

| Benchmark | LocalCPA-Qwen3.5-4B | Gemma-4-E4B | Gemma-4-12B |
|---|---|---|---|
| Total strict (336) | 284/336 (84,52%) | No disponible | No disponible |
| Total core (336) | 295/336 (87,80%) | 264/336 | 268/336 |
| calc_ab_100 | 98/100 (98,0%) | No disponible | No disponible |
| AgenticClose-8 | 8/8 (100,0%) en 87,2 s | No disponible | No disponible |
| AccountantLife-30 | 26/30 (86,7%) | No disponible | No disponible |
| TaxBench-24 (caida OBBBA 2026, Form 1040, 7203, 2210) | 19/24 (79,2%) | No disponible | No disponible |
| MessyAuditDocs-70 | 64/70 (91,4%) | No disponible | No disponible |
| VisionOCR-12 | 11/12 | No disponible | No disponible |
| VisionOCR-Hard-12 | 10/12 | No disponible | No disponible |

El autor reporta mejora de +31 puntos core sobre Gemma-4-E4B (p = 0,9998) con un 48% menos de tamano y +27 puntos sobre Gemma-4-12B (p = 0,9992). No se han publicado resultados en benchmarks publicos independientes (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,28 GiB cargados con cuantizacion Q8_0 en el proyector de vision y cache KV de 32.768 tokens; el peso principal ocupa 2,64 GiB y el proyector 0,34 GiB en disco.
- GPU recomendadas: gama de entrada con 4-6 GB de VRAM; tambien funciona en portatiles de oficina con 8-12 GB de RAM y escritorios ligeros Windows o macOS.
- Compatible con GPU de consumo: si, tipicamente modelos con 6 GB o mas de VRAM; sin proyector de vision puede ejecutarse en entornos con 4 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` (con soporte de `--mmproj`, `--jinja`, flash-attention y cache KV Q8_0), Ollama (`ollama run hf.co/mzeidan/LocalCPA-Qwen3.5-4B-v0.1-GGUF`) y la aplicacion de escritorio LocalCPA con runtime MCP/CLI de 73 herramientas.
- Latencia y throughput estimados: 87,2 s para el cierre AgenticClose-8 en el hardware de referencia del autor; throughput detallado no disponible para este tier. El tier flagship (30B) reporta 106,7 tok/s con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite LocalCPA 336) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-4B-v0.1 | 4,3B | 32K | 295/336 core (87,80%) | Apache-2.0 | Hugging Face, Ollama, app LocalCPA |
| LocalCPA-Qwen3.5-9B-v0.3.5 | No disponible | No disponible | 318/336 core (94,6%) | Apache-2.0 | Hugging Face |
| LocalCPA-Qwen3.6-18B-A3B-v0.2 | 18B MoE, 3B activos | No disponible | 321/336 core (95,5%) | Apache-2.0 | Hugging Face |
| LocalCPA-Muse-Glimmer-1.5-30B-v0.2 | 30B | No disponible | 326/336 core (97,0%) | Apache-2.0 | Hugging Face |
| Gemma-4-E4B | No disponible | No disponible | 264/336 core | No disponible | No disponible en la informacion |

El modelo comparado con alternativas de la misma categoria (modelos contables locales) muestra un comportamiento inversamente proporcional al tamano: el 4B es el tier mas ligero de la familia LocalCPA, con menor puntuacion que los tiers 9B, 18B y 30B pero con el menor requisito de hardware (4,3 GiB de VRAM). Frente a Gemma-4-E4B, el modelo es un 48% mas pequeno y supera en 31 puntos la puntuacion core.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente para contabilidad y fiscalidad estadounidenses (GAAP, GASB, IRC § 7216); no esta disenado para otras jurisdicciones ni para contabilidad internacional.
- Riesgo de alucinacion: aunque la model card enfatiza el uso de herramientas deterministas Decimal y `never auto-posts`, el modelo puede producir cifras o referencias no verificadas; las salidas deben revisarse por un contador publico colegiado.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto limitada a 32K tokens en la configuracion recomendada, lo que puede ser insuficiente para libros contables extensos o multi-ejercicio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el cumplimiento de IRC § 7216 depende de la arquitectura de despliegue (debe ejecutarse en local o en un entorno controlado) y no del modelo por si mismo.
- Caveat para produccion: el modelo es complementario a software de declaracion de impuestos y al juicio de un CPA; no debe usarse como fuente unica para presentaciones fiscales ni para auditorias reguladas sin revision humana.
- El proyector de vision (mmproj) es necesario para el modo OCR; sin el, el modelo pierde las capacidades de extraccion sobre documentos escaneados.
- La receta de cuantizacion Tacita-SeqGPTQ-d10 es especifica del autor y no esta documentada en detalle; el rendimiento de otras cuantizaciones (Q4_0, Q5_K_M, etc.) no esta verificado.
- No hay resultados publicos en benchmarks independientes, solo la suite interna del autor, que puede reflejar sesgos de evaluacion.
- El modelo fue creado y actualizado en 2026-12-28; la version v0.1 sugiere que es una primera iteracion y su comportamiento en produccion puede cambiar en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-4B-v0.1-GGUF
- Repositorio GitHub LocalCPA: https://github.com/mozap01/localcpa
- Aplicacion de escritorio (macOS y Windows): https://github.com/mozap01/localcpa/releases/latest
- PyPI: https://pypi.org/project/localcpa/
- CPA Eval: https://mozap.io/plug
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Otros tiers de la familia: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF, https://huggingface.co/mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF, https://huggingface.co/mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF
