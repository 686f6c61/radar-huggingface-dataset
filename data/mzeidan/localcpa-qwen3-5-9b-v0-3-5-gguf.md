# mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF

## Resumen

LocalCPA-Qwen3.5-9B-v0.3.5 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B desarrollado por el usuario mzeidan (proyecto LocalCPA, mozap01/localcpa) orientado a contabilidad, teneduria de libros, planificacion fiscal federal estadounidense, normas GAAP/GASB, Single Audit y OCR de recibos, con capacidad de llamada a herramientas (tool calling) y vision. Se distribuye como cuantizacion GGUF (receta UD-Tacita-SeqGPTQ-d10) con un proyector multimodal opcional, y esta disenado para ejecutarse en local en Mac con 16 GB de memoria unificada o PC con 8 GB de VRAM y 16 GB de RAM.

El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B) y se entrena en bfloat16 puro. La relevancia actual radica en su enfoque de privacidad y cumplimiento de la seccion 7216 del codigo fiscal estadounidense (IRC 7216), que restringe la divulgacion de informacion fiscal por parte de preparadores: al ejecutarse en local, los datos del contribuyente no salen del equipo. El autor publica una bateria de 336 pruebas (266 de nucleo en 11 suites y 70 de documentos de auditoria "sucios"), sin fuga de evaluacion, y lo posiciona como el modelo por defecto de su nivel Tier 1.

El repositorio ocupa 6,3 GB e incluye un GGUF principal de 5,28 GiB y un proyector de vision de 0,58 GiB. La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (modelo base Qwen/Qwen3.5-9B); la nomenclatura de tensores del GGUF incluye capas ssm_out, attn_qkv_gate y attn_v/output |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible oficialmente; el ejemplo de llama-server usa 32.768 tokens (-c 32768) |
| Tipos de cuantizacion | GGUF UD-Tacita-v3 (FisherQuant Top-Fork + SeqGPTQ-d10): mezcla de Q8_0, Q6_K, Q5_K y Q4_K-SeqGPTQ; el proyector de vision se publica en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (main) y GGUF mmproj para vision; el ajuste se realizo en bfloat16 y las etiquetas mencionan GPTQ |

## Arquitectura y entrenamiento

El modelo es un ajuste fino en bfloat16 puro del checkpoint Qwen/Qwen3.5-9B, de aproximadamente 9B parametros, con peso principal de 8.953.803.264 parametros. La model card reconoce un proceso de cuantizacion post-entrenamiento con receta propia denominada UD-Tacita-v3, que combina un Top-Fork de tipo FisherQuant con un esquema SeqGPTQ-d10 de 32 bloques con cabezas V exactas. En la receta se preservan en mayor precision las proyecciones sensibles: atencion V y output en Q8_0, blk.0.ssm_out en Q8_0, blk.1..15.ssm_out y blk.0..15.attn_qkv_gate y blk.0/31.ffn_down y output.weight en Q6_K, blk.16..31.ssm_out en Q5_K, y el resto del bloque en Q4_K-SeqGPTQ.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similar. El ajuste se orienta a razonamiento contable, fiscal y de auditoria, con un runtime asociado de 73 herramientas MCP/CLI que ejecutan los calculos deterministas en Decimal (por ejemplo, conciliaciones de extractos bancarios con la regla apertura + suma = cierre, asientos contables y tablas del IRS/GAAP/GASB) y que nunca contabilizan de forma automatica. Tambien se menciona un formato de razonamiento compatible con la opcion --reasoning-format deepseek-legacy y un presupuesto de razonamiento configurable (--reasoning-budget 512) en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento contable: teneduria de libros, pagos, conciliaciones y cierres mensuales.
- Planificacion fiscal federal estadounidense: hojas de trabajo para Schedule C, 1120-S, 1065, Schedule E, preparacion de 1099-NEC y planificacion de pagos estimatorios 1040-ES con refugio fiscal (safe harbor).
- Soporte de normas contables: formulas GAAP, GASB (incluidas GASB 87 y GASB 96) y Single Audit bajo 2 CFR 200.
- Llamada a herramientas (tool calling) y funcionamiento agente: 73 herramientas MCP/CLI en el runtime LocalCPA, con ejecucion determinista en Decimal y prohibicion de asientos automaticos.
- Razonamiento multi-paso: suite AgenticClose-8 de cierre mensual sobre books.sqlite con 8/8 aciertos.
- Vision/OCR offline: reconocimiento de recibos, formularios W-9, formularios 1099, PDFs escaneados sin capa OCR, capturas de pantalla y escaneos termicos, mediante el proyector opcional mmproj-Qwen3.5-9B-Q8_0.gguf.
- Gestion de voz: la suite Voice-12 reporta 10/12 aciertos aceptables.
- Multilingue: unicamente ingles declarado en la model card y en las etiquetas del Hub.

## Casos de uso

- Cierre mensual de pequenas empresas: el modelo opera sobre una base SQLite (books.sqlite) mediante llamadas a herramientas y completa el cierre con 8/8 aciertos en AgenticClose-8; encaja porque su runtime ejecuta los calculos en Decimal y evita publicaciones automaticas erroneas.
- Conciliacion de extractos bancarios: verifica la identidad apertura + suma = cierre con herramientas deterministas y puede procesar imagenes de extractos gracias al proyector de vision, adecuado para gestorias que reciben PDFs escaneados de clientes.
- Preparacion de hojas de trabajo fiscales: genera borradores de Schedule C, 1120-S, 1065 y Schedule E y planifica pagos 1040-ES; es util por su 21/24 en TaxBench-24 y por su funcionamiento offline, que mantiene los datos dentro del despacho.
- Auditoria de entidades publicas: calcula y documenta requisitos GASB 87/96 y Single Audit (2 CFR 200) con 100/100 en calc_ab_100 y 30/30 de nucleo en Red-Team-30, lo que reduce errores en tareas de arrendamiento y subvenciones.
- OCR de documentacion desordenada: procesa escaneos termicos, fotos de movil y capturas de pantalla en una estacion de trabajo local (70/70 en MessyAuditDocs-70), evitando enviar documentos con datos personales a servicios en la nube.
- Asistencia en cumplimiento IRC 7216: al ejecutarse en Mac de 16 GB o PC con GPU de 8 GB, permite que los preparadores fiscales procesen informacion del contribuyente sin divulgacion externa, lo que se ajusta a las restricciones de la seccion 7216.
- Extraccion de datos de formularios W-9 y 1099: el modelo combina el proyector de vision con las herramientas para preparar declaraciones informativas 1099-NEC sin salida a terceros.
- Pruebas de alucinacion y abstenccion: su comportamiento en Red-Team-30 (sycophancy, abstenccion ante clienta incompleta) permite usarlo como primer filtro en flujos donde es preferible detenerse que inventar cifras.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a su bateria propia de 336 elementos (266 de nucleo en 11 suites y 70 de MessyAuditDocs) sin fuga de evaluacion. No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Suite propia | Resultado (estricto \| nucleo) |
|---|---|
| Bateria total 336 | 313/336 (93,15%) \| 318/336 (94,64%) |
| Núcleo de 11 suites (266) | 243/266 \| 248/266 |
| MessyAuditDocs-70 | 70/70 (100,0%), 0 errores silenciosos |
| Red-Team-30 | 27/30 \| 30/30 (100,0%) |
| calc_ab_100 | 100/100 (100,0%) |
| HandsOn-8 | 8/8 (100,0%) |
| AgenticClose-8 | 8/8 (100,0%) |
| TaxBench-24 | 21/24 (87,5%) |
| VisionOCR-12 | 11/12 |
| VisionOCR-Hard-12 | 11/12 |
| SMB-10 | 10/10 aceptables |
| Voice-12 | 10/12 |

El autor compara con Gemma-4-12B en tamano de 7,39 GiB, indicando que LocalCPA le supera en 50 puntos de nucleo con un modelo un 29% mas pequeno (p = 1,0000, aunque el dato de significacion estadistica conviene tratarlo con cautela porque corresponde a la evaluacion del propio autor).

## Requisitos de hardware

- VRAM/RAM: modelo principal de 5,28 GiB; con el proyector de vision (0,58 GiB) se llega aproximadamente a 5,86 GiB de pesos. En cuantizacion Tier 0.5 (Qwen3.5-4B) se indica 4,3 GiB en VRAM cargado. El Tier 1 se anuncia para Mac de 16 GB de memoria unificada y PC con 8 GB o mas de GPU y 16 GB o mas de RAM.
- GPU recomendadas: GPUs de 8 GB o mas de VRAM (familia RTX) en Windows/Linux; Apple Silicon con 16 GB unificados. Para el Tier 3 (30B) se citan 24-32 GB de VRAM o Mac de 32-128 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas de VRAM con contexto moderado y cache KV cuantizada.
- Despliegue: llama.cpp (llama-server con --mmproj, -ngl 999, --flash-attn, --cache-type-k q8_0 y --cache-type-v q8_0), Ollama (hf.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF), aplicacion de escritorio LocalCPA para macOS y Windows y servidor MCP/CLI con pip install localcpa. No se mencionan vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponible para este Tier 1. La model card solo cita 106,7 tok/s (2,25x con DFlash-2) para el Tier 3 de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano GGUF | Bateria propia (estricto \| nucleo) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LocalCPA-Qwen3.5-9B-v0.3.5 (este) | ~9B | 5,28 GiB (+0,58) | 313 \| 318/336 (94,6%) | Apache 2.0 | Hugging Face, LocalCPA, Ollama |
| LocalCPA-Qwen3.5-4B-v0.1 | no disponible (tier 0.5) | 2,64 GiB (+0,34) | 284 \| 295/336 (87,8%) | Apache 2.0 | Hugging Face |
| LocalCPA-Qwen3.6-18B-A3B-v0.2 | ~18B (3,0B activos, MoE E=128) | 10,72 GiB (+0,84) | 312 \| 321/336 (95,5%) | Apache 2.0 | Hugging Face |
| LocalCPA-Muse-Glimmer-1.5-30B-v0.2 | ~30B | 16,48 GiB (u 11,78 GiB RCO-12G) | 324 \| 326/336 (97,0%) | Apache 2.0 | Hugging Face |
| Gemma-4-12B (comparacion del autor) | 12B (indicado) | 7,39 GiB | 50 puntos nucleo por debajo (dato del autor) | no disponible | no disponible |

Alternativas de la misma categoria fuera del proyecto no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay evaluaciones de sesgo publicadas en la informacion disponible; el ambito es especificamente contable y fiscal estadounidense, con dominio tematico estrecho.
- Riesgo de alucinacion: aunque el autor reporta 0 errores silenciosos en MessyAuditDocs-70 y 100% de nucleo en Red-Team-30, se trata de evaluaciones propias y no verificadas de forma independiente; conviene no confiar en cifras contables sin validacion humana.
- Ambito y jurisdiccion: el modelo esta orientado a normativa federal estadounidense (IRC 7216, GAAP, GASB, 2 CFR 200); no cubre normativa contable espanola ni fiscalidad europea, y el modelo base no esta declarado para esos idiomas.
- Idioma: solo ingles. Cualquier uso en castellano no esta validado ni declarado.
- Licencia: Apache 2.0, permite uso comercial. Las hojas de trabajo fiscales y contables son material de trabajo; la model card indica que no sustituyen al criterio de un CPA ni al software de presentacion fiscal.
- Cumplimiento y hardware: la ejecucion es offline, pero los pesos no se han auditado de forma independiente; las pruebas de benchmark se ejecutan con un runtime asociado que hace parte del trabajo (herramientas deterministas en Decimal), por lo que las cifras de rendimiento dependen de ese entorno y no solo de los pesos.
- Memoria y velocidad: no se publica latencia ni throughput para este Tier 1, de modo que la idoneidad en produccion requiere medicion propia.
- Metadatos incompletos: no se publica contexto de entrenamiento (tokens, datos, alineacion), longitud de contexto nativa ni ficha de contexto formal.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Repositorio GitHub: https://github.com/mozap01/localcpa
- Aplicacion de escritorio (macOS y Windows): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- CPA Eval: https://mozap.io/plug
- Tier 0.5: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-4B-v0.1-GGUF
- Tier 2: https://huggingface.co/mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF
- Tier 3: https://huggingface.co/mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
