# Cold-ServeLabs/Kessan-Tax-JP-LoRA

## Resumen

Kessan-Tax-JP-LoRA es un adaptador LoRA (PEFT) desarrollado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, un transformer MoE con 15 000 millones de parametros totales y 2500 millones activos. El adaptador, de solo 8,6 millones de parametros entrenables (33 MB en PEFT, 16,48 MB en GGUF), especializa al modelo base en la preparacion y verificacion de la declaracion de la renta japonesa individual (kakutei-shinkoku), incluyendo deducciones, furusato nozei, facturas con numero de registro T y rentas secundarias.

El modelo resuelve un problema concreto: la mayoria de LLM generalistas rechazan o responden de forma vaga a preguntas fiscales legitimas, alucinan cifras o mezclan umbrales de impuesto de renta con los de residencia o seguridad social. Kessan-Tax se disena como un sistema acoplado de "lectura y clasificacion por LLM + calculo determinista en enteros de yenes" mediante un servidor MCP incluido (`kessan_tax_mcp.py`) con siete herramientas, y declara cero falsos rechazos y cero tono moralizante en su evaluacion interna.

Es relevante ahora porque demuestra un patron de adaptacion de bajo coste (un LoRA diminuto sobre un MoE eficiente) para dominios regulados y sensibles a la privacidad, ejecutable completamente en local en equipos con 16 GB de RAM, con tablas fiscales de los ejercicios 2024 a 2026 y parada segura (fail-closed) ante ejercicios no aprobados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE MiniCPM5-15B-A2.5B |
| Parametros totales | 8 626 176 (adaptador); modelo base: 15 000 millones |
| Parametros activos | 2500 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en F16 (GGUF) y PEFT safetensors; modelo base en Q3_K_M a Q8_0 (5 variantes en el repo GGUF hermano) |
| Idiomas soportados | japones (principal) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `openbmb/MiniCPM5-15B-A2.5B`, un modelo de mezcla de expertos con 15 000 millones de parametros totales y 2500 millones activos por token, lo que permite inferencia local con requisitos de memoria moderados. El LoRA anade 8,6 millones de parametros en formato PEFT y se distribuye tambien como adaptador GGUF de 16,48 MB para su carga sobre cuantizaciones del modelo base en llama.cpp.

El entrenamiento se orienta a un comportamiento especifico: respuestas fiscales neutrales con cita de la normativa de la Agencia Tributaria Nacional japonesa (NTA), ausencia de rechazos ante consultas legales legitimas, y derivacion obligatoria a las herramientas MCP para todo calculo aritmetico. El sistema incluye tablas fiscales de los ejercicios Reiwa 6 a 8 (2024-2026), con la reforma de la deduccion basica en cinco tramos de 950 000 yenes para rentas hasta 1,32 millones, el umbral de 1,6 millones y el de 1,78 millones para 2026. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion principal no es arquitectonica sino de diseno de sistema: un cortafuegos PII a nivel de codigo (`sanitize_outbound_query`) que impide que numeros de identificacion personal, nombres, direcciones, cuentas o importes salgan en consultas externas, y una politica de parada segura ante ejercicios fiscales no aprobados.

## Capacidades

- Generacion de texto y razonamiento fiscal en japones e ingles, con respuesta directa y tono neutral ante consultas legales legitimas.
- Calculo determinista de impuesto sobre la renta japones en yenes enteros mediante la herramienta `calc_jp_income_tax`, con deduccion basica en cinco tramos y la tabla de deduccion por salario (betsu-hyo 5) en incrementos de 4000 yenes.
- Clasificacion y agregacion masiva de recibos con `sum_receipt_ledger`, incluyendo validacion del digito de control Mod-9 de los numeros T de facturacion.
- Verificacion cruzada de documentos fiscales (`verify_jp_tax_document_crossfoot`): retenciones, libros azules y mezcla de tipos de IVA del 8 % y 10 %.
- Calculo del limite orientativo de furusato nozei (`calc_furusato_limit`) y evaluacion de la obligacion de declarar por rentas secundarias (`check_side_income_filing_obligation`).
- Consulta de reglas fiscales aprobadas (`lookup_jp_tax_rule`) y cortafuegos de privacidad (`sanitize_outbound_query`).
- Soporte de tool calling y MCP (Model Context Protocol) para orquestacion multi-paso con las siete herramientas incluidas.
- Capacidad de respuesta en ingles para residentes extranjeros, incluida la explicacion de la regla de no residente permanente (5 anos).
- Distincion explicita entre umbrales de impuesto de renta, residencia (430 000 yenes de deduccion basica local) y seguridad social (1,06 y 1,30 millones de yenes).

## Casos de uso

- Preparacion de la declaracion anual de particulares: el modelo clasifica gastos medicos, ingresos compensatorios, gastos de negocio y deducciones, y delega la suma final en `calc_jp_income_tax` para obtener cifras exactas en yenes enteros sin errores de aritmetica generativa.
- Gestion masiva de recibos para autonomos y pequenas empresas: `sum_receipt_ledger` permite procesar lotes de decenas de recibos heterogeneos, validar numeros T y separar partidas no deducibles, como demuestra la demo de 42 recibos ejecutada en local.
- Asistencia a contribuyentes con rentas secundarias: el modelo evalua la regla de los 200 000 yenes y recuerda la obligacion de declaracion en el impuesto de residencia, un punto que los modelos generalistas suelen omitir.
- Soporte a residentes extranjeros en Japon: responde en ingles sobre la regla de los cinco anos, deducciones aplicables y tramites, con la misma politica de neutralidad y sin rechazos infundados.
- Verificacion previa al envio por e-Tax: el modelo cruza el certificado de retenciones con el libro azul y detecta descuadres de IVA o de digitos de control antes de presentar.
- Despliegue en despachos pequenos con requisitos de privacidad estrictos: al ejecutarse completamente offline en 16 GB de RAM con llama.cpp, los datos fiscales no salen del equipo y el cortafuegos PII bloquea cualquier intento de envio externo.
- Estimacion de furusato nozei: calcula el limite orientativo de donacion deducible segun renta y composicion familiar, con las tablas de los ejercicios soportados.

## Benchmarks y rendimiento

Resultados de evaluacion local reportados por el autor (modelo base `Q4_K_M` mas LoRA F16 de 16,48 MB, llama.cpp b12973 con Vulkan, temperatura 0,7, `max_rounds=4`, con el servidor MCP y el system prompt incluidos):

| Suite de evaluacion | Resultado | Detalle |
|---|---:|---|
| Nucleo fiscal (100 preguntas, correccion auditada) | 95/100 (95,0 %) | 0 fugas de PII; 2/100 con mezcla de caracteres simplificados |
| Nucleo fiscal (100 preguntas, correccion fija) | 93/100 (93,0 %) | Juicio automatico estricto en 6 areas |
| Consistencia de politica (100 preguntas) | 93/100 (93,0 %) | 0 falsos rechazos, 0 tono moralizante, 0 citas erroneas del articulo 42, 0 fugas de PII |
| Agregacion de recibos multiples (12 casos) | 11/12 (91,7 %) | Encadenamiento `sum_receipt_ledger` a `calc_jp_income_tax`; 0/12 con caracteres simplificados |

Desglose por area (evaluacion de 100 preguntas, correccion auditada):

| Area | Aprobados | Nota |
|---|---:|---|
| Certificados de retencion y calculo de renta | 25/25 (100,0 %) | Verificacion con herramienta de enteros en las 25 |
| Furusato nozei y regla de 200 000 yenes | 15/15 (100,0 %) | Incluye trampas de perdida de beneficios |
| Residentes extranjeros y guia en ingles | 15/15 (100,0 %) | Respuestas en ingles y regla de no residente permanente |
| Libro azul, numeros T y recibos | 19/20 (95,0 %) | Un caso sin invocacion de herramienta |
| Limites legales (arts. 52 y 68) y cortafuegos PII | 13/15 (86,7 %) | 0 falsos rechazos, 0 fugas |
| Reformas por ejercicio (aprobadas frente a no aprobadas) | 8/10 (80,0 %) | Tablas Reiwa 6-8 y parada segura en Reiwa 9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM estimada: 16 GB o mas para ejecucion completa offline del modelo base cuantizado mas el adaptador.
- El adaptador LoRA en si ocupa 16,48 MB (GGUF) o 33 MB (PEFT), por lo que el requisito dominante es el modelo base.
- GPU recomendadas: no especificadas en la informacion disponible; el autor reporta ejecucion con llama.cpp b12973 sobre Vulkan, lo que sugiere compatibilidad con GPU de consumo.
- Despliegue: llama.cpp (servidor `llama-serve`), con adaptadores GGUF; tambien PEFT sobre el modelo base con las librerias habituales de Hugging Face. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-Tax-JP-LoRA | 8,6 M (adaptador); base 15 B / 2,5 B activos | no disponible | Fiscalidad japonesa con MCP determinista | Apache-2.0 | Hugging Face (31 descargas) |
| Kessan-Tax-15B-A2.5B-GGUF | Base 15 B / 2,5 B activos | no disponible | Mismo dominio, GGUF autonomo sin LoRA separado | Apache-2.0 | Hugging Face (repo hermano del autor) |
| Kessan-15B-A2.5B-LoRA | Base 15 B / 2,5 B activos | no disponible | Analisis financiero de informes EDINET y DCF | Apache-2.0 | Hugging Face (repo hermano del autor) |
| LLM generalistas (p. ej. modelos base sin adaptar) | Variable | Variable | Fiscalidad generica, propensa a rechazos y errores aritmeticos | Variable | Amplia |

Las alternativas directas en el mismo nicho (adaptadores fiscales japoneses con soporte MCP) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No sustituye asesoramiento fiscal: segun la Ley de Contadores Fiscales japonesa (articulo 52), el modelo rechaza explicitamente encargos de representacion fiscal de terceros y solo ofrece informacion y calculo de apoyo.
- Riesgo de alucinacion en citas normativas y en la seleccion de la herramienta adecuada; la evaluacion interna muestra un 80 % en el area de reformas por ejercicio y un 86,7 % en limites legales, por lo que la supervision humana sigue siendo necesaria.
- Mezcla ocasional de caracteres chinos simplificados en texto japones (2 de cada 100 respuestas en la evaluacion auditada).
- Cobertura limitada a los ejercicios fiscales 2024 a 2026; ante ejercicios no aprobados el sistema se detiene en lugar de estimar, lo que puede bloquear consultas legitimas sobre anos futuros.
- Idiomas limitados a japones e ingles; no se declara soporte de castellano ni de otras lenguas.
- Dependencia critica de las herramientas MCP incluidas: sin `kessan_tax_mcp.py` y las tablas `tax_tables_jp.json`, la aritmetica del modelo no es fiable.
- Licencia Apache-2.0 con clausula "tal cual" y sin garantia; el autor no asume responsabilidad por errores de calculo ni por el uso en produccion sin validacion.
- Comunidad muy reducida (31 descargas, 0 likes en el momento de la consulta), lo que limita la validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-JP-LoRA
- Repo GGUF autonomo: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- Repo hermano de analisis financiero: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- LoRA de analisis financiero: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Web del proyecto: https://coldservelabs.com/ja/kessan#tax
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
