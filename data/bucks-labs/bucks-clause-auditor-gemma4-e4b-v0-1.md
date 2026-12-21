# bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1

## Resumen

Bucks-ClauseAuditor-Gemma4-E4B-v0.1 es un ajuste fino multimodal de `unsloth/gemma-4-E4B-it` desarrollado por Bucks Labs LLC, orientado a la auditoria de cumplimiento documental en entornos aislados (air-gapped). El modelo recibe imagenes de documentos (PDF renderizados a PNG) y devuelve un informe JSON estricto conforme a un esquema (`clause_audit_report.schema.json`) que incluye tipo de documento, veredicto pass/fail/warning, categorias de defecto, plazos extraidos y cajas delimitadoras.

El entrenamiento se realizo con LoRA de 16 bits (`r=16`, `alpha=32`) sobre NVIDIA DGX Spark (GB10) en modo estricto de JSON sin razonamiento (`enable_thinking=False`), con `max_soft_tokens=560` y `resize="max"`. Su relevancia practica radica en que sustituye a la base, que no produce JSON valido de forma consistente, por un modelo que alcanza el 100 % de validez de esquema en el conjunto de evaluacion de 60 documentos retenidos, con una latencia media de 11,06 s por documento y capacidad de ejecucion local en portatiles Apple Silicon.

Se distribuye bajo licencia Apache-2.0 en tres formatos: adaptador LoRA, SafeTensors fusionado en 16 bits y un paquete GGUF (`Q4_K_M` + `BF16-mmproj`) para `llama.cpp`. El repositorio ocupa 22,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `Gemma4ForConditionalGeneration`); vision + texto |
| Parametros totales | No disponible (la model card no declara el recuento; el alcance del recuento de parametros de HF figura como sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de despliegue usan `-c 8192` |
| Tipos de cuantizacion | `Q4_K_M` (GGUF) y `BF16` (proyector multimodal); SafeTensors en 16 bits (`merged_16bit`); LoRA |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`merged_16bit`), GGUF (`Q4_K_M.gguf` + `BF16-mmproj.gguf`), LoRA |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un modelo condicional de imagen y texto de la familia Gemma 4, y se ajusta mediante LoRA de 16 bits con rango 16 y alpha 32. El entrenamiento se ejecuto en una NVIDIA DGX Spark con GPU GB10, con `max_soft_tokens=560` y `resize="max"` para el procesador de imagen. La inferencia se configura en modo JSON estricto sin modo de razonamiento (`enable_thinking=False`), lo que evita que el modelo emita texto libre antes del objeto JSON.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo sobre 60 documentos sinteticos disjuntos (`data/eval.jsonl`), con una puerta de calidad definida como `strict_schema_rate >= 90.0%`, superada con un 100,0 %. El pipeline de evaluacion incluye renderizado de PDF con `pypdfium2` a alta resolucion y comparacion de cajas delimitadoras mediante IoU.

## Capacidades

- Generacion de informes JSON estrictos conformes a `clause_audit_report.schema.json` a partir de imagenes de documentos.
- Clasificacion del tipo de documento y emision de veredicto `pass`/`fail`/`warning`.
- Deteccion de defectos categorizados (micro-F1 de 100,0 % en el conjunto retenido).
- Extraccion estructurada de plazos de cumplimiento (exact F1 de 100,0 %).
- Localizacion espacial de defectos mediante cajas delimitadoras (IoU medio de 1,000).
- Auditoria de correo certificado y notificaciones legales (`ClauseMail`): verificacion de zonas de direccion USPS y QR/codigo de barras, deteccion de marcadores `{PLACEHOLDER}` sin sustituir y de fechas de subsanacion contradictorias.
- Deteccion de PII en texto plano sin redactar (SSN, fecha de nacimiento, identificadores de cuenta o MRN).
- Deteccion de firmas de ejecucion ausentes y artefactos de escaneo ilegibles.
- Procesamiento multimodal imagen-texto (`image-text-to-text`) con soporte conversacional.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Auditoria de correo certificado y notificaciones legales: el modelo analiza la imagen renderizada de la carta, comprueba las zonas de exclusion de direccion USPS y codigos QR, y devuelve un JSON con los defectos detectados y las fechas de subsanacion extraidas, lo que permite automatizar la revision previa al envio.
- Cumplimiento en contratacion publica (GovCon) en red aislada: al ejecutarse con `llama.cpp` o `transformers` sin salida a API externa, puede desplegarse en entornos sin conexion para revisar paquetes de licitacion y detectar firmas ausentes o marcadores de plantilla sin sustituir.
- Triaje de expedientes legales y medicos: el modelo localiza PII en texto plano (SSN, fecha de nacimiento, MRN) en formularios escaneados y señala las regiones afectadas con cajas delimitadoras para su redaccion posterior.
- Control de calidad de digitalizacion: al medir la legibilidad y marcar artefactos de escaneo, puede integrarse en un pipeline de ingesta documental que rechace o reenvie a reescaneo los documentos con calidad insuficiente.
- Extraccion de plazos para sistemas de gestion de casos: la salida JSON estructurada con plazos exactos alimenta directamente bases de datos o calendarios de vencimientos sin postprocesado de texto libre.
- Despliegue en portatil para revision puntual: con el paquete GGUF `Q4_K_M` + `BF16-mmproj` (5,89 GiB en disco) y unos 6,5 GiB de RSS en `llama-server`, un analista puede auditar documentos localmente en un portatil de 16 GB de memoria unificada.
- Servicio HTTP interno de auditoria documental: el ejemplo de `llama-server` con `--jinja` y contexto de 8192 tokens permite exponer el modelo como endpoint compatible con clientes conversacionales dentro de la organizacion.

## Benchmarks y rendimiento

Evaluacion sobre 60 documentos sinteticos retenidos (`data/eval.jsonl`), comparando la base `gemma-4-E4B-it` con el modelo ajustado:

| Metrica | Base `gemma-4-E4B-it` | Bucks-ClauseAuditor-v0.1 | Delta |
|---|---:|---:|---:|
| Tasa de parseo JSON estricto | 0,0 % | 100,0 % | +100,0 pp |
| Validez de esquema (`clause_audit_report.schema.json`) | 0,0 % | 100,0 % | +100,0 pp |
| Precision del tipo de documento | 0,0 % | 100,0 % | +100,0 pp |
| Coincidencia exacta de estado (`pass`/`fail`/`warning`) | 0,0 % | 95,0 % | +95,0 pp |
| Precision pass/fail | 0,0 % | 100,0 % | +100,0 pp |
| Exhaustividad pass/fail | 0,0 % | 100,0 % | +100,0 pp |
| F1 pass/fail | 0,0 % | 100,0 % | +100,0 pp |
| Micro-F1 de categoria de defecto | 0,0 % | 100,0 % | +100,0 pp |
| F1 exacto de extraccion de plazos | 0,0 % | 100,0 % | +100,0 pp |
| IoU medio de cajas delimitadoras | 0,000 | 1,000 | +1,000 |
| Tasa de cajas con IoU >= 0,50 | 0,0 % | 100,0 % | +100,0 pp |
| Latencia media (s/documento) | 13,55 s | 11,06 s | -2,49 s |

Benchmark en hardware de consumo (Apple M1 Max, 64 GB de memoria unificada, `llama.cpp 1.2.0` con Metal, `llama-server -ngl 99 -c 8192 --jinja --models-max 1`, paquete GGUF `Q4_K_M` + `BF16-mmproj` de 5,89 GiB):

| Metrica | Valor |
|---|---|
| Velocidad de generacion | 32,32 tok/s |
| Latencia extremo a extremo | 12,33 s (incluye renderizado PDF con `pypdfium2` y arranque en frio del router) |
| Memoria pico de `llama-server` (RSS) | ~6,5 GiB |
| Cumplimiento de esquema JSON local | 100,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para GPU; la model card solo reporta el consumo en Apple Silicon (~6,5 GiB de RSS con `Q4_K_M` + `BF16-mmproj`).
- Tamaño en disco del paquete cuantizado: 4,97 GiB (`Q4_K_M.gguf`) + 945,6 MiB (`BF16-mmproj.gguf`) = 5,89 GiB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) para el entrenamiento LoRA en 16 bits; no se especifican GPU concretas para inferencia.
- Cabe en GPU de consumo: si, segun la model card cabe en un portatil de 16 GB de memoria unificada; en Apple M1 Max (64 GB) el pico medido es de ~6,5 GiB.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj` y `--jinja`), `transformers` con `AutoProcessor` y `Gemma4ForConditionalGeneration` (subcarpeta `merged_16bit`), y adaptador LoRA.
- Latencia y throughput: 32,32 tok/s y 12,33 s extremo a extremo por documento en Apple M1 Max con `Q4_K_M`; 11,06 s por documento de media en el conjunto de evaluacion (hardware de evaluacion no detallado).
- El router de `llama.cpp` descarga el modelo a 0 GiB cuando esta inactivo (`--models-max 1`).

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. La unica comparacion documentada es frente a su modelo base:

| Modelo | Tipo | Contexto | JSON estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unsloth/gemma-4-E4B-it` | Base multimodal | No disponible | 0,0 % | Apache-2.0 (segun modelo base) | Hugging Face |
| `bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1` | Ajuste fino LoRA multimodal | No disponible | 100,0 % | Apache-2.0 | Hugging Face (SafeTensors, GGUF, LoRA) |

## Limitaciones y advertencias

- Los resultados de evaluacion (100 % en la mayoria de metricas) proceden de 60 documentos sinteticos disjuntos; no hay validacion publicada sobre documentos reales, lo que limita la confianza en generalizacion fuera de la distribucion sintetica.
- La coincidencia exacta de estado (`pass`/`fail`/`warning`) es del 95,0 %, inferior al resto de metricas; existen casos de discrepancia en la clasificacion del veredicto.
- No se declaran los idiomas soportados; el caso de uso documentado es exclusivamente para documentos de EE. UU. (USPS, GovCon), por lo que el rendimiento en otros idiomas o formatos administrativos no esta verificado.
- No se especifica el recuento de parametros ni la longitud de contexto maxima del modelo base en la model card; el contexto de 8192 tokens es solo el valor usado en los ejemplos de despliegue.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Riesgo de alucinacion en la extraccion de plazos y categorias de defecto no cuantificado fuera del conjunto retenido; en produccion conviene validar la salida contra el esquema JSON y aplicar revision humana en decisiones de cumplimiento.
- El modelo esta configurado para modo JSON estricto sin razonamiento; no se documenta su comportamiento en tareas generativas abiertas ni en conversaciones multi-turno complejas.
- El procesador de imagen requiere `max_soft_tokens=560` y `resize="max"` para reproducir el comportamiento entrenado; otras configuraciones pueden degradar la precision.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Sitio del autor: https://buckslabs.com
- Repositorio de `llama.cpp`: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
