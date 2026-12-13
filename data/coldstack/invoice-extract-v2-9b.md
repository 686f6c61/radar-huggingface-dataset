# Coldstack/invoice-extract-v2-9b

## Resumen

`invoice-extract-v2-9b` es un adaptador LoRA en formato GGUF (64,5 MB) publicado por Coldstack para el modelo base `Qwen/Qwen3.5-9B`. Su proposito es muy concreto: extraer de forma literal los campos de facturas comerciales multiculumna y devolverlos como JSON estricto, bloqueado contra un esquema, para permitir una reconciliacion determinista a nivel de centimo (Decimal). No es un modelo generalista, sino un "cartucho" intercambiable (ColdCartridge) que se acopla al modelo base mediante `llama-server --lora`.

El adaptador es de rango 16, con 304 tensores y licencia Apache-2.0, y se distribuye junto a un paquete firmado con Ed25519 y un escaneo de seguridad estatico marcado como limpio. La propuesta de valor es sustituir llamadas a modelos frontera en un pipeline de extraccion documental: segun la model card, alcanza 38/40 (95,0%) en su suite de 40 facturas no vistas, igualando a `claude-opus-5-5` con un 39% menos de tokens de salida y coste cero por documento.

Es relevante ahora porque demuestra un patron de especializacion barato: un adaptador de decenas de megabytes sobre un modelo abierto de 9B, ejecutable en una sola GPU de consumo, compite en una tarea estrecha con modelos propietarios de gama alta, con artefactos de evaluacion y reproducibilidad publicados en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 304 tensores) sobre transformer `Qwen/Qwen3.5-9B` |
| Parametros totales | 32.243.712 en safetensors del repo; adaptador de 64.508.320 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el quickstart con `-c 4096`) |
| Tipos de cuantizacion | adaptador en GGUF; el modelo base se usa en Q4_K_M en el ejemplo |
| Idiomas soportados | en |
| Licencia | apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (adaptador LoRA); safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 que se inyecta sobre `Qwen/Qwen3.5-9B`, fijado con un `base_sha256` concreto (`03b74727...`). La arquitectura subyacente es la del transformer del modelo base; el adaptador no modifica el esquema de atencion ni introduce mecanismos nuevos, sino que especializa el comportamiento de salida hacia JSON estricto bloqueado por esquema. El entrenamiento se realizo sobre un corpus de referencia de 320 ejemplos (`train_corpus_320.jsonl.gz`), que se publica como referencia de la puerta 7 del evaluador (deteccion de copia literal del entrenamiento).

La innovacion destacable no esta en la arquitectura sino en el empaquetado y la evaluacion: el adaptador se distribuye como cartucho firmado (Ed25519), con hash SHA-256 verificado, metadatos eliminados y un escaneo estatico sin hallazgos. La evaluacion se hace con un grader determinista en Python de 7 puertas (sin juez LLM), lo que permite re-puntuar cualquier salida localmente en segundos. No se detalla en la informacion disponible la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extraccion literal de campos de facturas multiculumna a JSON estricto bloqueado por esquema.
- Reconciliacion aritmetica a nivel de centimo mediante funcion `reconcile_invoice()` del evaluador.
- Manejo de descuentos, lineas mixtas con y sin impuesto, envio, retenciones y trampas de discrepancia matematica del proveedor.
- Salida compacta: ~231 tokens de media frente a ~375,9 de `claude-opus-5-5`.
- Funciona con `llama-server` por defecto, sin necesidad de la bandera `--reasoning off`.
- Sin fugas de etiquetas think en la evaluacion (0/40).
- Sin fugas de idioma (100% zero LangLeak) y sin copia del entrenamiento (100% zero train copy).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Procesamiento de facturas por lotes: el adaptador convierte el texto de cada factura en JSON bloqueado por esquema, listo para ingesta en un ERP, con coste cero por documento y ~1,9 s de latencia en una RTX 3090.
- Conciliacion contable automatizada: la salida se pasa a `reconcile_invoice()` para verificar sumas de lineas y checksum de centimos antes de registrar el asiento, reduciendo revision manual.
- Validacion de facturas de proveedor con discrepancias: el modelo esta evaluado contra 8 trampas de discrepancia matematica, por lo que encaja en flujos de deteccion de facturas manipuladas o erroneas.
- Despliegue on-premise en una sola GPU: al ser un adaptador de 64,5 MB sobre un 9B cuantizado en Q4_K_M, cabe en hardware de consumo y evita enviar documentos financieros a APIs externas.
- Sustitucion de llamadas a modelos frontera en pipelines existentes: se mantiene la interfaz de `llama-server` y se reduce el gasto por token de salida en torno al 39%.
- Prototipado rapido de extraccion estructurada: el cartucho se intercambia sin reentrenar el modelo base, lo que permite probar variantes de esquema o de dominio con el mismo servidor.
- Auditoria y reproducibilidad: el paquete incluye entradas de test, salidas crudas y recibos de puntuacion, de modo que un equipo puede re-ejecutar la evaluacion y verificar el 95,0% antes de adoptarlo.

## Benchmarks y rendimiento

Resultados de la model card sobre 40 facturas comerciales no vistas, grader determinista de 7 puertas:

| Modelo y modo | 7 puertas | Trampas | JSON estricto | Matematica de lineas | Checksum de centimos | Fact-lock | Tokens salida | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `invoice-extract-v2-9b` (compat, t=0.0) | 38/40 (95,0%) | 7/8 | 100,0% | 95,0% | 97,5% | 100,0% | 231 | ~1,9 s (3090) |
| `invoice-extract-v2-9b` (default, t=0.0) | 37/40 (92,5%) | 7/8 | 97,5% | 95,0% | 95,0% | 95,0% | 233 | ~1,9 s (3090) |
| `invoice-extract-v2-9b` (default, t=0.75) | 35/40 (87,5%) | 7/8 | 92,5% | 90,0% | 90,0% | 90,0% | 222 | ~1,9 s (3090) |
| `claude-opus-5-5` | 38/40 (95,0%) | 8/8 | 100,0% | 100,0% | 100,0% | 95,0% | 375,9 | 3,41 s |
| `claude-sonnet-5-5` | 39/40 (97,5%) | 8/8 | 100,0% | 100,0% | 100,0% | 97,5% | 350,0 | 2,72 s |
| `Qwen3.5-9B` stock (`--reasoning off`) | 21/40 (52,5%) | 5/8 | 100,0% | 57,5% | 57,5% | 85,0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 64,5 MB; el grueso corresponde al modelo base `Qwen3.5-9B` cuantizado. En Q4_K_M, un 9B requiere aproximadamente 5-6 GB de VRAM, aunque la cifra exacta no se publica en la informacion disponible.
- GPU recomendadas: RTX 3090 es la referencia medida en la model card (~1,9 s por factura); cabe en GPUs de consumo con al menos 8 GB de VRAM en cuantizaciones Q4.
- Despliegue: `llama-server` con `--lora` es el metodo documentado; tambien existe la via `cold-cartridge` (opcion 2 del quickstart, truncada en la informacion disponible). No se documentan vLLM, TGI ni Ollama para este adaptador.
- Contexto de servicio: `-c 4096` en el ejemplo de arranque.
- Throughput y latencia: ~1,9 s por factura en RTX 3090 segun la model card; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la suite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `invoice-extract-v2-9b` | 9B base + LoRA r16 | 4096 | 38/40 (95,0%) | Apache-2.0 | GGUF en Hugging Face |
| `claude-opus-5-5` | no disponible | no disponible | 38/40 (95,0%) | propietaria | API |
| `claude-sonnet-5-5` | no disponible | no disponible | 39/40 (97,5%) | propietaria | API |
| `Qwen3.5-9B` stock | 9B | no disponible | 21/40 (52,5%) | no disponible | abierto |

La comparativa se limita a la tarea de extraccion de facturas: el adaptador iguala a Opus en la metrica global con menos tokens y latencia menor en GPU local, aunque queda un punto por debajo en la deteccion de trampas matematicas (7/8 frente a 8/8).

## Limitaciones y advertencias

- Especializado en un unico dominio (facturas comerciales en ingles); no es un modelo generalista.
- Solo idioma ingles declarado; el rendimiento en facturas en castellano no esta evaluado.
- Detecta 7 de 8 trampas de discrepancia matematica; no sustituye por completo la revision contable humana.
- Depende de un `base_sha256` concreto de `Qwen3.5-9B`; usar otra revision o cuantizacion puede degradar resultados.
- Requiere el system prompt de dos lineas con las claves JSON de `eval_prompts_40.jsonl`; sin el, el modelo puede devolver una tabla Markdown en lugar de JSON.
- La temperatura importa: a t=0,75 el resultado cae a 35/40 (87,5%); se recomienda t=0.0.
- Riesgo de alucinacion en campos ausentes o ilegibles de la factura; la verificacion con `reconcile_invoice()` es parte del flujo previsto.
- Licencia Apache-2.0 con `commercial_safe: true`, pero conviene revisar `LICENSE` y `NOTICE` del repo antes de uso comercial.
- El repositorio tiene pocas descargas (125) y ningun like; validar el cartucho en el propio pipeline antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coldstack/invoice-extract-v2-9b
- Homepage de Coldstack: https://coldstack.dev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador determinista: `eval_invoice_extract_v2.py` (en el repositorio)
- Entradas de evaluacion: `eval_prompts_40.jsonl` (en el repositorio)
- Corpus de entrenamiento de referencia: `train_corpus_320.jsonl.gz` (en el repositorio)
- Salidas crudas y recibos de puntuacion: `raw_outputs_*.jsonl.gz` y `eval_*.json` (en el repositorio)
