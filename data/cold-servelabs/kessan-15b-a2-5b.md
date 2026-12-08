# Cold-ServeLabs/Kessan-15B-A2.5B

## Resumen

Kessan-15B-A2.5B (決算) es un adaptador LoRA de tipo PEFT desarrollado por Cold-Serve Labs sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, un transformer de mezcla de expertos (MoE) con 15B parámetros totales y 2,5B activos por token. El adaptador está especializado en la lectura de informes financieros corporativos japoneses (`有価証券報告書`, presentados vía EDINET) y en análisis fundamental de renta variable: cribado de valor profundo, cálculo de NCAV net-net, rendimiento de flujo de caja libre y modelos DCF a cinco años.

El modelo resuelve cuatro problemas concretos del modelo base en este dominio: filtración de caracteres chinos simplificados en texto financiero japonés (afectaba al 40,0% de los documentos en el benchmark EDINET-Bench), bucles de razonamiento largos que provocaban timeouts en el 32,5% de los casos, invención de cifras de mercado (PER, PBR, precios objetivo DCF) cuando no se proporcionaban, y contabilidad de yenes a 13 dígitos que requiere cálculo determinista. Para ello, el adaptador se acompaña de un conjunto de herramientas MCP en Python sin dependencias (`tools/kessan_mcp_tools.py`) que ejecutan los cálculos de forma auditable.

El adaptador pesa solo 16,48 MB en formato GGUF o 33 MB en PEFT, lo que lo hace extremadamente ligero de distribuir. Combinado con el modelo base cuantizado a Q4_K_M (8,5 GiB), el conjunto completo ocupa aproximadamente 11,5 GiB de memoria a 8K de contexto, lo que permite su despliegue en GPU de consumo de 12-16 GB. La licencia es Apache 2.0 y los idiomas soportados son japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; adaptador LoRA/PEFT |
| Parametros totales | 15B (modelo base); 8.626.176 parametros del adaptador (safetensors) |
| Parametros activos | 2,5B por token (modelo base) |
| Longitud de contexto | 524K nativo (modelo base); benchmarks locales medidos a 4.096-8.192 |
| Tipos de cuantizacion | GGUF Q3_K_M a Q8_0 (repositorio hermano); LoRA en PEFT y GGUF |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF (adaptador y modelo base cuantizado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openbmb/MiniCPM5-15B-A2.5B`, un modelo MoE con 15B parámetros totales de los que 2,5B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Kessan deja intactos los expertos enrutados y los embeddings del modelo base, de modo que la columna vertebral de contexto largo (524K nativo) permanece operativa. El adaptador es un LoRA de tipo PEFT que ajusta el comportamiento del modelo para el dominio financiero japonés sin alterar la arquitectura subyacente.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre un dataset de elaboración propia publicado por el autor: `Cold-ServeLabs/Kessan-EDINET-Quant-SFT`, con 1.060 filas. El modelo base incorpora tool calling nativo mediante etiquetas XML de función, capacidad que el adaptador preserva (6/6 invocaciones nativas correctas en las pruebas del autor). La innovación principal no reside en la arquitectura del adaptador sino en el ecosistema que lo acompaña: un conjunto de herramientas MCP en Python sin dependencias (`calc_edinet_metrics`, `calc_dcf_5y`, `run_python_math`, `fetch_jp_quote`, `read_ir_pdf`, `parse_minicpm5_tool_calls`) que externaliza los cálculos numéricos críticos a código determinista, evitando que el modelo improvise cifras contables.

## Capacidades

- Lectura y resumen de informes financieros corporativos japoneses (`有価証券報告書`) presentados vía EDINET, incluyendo tablas en unidades de `百万円`.
- Análisis fundamental de renta variable: cribado de valor profundo, cálculo de NCAV net-net, rendimiento de flujo de caja libre y modelos DCF a cinco años.
- Tool calling nativo mediante etiquetas XML de función, preservado del modelo base (6/6 en pruebas del autor).
- Integración con herramientas MCP para cálculo determinista de métricas EDINET, DCF y matemáticas financieras.
- Generación de prosa financiera en japonés limpio, sin filtración de caracteres chinos simplificados (0/50 fugas en JFinQA según el autor).
- Respuestas concisas en preguntas financieras, con reducción de los bucles de razonamiento largos del modelo base.
- Capacidades multilingües limitadas a japonés e inglés.
- Soporte de contexto largo heredado del modelo base (524K nativo) para informes multi-ejercicio y sesiones de investigación agéntica extendidas.

## Casos de uso

- Análisis de informes anuales EDINET: el modelo lee y resume `有価証券報告書` completos, extrayendo partidas contables y tablas en `百万円` con prosa japonesa limpia, lo que lo hace adecuado para equipos de análisis que procesan decenas de informes por ejercicio.
- Cribado de valor profundo: combinado con `calc_edinet_metrics` y `fetch_jp_quote`, permite aplicar pantallas de cinco ratios y detectar candidatos net-net (NCAV) sobre el universo cotizado japonés, con cifras exactas y auditables en lugar de estimaciones en prosa.
- Modelado DCF a cinco años: con la herramienta `calc_dcf_5y` adjunta, el modelo pasa de un 0,0% a un 100,0% (5/5) en tareas DCF del benchmark del autor, lo que lo hace viable para valoración fundamental reproducible.
- Investigación agéntica multi-paso: gracias al contexto de 524K del modelo base y al tool calling nativo, puede encadenar lectura de PDF de relaciones con inversores (`read_ir_pdf`), consulta de cotizaciones (`fetch_jp_quote`) y cálculo de métricas en una sola sesión.
- Despliegue local con privacidad: al caber en una GPU de consumo de 12-16 GB (RTX 4070/4080/5070) o en portátil con memoria unificada de 16 GB o más, permite procesar documentos financieros confidenciales sin enviarlos a la nube.
- Generación de informes de análisis en japonés para equipos internacionales: el adaptador produce prosa financiera japonesa sin fugas de chino simplificado, lo que reduce la corrección manual en informes destinados a clientes nipones.
- Automatización de extracción de datos contables: la combinación de comprensión de documentos y calculadora determinista permite construir pipelines que convierten informes EDINET en tablas de métricas normalizadas con trazabilidad de cada cifra.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark / tarea | Modelo base | Kessan (sin herramientas) | Kessan (con herramientas MCP) |
|---|---|---|---|
| JFinQA (precisión) | no disponible | 88,0% | no disponible |
| Fugas de chino simplificado en EDINET-Bench | 40,0% de documentos | 0/50 en JFinQA | no disponible |
| Timeouts en previsión de resultados EDINET-Bench | 32,5% | no disponible | no disponible |
| Tareas duras de valoración EDINET (37 tareas), estricto | no disponible | 45,9% | 73,0% |
| Tareas duras de valoración EDINET (37 tareas), matemáticas exactas | no disponible | no disponible | 78,4% |
| DCF a 5 años | no disponible | 0,0% (0/5) | 100,0% (5/5) |
| NCAV en inglés | no disponible | 80% (4/5) | 100% (5/5) |
| Invocación de herramientas nativa | 6/6 | 6/6 | 34 de 37 tareas, 0 errores de ejecución |

Rendimiento de decodificación medido por el autor en iGPU de portátil (AMD Radeon 8060S, Vulkan, llama.cpp): 83-90 tok/s de decodificación y hasta 1.585 tok/s de prefill de prompt.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GiB totales a 8K de contexto con el modelo base en Q4_K_M (8,5 GiB / 9,12 GB) más el adaptador (16,48 MB).
- GPU de consumo compatibles: RTX 4070, RTX 4080, RTX 5070 (12-16 GB de VRAM); portátiles con memoria unificada de 16 GB o más (Apple Silicon, AMD Strix Halo).
- GPU de datacenter: A100 y H100 no son necesarias para el tamaño cuantizado, pero permiten mayor contexto y throughput; no se han publicado cifras específicas para estas GPU.
- Cabe en GPU de consumo: sí, en el rango de 12-16 GB con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (probado con backend Vulkan por el autor), formato GGUF Q3_K_M a Q8_0; el adaptador PEFT puede cargarse sobre el modelo base en frameworks compatibles con PEFT. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 83-90 tok/s de decodificación y hasta 1.585 tok/s de prefill en iGPU de portátil según el autor; sin datos para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-15B-A2.5B | 15B totales / 2,5B activos (LoRA) | 524K (base) | Finanzas japonesas (EDINET, DCF, NCAV) | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | 524K | Propósito general | no disponible en la información | Hugging Face (openbmb) |
| Kessan-Tax-15B-A2.5B | 15B totales / 2,5B activos (LoRA) | 524K (base) | Fiscalidad personal japonesa (`確定申告`) | Apache 2.0 | Hugging Face (Cold-ServeLabs) |

No se dispone de datos de benchmarks comparativos con otros modelos financieros japoneses en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del propio autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El adaptador está especializado en finanzas corporativas japonesas; su rendimiento en otros dominios o idiomas no está documentado y probablemente sea inferior al del modelo base.
- Los idiomas soportados son únicamente japonés e inglés; no se ha validado su comportamiento en castellano ni en otras lenguas.
- Riesgo de alucinación en cifras de mercado: el autor documenta que el modelo base inventa PER, PBR y precios objetivo DCF cuando no se le proporcionan datos; por ello el uso de las herramientas MCP es crítico para cualquier cifra contable o de valoración.
- La contabilidad japonesa a 13-14 dígitos en yenes requiere cálculo determinista; no debe confiarse en la aritmética en prosa del modelo para cifras auditables.
- Los benchmarks locales se midieron a contexto de 4.096-8.192 tokens, muy por debajo del máximo nativo de 524K; el rendimiento a contextos muy largos no está validado empíricamente.
- El adaptador deja intactos los expertos y embeddings del modelo base, por lo que hereda los sesgos y limitaciones de este, que no se detallan en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El modelo depende de un toolkit Python externo (`tools/kessan_mcp_tools.py`) para alcanzar los resultados de valoración reportados; sin él, el rendimiento cae notablemente (45,9% frente a 73,0% en tareas duras).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B
- GGUFs cuantizados del modelo: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Dataset SFT: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Colección Kessan: https://huggingface.co/collections/Cold-ServeLabs/kessan-6b12f752aebd9f0def6d16bd
- Modelo hermano de fiscalidad personal: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- LoRA de fiscalidad personal: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Sitio del autor: https://coldservelabs.com
- GitHub del autor: https://github.com/Cold-Serve-Labs
- X del autor: https://x.com/Coldservelabs
- Apoyo al proyecto: https://ko-fi.com/coldservelabs
