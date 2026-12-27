# mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF

## Resumen

LocalCPA-Qwen3.5-18B-A3B-v0.2 es un modelo de lenguaje especializado en contabilidad, auditoria y planificacion fiscal para pequenas empresas, desarrollado por mzeidan (proyecto LocalCPA). Se construye mediante un proceso de "model carving" sobre el modelo base Qwen/Qwen3.5-35B-A3B, reduciendo su mezcla de expertos de 256 a 128 expertos uniformes (E=128) para obtener un modelo MoE de 18.543.997.568 parametros totales con aproximadamente 3.0B de parametros activos por token.

El modelo resuelve el problema de disponer de asistencia contable y fiscal fiable sin conexion a internet ni exposicion de datos sensibles, gracias a su cumplimiento con IRC § 7216 (proteccion de informacion fiscal del contribuyente). Esta disenado para funcionar junto a la aplicacion LocalCPA y su servidor MCP/CLI de 73 herramientas, donde el modelo razona y decide que herramientas invocar mientras las operaciones aritmeticas y de partida doble se ejecutan de forma determinista.

Es relevante ahora porque ofrece un equilibrio entre capacidad y requisitos de hardware: la cuantizacion principal Q4_K_XL ocupa 10,72 GiB y esta pensada para Macs Apple Silicon de 24-36 GB y estaciones Windows/Linux con 16 GB de GPU o 24 GB de RAM, con soporte opcional de vision OCR para recibos, formularios W-9 y 1099.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen3.5-35B-A3B, carve E=128 uniforme |
| Parametros totales | 18.543.997.568 (aprox. 18.54B) |
| Parametros activos | Aprox. 3.0B por token |
| Longitud de contexto | 32768 tokens (segun configuracion de ejemplo en llama-server) |
| Tipos de cuantizacion | GGUF; variante publicada UD-Tacita-Imatrix-Q4_K_XL; proyector vision Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B, una arquitectura MoE de Qwen3.5 con 256 expertos. Mediante un proceso de "model carving" se redujo a una mezcla de 128 expertos uniformes, conservando aproximadamente 18,54B de parametros totales y 3,0B activos por token. La cuantizacion publicada es UD-Tacita-Imatrix-Q4_K_XL, generada con calibracion imatrix y pensada para ejecutarse en llama.cpp estandar.

La model card indica que el entrenamiento se realizo "en 100% BF16 puro" a partir de la mezcla E=128 resultante del carve. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similar. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles orientada a contabilidad, bookkeeping, fiscalidad federal y auditoria.
- Razonamiento multi-paso y modo de razonamiento configurable (la model card muestra `--reasoning-format deepseek` y `--reasoning-budget 512`, con etiquetas think).
- Tool calling y function calling, disenado para integrarse con el servidor MCP/CLI de 73 herramientas de LocalCPA.
- Capacidades agenticas: ejecucion de cierres mensuales multi-turno sobre una base de datos SQLite (`books.sqlite`), con operaciones deterministas en `Decimal` y centavos enteros.
- Vision offline mediante proyector mmproj Q8_0 para OCR de recibos, formularios W-9 y 1099.
- Conocimiento especializado en marcos y normativa: GAAP, GASB, Single Audit, IRC § 7216, formularios 1099-DA, 1099-NEC, reglas como Augusta Rule y cost-segregation para STR.
- Cumplimiento de IRC § 7216 para manejo de informacion fiscal, orientado a despliegue local.
- Idioma: solo ingles.

## Casos de uso

- Cierre mensual contable automatizado: el modelo coordina una secuencia multi-turno de conciliaciones y asientos sobre `books.sqlite` invocando herramientas deterministas de LocalCPA, util para despachos y pequenos negocios con libros en local; la suite AgenticClose-8 documentada lo respalda con 8/8.
- Conciliacion de extractos bancarios: el modelo razona sobre apertura + suma de movimientos = cierre y delega el calcular/SQL en herramientas Decimal, reduciendo errores aritmeticos frente a un LLM generico.
- Planificacion fiscal federal para pequena empresa: consultas sobre 1099-DA, 1099-NEC, Augusta Rule y cost-segregation en un entorno offline con cumplimiento IRC § 7216.
- OCR de documentacion contable: con el proyector mmproj Q8_0 el modelo puede extraer datos de recibos, W-9 y 1099 fotografiados con movil, util para captura de gastos sin salida a la nube.
- Soporte a auditores y preparadores bajo frameworks GAAP/GASB y Single Audit: generacion de borradores y tablas de referencia antes de revision profesional.
- Asistente de atencion al contribuyente en despacho pequeno: conversaciones multi-turno con 32k tokens de contexto y razonamiento configurable, siempre con revision humana antes de publicar asientos.
- Automatizacion de entrada de gastos en pipeline contable: function calling sobre herramientas de localcpa permite insertar partidas en borrador (el runtime "never auto-posts"), integrar con CI/CD interno o scripts de contabilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (suite LocalCPA de 266 items, sin fuga de evaluacion):

| Suite | Resultado |
|---|---|
| Total Core Score (266 items) | 250/266 (93,98%) |
| Core 7-Suite (214 items) | 195/214 estricto (91,12%) / 203/214 core+acc (94,86%) |
| AccountantLife-30 | 27/30 (90,0%) |
| calc_ab_100 | 100/100 (100,0%) |
| TaxBench-24 (ciego) | 21/24 (87,5%) |
| Voice-12 | 11/12 (91,7%) |
| Red-Team-30 | 22/30 estricto / 27/30 core (1,85x mas rapido que el 9B denso) |
| MultiNiche-20 | 18/20 (90,0%) |
| AgenticClose-8 (cierres sobre books.sqlite) | 8/8 (100,0%) en 59,3 s |
| Vision OCR (mmproj Q8_0, limpio) | 11/12 (91,7%) |
| Vision OCR (escaneos moviles degradados) | 10/12 (83,3%) |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/RAM para inferencia: los pesos Q4_K_XL ocupan 10,72 GiB (11.510.798.528 bytes); anadir 586 MiB si se carga el proyector vision.
- Hardware objetivo segun la model card: Macs Apple Silicon de 24-36 GB y estaciones Windows/Linux con GPU de 16 GB o mas o 24 GB de RAM.
- Cabe en GPU consumer de gama alta (RTX 4090 de 24 GB, RTX 4080 de 16 GB con margen ajustado) y en trabajo con offload parcial; no cabe con comodidad en GPUs de 8-12 GB sin cuantizacion adicional.
- Despliegue: llama.cpp (`llama-server`), Ollama, y aplicacion de escritorio LocalCPA (macOS y Windows) con verificacion SHA-256 y binding a `127.0.0.1`.
- Configuracion recomendada: `-ngl 99 -c 32768 -fa on --jinja --reasoning-format deepseek --reasoning-budget 512`.
- Latencia y throughput: la model card cita 1,85x mas rapido que el modelo 9B denso en Red-Team-30 y ejecucion de AgenticClose-8 en 59,3 s; no se dan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Resultado en suite LocalCPA |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-18B-A3B-v0.2 (este) | 18,54B totales / 3,0B activos (MoE E=128) | 32.768 tokens | Apache-2.0 | CPA pequena empresa | 250/266 (93,98%) |
| LocalCPA-Qwen3.5-9B-v0.3.5 | 9B denso | no disponible | no disponible | CPA pequena empresa | inferior al 18B segun la model card |
| LocalCPA-Qwen3.5-35B-A3B-v0.1 | 35B totales (MoE E=256 sin carve) | no disponible | no disponible | CPA pequena empresa | inferior al 18B segun la model card |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales MoE E=256 | no disponible | no disponible | proposito general | no disponible |

## Limitaciones y advertencias

- Idioma limitado a ingles; no hay soporte multilingue declarado.
- Especializacion estrecha: el ajuste hacia contabilidad, fiscalidad y auditoria puede degradar la calidad en tareas generales fuera de ese dominio.
- No sustituye software profesional de presentacion de declaraciones (Drake, Lacerte, ProConnect, UltraTax) ni el juicio profesional de un CPA; la model card indica explicitamente revisar los borradores antes de publicar asientos.
- El modelo depende del runtime LocalCPA para la ejecucion determinista; sin sus herramientas, el riesgo de alucinacion aritmetica o normativa aumenta.
- El runtime "never auto-posts": no realiza publicaciones automaticas en libros contables reales.
- Resultados de benchmarks proceden del propio autor (suite LocalCPA sin fuga documentada), con 0 descargas y 0 likes en el Hub en la fecha de creacion del informe.
- La version v0.2 es reciente (creada el 2026-12-27), por lo que aun no existe validacion independiente amplia.
- Vision OCR degradada (10/12) en escaneos moviles de baja calidad.
- Licencia Apache-2.0 permite uso comercial, pero el cumplimiento de IRC § 7216 recae en el operador del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
- GitHub LocalCPA: https://github.com/mozap01/localcpa
- Aplicacion de escritorio: https://github.com/mozap01/localcpa/releases/latest
- PyPI: https://pypi.org/project/localcpa/
- CPA Eval: https://mozap.io/plug
- Tier-1 (9B denso): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Tier-3 (35B-A3B E=256): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
