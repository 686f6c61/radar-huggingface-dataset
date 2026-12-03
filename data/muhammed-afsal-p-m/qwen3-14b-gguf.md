# muhammed-afsal-p-m/Qwen3-14B-GGUF

## Resumen

Qwen3-14B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen3-14B, desarrollado originalmente por el equipo Qwen de Alibaba. La publicación corre a cargo de muhammed-afsal-p-m, que genera los ficheros con matrices de importancia (imatrix) calculadas sobre el modelo BF16 original y mide cada cuantización frente a la referencia. El objetivo es ofrecer versiones ejecutables en hardware de consumo sin renunciar a las capacidades del modelo base: modo de razonamiento (thinking), tool calling y soporte multilingüe amplio.

El modelo base es un transformer denso de 14.768.307.200 parámetros (aproximadamente 14,8 mil millones), con licencia Apache 2.0 y soporte declarado para 19 idiomas, entre ellos el castellano, el hindi, el malayalam y el tamil. Esta colección incluye siete cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M e IQ3_M) que cubren desde los 15,7 GB del Q8_0 hasta los 6,9 GB del IQ3_M, con lo que el modelo puede desplegarse desde GPUs de 24 GB hasta tarjetas de 8 GB con contexto reducido.

La relevancia de esta ficha reside en la trazabilidad de las mediciones: cada fichero se evalúa con perplejidad, divergencia KL y tasa de coincidencia del token más probable frente al BF16, además de pruebas funcionales de thinking y tool calling y evaluación de precisión en malayalam, hindi y código Python. Eso permite elegir la cuantización por calidad medida y no solo por tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (las pruebas usan contexto de 8K y 16K en llama-server) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | en, zh, hi, ml, ta, te, bn, ar, fr, de, es, pt, ru, ja, ko, vi, id, th, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-14B es un transformer denso de aproximadamente 14,8 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de preentrenamiento ni las fases de alineación (RLHF, DPO) del modelo original; esos datos corresponden a la model card de Qwen/Qwen3-14B y no se incluyen aquí. Lo que sí documenta esta publicación es el proceso de cuantización: la matriz de importancia se calcula sobre el modelo BF16 original con 164.000 tokens de chat, código, matemáticas, trazas de razonamiento en modo thinking y texto multilingüe, renderizados con la plantilla de chat propia de Qwen3.

Cada fichero GGUF se mide frente al BF16 con tres métricas: divergencia KL media, perplejidad sobre wikitext-2 y tasa de coincidencia del token más probable. Además, se ejecutan pruebas funcionales de thinking activado, thinking desactivado y tool calling en todos los ficheros, junto con 43 preguntas puntuadas por fichero sobre razonamiento, matemáticas, código, SQL, malayalam e hindi. La perplejidad de referencia del BF16 es 8,5685, con una incertidumbre de medición de aproximadamente ±0,13, de modo que diferencias menores que ese margen no son significativas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen3.
- Modo de razonamiento (thinking) activado por defecto, desactivable por petición mediante `chat_template_kwargs` o con el modificador `/no_think` en el mensaje.
- Tool calling y function calling, verificado funcionalmente en todas las cuantizaciones.
- Razonamiento multi-paso y resolución de problemas matemáticos.
- Generación y análisis de código, con evaluación específica sobre Python.
- Soporte multilingüe declarado para 19 idiomas, con medición de precisión en malayalam, hindi e inglés.
- Compatibilidad con APIs compatibles con OpenAI a través de llama-server.
- Integración con llama.cpp, Ollama y LM Studio.

## Casos de uso

- Asistente de atención al cliente: el modelo gestiona conversaciones multi-turno con contexto de hasta 16K tokens en llama-server, suficiente para hilos de soporte con historial e instrucciones de sistema extensas, y el modo thinking permite respuestas razonadas en consultas complejas.
- Generación de código en producción: con tool calling verificado, puede integrarse en pipelines que invocan herramientas externas (linters, ejecutores de tests) y en flujos de CI/CD para revisión automática de parches, ejecutando la cuantización Q4_K_M en una RTX 3060 de 12 GB.
- Despliegue local en estación de trabajo: la cuantización Q8_0 (15,7 GB) corre en una GPU de 24 GB con contexto largo y calidad prácticamente idéntica al BF16, útil para prototipado sin depender de la nube.
- Procesamiento de documentación multilingüe: con soporte medido en malayalam, hindi e inglés, es adecuado para resumir y clasificar textos en esos idiomas, y el soporte declarado incluye castellano, francés, alemán y portugués.
- Razonamiento matemático asistido: el modo thinking permite cadenas de razonamiento explícitas para problemas de varios pasos, con la opción de desactivarlo cuando se prioriza latencia.
- Agentes con herramientas: la combinación de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan SQL y encadenan acciones, con la cuantización IQ4_XS (8,1 GB) como opción para GPUs de 10 GB.
- Evaluación de cuantizaciones en investigación: los datos de divergencia KL y perplejidad por idioma permiten estudiar el impacto de la cuantización en modelos multilingües sin reejecutar la medición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La publicación incluye métricas de fidelidad de cuantización frente al BF16 y velocidades de generación medidas en una RTX 6000 Ada:

| Cuantización | Tamaño | Bits/peso | VRAM estimada | Perplejidad | KLD media | Coincidencia token top | Velocidad (tok/s) |
|---|---|---|---|---|---|---|---|
| Q8_0 | 15,7 GB | 8,50 | ~17 GB | 8,5871 | 0,0010 | 98,63 % | 51,4 |
| Q6_K | 12,1 GB | 6,56 | ~14 GB | 8,6077 | 0,0034 | 97,66 % | 64,3 |
| Q5_K_M | 10,5 GB | 5,69 | ~12 GB | 8,6217 | 0,0059 | 96,75 % | 71,7 |
| Q4_K_M | 9,0 GB | 4,88 | ~11 GB | 8,6734 | 0,0188 | 94,25 % | 80,9 |
| IQ4_XS | 8,1 GB | 4,39 | ~10 GB | 8,6165 | 0,0257 | 93,59 % | 88,6 |
| Q3_K_M | 7,3 GB | 3,97 | ~9 GB | 8,8382 | 0,0614 | 90,14 % | 92,7 |
| IQ3_M | 6,9 GB | 3,73 | ~9 GB | 8,8144 | 0,0716 | 89,31 % | 91,9 |

Divergencia KL media por idioma frente al BF16 (menor es mejor):

| Cuantización | Inglés | Malayalam | Hindi | Código Python |
|---|---|---|---|---|
| Q8_0 | 0,0010 | 0,0006 | 0,0006 | 0,0006 |
| Q6_K | 0,0034 | 0,0025 | 0,0024 | 0,0017 |
| Q5_K_M | 0,0059 | 0,0044 | 0,0043 | 0,0034 |
| Q4_K_M | 0,0188 | 0,0142 | 0,0150 | 0,0090 |
| IQ4_XS | 0,0257 | 0,0195 | 0,0205 | 0,0124 |
| Q3_K_M | 0,0614 | 0,0498 | 0,0504 | 0,0316 |
| IQ3_M | 0,0716 | 0,0603 | 0,0603 | 0,0383 |

## Requisitos de hardware

- VRAM estimada para inferencia (modelo más ~8K de contexto): entre ~9 GB (IQ3_M) y ~17 GB (Q8_0), según la tabla del autor.
- GPU de 24 GB: Q8_0 con margen para contexto largo.
- GPU de 16 GB: Q6_K.
- GPU de 12 GB (RTX 3060 12 GB, RTX 4070): Q4_K_M como opción por defecto, o Q5_K_M con contexto más corto.
- GPU de 10 GB: IQ4_XS o Q3_K_M.
- GPU de 8 GB: IQ3_M con contexto corto (unos 4K tokens).
- Despliegue: llama.cpp (probado con build b12345 mediante `llama-server -m ... -ngl 99 -c 16384 --jinja`), Ollama (probado con 0.40.18, `ollama run hf.co/muhammed-afsal-p-m/Qwen3-14B-GGUF:Q4_K_M`) y aplicaciones basadas en llama.cpp como LM Studio.
- Throughput medido en RTX 6000 Ada: de 51,4 tok/s (Q8_0) a 92,7 tok/s (Q3_K_M), con Q4_K_M en 80,9 tok/s.
- Latencia no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-GGUF (esta ficha) | 14,8 B | no disponible | Apache 2.0 | GGUF (7 cuantizaciones) | Cuantizado con imatrix y medición KLD por idioma |
| Qwen/Qwen3-14B (base) | 14,8 B | no disponible | Apache 2.0 | safetensors | Referencia BF16, perplejidad 8,5685 |
| Otras cuantizaciones GGUF de Qwen3-14B | 14,8 B | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento de tarea con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones de 3 bits (Q3_K_M e IQ3_M) presentan una pérdida de calidad notable: KLD media de 0,0614 y 0,0716 frente a 0,0010 del Q8_0, y coincidencia del token top por debajo del 91 %.
- La perplejidad se mide sobre wikitext-2 en inglés con contexto de 512 tokens; matemáticas y contexto largo no se evalúan por separado, según advierte el propio autor.
- Las pruebas funcionales son smoke tests (un prompt por característica) y confirman que la función opera, pero no puntúan calidad.
- El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva por petición.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su model card original.
- El repositorio ocupa 69,7 GB, por lo que la descarga completa de todas las cuantizaciones requiere espacio considerable; conviene descargar solo el fichero necesario.
- El rendimiento medido corresponde a una RTX 6000 Ada; en GPUs de consumo las velocidades serán inferiores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muhammed-afsal-p-m/Qwen3-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Código del pipeline de cuantización: https://github.com/muhammedafsalpm/qwen-gguf-quantization
- Script de comparación de cuantizaciones: https://github.com/muhammedafsalpm/qwen-gguf-quantization/blob/main/tools/compare_quants.py
