# keyvan-ai/belegant-4b

## Resumen

Belegant-4B es un modelo multimodal de tipo image-text-to-text especializado en la extraccion estructurada de datos de documentos financieros y contables (facturas, tickets de caja, requerimientos de pago, albaranes y facturas electronicas) emitidos en Suiza, Alemania y Austria. Lo desarrolla keyvan-ai y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se ha realizado un ajuste especifico para producir JSON con 45 campos a partir de la imagen del documento. Su propuesta central es la fidelidad: cualquier campo que no aparezca impreso en el documento se devuelve como `null`, lo que permite integrarlo en circuitos de contabilidad y pagos sin riesgo de datos inventados.

El modelo esta disenado para ejecutarse localmente, con cuantizaciones GGUF desde 2,3 GB (Q3_K_M) hasta 4,5 GB (Q8_0), ademas de pesos bf16 de 9,1 GB para vLLM y Transformers. Cubre idiomas de, fr e it, coherente con el ambito DACH mas Suiza, y se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial.

Su interes actual radica en la combinacion de un tamano reducido (4B), un rendimiento declarado de 98,7 % de Field-EM y una tasa de alucinacion de 0,9 % sobre BelegBench v3 (10 000 documentos), ademas de soportar casos como QR-bill suizo, ZUGFeRD/Factur-X, TSE aleman y RKSV austriaco, que son requisitos normativos concretos y no genericos de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B |
| Parametros totales | no disponible (el autor no declara el recuento verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16 384 tokens en la configuracion de despliegue recomendada (`-c 16384` / `--max-model-len 16384`) |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; bf16 en safetensors |
| Idiomas soportados | de, fr, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (incluye `mmproj-belegant-4b-f16.gguf` para el componente visual) |

## Arquitectura y entrenamiento

Belegant-4B se construye sobre Qwen/Qwen3.5-4B, un modelo multimodal que procesa imagen y texto en un unico pipeline. El autor no detalla en la model card la arquitectura interna del encoder visual ni la composicion exacta del dataset de entrenamiento; lo que si se especifica es el objetivo de la tarea: dado el system prompt incluido en `system_prompt.txt`, la imagen del documento (o varias en el caso de facturas multipagina) y la instruccion `Extrae todos los campos de este documento como JSON segun el esquema`, el modelo debe devolver un JSON con 45 campos. El entrenamiento se realizo con temperatura 0 y sin modo de razonamiento (thinking desactivado), y la evaluacion se hace en las mismas condiciones.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo esta ajustado para no rellenar campos ausentes, dejandolos como `null`. Esto se mide explicitamente con una metrica de tasa de alucinacion sobre BelegBench v3, donde cualquier campo rellenado sin respaldo impreso cuenta como alucinacion. El autor reporta que el modelo base, con la misma configuracion, obtiene 89,8 % de Field-EM y 10,1 % de alucinacion, frente al 98,7 % y 0,9 % del modelo ajustado. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de datos de documentos a JSON con 45 campos.
- Procesamiento de tickets de caja con datos fiscales especificos: TSE (Alemania), codigo RKSV (Austria) y redondeo al rappen (Suiza), incluyendo forma de pago, importe entregado y cambio, numero de caja y de transaccion, y tipo de impuesto por linea.
- Lectura de facturas y abonos con Swiss QR, EPC-QR (GiroCode), numeros de identificacion fiscal y UID, desglose de IVA, descuentos por pronto pago, reverse charge y divisas extranjeras.
- Procesamiento de requerimientos de pago, albaranes y facturas parciales o finales, incluyendo recargos por mora y facturas referenciadas, y albaranes sin importes.
- Manejo de facturas multipagina en una sola peticion (hasta 6 imagenes por prompt en la configuracion de vLLM).
- Procesamiento de facturas electronicas en formato ZUGFeRD / Factur-X.
- Extraccion desde fotografias de movil de documentos A4.
- Capacidad conversacional y de vision heredada del modelo base Qwen3.5-4B.
- Soporte multilingue limitado a aleman, frances e italiano.
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Automatizacion de contabilidad de proveedores: el modelo convierte facturas en PDF o imagen en JSON con 45 campos, dejando en `null` lo que no aparece impreso, lo que permite conciliar asientos sin revision manual de campos inventados y con una tasa de alucinacion declarada del 0,9 %.
- Procesamiento de tickets de gastos: para empleados que fotografian tickets con el movil, el modelo extrae TSE/RKSV/rappen, importe, IVA por linea y forma de pago, lo que encaja con flujos de reembolso y con la validacion fiscal exigida en DE, AT y CH.
- Gestion de cobros y requerimientos de pago: el modelo lee requerimientos, identifica el recargo por mora y la factura reclamada, y alimenta sistemas de dunning con datos verificables en lugar de campos deducidos.
- Digitalizacion de albaranes y facturas parciales: los albaranes sin importes y las facturas parciales o finales se procesan con el mismo esquema, lo que permite casar entregas con facturacion posterior.
- Procesamiento de facturas electronicas ZUGFeRD/Factur-X: el modelo puede extraer los campos del documento impreso o renderizado, util en pipelines que ya reciben e-invoices pero necesitan un JSON homogeneo para el ERP.
- Despliegue en local o en el borde: con cuantizacion Q6_K (3,5 GB) y el componente visual `mmproj` (0,7 GB), el modelo cabe en una GPU de consumo o incluso en CPU via llama.cpp/Ollama, lo que permite procesar documentos sensibles sin enviarlos a la nube.
- Atencion al cliente o back office documental: con contexto de 16 384 tokens y capacidad conversacional, se puede usar para responder consultas sobre un documento ya extraido manteniendo el JSON como base factual.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BelegBench v3 (10 000 documentos, CH · DE · AT), sin verificacion independiente:

| Pais | Documentos | Field-EM | Tasa de alucinacion | Field-EM modelo base | Alucinacion modelo base |
|---|---|---|---|---|---|
| DE | 3 668 | 98,3 % | 1,5 % | 89,6 % | 11,2 % |
| AT | 3 217 | 99,2 % | 0,9 % | 90,7 % | 11,5 % |
| CH | 3 115 | 98,8 % | 0,4 % | 89,1 % | 7,4 % |
| Total | 10 000 | 98,7 % | 0,9 % | 89,8 % | 10,1 % |

Desglose por tipo de documento:

| Tipo | Documentos | Field-EM | Tasa de alucinacion |
|---|---|---|---|
| Tickets de caja | 3 000 | 99,0 % | < 0,1 % |
| Requerimientos, albaranes, facturas parciales y finales | 2 000 | 97,5 % | 0,9 % |
| Facturas multipagina | 1 000 | 98,9 % | 1,9 % |
| Casos especiales | 1 000 | 98,4 % | 1,8 % |
| Fotos de movil | 2 000 | 99,3 % | 1,2 % |
| Facturas electronicas (ZUGFeRD / Factur-X) | 1 000 | 99,1 % | 2,3 % |

Comparativa de cuantizaciones sobre 900 documentos de v3 (300 por pais, seed 1, llama.cpp con `--image-max-tokens 4096`):

| Version | Field-EM | Tasa de alucinacion |
|---|---|---|
| bf16 | 98,7 % | 1,0 % |
| Q8_0 | 98,7 % | 1,0 % |
| Q6_K | 98,7 % | 0,9 % |
| Q4_K_M | 98,5 % | 2,0 % |

Otros conjuntos reportados (BelegBench v2 y v1):

| Config | Documentos | Field-EM | Alucinacion | Field-EM base | Alucinacion base |
|---|---|---|---|---|---|
| v2 `ch` | 300 | 98,7 % | 1,7 % | 94,1 % | 6,5 % |
| v2 `de` | 300 | 96,8 % | 6,6 % | 90,9 % | 17,0 % |
| v2 `at` | 300 | 98,8 % | 3,1 % | 93,8 % | 19,6 % |
| v1 `ch-v1` | 300 | > 99,9 % | 0,0 % | 99,4 % | 3,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB para Q6_K mas 0,7 GB del `mmproj` f16 (unos 4,2 GB en total); 2,3 GB para Q3_K_M; 4,5 GB para Q8_0; 9,1 GB para bf16 en vLLM o Transformers.
- GPU recomendadas: cualquier GPU con 6 GB o mas para cuantizaciones GGUF; para bf16 en vLLM se recomienda una GPU con al menos 16 GB (RTX 4090, A100, H100) para dejar margen a la cache KV con contexto de 16 384 tokens y hasta 6 imagenes por prompt.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares, e incluso en CPU via llama.cpp/Ollama con la version Q3_K_M o Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (mediante `Modelfile` incluido), vLLM (`vllm serve`) y Transformers. La API es compatible con OpenAI en los tres servidores.
- Parametros de despliegue recomendados por el autor: contexto 16 384, `--image-max-tokens 4096`, `--limit-mm-per-prompt '{"image": 6}'` en vLLM, temperatura 0, thinking desactivado y el system prompt de `system_prompt.txt`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belegant-4B | no disponible (base 4B) | 16 384 | Extraccion de documentos DACH a JSON | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Qwen3.5-4B (modelo base) | 4B | no disponible en la informacion | Multimodal general | no disponible en la informacion | Hugging Face |
| Alternativas de OCR/document AI de tamano similar | no disponible | no disponible | OCR y extraccion generica | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros que permitan una comparacion cuantitativa con otros modelos de extraccion documental; la unica comparacion publicada es contra el modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; la model card indica `verified: false` en las metricas del model-index.
- El modelo esta entrenado y medido con un system prompt concreto y temperatura 0; usarlo con otro prompt, con thinking activado o con temperatura distinta puede degradar el Field-EM y aumentar la alucinacion.
- La cobertura linguistica se limita a aleman, frances e italiano; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El ambito documental es DACH y Suiza (formatos fiscales DE, AT y CH); documentos de otros paises pueden no ajustarse al esquema de 45 campos.
- El esquema de salida es fijo (45 campos); no se documenta la posibilidad de personalizarlo.
- Las facturas electronicas ZUGFeRD/Factur-X presentan la tasa de alucinacion mas alta reportada (2,3 %), por lo que conviene validar esos casos en produccion.
- La cuantizacion Q4_K_M duplica la tasa de alucinacion respecto a Q6_K (2,0 % frente a 0,9 %); para entornos contables se recomienda Q6_K o superior.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a documentos degradados, manipulados o adversariales.
- Aunque la licencia es Apache 2.0, el autor no ofrece garantias sobre la exactitud de los datos extraidos; el uso en contabilidad y pagos exige validacion humana o controles automaticos adicionales.
- No se menciona soporte de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse para flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keyvan-ai/belegant-4b
- Dataset de evaluacion BelegBench: https://huggingface.co/datasets/keyvan-ai/belegbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- System prompt incluido en el repositorio: `system_prompt.txt` (dentro del repo del modelo)
- Modelfile para Ollama: `Modelfile` (dentro del repo del modelo)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
