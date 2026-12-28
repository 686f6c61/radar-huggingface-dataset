# mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF

## Resumen

LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF es una version cuantizada en GGUF del modelo LocalCPA-Qwen3.6-18B-A3B-v0.2, un modelo especializado en contabilidad, cierre de libros, fiscalidad estadounidense y auditoria para pequenas y medianas empresas, desarrollado por el usuario de Hugging Face mzeidan y publicado bajo licencia Apache-2.0. El modelo constituye el nivel "Tier 2" (Pro) de una familia de cuatro variantes de LocalCPA y esta pensado como el modelo offline de referencia para equipos Apple Silicon de 24-36 GB de memoria unificada y estaciones de trabajo Windows/Linux con GPU RTX de 16 GB o mas.

Tecnicamente es un "carve" (poda estructurada de expertos) del modelo base Qwen/Qwen3.6-35B-A3B, con 18.543.997.568 parametros totales y 3.0B de parametros activos por token en una arquitectura MoE de 128 expertos enrutados de forma uniforme (denominada E=128). El autor indica que el entrenamiento se realizo integramente en bfloat16 y que el modelo se disena para emparejarse con el runtime LocalCPA (app de escritorio y servidor MCP/CLI con 73 herramientas) que ejecuta los calculos contables en herramientas deterministas de tipo Decimal, evitando que el modelo escriba asientos directamente.

Su relevancia actual reside en que propone un flujo de trabajo fiscal y contable completamente offline y compatible con IRC 7216, con puntuaciones declaradas por el autor de 321/336 (95.54%) en una bateria propia de 336 pruebas sin fuga de evaluacion, rendimiento superior al del modelo base sin recortar segun la model card, y una huella de 10.72 GiB en cuantizacion Q4_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated-DeltaNet / SSM hibrida segun la model card) con 128 expertos enrutados (E=128), derivada de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 18.543.997.568 (18.5B) |
| Parametros activos | 3.0B por token |
| Longitud de contexto | 65536 tokens segun el ejemplo de despliegue con llama-server del autor |
| Tipos de cuantizacion | GGUF UD-Tacita-v3-Q4_K_XL (proteccion de bits a Q6_K en ssm_out y attn_qkv_gate); proyector de vision mmproj en F16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no publicado en este repo) |

Tamanos de archivo declarados: 10.72 GiB (11.512.969.568 B) para los pesos Q4_K_XL y 0.84 GiB (899.283.680 B) para el proyector de vision F16. El repositorio ocupa 12.4 GB en total.

## Arquitectura y entrenamiento

El modelo es un recorte estructurado ("model carving") del modelo Qwen/Qwen3.6-35B-A3B, en el que se ha reducido el numero de expertos enrutados a 128 distribuidos de forma uniforme, conservando 18.5B de parametros totales y 3.0B activos por token. La model card describe la arquitectura resultante como una MoE hibrida con componentes Gated-DeltaNet (arquitectura hbrida que combina mecanismos de atencion con capas de estado recurrente), y los metadatos de cuantizacion mencionan bit protection en los tensores ssm_out y attn_qkv_gate, lo que confirma la presencia de capas SSM. No se detailan en la informacion disponible el numero de capas, dimensiones de atencion ni cabezas.

En cuanto al entrenamiento, el autor indica que se realizo en bfloat16 puro ("100% pure bfloat16") como procedimiento de carve sobre el modelo base; no se especifican el volumen de tokens utilizados, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor afirma que la bateria de evaluacion de 336 items ("Zero Eval Leakage") no tiene fuga de datos. La cuantizacion emplea la receta UD-Tacita-v3-Q4_K_XL con un fichero imatrix, y se mantiene un proyector de vision mmproj-Qwen3.6-35B-A3B-F16.gguf para OCR offline. El formato de razonamiento se emite mediante etiquetas think y el runtime recomienda el formato de razonamiento deepseek con un presupuesto de 512 tokens.

## Capacidades

- Generacion de texto, razonamiento multi-paso y tareas conversacionales en ingles, con etiquetas think para razonamiento explicito.
- Soporte de tool calling y function calling (etiqueta tool-calling en la metadata), orientado a las 73 herramientas del servidor MCP/CLI de LocalCPA.
- Operaciones contables y fiscales especializadas: write-ups de pequenas empresas, reconciliacion bancaria, cierre mensual de libros, auditoria, planificacion fiscal federal estadounidense.
- Casuistica fiscal y normativa cubierta segun el autor: GAAP, GASB, Single Audit, IRC 7216, Form 1040 (referencia a la ley OBBBA de 2026), Form 7203, Form 2210, S-Corp.
- Vision offline para OCR de recibos, facturas, formularios W-9, 1099 y PDFs escaneados no OCR-ables, mediante el proyector mmproj F16.
- Modo de comportamiento con deteccion de datos faltantes (NEEDS_FACTS) y tolerancia a documentos sucios (capturas, fotos moviles, escaneos termicos).
- Capacidades de agentes: cierre mensual multi-turno contra una base de datos books.sqlite (AgenticClose-8).
- Salida de tablas y calculos fiscales ejecutados en herramientas deterministas Decimal, nunca auto-posting.

## Casos de uso

- Cierre contable mensual asistido: el modelo puede mantener un flujo multi-turno de cierre mensual contra una base de datos SQLite de libros contables, con 8/8 en AgenticClose-8 segun el autor, integrado en el servidor MCP/CLI de LocalCPA.
- Reconcilacion bancaria y tie-outs: ejecuta el calculo opening + suma = closing en herramientas deterministas Decimal mientras el modelo razona sobre las partidas, evitando errores aritmeticos propios de un LLM.
- OCR offline de recibos y documentos fiscales: con el proyector mmproj F16 procesa fotos moviles, escaneos termicos y PDFs sin capa de texto para extraer datos de recibos, facturas, W-9 y 1099 en equipo local sin salida de datos.
- Preparacion de write-ups para pequenas empresas: genera borradores de write-ups y clasificaciones contables en entorno local para despachos que necesitan cumplir con IRC 7216 sin transmitir datos de clientes.
- Planificacion fiscal federal y comparativas de escenarios: plantea escenarios de Form 1040, computo de S-Corp, base de Form 7203 y calculo de Form 2210 (penalizaciones estimadas) con ayuda de las herramientas deterministicas.
- Triage de documentacion desordenada: clasificacion y separacion de respuestas de correo con varios campos y deteccion de informacion faltante (NEEDS_FACTS) antes de derivar a un profesional.
- Agente de auditoria local: ejecucion de comprobaciones GAAP/GASB/Single Audit en estaciones de trabajo sin conexion a la nube, apto para entornos con requisitos de confidencialidad.
- Asistente de consultoria contable en escritorio: la aplicacion LocalCPA Desktop (macOS y Windows) ofrece un flujo de instalacion de un clic sobre este modelo Tier 2.

## Benchmarks y rendimiento

Los resultados declarados provienen de la bateria propia del autor (336 items, sin fuga de evaluacion segun la model card), no de benchmarks publicos estandar como MMLU o HumanEval. No se han publicado resultados de benchmarks publicos independientes en la informacion disponible.

| Suite | Resultado declarado |
|---|---|
| Total 336 items | 312/336 estricto (92.86%); 321/336 core (95.54%) en 956.6 s |
| MessyAuditDocs-70 | 70/70 (100.0%) en 224.3 s |
| calc_ab_100 (calculadores contables/fiscales) | 100/100 (100.0%) |
| VisionOCR-Hard-12 | 12/12 (100.0%) |
| VisionOCR-12 | 11/12 (91.7%) |
| AgenticClose-8 | 8/8 (100.0%) en 71.3 s |
| Blind TaxBench-24 | 22/24 (91.7%) |
| AccountantLife-30 | 27/30 (90.0%) |
| SMB-10 | 10/10 (100.0%) en 3.1 s |

Segun el autor, el modelo sin recortar Qwen3.6-35B-A3B obtuvo 251/266 core frente a 321/336 de esta variante recortada, con una huella de 20.8 GiB. Tambien afirma que es 5.6 veces mas rapido que modelos densos de 27B en estas pruebas. Se trata de afirmaciones del autor no verificadas de forma independiente.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: unos 10.72 GiB para los pesos Q4_K_XL mas 0.84 GiB del proyector de vision; el autor indica que requiere 16 GB de RAM o VRAM y recomienda 24-36 GB en Mac Apple Silicon y 16 GB de VRAM en RTX.
- GPU y hardware: Apple Silicon con 24-36 GB de memoria unificada (Tier 2); estaciones Windows/Linux con RTX de 16 GB o mas; el modelo se posiciona como 1-click offline para Mac de 24-36 GB y PC de 16 GB+ de RAM.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 999, flash attention activada, cache K y V en q8_0 y --jinja, segun el ejemplo del autor), Ollama (ollama run hf.co/mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF) y la aplicacion de escritorio LocalCPA con instalacion de un clic.
- Contexto de despliegue: el ejemplo usa -c 65536 y --mmproj para vision OCR offline; la opcion endpoints_compatible aparece en la metadata del repositorio, lo que sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput: no disponibles especificamente para este modelo; el ejemplo con cache K/V q8_0 y velocidad total de las 336 pruebas (956.6 s) es el unico dato aportado.

## Comparativa con modelos similares

| Modelo (misma familia LocalCPA) | Parametros | GGUF | Puntuacion 336 (Strict / Core) | Notas |
|---|---|---|---|---|
| LocalCPA-Qwen3.5-4B-v0.1 | 4B denso | 2.64 GiB (+0.34 GiB mmproj) | 295/336 (87.8%) | 4.3 GiB VRAM cargado; Tier 0.5 |
| LocalCPA-Qwen3.5-9B-v0.3.5 | 9B denso | 5.28 GiB (+0.58 GiB) | 313 estricto / 318/336 (94.6%) | Tier 1, 16 GB Mac / 8 GB RTX |
| LocalCPA-Qwen3.6-18B-A3B-v0.2 (este) | 18.5B totales, 3.0B activos | 10.72 GiB (+0.84 GiB) | 312 estricto / 321/336 (95.5%) | E=128 MoE, Tier 2 |
| LocalCPA-Muse-Glimmer-1.5-30B-v0.2 | 30B | 16.48 GiB (o 11.78 GiB RCO-12G) | 324 estricto / 326/336 (97.0%) | Tier 3, 24/24 TaxBench-24 |
| Qwen/Qwen3.6-35B-A3B (base, sin recortar) | 35B totales, 3.0B activos | 20.8 GiB (referencia del autor) | 245/266 core (dato del autor) | Modelo base Apache-2.0 |

Frente a modelos publicos generalistas como la serie Qwen3 o Llama en tamano equivalente, este modelo no publica comparativas en benchmarks estandar (MMLU, HumanEval, GSM8K); la comparativa relevante es con los propios tiers de LocalCPA y con su modelo base. Todos los modelos de la familia se publican bajo Apache-2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: los resultados de 100% en las suites propias son afirmaciones del autor y no han sido verificados de forma independiente; los calculos fiscales y contables deben ejecutarse en herramientas deterministas, y el modelo no debe usarse como unico decisor sin revision profesional.
- Ambito restringido: orientado a normativa estadounidense (GAAP, GASB, IRC 7216, Single Audit, Form 1040/7203/2210, S-Corp); no se documenta soporte para normativa contable de otros paises ni para el idioma castellano.
- Idioma: solo ingles (en); no se bile.
- Licencia: Apache-2.0, sin restricciones de uso comercial documentadas; la model card invoca el marco IRC 7216 como garantia de confidencialidad del flujo, pero el responsable del tratamiento sigue siendo el despliegue.
- Cuantizacion agresiva (Q4_K_XL): puede degradar ligeramente resultados frente a bfloat16; el propio autor protege bits en tensores sensibles.
- Solo se proporciona un fichero de cuantizacion (Q4_K_XL) y el proyector F16; no hay opciones FP16 o Q8 documentadas en el repo.
- El runtime recomendado (LocalCPA Desktop / servidor MCP) no es un modelo generico: esta preconfigurado para 73 herramientas contables; usar este GGUF con otros clientes de llama.cpp requiere aportar las herramientas externamente.
- Repositorio recien creado (2026-12-28) con metricas publicas de 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por terceros.
- No se detalla la composicion del dataset de carve ni si hubo ajuste con humanos, por lo que el comportamiento en dominios fuera de la contabilidad puede ser incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF
- GitHub LocalCPA: https://github.com/mozap01/localcpa
- Aplicacion de escritorio (releases): https://github.com/mozap01/localcpa/releases/latest
- Paquete PyPI: https://pypi.org/project/localcpa/
- Evaluacion CPA: https://mozap.io/plug
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Tiers relacionados:
  - https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-4B-v0.1-GGUF
  - https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
  - https://huggingface.co/mzeidan/LocalCPA-Qwen3.6-18B-A3B-v0.2-GGUF
  - https://huggingface.co/mzeidan/LocalCPA-Muse-Glimmer-1.5-30B-v0.2-GGUF
