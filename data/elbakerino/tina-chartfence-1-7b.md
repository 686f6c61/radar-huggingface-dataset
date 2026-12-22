# elbakerino/Tina-Chartfence-1.7B

## Resumen

Tina-Chartfence-1.7B es un ajuste fino (fine-tune) de LiquidAI/LFM3-1.7B orientado a consultas analiticas sobre DuckDB, generacion de "fences" de visualizacion en Markdown y llamadas a herramientas. Lo desarrolla el usuario elbakerino y se distribuye como GGUF cuantizado (Q4_K_M, 1,02 GB) bajo la licencia LFM Open License v1.0. El modelo combina siete modos de tarea: consultas DuckDB con visualizacion (tabla, linea, barra, tarta), fences `json`/`yaml` con valores fundamentados, informes SQL multipanel en Markdown, autocompletado `.sql` sin fence (incluido fill-in-the-middle), llamadas a herramientas estilo OpenAI y MCP en episodios multiturno, y QA fundamentado sobre multiples documentos o politicas.

El modelo base es LFM3-1.7B, con arquitectura `lfm3` y una longitud de contexto maxima de 262.144 tokens. El ajuste se realizo mediante LoRA SFT con solo completado (r=32, alpha=64, dropout=0.05, 2 epocas) sobre datos sinteticos verificados con `EXPLAIN`/`PREPARE` de DuckDB y los datasets LiquidAI/grounded-qa y LiquidAI/structured-extraction. Es relevante porque ofrece un modelo pequeno (1,7B parametros) que cabe en GPU de consumo y cubre tareas analiticas concretas con un modo rapido sin razonamiento (`enable_thinking: false`) y un modo opcional con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (segun nombre y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens maximos; recomendado 8.192-32.768 |
| Tipos de cuantizacion | GGUF Q4_K_M (artefacto principal) |
| Idiomas soportados | en, de, fr, es |
| Licencia | LFM Open License v1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B (arquitectura `lfm3`, contexto maximo de 262.144 tokens) y se ajusta mediante LoRA SFT con solo completado: rango 32, alpha 64, dropout 0,05 y 2 epocas. Los modulos objetivo del LoRA son `g_proj`, `in_proj`, `k_proj`, `o_proj`, `out_proj`, `q_proj`, `v_proj`, `w1`, `w2` y `w3`. La mejor perdida de evaluacion fue 0,1585 en el checkpoint-3008, desde el que se fusiono el LoRA para generar el GGUF.

Los datos de entrenamiento son sinteticos y verificados con `EXPLAIN`/`PREPARE` de DuckDB, complementados con los datasets curados LiquidAI/grounded-qa y LiquidAI/structured-extraction. El modelo maestro para sintesis fue google/gemma-4-E4B-it. Se entreno con dos rutas: un modo directo sin razonamiento (`enable_thinking: false`, recomendado por defecto) y un modo opcional con etiquetas think compactas en ingles, que no se activa en el modo fill-in-the-middle (`pure_sql_inbetween` siempre ejecuta con 0 de presupuesto de razonamiento).

## Capacidades

- Generacion de consultas DuckDB de solo lectura dentro de fences Markdown `sql` con directiva `display=table|line|bar|pie`.
- Generacion de fences `json`/`yaml` con valores fundamentados y directivas de visualizacion.
- Informes analiticos multipanel en Markdown que intercalan encabezados, prosa concisa y 2-3 paneles de visualizacion SQL.
- Autocompletado `.sql` sin fence y fill-in-the-middle (`pure_sql` y `pure_sql_inbetween`).
- Llamadas a herramientas estilo OpenAI con etiquetas `<tools>` y episodios multiturno con MCP y sistema de archivos virtual.
- QA fundamentado sobre multiples documentos y politicas, con traduccion a SQL (`gqa_episode`).
- Modo opcional de razonamiento con etiquetas think (`enable_thinking: true`) para planificacion multipaso.
- Soporte multilingue en ingles, aleman, frances y espanol.
- Extraccion estructurada y respuesta fundamentada en contexto.

## Casos de uso

- Analisis ad-hoc sobre bases DuckDB: el modelo traduce preguntas en lenguaje natural a consultas SQL de solo lectura y puede adjuntar una visualizacion (tabla, linea, barra o tarta) en el mismo fence, lo que simplifica la construccion de interfaces generativas.
- Informes analiticos automatizados: genera informes Markdown multipanel con prosa concisa y varios paneles SQL intercalados, adecuado para dashboards generados bajo demanda.
- Autocompletado de SQL en editores: el modo `pure_sql` y `pure_sql_inbetween` permite sugerencias inline y relleno de huecos en consultas existentes sin salida conversacional.
- Agentes con herramientas en produccion: soporta llamadas a funciones con esquemas `<tools>` y episodios MCP multiturno, util para orquestar consultas a bases de datos y sistemas de archivos virtuales.
- QA fundamentado sobre politicas y documentacion: el modo `gqa_episode` responde preguntas citando documentos y traduciendo la logica a SQL, apropiado para asistentes internos de compliance o soporte.
- Extraccion estructurada de datos: produce salidas `json`/`yaml` con valores fundamentados en el contexto, util para pipelines de ingesta y normalizacion.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de 1,02 GB, puede ejecutarse en portatiles y GPUs de consumo mediante llama.cpp u Ollama, con opcion de desactivar el razonamiento para baja latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (mejor checkpoint) | 0,1585 (checkpoint-3008) |
| Holdout live-DuckDB + tool-calling (datos no vistos) | 90,0% |
| Holdout live-DuckDB + tool-calling (datos vistos) | 95,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M (pesos de 1,02 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (>= b12973), Lemonade (>= v2026.50.5), servidor compatible con OpenAI via `llama-server`; requiere soporte de arquitectura `lfm3`.
- Latencia y throughput estimados: no disponibles. El modo `enable_thinking: false` con `--reasoning-budget 0` esta pensado para baja latencia en SQL y despacho de herramientas.
- Contexto recomendado: 8.192-32.768 tokens; maximo 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tina-Chartfence-1.7B | 1,7B | 262.144 | LFM Open License v1.0 | DuckDB SQL, visualizacion, tool calling |
| LiquidAI/LFM3-1.7B | 1,7B | 262.144 | LFM Open License v1.0 | Modelo base generalista |
| no disponible | - | - | - | - |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo derivado no oficial: no esta respaldado ni soportado por Liquid AI; "LFM" y "Liquid AI" solo indican el modelo base.
- Licencia restrictiva: el uso comercial solo se permite por debajo de 10 millones de USD de ingresos anuales.
- Riesgo de alucinacion en SQL y en valores fundamentados; se recomienda temperatura 0,0 o 0,1 y verificacion con `EXPLAIN`/`PREPARE` en produccion.
- El modo de razonamiento con etiquetas think solo se entrena en ingles; el resto de idiomas puede degradarse al activarlo.
- El fill-in-the-middle no admite razonamiento (`pure_sql_inbetween` siempre con 0 de presupuesto).
- Requiere versiones recientes de llama.cpp (>= b12973) o Lemonade (>= v2026.50.5) con soporte de arquitectura `lfm3`.
- Contexto maximo de 262.144 tokens, pero el entrenamiento y las recomendaciones se centran en 8.192-32.768; el rendimiento mas alla de ese rango no esta documentado.
- Solo se distribuye un artefacto GGUF Q4_K_M; no hay versiones en safetensors ni otras cuantizaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/elbakerino/Tina-Chartfence-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo maestro de sintesis: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://huggingface.co/elbakerino/Tina-Chartfence-1.7B/blob/main/LICENSE
- NOTICE: https://huggingface.co/elbakerino/Tina-Chartfence-1.7B/blob/main/NOTICE
- Dataset structured-extraction: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Dataset grounded-qa: https://huggingface.co/datasets/LiquidAI/grounded-qa
