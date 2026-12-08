# Cold-ServeLabs/Kessan-15B-A2.5B-GGUF

## Resumen

Kessan-15B-A2.5B-GGUF es la distribucion cuantizada en formato GGUF de Kessan, un ajuste fino (LoRA) del modelo MoE openbmb/MiniCPM5-15B-A2.5B desarrollado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos. El modelo esta especializado en el analisis de informes corporativos anuales japoneses (有価証券報告書, presentados via EDINET) y en valoracion de acciones mediante metodologias de inversión en valor, como el descuento de flujos de caja (DCF) y el calculo de Net Current Asset Value (NCAV).

El modelo resuelve un problema concreto: extraer, normalizar y calcular metricas financieras exactas a partir de documentos regulatorios japoneses, una tarea donde los modelos generalistas cometen errores aritmeticos y de conversion de unidades (millones de yenes frente a yenes completos). Para ello se apoya en un kit de herramientas MCP en Python que el autor incluye y recomienda adjuntar, con el que declara una mejora medible en tareas de valoracion DCF y NCAV.

Con 15.000 millones de parametros totales y 2.500 millones activos (arquitectura MoE), el modelo base es Apache-2.0. Esta ficha cubre la version GGUF, que ofrece cinco cuantizaciones (Q3_K_M a Q8_0) listas para llama.cpp, Ollama y LM Studio, con los tensores afectados por el LoRA fusionados en F16 para preservar el ajuste. El modelo esta pensado para un publico nicho: analistas financieros, desarrolladores de herramientas de analisis de filings japoneses y equipos que construyen agentes de valoracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base MiniCPM5-15B-A2.5B) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base y en el LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 15B parametros totales y 2.5B activos, desarrollado por OpenBMB. Sobre el se aplico un ajuste fino LoRA que toca 168 tensores no-expertos (399,5 millones de parametros, el 2,6% del total del modelo), entrenado sobre un dataset de 1.060 filas verificadas con Python (Cold-ServeLabs/Kessan-EDINET-Quant-SFT). El dataset es de tipo "clean-room" y esta orientado a calculos financieros verificables sobre filings EDINET.

La innovacion tecnica principal de esta distribucion GGUF es el metodo de fusion. En lugar de recuantizar el modelo completo (lo que, segun el autor, destruye entre el 83% y el 99,4% del delta del LoRA, con rho de 0,0057 a 0,1685), se fusionan los 168 tensores afectados por el LoRA directamente en F16 (un incremento de 564 MB) y se copian los 250 tensores restantes (expertos MoE, embeddings, norms y salida) de forma bit-identica desde los GGUF oficiales de OpenBMB o bartowski. El resultado declarado es un rho medio de 0,9990 (minimo 0,9911) en los tensores fusionados y 250/250 tensores intactos con SHA-256 identico. El modelo esta disenado para funcionar con un kit de herramientas MCP en Python (`tools/kessan_mcp_tools.py`), que incluye funciones como `calc_edinet_metrics`, `calc_dcf_5y`, `run_python_math`, `fetch_jp_quote`, `read_ir_pdf` y `parse_minicpm5_tool_calls`.

## Capacidades

- Generacion de texto y resumen de informes corporativos anuales japoneses (有価証券報告書, EDINET).
- Extraccion y normalizacion de metricas financieras, incluidas conversiones de millones de yenes a yenes completos.
- Calculo de valoracion por DCF a cinco anos y de Net Current Asset Value (NCAV).
- Pantallas multi-ratio (multiples ratios financieros) sobre filings.
- Razonamiento multi-paso orientado a valoracion de acciones.
- Soporte de tool calling / function calling mediante el formato de MiniCPM5 y el parser `parse_minicpm5_tool_calls`.
- Capacidades bilingues japones-ingles.
- Lectura de PDF de relaciones con inversores (`read_ir_pdf`) y obtencion de cotizaciones japonesas (`fetch_jp_quote`) a traves del kit MCP.
- Modelo de razonamiento con soporte de etiquetas think (segun la base MiniCPM5).

## Casos de uso

- Analisis de informes anuales japoneses: el modelo lee y resume documentos EDINET y extrae tablas de magnitudes en millones de yenes, tarea en la que declara un 88,0% en JFinQA sin herramientas externas.
- Valoracion DCF automatizada: con el kit MCP adjunto, calcula flujos descontados a cinco anos sobre los datos del filing; el autor reporta un salto del 0,0% al 100,0% (5/5) en tareas DCF con herramientas.
- Cribado de acciones por valor (value investing): ejecuta pantallas multi-ratio sobre los estados financieros extraidos y aplica criterios NCAV; con herramientas reporta un 100% (5/5) en tareas NCAV en ingles.
- Generacion de informes de analisis fundamentales: produce fichas de empresa combinando resumen cualitativo del filing con metricas calculadas y auditables.
- Agente de atencion a analistas internos: integrado en un chatbot que responde preguntas sobre empresas cotizadas japonesas, apoyandose en tool calling para los calculos exactos y evitando errores aritmeticos.
- Pipeline de extraccion documental en banca o gestora: procesa lotes de PDF de relaciones con inversores y normaliza cifras para un data warehouse financiero.
- Auditoria y verificacion de cifras: al delegar el calculo en herramientas Python, cada cifra en yenes queda trazable y reproducible, lo que facilita la revision por parte de un analista humano.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (tareas EDINET y valoracion):

| Benchmark / tarea | Sin herramientas | Con herramientas MCP |
|---|---|---|
| JFinQA (tablas en millones de yenes) | 88,0% | no disponible |
| EDINET valoracion dura (37 tareas) | 45,9% estricto | 73,0% estricto / 78,4% exacto |
| DCF a 5 anos | 0,0% (0/5) | 100,0% (5/5) |
| NCAV en ingles | 80,0% (4/5) | 100,0% (5/5) |
| Errores de ejecucion de herramientas | — | 0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q3_K_M ~7,36 GiB; Q4_K_M ~9,02 GiB; Q5_K_M ~11,18 GiB; Q6_K ~12,76 GiB; Q8_0 ~15,22 GiB.
- El autor indica que el Q4_K_M (recomendado) cabe en una GPU de 12-16 GB de VRAM o en un sistema con 16 GB o mas de memoria unificada.
- GPUs consumer adecuadas: RTX 4070 Ti Super, RTX 4080, RTX 4090 (16-24 GB); tambien Mac con memoria unificada de 16 GB o mas.
- GPUs de datacenter (A100, H100) sobredimensionadas para este tamano, aunque validas para servir en lote.
- Opciones de despliegue: llama.cpp (build b12847 o superior), Ollama, LM Studio; el ejemplo oficial usa `llama-server` con `-ngl 99 -fa on --jinja`.
- Parametros de muestreo recomendados: temperature 0,7, top_p 0,95, min_p 0,0 (obligatorio para evitar bucles de repeticion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kessan-15B-A2.5B-GGUF | 15B total / 2,5B activos | no disponible | Filings EDINET, DCF, NCAV (ja/en) | Apache-2.0 | GGUF en HF |
| MiniCPM5-15B-A2.5B (base) | 15B total / 2,5B activos | no disponible | Proposito general | Apache-2.0 | HF (safetensors/GGUF) |
| Kessan-Tax-15B-A2.5B-GGUF | 15B total / 2,5B activos | no disponible | Impuesto sobre la renta personal japones | Apache-2.0 | GGUF en HF |
| Kessan-15B-A2.5B-LoRA | 15B total / 2,5B activos | no disponible | Mismo ajuste, formato LoRA (16,48 MB) | Apache-2.0 | LoRA en HF |

No se dispone de comparativas con modelos financieros de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta orientado a informes corporativos japoneses y valoracion; su rendimiento fuera de ese ambito probablemente sea inferior al del modelo base.
- Dependencia de herramientas: las cifras exactas en yenes y los calculos DCF/NCAV requieren adjuntar `tools/kessan_mcp_tools.py`; sin ellas el rendimiento en valoracion cae drasticamente (DCF 0,0% sin herramientas).
- Riesgo de alucinacion en cifras financieras: aunque el diseno delega los calculos en Python, cualquier respuesta sin herramienta debe verificarse; no usar salidas numericas sin auditoria en produccion.
- Cobertura linguistica limitada a japones e ingles; no se declara soporte de castellano.
- Longitud de contexto no especificada; el ejemplo oficial usa 8192 tokens, lo que puede ser insuficiente para filings extensos sin troceado.
- Requiere `--min-p 0` y una build reciente de llama.cpp (b12847+) para evitar bucles de repeticion; configuraciones antiguas pueden degradar la calidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las salidas financieras; la responsabilidad de validacion recae en el usuario.
- La model card esta redactada por el autor y los benchmarks son autodeclarados, sin verificacion independiente disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- LoRA: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-LoRA
- Modelo hermano (impuestos): https://huggingface.co/Cold-ServeLabs/Kessan-Tax-15B-A2.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Web del proyecto: https://coldservelabs.com/kessan
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
