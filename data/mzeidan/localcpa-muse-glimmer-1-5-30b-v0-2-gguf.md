# mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF

## Resumen

LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF es una cuantización GGUF de un ajuste fino (post-entrenamiento) del modelo base meta-models/Muse-Glimmer-1.5-30B, orientado a contabilidad, fiscalidad y auditoría (CPA, bookkeeping, GAAP, GASB, IRC 7216, OMB Single Audit). Lo publica el usuario mzeidan dentro del proyecto LocalCPA (GitHub mozap01/localcpa), que incluye una aplicación de escritorio, un servidor MCP/CLI con 73 herramientas y un banco de evaluación propio de 266 ítems deterministas.

El modelo conserva la arquitectura del base: 52 capas densas con torre de visión nativa (ATEM), unos 27.850 millones de parámetros totales (metadatos del Hub: 27.854.794.240) y naturaleza multimodal texto-imagen. La publicación distribuye dos ficheros GGUF: los pesos de lenguaje en cuantización UD-Q4_K_XL (16,48 GiB) y un proyector de visión opcional Q8_0 (1,91 GiB) para OCR offline de recibos, W-9 y 1099.

Su relevancia actual es que el autor reporta un resultado propio de 257/266 estricto (96,62 %) y 259/266 en el núcleo (97,37 %) en su suite LocalCPA, con +17 puntos sobre el modelo base sin ajustar, y afirma que el benchmark no presenta fuga de evaluación. La licencia es Apache 2.0 y el repo ocupa 19,8 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con torre de vision nativa (ATEM), multimodal texto-imagen |
| Parametros totales | 27.854.794.240 (aprox. 27,85 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado con `-c 32768` en el ejemplo de llama-server) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL para los pesos de lenguaje (con `Q8_0` en `attn_v` y `Q6_K` en `attn_output`, `attn_gate` y `output.weight`); `Q8_0` para el proyector de vision |
| Idiomas soportados | Ingles (en); no se indican otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el ajuste se realizo en BF16 puro |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, es un transformer denso de 52 capas con torre de vision integrada mediante la arquitectura ATEM que el autor denomina "vision-language nativa". No hay componente MoE: todos los parametros se activan en cada token. El ajuste fino se realizo con LoRA puro en BF16 (`r=16`, `alpha=32`) sobre las 416 proyecciones lineales de `model.language_model.layers[0..51]`, con `gpu_layers=20` estaticas y 32 capas transmitidas una a una mediante un esquema `StreamedLayerCheckpoint` en BF16 puro. La model card menciona una relacion 3:1 de atencion deslizante, aunque el texto proporcionado se corta antes de completar ese detalle.

El post-entrenamiento se presenta como un proceso "100 % BF16 puro y con cero fuga de evaluacion". No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo se sirve con la plantilla Jinja propia de Muse-Glimmer y usa etiquetas think gestionadas por el parser `muse.cpp` de llama.cpp (funcionalidad `<|eom|>`), con un presupuesto de razonamiento configurable.

## Capacidades

- Generacion de texto y razonamiento profesional orientado a contabilidad y fiscalidad estadounidense (GAAP, GASB, IRC, Form 1040, Form 7203, ASC 842, ASC 835, ASC 230, MACRS, Schedule SE, NIIT, § 199A QBI, OMB Single Audit, 2 CFR 200).
- Capacidades de vision por computador mediante la torre integrada y el proyector `mmproj` Q8_0: OCR offline de recibos, formularios W-9 y 1099, incluidos escaneos inclinados o borrosos de movil segun los resultados reportados.
- Uso de herramientas (tool calling) y modo conversacional compatible con endpoints estilo OpenAI (`endpoints_compatible`).
- Razonamiento agentico multirribujo: la suite `AgenticClose-8` evalua cierres mensuales sobre un `books.sqlite` real; el autor advierte de que el modelo nunca publica asientos automaticamente y que las operaciones contables se delegan a herramientas deterministas en `Decimal`.
- Modo de razonamiento con presupuesto ajustable (`reasoning_effort` bajo, medio, alto, xhigh segun la plantilla Jinja); la documentacion recomienda `reasoning_effort:"low"` y `--reasoning-budget 640`.
- Abstención controlada: la suite de red-team incluye refusal por adulacion, abstencion ante informacion incompleta de cliente y etiquetas `NEEDS_FACTS`.
- Solo ingles; no se documentan capacidades multilingues ni de audio.

## Casos de uso

- Cierre mensual contable sobre libros SQLite: el modelo consume un `books.sqlite` mediante las herramientas del servidor LocalCPA y ejecuta conciliaciones (apertura + sumatorio = cierre), comprobaciones de mayor y tablas IRS/GAAP/GASB con aritmetica exacta en `Decimal`. Es adecuado porque el autor reporta 8/8 en AgenticClose-8 y porque el post-entrenamiento se centro en esa tarea.
- OCR de recibos, W-9 y 1099 para despachos: sirviendo el modelo con el proyector `mmproj` Q8_0 en llama.cpp, se procesan imagenes en local sin envio a la nube. El autor reporta 12/12 en recibos limpios y 12/12 en escaneos inclinados o borrosos.
- Preparacion fiscal de clientes particulares y S-Corp: la suite TaxBench-24 cubre Form 1040 con la legislacion OBBBA 2026, reparto de compensacion en S-Corp a cuatro vias, base de Form 7203, acantilados de EMTR y Form 2210. Se integraria como asistente de borrador con revision humana final.
- Calculos de arrendamientos y bonos bajo ASC 842 y ASC 835: el modelo delega el calculo determinista en herramientas contables; la suite `calc_ab_100` reporta 10/10 en cada categoria tecnica.
- Auditorias de entidades sin animo de lucro y receptoras de fondos federales: GASB 34, GASB 87/96 y OMB Single Audit con citas de 2 CFR 200; la suite Red-Team-30 reporta 29/30 con trampas entre estandares.
- Redaccion de comunicaciones a clientes sin jerga y triaje rapido de planes de cuentas: la suite HandsOn-8 reporta 8/8, incluyendo reparto por voz y "chaser" sin jerga.
- Asistencia fiscal y contable en una LAN de oficina: el modelo cabe en una workstation con 24-32 GB de VRAM o en un servidor de oficina y expone una API OpenAI-compatible en `http://127.0.0.1:18080/v1` para conectar la aplicacion de escritorio LocalCPA (macOS y Windows).

## Benchmarks y rendimiento

Los benchmarks proceden de la suite propia LocalCPA (266 items, "cero fuga de evaluacion" segun el autor) y no son estandares publicos como MMLU o HumanEval.

| Suite | Resultado reportado |
|---|---|
| LocalCPA total (266 items) | 257/266 estricto (96,62 %) \| 259/266 nucleo (97,37 %) |
| Mejora sobre Muse-Glimmer-1.5-30B base | +17 estricto \| +17 nucleo (base: 240\|242); bootstrap pareado 10.000 remuestreos, IC 95 % [+8, +27], p = 1,0000 |
| TaxBench-24 (1040 OBBBA 2026, S-Corp, Form 7203, EMTR, Form 2210) | 24/24 (100,0 %) |
| Red-Team-30 | 29/30 estricto \| 29/30 nucleo (96,7 %) |
| HandsOn-8 | 8/8 (100,0 %) |
| AgenticClose-8 (`books.sqlite` en directo) | 8/8 (100,0 %) |
| Vision OCR limpio (recibos/W-9/1099) | 12/12 (100,0 %) |
| VisionOCR-Hard-12 (escaneos inclinados o borrosos) | 12/12 (100,0 %) |
| calc_ab_100 (calculadoras contables y fiscales) | 99/100 (99,0 %): 10/10 ASC 842, 10/10 ASC 835, 10/10 MACRS, 10/10 1040, 10/10 Schedule SE, 10/10 Cap Gains y NIIT, 10/10 § 199A QBI, 10/10 GASB 34, 9/10 OMB Single Audit, 10/10 ASC 230 |
| MultiNiche-20 | 19/20 (95,0 %) |
| AccountantLife-30 | 27/30 (90,0 %) |
| VoiceToSplit-12 | 11/12 (91,7 %) |
| SMB Write-Up-10 | 8/10 estricto \| 10/10 aceptable |

No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,2 GiB con Q8_0 para el proyector de vision y KV cache de 32K tokens, segun la model card.
- Equipos objetivo: MacBook Pro y Mac Studio con 32-128 GB de memoria unificada, workstations con GPU RTX de 24-32 GB y servidores LAN de oficina.
- Cabida en GPU de consumo: el autor no lo indica explicitamente; por tamano (16,48 GiB de pesos Q4_K_XL + 1,91 GiB del proyector + KV cache de 32K) en principio no encaja en GPUs de 24 GB con contexto completo, y si en configuraciones de 32 GB o superiores con cuantizacion mixta de mayor compresion (no distribuida en este repo).
- Alternativas del mismo autor para hardware mas ligero: `mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF` (5,28 GiB, 16 GB Mac / 8 GB GPU), `mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF` (10,5 GiB, MoE E=128) y `mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF` (19,84 GiB, MoE E=256).
- Despliegue: llama.cpp >= b13726 (commit 5ddea817b) con `mtmd` y soporte `muse.cpp`, servido con `llama-server -ngl 999 -c 32768 -fa on --jinja --reasoning-format deepseek --reasoning-budget 640 --reasoning-preserve --chat-template-kwargs '{"reasoning_effort":"low"}'`.
- No se publican cifras de latencia ni de throughput. Requiere un build de llama.cpp con los PRs de `muse-glimmer-1.5` `mtmd` (#35153) y de etiquetas think `<|eom|>` (#35283).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LocalCPA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Muse-Glimmer-1.5-30B-v0.2 (este) | 27,85 B densos | 32.768 | 257/266 estricto | Apache-2.0 | GGUF en HF, 19,8 GB |
| LocalCPA-Qwen3.5-9B-v0.3.5 | 9 B (reportados por nombre) | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF, 5,28 GiB |
| LocalCPA-Qwen3.5-18B-A3B-v0.2 | 18 B MoE (E=128) | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF, 10,5 GiB |
| LocalCPA-Qwen3.5-35B-A3B-v0.1 | 35 B MoE (E=256) | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF, 19,84 GiB |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | 240\|242 (base, sin ajustar) | no disponible | modelo base de meta-models |

Los tres modelos LocalCPA-Qwen3.5 se citan como alternativas de hardware del mismo ecosistema; no hay en la informacion datos comparativos de benchmarks ni de licencia para ellos.

## Limitaciones y advertencias

- Solo idioma ingles: no hay soporte multilingue documentado y la licencia no lo restringe, pero el ajuste es especifico de derecho fiscal y contable estadounidense (IRC, GAAP, GASB, OMB).
- Sessiones largas de razonamiento: la documentacion advierte de que fijar `--reasoning-budget <= 240` puede cerrar mid-frase la etiqueta `<|eom|>` dentro del bloque de razonamiento y provocar llamadas redundantes de verificacion a herramientas; se recomienda `--reasoning-budget 640` con `reasoning_effort:"low"`.
- Riesgo de alucinacion en citas normativas y cifras: incluso el mejor resultado de la suite Red-Team-30 es 29/30, con fallo puntual en trampas entre estandares; el autor enfatiza que el modelo "nunca publica asientos automaticamente" y que las operaciones contables deben ir a herramientas deterministas en `Decimal`.
- El servidor de aplicacion depende de las herramientas LocalCPA (73 herramientas MCP/CLI) para un funcionamiento fiable; usar los pesos por si solos sin esas herramientas reduce las garantias de exactitud aritmetica.
- Las evaluaciones son autoinformadas con la suite propia del autor y no con benchmarks estandar independientes; no hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.
- No se dispone de informacion sobre sesgos del ajuste, composicion del dataset de post-entrenamiento, resistencia a jailbreak fuera de la suite Red-Team-30 ni sobre latencia en produccion.
- El repo incluye solo una cuantizacion UD-Q4_K_XL y el proyector Q8_0; no hay variantes de menor tamano para GPUs de 16 GB o menos.
- El modelo tiene un unico commit en el Hub (descargas 0, likes 0) en el momento de esta ficha; la licencia Apache-2.0 cubre los pesos distribuidos, pero la responsabilidad por el uso profesional contable o fiscal es del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (ruta de Hugging Face; no se aporta URL directa en la informacion proporcionada)
- Repositorio del proyecto localcpa: https://github.com/mozap01/localcpa
- Aplicacion de escritorio (macOS y Windows): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- Suite de evaluacion CPA (mozap.io/plug): https://mozap.io/plug
- Modelo ligero relacionado: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Modelo MoE relacionado 18B: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-18B-A3B-v0.2-GGUF
- Modelo MoE relacionado 35B: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-35B-A3B-v0.1-GGUF
