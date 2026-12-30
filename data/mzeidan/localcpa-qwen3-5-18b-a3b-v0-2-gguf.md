# mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF

## Resumen
LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF es un modelo especializado en contabilidad, conciliacion bancaria, auditoria y planificacion fiscal federal estadounidense, publicado por el usuario mzeidan para el proyecto LocalCPA. Parte de Qwen/Qwen3.5-35B-A3B y se obtiene mediante un recorte uniforme de mezcla de expertos (model carving) con E=128, lo que reduce la huella a 18,54 mil millones de parametros totales con 3,0 mil millones activos por token. La cuantizacion distribuida es UD-Tacita-Imatrix-Q4_K_XL en GGUF, con un archivo principal de 10,72 GiB.

El modelo esta pensado para ejecutarse en local en Macs Apple Silicon de 24-36 GB y estaciones Windows/Linux con GPU RTX de 16 GB o mas o 24 GB de RAM. Su licencia Apache 2.0 y su diseno orientado a IRC 7216 y al manejo offline de datos financieros lo hacen interesante para despachos contables pequenos que no pueden enviar documentos fiscales a servicios en la nube. Aunque es un modelo de proposito general en arquitectura, la evaluacion y el ajuste del autor se centran en tareas de cierre contable, conciliacion, OCR de recibos y planificacion fiscal.

Su relevancia ahora reside en la combinacion de un MoE eficiente (3B activos), soporte de tool calling y vision opcional mediante un proyector mmproj, y su integracion con un runtime de 73 herramientas MCP/CLI que ejecuta operaciones contables deterministas en Decimal sin publicar asientos automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen3.5-35B-A3B recortado a E=128 expertos) |
| Parametros totales | 18.543.997.568 (~18,54B) |
| Parametros activos | 3,0B por token |
| Longitud de contexto | no disponible (en la receta de llama-server se sugiere `-c 32768`, pero el autor no publica el limite oficial) |
| Tipos de cuantizacion | UD-Tacita-Imatrix-Q4_K_XL (GGUF); proyector vision Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Se trata de un modelo de mezcla de expertos derivado de Qwen/Qwen3.5-35B-A3B. El autor aplica un recorte uniforme de expertos con E=128 (frente a los E=256 del base) y afirma haber entrenado los pesos en BF16 puro, manteniendo 18,54B totales y 3,0B activos por token, lo que reduce el coste de inferencia frente a un denso de tamano equivalente.

Segun la model card, el entrenamiento o ajuste se orienta a tareas de CPA: escritura contable, conciliacion, auditoria, planificacion fiscal y manejo de normativa estadounidense (GAAP, GASB, Single Audit, IRC 7216). No se especifica el numero de tokens entrenados ni la composicion del dataset, ni se confirma el uso de RLHF o DPO. La cuantizacion emplea imatrix, lo que sugiere calibracion de importancia para preservar calidad en Q4_K_XL. Se distribuye tambien un proyector multimodal Q8_0 (mmproj) para OCR de recibos y formularios W-9/1099.

## Capacidades
- Generacion de texto conversacional y multirronda en ingles.
- Escritura contable y conciliacion bancaria asistida (opening + suma = closing) combinada con herramientas Decimal del runtime.
- Razonamiento fiscal y normativo: GAAP, GASB, Single Audit, IRC 7216, 1099-DA, 1099-NEC, regla de coste por segmento, regla de Augusta y OBBBA.
- Tool calling / function calling integrado con el servidor MCP/CLI de 73 herramientas del proyecto LocalCPA.
- Razonamiento de varios pasos en cierres mensuales guiados por herramientas (benchmark AgenticClose-8).
- Capacidad multimodal opcional de OCR offline de recibos, formularios y documentos degradados mediante el proyector mmproj.
- Modo de razonamiento con etiquetas think y presupuesto de razonamiento (se recomienda `--reasoning-format deepseek --reasoning-budget 512`).
- Idiomas: solo ingles.

## Casos de uso
- Conciliacion bancaria automatica: emparejar movimientos del extracto con asientos del libro usando las herramientas deterministas del runtime, con el modelo proponiendo los match y revisando los descuadres antes de que un contable los apruebe.
- Cierre mensual asistido: guiar un flujo de varias fases (ingreso de saldos, posteos, ajustes y cierre) sobre una base SQLite, apoyandose en su capacidad de razonamiento multi-paso y tool calling.
- Preparacion de borradores de escritura contable para pequenas empresas: clasificar transacciones, sugerir cuentas GAAP y generar resumenes explicativos sin publicar asientos automaticamente.
- OCR offline de recibos y formularios W-9/1099: extraer campos clave de documentos escaneados o fotografiados con movil empleando el proyector Q8_0 y revisar las extracciones antes de registrarlas.
- Asistencia en planificacion fiscal federal: responder consultas sobre reglas 1099-DA, 1099-NEC o Single Audit y producir notas de soporte para el despacho, siempre como complemento y no sustituto del software de declaracion.
- Revision de consistencia y deteccion de errores en documentos contables: auditar borradores y resaltar anomalies o datos faltantes antes de la revision humana.
- Despliegue como asistente privado en despacho: ejecutar como 1-clic en la app de escritorio LocalCPA, con modelo descargado localmente, verificacion SHA-256 y bind a 127.0.0.1.

## Benchmarks y rendimiento
Los datos publicados corresponden a la suite propia del autor, no a benchmarks academicos estandar.

| Prueba | Resultado |
|---|---|
| Total Core (266 items) | 250/266 (93,98%) |
| Core 7-Suite (214 items, estricto) | 195/214 (91,12%) |
| Core 7-Suite (core+acc) | 203/214 (94,86%) |
| AccountantLife-30 | 27/30 (90,0%) |
| calc_ab_100 | 100/100 (100,0%) |
| TaxBench-24 (blind) | 21/24 (87,5%) |
| Voice-12 | 11/12 (91,7%) |
| Red-Team-30 | 22/30 estricto, 27/30 core (1,85x mas rapido que el 9B denso segun el autor) |
| MultiNiche-20 | 18/20 (90,0%) |
| AgenticClose-8 | 8/8 (100,0%) en 59,3 s |
| Vision OCR offline (mmproj Q8_0) | 11/12 (91,7%) limpio; 10/12 (83,3%) en escaneos degradados |

No se publican resultados en benchmarks externos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- Tamano principal GGUF: 10,72 GiB (mas 586 MiB si se activa la vision con mmproj).
- Objetivo del autor: Macs Apple Silicon de 24-36 GB y estaciones Windows/Linux con 16 GB o mas de VRAM o 24 GB o mas de RAM.
- GPU recomendadas: RTX con 16 GB o mas; el modelo cabe en GPU consumer con ese nivel de VRAM; no se recomienda en tarjetas de 8-12 GB (el tier 9B del autor esta pensado para 8 GB de GPU o 16 GB de Mac).
- Opciones de despliegue: `llama-server` de llama.cpp (opcion sugerida), Ollama (`ollama run hf.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF:E128-UD-Tacita-Imatrix-Q4_K_XL`) y la app de escritorio LocalCPA.
- Parametros sugeridos por el autor: `-ngl 99 -c 32768 -fa on --jinja --no-webui`.
- Latencia y throughput: no disponibles salvo la observacion del autor de que el bloque de prueba Red-Team-30 es 1,85x mas rapido que el 9B denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-18B-A3B-v0.2 (este) | 18,54B total / 3,0B activos | no disponible | Contabilidad, auditoria, fiscal | apache-2.0 | HF + runtime LocalCPA |
| LocalCPA-Qwen3.5-9B-v0.3.5 | no disponible | no disponible | Tier-1 estandar, 5,28 GiB | no disponible | HF (mzeidan) |
| LocalCPA-Qwen3.5-35B-A3B-v0.1 | 35B (E=256 sin recortar) | no disponible | Tier-3 flagship, 19,84 GiB | no disponible | HF (mzeidan) |
| LocalCPA-Qwen3.6-18B-A3B-v0.2 | no disponible | no disponible | Sucesor Tier-2 (321/336 core) | no disponible | HF (mzeidan) |

## Limitaciones y advertencias
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion en un dominio normativo sensible; la model card advierte explicitamente de revisar los borradores antes de contabilizarlos.
- Restricciones de licencia: apache-2.0 permite uso comercial amplio, pero la IrC 7216 y la normativa profesional del CPA son requisitos del caso de uso, no de la licencia del modelo.
- Disenado para trabajar complementado con las herramientas deterministas de LocalCPA; no es un sustituto de software de declaracion (Drake, Lacerte, ProConnect, UltraTax) ni del criterio profesional.
- Posee una carrera corta en el ecosistema (publicado 2026-12-27, 0 likes, 1.256 descargas) y el autor ya ha publicado un sucesor (Qwen3.6-18B-A3B-v0.2 con 321/336 core), lo que sugiere revisiones frecuentes.
- Los benchmarks publicados son de mezcla propia y 266 items; no equivalen a evaluaciones academicas externas.
- El OCR multimodal solo se ha verificado con 12 casos; no esta pensado para documentos de alta densidad tipografica compleja.
- Requiere un runtime especifico con servidor de herramientas para que las operaciones aritmeticas y de escritura sean deterministas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
- GitHub del proyecto: https://github.com/mozap01/localcpa
- Descargas de escritorio LocalCPA: https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- Evaluacion CPA: https://mozap.io/plug
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Sucesor Tier-2: https://huggingface.co/mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF
- Flagship Tier-3: https://huggingface.co/mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF
- Tier-1 estandar (9B): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Tier-3 sin recortar (35B): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF
