# Cold-ServeLabs/Kessan-JP-15B-A2.5B-GGUF

## Resumen

Kessan-15B-A2.5B-GGUF es la versión cuantizada en formato GGUF de Kessan, un ajuste fino (fine-tune) de tipo LoRA sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, desarrollado por Cold-ServeLabs, un laboratorio independiente de IA de pesos abiertos. El modelo está especializado en el análisis de informes corporativos anuales japoneses (有価証券報告書, presentados a través del sistema EDINET), valoración de acciones mediante DCF (flujo de caja descontado) y estrategias de inversión en valor como Net-Net (NCAV). Resuelve el problema de extraer y calcular con precisión cifras financieras en yenes a partir de documentación contable japonesa, una tarea donde los modelos generalistas fallan por errores aritméticos y de conversión de unidades.

Arquitectura MoE (Mixture of Experts) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, heredada del modelo base MiniCPM5. El ajuste LoRA afecta únicamente a 168 tensores no-expertos (399,5 millones de parámetros, el 2,6% del total), mientras que los 250 tensores de expertos MoE, embeddings, normas y salida se copian bit a bit desde los GGUF oficiales de OpenBMB y bartowski. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia actual del modelo radica en su enfoque híbrido: combina un LLM especializado con un kit de herramientas MCP de calculadora en Python (stdlib-only) que eleva la precisión en tareas duras de valoración EDINET del 45,9% al 73,0% en modo estricto y al 78,4% en matemática exacta, y lleva el DCF a 5 años del 0,0% al 100,0% (5/5). Está disponible en cinco cuantizaciones (Q3_K_M a Q8_0) listas para usar en llama.cpp, Ollama y LM Studio sin necesidad de aplicar el adaptador LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basada en MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.500 millones (2.5B) por token |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo de llama-server (valor maximo nativo no disponible) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base y el adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con arquitectura de mezcla de expertos (MoE) de 15B parámetros totales y 2,5B activos por token. Kessan se construye mediante un ajuste fino LoRA que toca solo 168 tensores no-expertos (399,5M parámetros, 2,6% del total del modelo), dejando intactos los 250 tensores de expertos MoE, embeddings, normas y capa de salida. El dataset de entrenamiento es Kessan-EDINET-Quant-SFT, compuesto por 1.060 filas verificadas con Python en un entorno clean-room, centradas en informes anuales japoneses, cálculos DCF y métricas NCAV.

La innovación técnica principal está en el proceso de fusión de cuantización: en lugar de recuantizar el modelo completo (lo que destruiría entre el 83% y el 99,4% del delta LoRA, con rho entre 0,0057 y 0,1685), Cold-ServeLabs fusiona los 168 tensores afectados por el LoRA en F16 y copia los 250 tensores restantes de forma bit-idéntica (SHA-256) desde los GGUF oficiales de OpenBMB y bartowski. El resultado verificado en merge_report.json es un mean_rho de 0,9990 (min_rho de 0,9911) sobre los 168 tensores fusionados, con los 250 tensores no tocados idénticos byte a byte. El modelo está diseñado para funcionar junto a un kit de herramientas MCP en Python (tools/kessan_mcp_tools.py) que incluye funciones como calc_edinet_metrics, calc_dcf_5y, run_python_math, fetch_jp_quote, read_ir_pdf y parse_minicpm5_tool_calls.

## Capacidades

- Generación de texto y razonamiento especializado en finanzas corporativas japonesas.
- Lectura y resumen de informes anuales japoneses (有価証券報告書) y documentos EDINET.
- Extracción de tablas financieras en unidades de 百万円 (millones de yenes) con una precisión del 88,0% en JFinQA.
- Cálculo de métricas financieras EDINET: conversión a yenes completos, screens multi-ratio y valoración DCF a 5 años.
- Estrategias de inversión en valor: cálculo de NCAV (Net Current Asset Value) y análisis Net-Net.
- Soporte de tool calling / function calling mediante el kit MCP incluido (formato compatible con MiniCPM5).
- Capacidades bilingües japonés-inglés.
- Integración con agentes multi-paso para pipelines de valoración auditables.

## Casos de uso

- Análisis automatizado de informes anuales EDINET: el modelo lee y resume documentos 有価証券報告書, extrayendo cifras clave en tablas de 百万円 con una precisión medida del 88,0% en JFinQA, adecuado para equipos de análisis fundamental que procesan decenas de filings por trimestre.
- Valoración DCF a 5 años en producción: con el kit MCP adjunto (calc_dcf_5y), el modelo pasa de un 0,0% a un 100,0% (5/5) de éxito en tareas DCF, lo que lo hace apto para generar valoraciones auditables con cifras exactas en yenes.
- Screening de acciones por criterios Net-Net / NCAV: el modelo calcula NCAV y aplica filtros multi-ratio (calc_edinet_metrics) para identificar empresas que cotizan por debajo de su valor liquidativo, con precisión del 100% (5/5) en NCAV en inglés cuando se usa con herramientas.
- Extracción y conversión de cifras financieras: convierte unidades de 百万円 a yenes completos de forma exacta mediante run_python_math, evitando los errores aritméticos típicos de los LLM generalistas en documentación contable japonesa.
- Generación de informes de inversión bilingües: redacta resúmenes en japonés e inglés de los fundamentales de una empresa a partir de sus filings, útil para equipos internacionales que cubren el mercado japonés.
- Asistencia a analistas en due diligence: el modelo responde preguntas multi-turno sobre un informe anual concreto (contexto de 8.192 tokens en la configuración recomendada), citando las secciones relevantes del documento.
- Integración en pipelines de agentes financieros: mediante tool calling y parse_minicpm5_tool_calls, se puede orquestar un agente que consulte cotizaciones (fetch_jp_quote), lea PDFs de relaciones con inversores (read_ir_pdf) y ejecute cálculos verificables.

## Benchmarks y rendimiento

| Benchmark / tarea | Sin herramientas MCP | Con herramientas MCP |
|---|---:|---:|
| JFinQA (tablas 百万円) | 88,0% | no disponible |
| EDINET valuation (37 tareas, estricto) | 45,9% | 73,0% |
| EDINET valuation (37 tareas, matemática exacta) | no disponible | 78,4% |
| DCF a 5 años (5 tareas) | 0,0% | 100,0% (5/5) |
| NCAV en inglés (5 tareas) | 80% | 100% (5/5) |
| Errores de ejecución de herramientas | — | 0 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q3_K_M 7,36 GiB (7,90 GB), Q4_K_M 9,02 GiB (9,68 GB), Q5_K_M 11,18 GiB (12,01 GB), Q6_K 12,76 GiB (13,71 GB), Q8_0 15,22 GiB (16,35 GB).
- Cabe en GPUs de consumo con 12-16 GB de VRAM (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090) usando Q4_K_M o Q5_K_M; también en sistemas con 16 GB o más de memoria unificada (Apple Silicon).
- GPUs profesionales recomendadas para Q8_0 o mayor contexto: A100, H100, L40S.
- Opciones de despliegue: llama.cpp (b12847 o superior), llama-server, Ollama, LM Studio. No se menciona soporte de vLLM ni TGI en la información disponible.
- Configuración recomendada de llama-server: -ngl 99 -fa on --min-p 0 -c 8192 --jinja, con temperature=0.7 y top_p=0.95. El flag --min-p 0 es obligatorio según OpenBMB para evitar bucles de repetición.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-15B-A2.5B-GGUF | 15B totales / 2,5B activos | 8.192 (config. recomendada) | Finanzas corporativas japonesas (EDINET, DCF, NCAV) | Apache-2.0 | GGUF en Hugging Face |
| MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | no disponible | Propósito general | Apache-2.0 | safetensors y GGUF |
| Kessan-Tax-15B-A2.5B-GGUF | 15B totales / 2,5B activos | no disponible | Impuesto sobre la renta personal japonés (確定申告) | Apache-2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos financieros en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para informes corporativos japoneses y fiscalidad asociada; su rendimiento en dominios generales puede degradarse respecto al modelo base.
- Dependencia de herramientas: sin el kit MCP adjunto, el rendimiento en valoración EDINET cae al 45,9% estricto y el DCF a 5 años al 0,0%; el uso en producción de cálculos financieros exige adjuntar tools/kessan_mcp_tools.py.
- Riesgo de alucinación en cifras: aunque el modelo está optimizado para tablas y conversiones, cualquier cifra financiera debe validarse contra el documento fuente antes de tomar decisiones de inversión.
- Cobertura lingüística limitada a japonés e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto de 8.192 tokens en la configuración recomendada, insuficiente para informes anuales completos que pueden superar esa longitud; requiere troceado o recuperación previa.
- El flag --min-p 0 es obligatorio para evitar bucles de repetición; ignorarlo puede producir salidas degeneradas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no constituye asesoramiento financiero y su uso en decisiones de inversión requiere supervisión humana.
- No se han publicado evaluaciones independientes de sesgos; al estar entrenado sobre documentación corporativa japonesa, puede heredar sesgos presentes en esos textos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cold-ServeLabs/Kessan-JP-15B-A2.5B-GGUF
- Adaptador LoRA: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-LoRA
- Modelo hermano (fiscalidad personal): https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- Adaptador LoRA de fiscalidad: https://huggingface.co/Cold-ServeLabs/Kessan-Tax-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Página del proyecto: https://coldservelabs.com/kessan
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
