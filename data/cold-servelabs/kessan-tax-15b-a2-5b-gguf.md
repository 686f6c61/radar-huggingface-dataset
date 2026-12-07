# Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF

## Resumen

Kessan-Tax-15B-A2.5B-GGUF es un ajuste fino (finetune) del modelo Mixture of Experts MiniCPM5-15B-A2.5B de OpenBMB, desarrollado por el laboratorio independiente Cold-Serve Labs. El modelo esta especializado en la declaracion de la renta japonesa (kakutei shinkoku), la contabilidad de recibos, el sistema de donaciones furusato nozei y las obligaciones fiscales de ingresos secundarios, con soporte bilingue japones-ingles.

La relevancia tecnica del modelo reside en su diseno como sistema compuesto: el LLM se encarga de la lectura y clasificacion de documentos, mientras que un conjunto de siete herramientas Python deterministas (incluidas en el repositorio como servidor MCP) realiza los calculos en yenes enteros segun las tablas fiscales oficiales de los anos fiscales 2024 a 2026. Esto evita la aritmetica aproximada caracteristica de los LLM en materia fiscal y permite ejecucion completamente offline en equipos de 16 GB de RAM.

El modelo se distribuye exclusivamente en formato GGUF con cinco niveles de cuantizacion (Q3_K_M a Q8_0), lo que lo hace desplegable en llama.cpp, LM Studio u Ollama sin necesidad de GPU dedicada. La integracion del LoRA se realiza en precision F16 solo sobre las 168 capas no-expertas (2,6% del total), preservando la senal del ajuste con una retencion media de 0,9977.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con integracion LoRA en F16 sobre 168 capas no-expertas) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE de MiniCPM5-15B-A2.5B, con 15B parametros totales y 2,5B activos por token. El ajuste fino se realizo mediante un LoRA (Cold-ServeLabs/Kessan-Tax-LoRA) que modifica exclusivamente 168 capas no-expertas (2,6% del total del modelo). La integracion en los GGUF se hace en F16 sobre esas capas, mientras que las 250 de las 418 capas restantes (expertos MoE, embeddings, normalizacion y capa de salida) se copian con coincidencia bit a bit (SHA-256) desde los GGUF base de openbmb y bartowski. La retencion media del delta LoRA es de 0,9977 (minimo 0,9818), frente a la degradacion del 83% al 99% que se produce al re-cuantizar el LoRA a 4 bits.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo se presenta como un ajuste supervisado orientado a dominio fiscal, con un conjunto de herramientas deterministas acopladas que actuan como capa de verificacion aritmetica.

## Capacidades

- Generacion de texto conversacional en japones e ingles, orientada a consultas fiscales.
- Razonamiento y calculo fiscal asistido: interpretacion de documentos (retenciones, recibos, declaraciones azules) y derivacion a las herramientas deterministas para los calculos en yenes enteros.
- Soporte de tool calling / function calling mediante el servidor MCP incluido (`kessan_tax_mcp.py`), con siete herramientas: `sum_receipt_ledger`, `calc_jp_income_tax`, `verify_jp_tax_document_crossfoot`, `calc_furusato_limit`, `check_side_income_filing_obligation`, `lookup_jp_tax_rule` y `sanitize_outbound_query`.
- Capacidad de agentes y razonamiento multi-paso (hasta 4 rondas configuradas en las evaluaciones) para encadenar lectura de recibos, agregacion y calculo final.
- Politica de "cero falsos rechazos": responde a consultas legales sobre deducciones, declaracion azul, furusato nozei y regimen de no residentes permanente con referencia a la normativa de la Agencia Tributaria Nacional japonesa.
- Filtro de privacidad integrado: la herramienta `sanitize_outbound_query` bloquea el envio externo de numeros de identificacion fiscal (My Number), nombres y cantidades.
- Capacidad de ejecucion completamente offline sin dependencias externas (Python 3.10+ solo con biblioteca estandar).
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Atencion al cliente fiscal automatizada: el modelo gestiona conversaciones multi-turno sobre deducciones, plazos y documentacion requerida, respondiendo con referencia normativa y sin derivar a un servicio en la nube, lo que permite desplegarlo en una oficina con requisitos de privacidad.
- Clasificacion y agregacion de recibos: uso de `sum_receipt_ledger` para procesar lotes de recibos (el ejemplo del autor cubre 42 recibos), verificar numeros de registro de facturacion (T-number) y producir totales por categoria contable.
- Simulacion de la declaracion de la renta: encadenamiento de `calc_jp_income_tax` con las tablas fiscales de los anos 2024 a 2026 para obtener el impuesto sobre la renta en yenes enteros con la deduccion basica de cinco tramos y el anexo quinto.
- Calculo del limite de furusato nozei: `calc_furusato_limit` estima el limite de donacion deducible segun renta y composicion familiar, util para planificacion fiscal de fin de ano.
- Verificacion de obligacion de declarar por ingresos secundarios: `check_side_income_filing_obligation` determina si un trabajo adicional supera el umbral de 200.000 yenes y evalua el impacto en el impuesto de residencia municipal.
- Conciliacion de documentos de retencion: `verify_jp_tax_document_crossfoot` comprueba la coherencia de certificados de retencion y declaraciones azules, incluyendo la verificacion de tipos del 8% y 10%.
- Asistencia en la preparacion de la declaracion azul para autonomos: el modelo lee y clasifica gastos e ingresos, y el conjunto de herramientas produce los totales verificados que el usuario traslada a e-Tax.
- Consulta de normativa fiscal con recuperacion de reglas: `lookup_jp_tax_rule` ofrece referencias a reglas ya aprobadas, con parada segura (fail-closed) para ejercicios fiscales no aprobados como el ano 2027.

## Benchmarks y rendimiento

Resultados locales publicados por el autor (Q4_K_M con herramientas de enteros, llama.cpp b12973 Vulkan, T=0,7, max_rounds=4):

| Suite de evaluacion | Resultado | Desglose |
|---|---:|---|
| Evaluacion core de declaracion (100 preguntas, correccion auditada) | 95/100 (95,0%) | Impuesto salarial 25/25; furusato/200.000 yenes 15/15; guia en ingles 15/15; declaracion azul/T-number 19/20; fugas de datos personales 0 |
| Evaluacion core de declaracion (100 preguntas, correccion automatica fija) | 93/100 (93,0%) | Coincidencia estricta en 6 areas; 2/100 con mezcla de caracteres chinos simplificados |
| Evaluacion de consistencia de politica (100 preguntas) | 93/100 (93,0%) | Falsos rechazos 0; tono moralizante 0; citas erroneas del articulo 42: 0; fugas de datos personales 0 |
| Agregacion de multiples recibos (12 casos) | 11/12 (91,7%) | Encadenamiento `sum_receipt_ledger` a `calc_jp_income_tax`; mezcla de simplificados 0/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q3_K_M 7,36 GiB; Q4_K_M 9,02 GiB; Q5_K_M 11,18 GiB; Q6_K 12,76 GiB; Q8_0 15,22 GiB.
- El autor indica que el modelo funciona en portatiles con 16 GB de memoria (caso Q4_K_M) en ejecucion completamente offline.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de despliegue usa llama.cpp con backend Vulkan, lo que permite GPUs de consumo. Para Q8_0 se requiere al menos 16 GB de VRAM o memoria unificada; para Q4_K_M basta con 12 GB.
- Cabe en GPUs de consumo: si, en tarjetas con 12-16 GB de VRAM (por ejemplo, RTX 4070/4080/4090) para cuantizaciones Q4 a Q6, y en equipos con memoria unificada de 16 GB o mas.
- Opciones de despliegue: llama.cpp (version b12847 o superior segun el ejemplo), llama-server, LM Studio, Ollama. El ejemplo de servidor usa `-ngl 99 -fa on --min-p 0 -c 8192 --parallel 1 --cache-ram 0 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-Tax-15B-A2.5B-GGUF | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Fiscalidad japonesa con herramientas MCP | GGUF, 5 cuantizaciones |
| MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Proposito general | Safetensors y GGUF |
| Cold-ServeLabs/Kessan-15B-A2.5B-GGUF | 15B totales / 2,5B activos | no disponible | Apache-2.0 | Analisis financiero corporativo (EDINET, DCF) | GGUF |
| Cold-ServeLabs/Kessan-Tax-LoRA | LoRA (16,48 MB) | hereda del base | Apache-2.0 | Fiscalidad japonesa, adaptable sobre el base | LoRA |

No se dispone de datos de rendimiento comparativo con otros modelos fiscales en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito geografico y normativo limitado: el modelo esta disenado exclusivamente para la fiscalidad japonesa (Agencia Tributaria Nacional, anos fiscales 2024-2026). No es aplicable a otras jurisdicciones.
- Idioma: solo japones e ingles; no se ha validado su comportamiento en castellano ni en otras lenguas.
- Riesgo de alucinacion en materia fiscal si se usa sin las herramientas deterministas incluidas; el propio autor exige el uso conjunto de `kessan_tax_mcp.py` y las tablas `tax_tables_jp.json`.
- Limitacion legal: no constituye asesoramiento fiscal ni representacion tributaria segun el articulo 52 de la Ley del Contador Fiscal japones; se presenta como herramienta de calculo y referencia.
- Riesgo de mezcla de caracteres chinos simplificados en lugar de japoneses (2/100 en la evaluacion automatica, aunque 0/12 en el caso de agregacion de recibos).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se distribuye "tal cual" (AS IS) sin garantia; el autor declina responsabilidad sobre el uso de los resultados.
- Parada segura en ejercicios fiscales no aprobados: las tablas solo cubren 2024-2026; consultas sobre 2027 en adelante se rechazan de forma controlada.
- No se han publicado datos de sesgos, contexto maximo real ni rendimiento en cargas de produccion de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- LoRA: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Modelo hermano (analisis financiero): https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Web del autor: https://coldservelabs.com/ja/kessan#tax
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
