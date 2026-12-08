# Cold-ServeLabs/Kessan-15B-A2.5B-LoRA

## Resumen

Kessan-15B-A2.5B (決算, "liquidación de cuentas" en japonés) es un adaptador LoRA desarrollado por Cold-Serve Labs sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, un transformer de mezcla de expertos (MoE) con 15B parámetros totales y 2,5B activos por token. El adaptador está especializado en la lectura de informes financieros corporativos japoneses (有価証券報告書, presentados vía EDINET) y en análisis fundamental de acciones: cribado de valor profundo, cálculo de NCAV net-net, rendimiento de flujo de caja libre y modelos DCF a cinco años.

El problema que aborda es concreto: los modelos generalistas pequeños filtran caracteres chinos simplificados en la prosa financiera japonesa (el 40,0% de los documentos en EDINET-Bench), generan respuestas excesivamente largas (794–1.092 tokens de media) y agotan el tiempo en el 32,5% de los informes de previsiones de resultados. Además, cuando solo disponen del documento, tienden a inventar cifras de mercado como PER o PBR en lugar de limitarse a lo que aparece en el texto. Kessan corrige estos comportamientos y se distribuye junto con un conjunto de herramientas Python de cálculo determinista.

El adaptador es extremadamente ligero: 16,48 MB en formato GGUF y 33 MB en formato PEFT, con 8.626.176 parámetros entrenables según los safetensors del repositorio. Se publica bajo licencia Apache 2.0, soporta japonés e inglés, y está pensado para ejecutarse en una única GPU de consumo de 12–16 GB de VRAM junto con el modelo base cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE MiniCPM5-15B-A2.5B |
| Parámetros totales | 8.626.176 (adaptador LoRA); modelo base: 15B |
| Parámetros activos | 2,5B por token (modelo base MoE) |
| Longitud de contexto | 524K nativa en el modelo base; benchmarks locales medidos a 4.096–8.192 tokens |
| Tipos de cuantización | GGUF (Q3_K_M–Q8_0 para el modelo base empaquetado); adaptador PEFT en safetensors |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador y modelo base empaquetado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openbmb/MiniCPM5-15B-A2.5B`, un transformer de mezcla de expertos con 15B parámetros totales y 2,5B activos por token. Kessan deja intactos todos los expertos enrutados y los embeddings del modelo base, de modo que la columna vertebral de contexto largo (524K tokens nativos) permanece operativa. El ajuste fino se realizó mediante LoRA sobre un conjunto de datos SFT de dominio financiero japonés (el autor publica el dataset Kessan-EDINET-Quant-SFT con 1.060 filas). El adaptador conserva el soporte nativo de tool calling en XML del modelo base (etiquetas function), que se mantuvo en 6 de 6 pruebas.

La innovación principal no está en la arquitectura del adaptador sino en el ecosistema que lo acompaña: un conjunto de herramientas Python sin dependencias (`tools/kessan_mcp_tools.py`) que incluye `calc_edinet_metrics`, `calc_dcf_5y`, `run_python_math`, `fetch_jp_quote`, `read_ir_pdf` y `parse_minicpm5_tool_calls`. El modelo se entrena para delegar en estas herramientas los cálculos aritméticos de alta precisión (conversiones a yenes completos de 13–14 dígitos, ratios de valoración, DCF a cinco años) en lugar de intentar resolverlos en prosa. Según el autor, esta combinación eleva la precisión estricta en tareas difíciles de valoración EDINET del 45,9% al 73,0% (78,4% de matemática exacta), y el DCF a cinco años del 0,0% al 100,0% (5 de 5).

## Capacidades

- Lectura y resumen de informes financieros corporativos japoneses (有価証券報告書) procedentes de EDINET, con tablas en unidades de 百万円.
- Análisis fundamental de acciones: cribado de valor profundo, NCAV net-net, rendimiento de flujo de caja libre y valoración DCF a cinco años.
- Tool calling nativo en XML (etiquetas function) heredado del modelo base, con integración de las herramientas MCP incluidas.
- Cálculo determinista y auditable de métricas financieras mediante Python, con cero errores de ejecución reportados en las pruebas del autor.
- Generación de prosa financiera japonesa limpia, sin filtraciones de caracteres chinos simplificados (0 de 50 fugas en JFinQA).
- Respuestas concisas en el dominio financiero, corrigiendo los bucles de razonamiento largos del modelo base.
- Capacidad multilingüe limitada a japonés e inglés.
- Soporte de conversaciones multi-turno y sesiones de investigación agéntica gracias al contexto largo del modelo base.

## Casos de uso

- Análisis de informes anuales japoneses: el modelo lee un 有価証券報告書 completo y extrae las magnitudes clave en tablas de 百万円, apoyándose en el contexto de 524K tokens del modelo base para documentos de varios ejercicios.
- Cribado de valor profundo: se introducen los datos del informe y el modelo aplica los cinco ratios de valoración mediante `calc_edinet_metrics`, generando una lista priorizada de candidatos net-net con cifras verificables.
- Valoración DCF a cinco años: con la herramienta `calc_dcf_5y`, el modelo construye el modelo de descuento con aritmética exacta y trazable, adecuado para informes de inversión internos.
- Asistencia a analistas de renta variable japonesa: sesiones multi-turno donde el modelo resume informes, responde preguntas de seguimiento y mantiene coherencia numérica entre documentos.
- Automatización de pipelines de investigación fundamental: integración del adaptador y las herramientas MCP en flujos de CI/CD o agentes que procesan lotes de informes EDINET y producen fichas comparables.
- Despliegue local con privacidad total: ejecución en una GPU de consumo de 12–16 GB (RTX 4070/4080/5070) o portátil con memoria unificada de 16 GB o más, sin coste marginal por token ni latencia de cola.
- Extracción de cotizaciones de mercado: la herramienta `fetch_jp_quote` permite completar el análisis con precios reales, evitando que el modelo invente cifras de PER o PBR.

## Benchmarks y rendimiento

| Benchmark / tarea | Resultado |
|---|---|
| JFinQA (prosa japonesa limpia) | 88,0%; 0 de 50 fugas de chino simplificado |
| EDINET-Bench, tareas difíciles de valoración (37 tareas), sin herramientas | 45,9% estricto |
| EDINET-Bench, tareas difíciles de valoración (37 tareas), con herramientas | 73,0% estricto; 78,4% matemática exacta |
| DCF a cinco años, con herramientas | 100,0% (5 de 5) |
| NCAV en inglés, con herramientas | 100,0% (5 de 5); 80% sin herramientas |
| Tool calling nativo | 6 de 6 preservado; invocación en 34 de 37 tareas; 0 errores de ejecución |
| Velocidad de decodificación (iGPU AMD Radeon 8060S, Vulkan llama.cpp) | 83–90 tok/s |
| Prefill de prompt | hasta 1.585 tok/s |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5 GiB en total a contexto de 8K, combinando el modelo base Q4_K_M (8,5 GiB / 9,12 GB) y el adaptador LoRA (16,48 MB).
- GPU de consumo recomendadas: RTX 4070, 4080 o 5070 (12–16 GB de VRAM).
- Portátiles válidos: equipos con memoria unificada de 16 GB o más (Apple Silicon, AMD Strix Halo).
- Cabe en GPU de consumo: sí, en el rango de 12–16 GB con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (probado con Vulkan en iGPU), Ollama, y el ecosistema PEFT para cargar el adaptador sobre el modelo base en transformers; también se distribuyen GGUF independientes con cinco cuantizaciones (Q3_K_M–Q8_0).
- Latencia y throughput: 83–90 tok/s de decodificación y hasta 1.585 tok/s de prefill en iGPU AMD Radeon 8060S; no se han publicado cifras para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-15B-A2.5B-LoRA | 15B totales / 2,5B activos (adaptador de 8,6M) | 524K (base) | Finanzas japonesas, EDINET, valoración fundamental | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | 524K | Propósito general, tool calling | no disponible en la información proporcionada | Hugging Face |
| Kessan-Tax-15B-A2.5B | 15B totales / 2,5B activos | 524K (base) | Declaración de renta personal japonesa (確定申告) | Apache 2.0 | Hugging Face (GGUF y LoRA) |

No se dispone de datos de benchmarks comparativos con otros modelos financieros japoneses en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en finanzas corporativas japonesas; su rendimiento en dominios generales no está evaluado y probablemente sea inferior al del modelo base.
- Solo soporta japonés e inglés; no se ha validado su comportamiento en otros idiomas.
- Los benchmarks locales se midieron a contextos de 4.096–8.192 tokens, no a los 524K nativos del modelo base; el rendimiento a contextos muy largos no está verificado.
- Requiere adjuntar las herramientas MCP (`tools/kessan_mcp_tools.py`) para obtener precisión aritmética auditable; sin ellas, la precisión estricta en valoración cae al 45,9%.
- Riesgo de alucinación en cifras de mercado: el modelo base tiende a inventar PER, PBR o precios objetivo cuando no dispone de datos; el adaptador lo mitiga, pero conviene verificar siempre las cifras contra la fuente.
- El adaptador tiene solo 81 descargas y 0 likes en el momento de la ficha; es un proyecto reciente (creado en diciembre de 2026) sin validación independiente de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial en producción financiera exige revisión propia de exactitud y cumplimiento normativo; no se ofrece garantía alguna.
- El tamaño del repositorio (0,1 GB) incluye únicamente el adaptador; el modelo base debe descargarse por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-LoRA
- GGUF independientes: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Dataset SFT: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Colección Kessan: https://huggingface.co/collections/Cold-ServeLabs/kessan-6b12f752aebd9f0def6d16bd
- Modelo hermano (renta personal): https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- LoRA de renta personal: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Sitio web del autor: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
