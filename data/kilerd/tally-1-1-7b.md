# Kilerd/tally-1-1.7b

## Resumen

Tally-1 1.7B es un modelo de lenguaje especializado en contabilidad por partida doble, desarrollado por Kilerd y ajustado a partir de Qwen/Qwen3-1.7B. Su objetivo es convertir transacciones en lenguaje natural, recibos escaneados o extractos bancarios en asientos contables estructurados y balanceados, compatibles con Zhang Accounting y Beancount. Se distribuye en safetensors BF16 (3,2 GB) y en GGUF Q4_K_M (1,05 GiB), lo que permite ejecutarlo en local.

El modelo destaca por su capacidad de adaptarse en tiempo de inferencia a cualquier plan de cuentas (Chart of Accounts) definido por el usuario mediante decodificacion restringida con JSON Schema o gramatica GBNF. Segun la model card, mantiene un 88,50 % de acierto Top-1 sobre planes de cuentas completamente no vistos frente a un 89,43 % en planes vistos, una caida de solo 0,93 puntos porcentuales, y supera en 45,25 puntos porcentuales a un Qwen3-4B en modo zero-shot.

Es relevante porque cubre una tarea de nicho con requisitos estrictos de exactitud numerica y balance contable, con soporte trilingue (ingles, chino y japones), tolerancia a OCR ruidoso y datos de entrenamiento exclusivamente permisivos para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de 1.720 millones de parametros, y se ajusta mediante fine-tuning supervisado para la generacion de asientos contables estructurados. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica el origen de los datos: Overture Maps Places (CDLA-Permissive-2.0), DoDataThings (MIT), SROIE (MIT), Katanaml Invoices (MIT), CORD-v2 (CC-BY-4.0), prototipos CC0 y aumentacion sintetica con modelos de pesos abiertos. No se menciona el uso de RLHF ni DPO.

La innovacion tecnica principal es el entrenamiento con CoA-Shuffling procedural multilingue de 2, 3 y 4 capas, que permite al modelo generalizar a planes de cuentas no vistos. En inferencia, el modelo se combina con decodificacion restringida (JSON Schema o GBNF) y con `enable_thinking=False` para forzar salidas estructuradas y deterministas. Tambien incorpora etiquetas especiales para gestionar casos fuera de taxonomia (`__PROPOSE_NEW__`) y situaciones ambiguas (`__UNCERTAIN__`).

## Capacidades

- Generacion de asientos contables por partida doble con balance exacto.
- Desglose de transacciones multi-leg: impuestos, propinas, envios, divisiones entre amigos, reembolsos de empresa.
- Conversion de divisas con notacion `@` y `@@` de Beancount.
- Adaptacion dinamica a planes de cuentas personalizados mediante decodificacion restringida.
- Robustez ante OCR ruidoso de recibos y capturas de pago movil (Apple Vision, SROIE, CORD-v2, WeChat Pay, Alipay, PayPay, facturas electronicas).
- Deteccion de cuentas fuera de taxonomia con propuesta de cuenta nueva (`__PROPOSE_NEW__`).
- Marcado de ambiguedad (`__UNCERTAIN__`) cuando la transaccion no es clara.
- Soporte trilingue en ingles, chino y japones.
- Salida estructurada compatible con JSON Schema y GBNF.
- No se documentan capacidades de tool calling, agentes, vision nativa ni modo de razonamiento activado.

## Casos de uso

- Contabilidad personal automatizada: el modelo convierte correos, SMS o notas de gastos en asientos Beancount balanceados, con cuentas adaptadas al plan de cuentas del usuario mediante decodificacion restringida.
- Gestion de gastos de empresa: procesa recibos y facturas electronicas con OCR ruidoso y genera asientos con desglose de IVA, propinas y envios, manteniendo el balance exacto en cada transaccion.
- Division de gastos entre amigos: interpreta transacciones multi-leg y genera asientos de reembolso o division con las cuentas correctas, algo que los modelos generalistas suelen fallar.
- Integracion con feeds bancarios: transforma descripciones de movimientos bancarios en asientos contables, con marcado de ambiguedad cuando la informacion es insuficiente.
- Asistente contable en movil: la version GGUF Q4_K_M de 1,05 GiB permite ejecutar el modelo en dispositivos locales sin conexion, util para recibos y pagos moviles en China, Japon o paises angloparlantes.
- Deteccion de cuentas faltantes: cuando una transaccion no encaja en el plan de cuentas existente, el modelo emite `__PROPOSE_NEW__` con una propuesta, facilitando el mantenimiento del catalogo contable.
- Normalizacion de datos para auditoria: convierte registros heterogeneos (recibos, correos, extractos) en un formato contable uniforme y verificable.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre OpenLedger-Bench v1 (test ciego con N = 2.000 transacciones y N = 371 en prueba de OCR ruidoso):

| Modelo | 5-Gate Valid | Balance Pass | Invalid Acct | Numeric Exact | Date Exact | Overall Top-1 | Seen CoA | Unseen CoA | OOT Refusal F1 | Multi-Leg Split F1 | Dirty OCR Top-1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base Qwen3-1.7B (zero-shot) | 33,25 % | — | — | — | — | 3,35 % | 3,57 % | 2,83 % | 0,00 % | — | — |
| Base Qwen3-4B (zero-shot) | 90,75 % | — | — | — | — | 43,90 % | 46,64 % | 37,50 % | 1,20 % | 29,20 % | — |
| Tally-1 1.7B (v1.0.0, BF16) | 99,55 % | 99,75 % | 0,00 % | 98,80 % | 98,45 % | 89,15 % | 89,43 % | 88,50 % | 87,54 % | 82,45 % | 91,91 % |

Desglose adicional por idioma y canal: chino 90,70 %, japones 89,39 %, ingles 87,50 %; texto libre 95,77 %, OCR limpio 94,34 %, OCR ruidoso 91,91 %, correo/SMS 85,69 %, feed bancario 80,95 %.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,4-4 GB para los pesos, mas overhead de contexto y KV cache.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 1,1-1,5 GB, apto para GPU de consumo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; en servidor, A100 o H100 no son necesarias pero permiten mayor concurrencia.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas en BF16 y con 2 GB o mas en Q4_K_M.
- Opciones de despliegue: Transformers, vLLM (BF16), llama.cpp (GGUF), y en general cualquier runtime compatible con GGUF o safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea contable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tally-1 1.7B | 1,72 B | No disponible | 89,15 % Top-1 en OpenLedger-Bench v1 | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-1.7B (base) | 1,72 B | No disponible | 3,35 % Top-1 en OpenLedger-Bench v1 | Apache-2.0 | Hugging Face |
| Qwen3-4B (base) | 4 B aprox. | No disponible | 43,90 % Top-1 en OpenLedger-Bench v1 | Apache-2.0 | Hugging Face |
| Tally-1 0.6B | 0,6 B aprox. | No disponible | 83,70 % Top-1 en OpenLedger-Bench v1 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en contabilidad; su rendimiento en tareas generales de lenguaje no esta documentado y probablemente sea inferior al de su modelo base.
- Solo soporta ingles, chino y japones; no hay soporte declarado para castellano ni otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar usos con documentos extensos.
- El rendimiento en feeds bancarios (80,95 %) y correo/SMS (85,69 %) es inferior al de texto libre y OCR, por lo que conviene validar esos canales en produccion.
- Requiere decodificacion restringida (JSON Schema o GBNF) y `enable_thinking=False` para alcanzar los resultados publicados; sin esas restricciones el rendimiento puede degradarse.
- Riesgo de alucinacion en importes, fechas o cuentas cuando la entrada es ambigua; el modelo dispone de `__UNCERTAIN__` y `__PROPOSE_NEW__`, pero no garantiza deteccion perfecta.
- Aunque la licencia es Apache-2.0, los datos de entrenamiento incluyen conjuntos con licencias especificas (CC-BY-4.0, MIT, CDLA-Permissive-2.0); conviene revisar obligaciones de atribucion si se redistribuye.
- El modelo se publico en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta; la validacion comunitaria es practicamente inexistente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Kilerd/tally-1-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version movil: https://huggingface.co/Kilerd/tally-1-0.6b
- Zhang Accounting: https://github.com/zhang-accounting/zhang
