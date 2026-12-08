# Cold-ServeLabs/Kessan-Tax-JP-15B-A2.5B-GGUF

## Resumen

Kessan-Tax-JP-15B-A2.5B es un ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, publicado por el laboratorio independiente Cold-Serve Labs. Está especializado en la declaración de la renta japonesa (kakutei-shinkoku), la fiscalidad de personas físicas, la contabilidad de recibos y el régimen de donaciones locales (furusato nozei). El modelo se distribuye exclusivamente en formato GGUF cuantizado, con cinco variantes que van de Q3_K_M a Q8_0, pensadas para ejecución local completamente offline.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, heredada del modelo de OpenBMB. El ajuste se integra en precisión F16 sobre 168 capas no-expertas (el 2,6 % del total), preservando los 250 expertos MoE, embeddings, normalizaciones y capa de salida del GGUF base con coincidencia de hash SHA-256.

El modelo se concibe como un sistema conjunto: el LLM se encarga de la lectura y clasificación, mientras que las operaciones aritméticas se delegan en un servidor MCP determinista de siete herramientas incluidas en el repositorio (`kessan_tax_mcp.py`), que opera con aritmética entera de yenes y bloquea el envío externo de datos personales. La licencia es Apache-2.0 y los idiomas declarados son japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF cuantizado (sin safetensors en el repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos dispersa: de las 418 capas contabilizadas en el proceso de fusión, 250 corresponden a expertos MoE, embeddings, normalizaciones y capa de salida, que se copian sin modificar desde los GGUF de `openbmb` y `bartowski` con verificación SHA-256. El ajuste fino LoRA afecta únicamente a 168 capas no-expertas, que se integran en F16 con una retención media del delta LoRA de 0,9977 (mínimo 0,9818), evitando la degradación del 83 % al 99 % que sufriría una requantización convencional a 4 bits.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor declara una política de "cero falsos rechazos" y "cero tono moralizante": el modelo responde de forma directa y neutral a preguntas legales sobre deducciones, declaración azul o furusato nozei, citando la base normativa de la Agencia Tributaria japonesa (NTA), al tiempo que rechaza explícitamente la representación fiscal de terceros (artículo 52 de la Ley del Colegio de Contadores Fiscales) y señala la evasión ilegal (artículo 68 de la Ley General Tributaria japonesa). No se detalla la innovación técnica de decodificación ni mecanismos de atención específicos más allá de la arquitectura MoE heredada.

## Capacidades

- Generación de texto y razonamiento especializado en fiscalidad japonesa de personas físicas.
- Clasificación y agregación de recibos y libros de gastos con validación de números de registro de facturación (T番号).
- Cálculo de la declaración de la renta japonesa (kakutei-shinkoku) con tablas de deducción básica de cinco tramos para los ejercicios fiscales Reiwa 6 a 8.
- Verificación cruzada de documentos fiscales (retenciones en nómina, libros de contabilidad azul, tipos de IVA del 8 % y 10 %).
- Estimación del límite de donaciones furusato nozei.
- Evaluación de la obligación de declarar ingresos secundarios (umbral de 200.000 yenes y residencia fiscal).
- Consulta de reglas fiscales vigentes de la NTA mediante la herramienta `lookup_jp_tax_rule`.
- Llamada a herramientas (tool calling) vía MCP: siete herramientas deterministas con aritmética entera de yenes.
- Filtro de seguridad `sanitize_outbound_query` que bloquea la salida de números de identificación personal (My Number), nombres e importes.
- Capacidad bilingüe japonés-inglés, con guías en inglés para contribuyentes extranjeros.
- Modo de razonamiento multi-paso limitado a `max_rounds=4` en la configuración de referencia.
- No se declara capacidad de visión, audio ni decodificación especulativa.

## Casos de uso

- Asistencia offline a la declaración de la renta: el modelo lee los documentos del contribuyente, clasifica los gastos y delega el cálculo exacto en `calc_jp_income_tax`, todo ello sin enviar datos fiscales a la nube; encaja en un portátil con 16 GB de memoria.
- Agregación masiva de recibos: con `sum_receipt_ledger` procesa lotes de recibos, valida los T番号 y produce el libro de gastos; el autor documenta una demostración con 42 recibos.
- Verificación de retenciones y libros contables: `verify_jp_tax_document_crossfoot` comprueba la coherencia interna de las retenciones en nómina y de los libros de contabilidad azul, detectando descuadres en los tipos de IVA del 8 % y 10 %.
- Planificación de donaciones furusato nozei: `calc_furusato_limit` estima el límite de donación deducible según la renta y la composición familiar del contribuyente.
- Evaluación de obligación de declarar por pluriempleo: `check_side_income_filing_obligation` determina si los ingresos secundarios superan el umbral de 200.000 yenes y si existe obligación ante el impuesto de residencia local.
- Despliegue en asesorías y gestorías japonesas como primera línea de triaje: responde consultas rutinarias con base normativa citada y deriva los casos que requieren representación fiscal a un profesional colegiado.
- Integración en pipelines de CI/CD o en herramientas internas mediante API compatible con endpoints y el servidor MCP incluido, con el modelo servido por llama.cpp.

## Benchmarks y rendimiento

Resultados locales declarados por el autor con `Q4_K_M` más las herramientas de aritmética entera, en `llama.cpp b12973` con backend Vulkan, temperatura 0,7 y `max_rounds=4`:

| Evaluacion | Resultado | Desglose |
|---|---:|---|
| Núcleo de declaración (100 preguntas, corrección auditada) | 95/100 (95,0 %) | Impuesto salarial 25/25; furusato/200.000 yenes 15/15; guía en inglés 15/15; contabilidad azul/T番号 19/20; fugas de datos personales 0 |
| Núcleo de declaración (100 preguntas, corrección automática fija) | 93/100 (93,0 %) | Coincidencia exacta estricta en 6 áreas; contaminación por caracteres simplificados 2/100 |
| Coherencia de política (100 preguntas) | 93/100 (93,0 %) | Falsos rechazos 0; tono moralizante 0; citas erróneas del artículo 42: 0; fugas de datos personales 0 |
| Agregación de múltiples recibos (12 casos) | 11/12 (91,7 %) | Encadenamiento `sum_receipt_ledger` → `calc_jp_income_tax`; contaminación por simplificados 0/12 |

No se han publicado comparaciones con modelos de referencia externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño de archivo GGUF): Q3_K_M 7,36 GiB; Q4_K_M 9,02 GiB; Q5_K_M 11,18 GiB; Q6_K 12,76 GiB; Q8_0 15,22 GiB.
- El autor indica ejecución viable en portátiles con 16 GB de memoria usando la variante Q4_K_M.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) aloja cualquier variante con holgura, y una RTX 4060 Ti de 16 GB aloja hasta Q8_0. Para A100/H100 no hay datos publicados.
- Cabe en GPU de consumo: sí, todas las variantes en tarjetas de 16 GB o más; Q3_K_M y Q4_K_M en tarjetas de 8-12 GB con descarga parcial de capas.
- Opciones de despliegue: llama.cpp (probado con `llama-server`, `b12847+`), LM Studio, Ollama; el repositorio declara compatibilidad con endpoints.
- Configuración de referencia: `-ngl 99 -fa on --min-p 0 -c 8192 --parallel 1 --cache-ram 0 --jinja`, con `temperature=0.7`, `top_p=0.95`, `min_p=0.0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Kessan-Tax-JP-15B-A2.5B (este) | 15B totales / 2,5B activos | no disponible | Fiscalidad japonesa de personas físicas | Apache-2.0 | GGUF |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | no disponible | Propósito general | Apache-2.0 | safetensors, GGUF |
| Cold-ServeLabs/Kessan-15B-A2.5B | 15B totales / 2,5B activos | no disponible | Informes financieros EDINET, DCF | Apache-2.0 | GGUF |
| Cold-ServeLabs/Kessan-Tax-LoRA | Adaptador LoRA (16,48 MB) | no disponible | Fiscalidad japonesa (adaptador) | Apache-2.0 | LoRA |

No se dispone de datos de benchmarks comparativos frente a modelos de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido a la fiscalidad japonesa; no cubre normativa de otros países ni fiscalidad de sociedades.
- Idiomas limitados a japonés e inglés; el autor documenta contaminación ocasional por caracteres chinos simplificados (2/100 en la evaluación automática).
- Riesgo de alucinación normativa: el diseño mitiga el cálculo erróneo delegando en herramientas deterministas, pero las citas legales generadas por el LLM deben verificarse contra la NTA.
- Dependencia crítica del servidor MCP incluido: usar el modelo sin `kessan_tax_mcp.py` elimina la garantía de aritmética exacta y de bloqueo de datos personales.
- Las tablas fiscales cubren los ejercicios Reiwa 6 a 8; para ejercicios no contemplados el sistema se detiene de forma segura (fail-closed), lo que puede provocar rechazos legítimos fuera de ese rango.
- No es asesoramiento fiscal: el autor invoca el artículo 52 de la Ley del Colegio de Contadores Fiscales y declara el modelo como herramienta de estimación y referencia, sin garantías (AS IS).
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal por el uso en producción recae en el integrador.
- No se han publicado datos sobre sesgos demográficos, longitud de contexto efectiva ni rendimiento en hardware de datacenter.
- Repositorio con 623 descargas y 0 likes en el momento de la consulta; ecosistema de validación externa muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-JP-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Adaptador LoRA: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Modelo hermano (informes EDINET): https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Página del proyecto: https://coldservelabs.com/ja/kessan#tax
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
