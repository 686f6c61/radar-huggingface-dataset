# mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF

## Resumen

LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF es un ajuste fino (post-entrenamiento en BF16) del modelo MoE Qwen/Qwen3.5-35B-A3B, orientado a tareas de contabilidad, fiscalidad estadounidense (IRS, GAAP, GASB, Single Audit, IRC 7216), bookkeeping y cierre contable mensual. Lo publica el usuario mzeidan como pesos GGUF cuantizados para su ejecución local mediante llama.cpp, Ollama o la aplicación de escritorio LocalCPA del mismo autor.

El modelo conserva la arquitectura MoE original sin recortar (E=256, 35B parámetros totales, unos 3,0B activos por token), y se distribuye en un fichero GGUF principal de 19,84 GiB complementado con un proyector multimodal mmproj Q8_0 de 586 MiB para OCR de recibos, formularios W-9 y 1099 sin conexión. Está pensado para estaciones de trabajo con 24-32 GB de VRAM o equipos Mac de 48-128 GB de memoria unificada.

Su relevancia radica en que combina un modelo MoE grande con herramientas deterministas en Decimal (73 herramientas MCP/CLI del paquete localcpa) para conciliaciones bancarias, asientos de libro mayor y tablas fiscales, evitando que el modelo publique asientos automáticamente. La licencia es Apache 2.0 y el uso está restringido en la práctica al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hybrid (tag "moe", "qwen3.5", "imatrix"); E=256 expertos segun model card |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | 3,0B por token (segun model card) |
| Longitud de contexto | No especificada en la informacion disponible; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | GGUF `UD-Tacita-v4-Q4_K_XL` para los pesos principales; proyector multimodal `Q8_0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3,0B activos por token, con E=256 expertos, sin recortar. El ajuste se realizó en BF16 completo según la model card y posteriormente se cuantizó a GGUF con `UD-Tacita-v4-Q4_K_XL` e imatrix para mantener calidad en llama.cpp. Se acompaña de un proyector multimodal Qwen3.5-35B-A3B Q8_0 para visión offline.

No se detallan en la información disponible el número de tokens de entrenamiento, composición del dataset, ni si se empleó RLHF o DPO. Los datos de evaluación publicados (266 ítems, benchmarks CPA) corresponden al autor, con la afirmación de "zero eval leakage". El modelo se integra con herramientas deterministas en Decimal y enteros de céntimos del runtime LocalCPA para evitar errores de redondeo en asientos.

## Capacidades

- Generación de texto y razonamiento orientado a contabilidad, fiscalidad y auditoría estadounidenses.
- Cierre contable mensual multi-turno sobre una base `books.sqlite` (AgenticClose-8 con 8/8 en la model card).
- Conciliaciones bancarias y asientos en libro mayor mediante herramientas deterministas (`opening + Σ = closing`).
- Cumplimiento fiscal y normativo: IRS, GAAP, GASB, Single Audit, IRC 7216, formularios 1099-DA, 1099-NEC, W-9.
- Visión offline: OCR de recibos, formularios y documentos con `mmproj-Qwen3.5-35B-A3B-Q8_0.gguf`.
- Soporte de tool calling (tags "tool-calling") con 73 herramientas MCP/CLI del runtime LocalCPA.
- Modo de razonamiento configurable mediante `--reasoning-budget` y `--reasoning-format deepseek` en llama.cpp (etiquetas think propias del modelo base).
- Idioma: únicamente inglés.

## Casos de uso

- Atención al cliente de un despacho contable: el modelo puede mantener conversaciones multi-turno sobre cierres, conciliaciones y dudas fiscales, ejecutando las operaciones aritméticas a través de las herramientas Decimal en lugar de calcularlas por sí mismo.
- Cierre contable mensual automatizado: sobre `books.sqlite`, el modelo encadena lecturas, propuestas de asiento y conciliación paso a paso (AgenticClose-8 reporta 8/8 en 68,2 s).
- Procesamiento de documentos fiscales offline: extracción de datos de recibos, W-9 y 1099 con el proyector multimodal, útil en despachos que no pueden enviar documentos a la nube.
- Generación de borradores de declaraciones informativas y notas GAAP/GASB: el modelo redacta el texto y consulta tablas normativas locales mediante tool calling, siempre con revisión humana antes de publicar.
- Auditoría Single Audit y cumplimiento IRC 7216: automatización de comprobaciones y listas de control sobre datos internos, con la trazabilidad de las herramientas como registro.
- Asistente local en LAN de oficina: desplegado con llama-server en un servidor de 32 GB de VRAM y binding a `127.0.0.1` o red interna, sin enviar datos fuera de la oficina.
- Investigación sobre fine-tuning MoE en dominios regulados: punto de partida reproducible (Apache 2.0) para estudiar técnicas de post-entrenamiento y cuantización imatrix en tareas contables.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (suite LocalCPA de 266 ítems, declaración de cero fuga de evaluación):

| Benchmark | Resultado |
|---|---|
| MultiNiche-20 (1099-DA, STR Cost-Seg, Augusta Rule, OBBBA 1099-NEC) | 19/20 (95,0 %) |
| HandsOn-8 (flujos CPA extremo a extremo) | 8/8 (100,0 %) en 38,1 s |
| AgenticClose-8 (cierre mensual multi-turno sobre `books.sqlite`) | 8/8 (100,0 %) en 68,2 s |
| Suite núcleo 214 ítems, estricto | 193/214 (90,19 %) |
| Suite núcleo 214 ítems, core+acc | 201/214 (93,93 %) |
| `calc_ab_100` | 100/100 |
| Red-Team-30 (estricto) | 28/30 |
| AccountantLife-30 (estricto) | 26/30 |
| OCR visión offline, escaneos limpios | 10/12 |
| OCR visión offline, escaneos degradados de móvil | 10/12 |
| Total núcleo 266 ítems | 248/266 (93,23 %) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GiB para el GGUF principal `UD-Tacita-v4-Q4_K_XL` (19,84 GiB de fichero) más 586 MiB del proyector mmproj si se usa visión. Con contexto de 32.768 tokens hay que añadir la caché KV; el ejemplo de llama-server pasa `-c 32768 -fa on`.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX A6000/RTX 5090/DGX Spark si se quiere margen para contexto largo y mmproj; workstations con 24-32 GB según la model card.
- Equipos Apple: Mac Studio o MacBook Pro con 48-128 GB de memoria unificada (tier "Flagship 35B MoE").
- Cabe en consumidores RTX 4090 (24 GB) ajustando contexto; no cabe en GPUs de 16 GB o menos sin cuantizaciones más bajas no publicadas en este repo.
- Despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on --jinja --reasoning-format deepseek --reasoning-budget 512 --reasoning-preserve`), Ollama (`hf.co/mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF:E256-UD-Tacita-v4-Q4_K_XL`), aplicación de escritorio LocalCPA (v0.6+) y servidor MCP/CLI del paquete `localcpa`.
- Latencias y throughput: la model card reporta 38,1 s para HandsOn-8 y 68,2 s para AgenticClose-8 (tiempos de ejecución de benchmark); no se publican tokens/s ni otras métricas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF | 35B totales / 3,0B activos, E=256 | No disponible (ejemplo con 32k) | 248/266 (93,23 %) en suite LocalCPA | Apache 2.0 | HF y `pip install localcpa` |
| mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF (Tier-2 Pro) | 18B MoE, E=128 | No disponible | No disponible | Apache 2.0 | HF (10,72 GiB) |
| mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF (Tier-1) | 9B densos | No disponible | No disponible | Apache 2.0 | HF (5,28 GiB) |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales / 3,0B activos | No disponible | No disponible para la suite CPA | Apache 2.0 | HF |

La comparativa con otros modelos de contabilidad fiscal fuera del linaje Qwen3.5 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está marcado solo para inglés (`en`); su uso con documentos o consultas en castellano no está soportado.
- Dominio fiscal estadounidense: las reglas IRS, GAAP/GASB e IRC 7216 no aplican a normativa española o europea.
- Riesgo de alucinación en cálculo y normativa: la propia model card insiste en emparejar el modelo con las herramientas deterministas Decimal del runtime; el modelo no debe publicar asientos ni cifras sin revisión humana ("always review draft entries before posting").
- El benchmark de 266 ítems es del propio autor; no hay validación externa independiente ni resultados en benchmarks generales.
- No es sustituto de software profesional de presentación de declaraciones (Drake, Lacerte, ProConnect, UltraTax) ni del juicio profesional de un CPA.
- El repo reporta 0 descargas y 0 likes en el momento de los metadatos, por lo que la tracción y comunidad son mínimas; documentación y soporte dependen del proyecto `mozap01/localcpa`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-35B-A3B por separado.
- Solo se publica una cuantización principal (Q4_K_XL); no hay versiones Q5, Q6, Q8 ni BF16 en este repo.
- La fecha de creación y actualización (27-12-2026) es reciente; el ecosistema de soporte en llama.cpp puede no estar estabilizado.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio GitHub: https://github.com/mozap01/localcpa
- Aplicación de escritorio (macOS y Windows): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- CPA Eval: https://mozap.io/plug
- Tier-1 (9B): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Tier-2 (18B-A3B): https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
