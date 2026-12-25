# addddd123123112312/Brotik132M-C2R-LITE-GGUF

## Resumen
Brotik132M-C2R-LITE-GGUF es un modelo de lenguaje de 132,1 millones de parametros publicado por el usuario addddd123123112312 en Hugging Face, derivado de una arquitectura propia denominada BrotikLM (revision v4, variante C2R-LITE). Se distribuye como GGUF cuantizado en Q8_0 (135,2 MB) para su uso con llama.cpp, con tokenizador propio incluido en el repositorio. Esta especializado en ruso (idioma unico declarado) y en generacion de texto con soporte de razonamiento (etiquetas think) y llamada a herramientas.

El modelo resuelve el nicho de inferencia ultraligera en entornos con recursos muy limitados, incluyendo GPU consumer de gama baja como una GTX 1050 Ti, donde el autor reporta alrededor de 170,5 tok/s. Destaca por su tamano de ventana de 4096 tokens, vocabulario de 24K y un enfoque de entrenamiento orientado a instrucciones y uso de herramientas en ruso.

Es relevante ahora por la proliferacion de modelos sub-200M orientados a despliegues locales y agentes sencillos, y porque el autor publica mediciones reales de benchmarks en ruso junto al modelo. El repositorio tiene 135 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only BrotikLM (RMSNorm, RoPE con rope_theta=100000, GQA, SwiGLU), revision v4 (v2_mat_anchored) |
| Parametros totales | 132.148.992 (~132,1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq_len) |
| Tipos de cuantizacion | GGUF Q8_0 (135,2 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp; tokenizer.json y tokenizer_config.json incluidos en el repositorio |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer decoder-only propia llamada BrotikLM, de aproximadamente 132,1 millones de parametros. La model card especifica RMSNorm para normalizacion, RoPE con rope_theta=100000 para codificacion posicional, GQA (Grouped Query Attention) y SwiGLU como funcion de activacion en el bloque feed-forward. El vocabulario es de 24.000 tokens y la longitud maxima de secuencia es de 4096 tokens. La revision publicada es la v4, con la variante interna "v2_mat_anchored".

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor hace referencia a una fase de "polish" (ajuste posterior) cuyos efectos se reflejan en la comparativa de benchmarks entre la revision "Before polish" y la release Q8_0. Los tags del repositorio indican que el modelo esta orientado a tool calling y razonamiento, con una sintaxis especifica de etiquetas think y de llamada a herramientas.

## Capacidades
- Generacion de texto conversacional en ruso.
- Razonamiento con etiquetas think (formato `think` + `<tool_call>` segun la model card).
- Tool calling con cuatro funciones declaradas: web_search, fetch_url, calc y get_time.
- Soporte de razonamiento multi-paso orientado a agentes sencillos.
- Generacion de codigo: el autor enlaza un repositorio independiente con codigo y reportes en bruto (brotik-open-code), aunque no se detallan metricas de codigo en esta ficha.
- Capacidad de procesar contexto de hasta 4096 tokens, con mediciones del autor en long_ctx_3k (2.393 tokens procesados en 1,80 s sobre GTX 1050 Ti).
- No se mencionan capacidades de vision, audio ni multimodalidad.
- Multilingue: no disponible; el unico idioma declarado es ruso (ru).

## Casos de uso
- Atencion al cliente automatizada en ruso: el modelo puede mantener conversaciones multi-turno dentro de su ventana de 4096 tokens, adecuado para flujos de soporte acotados en entornos con hardware minimo.
- Agentes ligeros con acceso a herramientas: las funciones web_search, fetch_url, calc y get_time permiten construir asistentes que consultan la web, calculan y recuperan la hora dentro de un pipeline de agentes.
- Despliegue en hardware embebido o GPU de gama baja: al ocupar 135,2 MB en Q8_0 y ejecutarse en una GTX 1050 Ti a ~170 tok/s, sirve para prototipos locales y aplicaciones offline.
- Automatizacion de tareas de calculo y consulta puntual: el uso de la herramienta calc y get_time lo hace util para asistentes de escritorio o bots de chat con necesidades deterministicas.
- Investigacion academica sobre modelos sub-200M en ruso: el autor publica benchmarks comparativos frente a ruGPT3-small y BrotikLM-100M-Base, lo que permite reproducir estudios sobre modelos pequenos en ruso.
- Evaluacion de tecnicas de razonamiento estructurado (etiquetas think): el modelo expone un formato de razonamiento explicito que puede usarse para investigar la calidad del razonamiento en modelos muy pequenos.
- Integracion en pipelines de generacion de texto con llama.cpp: sirve como base para experimentos de inferencia local con llama-server y comparaciones de cuantizacion.

## Benchmarks y rendimiento
El autor publica dos conjuntos de mediciones en la model card.

Tabla 1: evaluacion final v4 con T=0 y GGUF Q8_0

| Revision | STYLE | ANTI-REF | TOOLS | COG (strict) | КЯМ | UNSEEN |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Before polish | 18/18 | 7/8 | 12/12 | 13/18 | 18/18 | 9/14 |
| Release (Q8_0) | 18/18 | 8/8 | 11/12 | 14/18 | 18/18 | 11/14 |

Tabla 2: benchmarks en ruso y EN Tiny ML (base S2/S1 v4)

| Modelo | Params | ruWiki byte PPL ↓ | ruOpenBookQA (norm) | ruWorldTree (norm) | PARus (norm) | Belebele (norm) | Avg 4-MC (norm) | BLiMP (67K) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Brotik132M-C2R-LITE-S2 | 132.1M | 1.5949 | 28.96 | 31.30 | 59.00 | 29.78 | 37.26 | 60.61 |
| BrotikLM-v4-132M-S1 | 132.1M | 1.5112 | 29.00 | 24.35 | 55.00 | 29.22 | 34.39 | 66.87 |
| ruGPT3-small (ref) | 125.2M | 1.4155 | 32.12 | 27.83 | 53.00 | 30.56 | 35.88 | no disponible |
| BrotikLM-100M-Base | 101.5M | 2.1381 | 27.59 | 19.13 | 48.00 | 25.89 | 30.15 | 53.89 |

Nota: los resultados corresponden a las variantes base S2/S1 v4, no necesariamente a la variante C2R-LITE publicada aqui. El autor enlaza a un archivo BENCHMARKS.md con tablas adicionales (ru_bench, tiny_ml y comparativa brotik_engine vs HF) no incluidas en esta ficha.

## Requisitos de hardware
- VRAM estimada: aproximadamente 135 MB para los pesos en Q8_0 mas el estado KV de 4096 tokens; no se especifica memoria adicional.
- GPU recomendadas: no se indican GPU de gama alta; el autor reporta ejecucion en GTX 1050 Ti a ~170,5 tok/s.
- Cabe en cualquier GPU consumer actual e incluso en CPU, dado el tamano de 135,2 MB.
- Opciones de despliegue: llama.cpp mediante llama-server (ejemplo: `llama-server -m Brotik132M-C2R-LITE-Q8_0.gguf -c 4096 -ngl 99 --port 8080`). No se mencionan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput reportados: ~170,5 tok/s en GTX 1050 Ti; en long_ctx_3k, 2.393 tokens procesados en 1,80 s.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Avg 4-MC (norm) | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | --- | --- |
| Brotik132M-C2R-LITE-GGUF | 132,1M | 4096 | no disponible para esta variante (S2: 37,26) | Apache 2.0 | Hugging Face (GGUF) |
| BrotikLM-v4-132M-S1 | 132,1M | no disponible | 34,39 | no disponible | no disponible |
| ruGPT3-small (ref) | 125,2M | no disponible | 35,88 | no disponible | no disponible |
| BrotikLM-100M-Base | 101,5M | no disponible | 30,15 | no disponible | no disponible |

La comparativa se apoya en los datos de la propia model card; no se dispone de informacion de contexto ni licencia para los modelos de referencia.

## Limitaciones y advertencias
- Idioma: unico idioma declarado es ruso; el rendimiento en castellano o ingles no esta documentado.
- Riesgo de alucinacion: al ser un modelo de 132M, la fiabilidad factual es limitada; no hay evaluaciones de factualidad publicadas.
- Contexto de 4096 tokens: insuficiente para tareas con documentos extensos o conversaciones largas.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento en un corpus restringido puede introducir sesgos propios del contenido en ruso utilizado.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se indican restricciones adicionales.
- Estado del repositorio: 0 likes y 135 descargas, creado el 22 de diciembre de 2026; no hay historial amplio de uso comunitario.
- Los benchmarks publicados corresponden a variantes base S1/S2 v4 y no directamente a la variante C2R-LITE; los resultados de esta ultima deben validarse.
- No se documentan datos de entrenamiento, proceso de ajuste ni composicion del dataset, lo que limita la evaluacion de riesgos de reproduccion.
- El ejemplo de llama.cpp incluye `-ngl 99`, asumiendo descarga completa a GPU; en entornos sin GPU se requiere configuracion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/addddd123123112312/Brotik132M-C2R-LITE-GGUF
- Repositorio de codigo y reportes: https://huggingface.co/addddd123123112312/brotik-open-code
- BENCHMARKS.md: https://huggingface.co/addddd123123112312/Brotik132M-C2R-LITE-GGUF/blob/main/BENCHMARKS.md
