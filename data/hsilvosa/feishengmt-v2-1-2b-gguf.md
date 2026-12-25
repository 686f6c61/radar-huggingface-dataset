# hsilvosa/feishengmt-v2-1.2B-GGUF

## Resumen

feishengmt-v2-1.2B-GGUF es un conjunto de cuantizaciones en formato GGUF, listas para `llama.cpp`, de la familia de modelos de traducción automática feishengmt v2. La desarrolla y publica el usuario hsilvosa en Hugging Face, y está orientada a la traducción de novelas web, con especial foco en contenidos chinos de género wuxia y xianxia hacia inglés y hacia otros idiomas.

El modelo deriva de tencent/Hy-MT2-1.8B (Apache-2.0): se le aplicaron procesos de poda, destilación y cuantización con matriz de importancia (imatrix) calibrada sobre 12 idiomas, hasta llegar a 1.178.677.248 parámetros (1,18B), un 34,2% menos que el modelo de 1,8B, con 24 capas. Según la model card, la versión v2.6 mejora todos los 11 idiomas secundarios respecto a v2.5 (8,863 a 7,898 en MetricX-24-XL) y alcanza un 99,8% de adherencia idioma en la generación.

Es relevante para desarrolladores porque combina un tamaño pequeño (archivos entre 643 MB y 765 MB) con despliegue ligero en CPU o GPU de consumo mediante `llama-server`, e incluye un pipeline de traducción por capítulos con gestión de contexto, glosario y salvaguardas contra fuga de contexto y caracteres CJK en la salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible detalle de atención), 24 capas |
| Parámetros totales | 1.178.677.248 (1,18B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en metadatos; el ejemplo de uso despliega `llama-server` con `-c 16384` |
| Tipos de cuantización | Q4_K_M, Q4_K_S (ambas con imatrix) e IQ4_XS con embeddings Q4_K |
| Idiomas soportados | 13 según la model card: zh, en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi; los metadatos de la ficha listan 8 (zh, en, ja, ko, fr, pt, es, id) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

Tamaño de cada archivo publicado en la versión v2.6:

| Archivo | Tamaño | Reducción frente a 1.8B Q4_K_M |
|---|---|---|
| feishengmt-v2.6-1.2B-Q4_K_M.gguf | 764,69 MB | 32,5% |
| feishengmt-v2.6-1.2B-Q4_K_S.gguf | 736,31 MB | 35,0% |
| feishengmt-v2.6-1.2B-IQ4_XS-q4kemb.gguf | 643,29 MB | 43,2% |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only basado en tencent/Hy-MT2-1.8B, del que se han eliminado capas y neuronas (poda) hasta reducir los parámetros a 1,18B en 24 capas. La destilación desde el modelo de 1,8B (versión v2.6 del modelo hermano) y la cuantización se realizaron calibrando con una matriz de importancia sin fuga de datos sobre 12 idiomas, con 330 bloques y 96 fragmentos (chunks).

La versión v2.6 introduce mejoras específicas en el uso de contexto previo (`prev_context`) con fuga cero, un glosario v3 de 210 términos en 12 idiomas y avances en los 11 idiomas secundarios frente a v2.5. La model card también menciona que la versión v2.5 se repodó con calibración equilibrada en 12 idiomas, elevando la adherencia del 62,8% al 99,7%. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El autor indica explícitamente que el modelo no está respaldado por Tencent.

## Capacidades

- Traducción automática de capítulos de novelas web (chino a inglés y a otros idiomas), con el pipeline `webnovel_mt.translate` incluido en el repositorio.
- Traducción multilingüe con 13 idiomas declarados: zh, en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi.
- Gestión de contexto previo por capítulo (`prev_context`) con fuga cero verificada (0,0% en Q4_K_M) y paridad de párrafos del 96,34%.
- Adherencia lingüística de salida: 99,8% declarado en la versión 1,2B.
- Soporte de glosario multilingüe v3 con 210 términos en 12 idiomas (96,6% de cumplimiento en Q4_K_M).
- Salvaguardas contra atascos, trampas de longitud y caracteres CJK no traducidos (0 incidentes declarados en Q4_K_M).
- Integración con `llama-server` con plantilla Jinja (`--jinja`), cacheado de KV en Q8_0 y prioridad en ruta de atención corta (`-fa on`).
- Generación conversacional en formato de chat (tag `conversational`).

## Casos de uso

- Traducción de novelas web chinas en producción: el pipeline `webnovel_mt.translate` procesa capítulos UTF-8 con contexto de capítulos anteriores y un servidor `llama-server` local, lo que permite traducir un capítulo en segundos sin depender de APIs de pago.
- Localización de novelas wuxia y xianxia: entrenado y calibrado para este género, el glosario v3 de 210 términos ayuda a mantener consistencia terminológica entre capítulos y a evitar nombres propios mal traducidos.
- Traducción multilingüe desde chino hacia 11 idiomas secundarios: útil para editoriales o plataformas que publican el mismo capítulo en español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita.
- Servidor de traducción interno de bajo coste: el modelo se despliega en GPUs de consumo o en CPU (IQ4_XS) y expone una API HTTP compatible con OpenAI mediante `llama-server --port 8080`, integrándose en herramientas internas de traducción.
- Investigación sobre destilación de modelos de traducción: las versiones v2.0, v2.5 y v2.6 con sus métricas comparativas permiten estudiar el impacto de la poda y la calibrada imatrix sobre la calidad de traducción.
- Extracción y traducción de textos con alto control de calidad: las métricas de paridad de párrafos (96,34%) y ausencia de caracteres CJK en la salida hacen al modelo adecuado para pipelines que no toleran post-procesado manual.
- Procesamiento por lotes en entornos sin GPU de datacenter: el archivo IQ4_XS (643 MB) y el rendimiento en CPU permiten ejecutar la traducción en servidores modestos o equipos de desarrollo.

## Benchmarks y rendimiento

Los datos disponibles de la model card se limitan a métricas internas de evaluación del autor. No hay comparaciones con otros modelos.

| Métrica | Valor declarado |
|---|---|
| MetricX-24-XL (11 idiomas secundarios) | 7,898 en v2.6 (mejora desde 8,863 en v2.5) |
| Adherencia de idioma | 99,8% |
| Paridad de párrafos | 96,34% |
| Suite 8 (Q4_K_M) | 72,73% |
| Glosario v3 (Q4_K_M) | 96,6% |
| Fuga de `prev_context` (Suite 7, Q4_K_M) | 0,0% |
| ECS (Q4_K_M) | 1,100 sin glosario / 1,034 con glosario |

No hay resultados públicos de MMLU, HumanEval, GSM8K u otros benchmarks generalistas; este es un modelo específico de traducción, no de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en Q4_K_M ocupan 764,69 MB; en Q4_K_S, 736,31 MB; en IQ4_XS, 643,29 MB. El cacheado de KV en Q8_0 y una ventana de 16.384 tokens añaden una fracción adicional (no cuantificada en la información disponible).
- GPU recomendadas: no se indican modelos concretos en la documentación. Por tamaño, cabe con holgura en GPUs de consumo como RTX 3060/4070/4090 o AMD/Intel equivalen; el despliegue de referencia es `llama-server`.
- Cabe en GPU de consumo: sí, sin problema; los tres archivos GGUF caben incluso en GPUs con 4 GB de VRAM.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`, `-c 16384`, `-np 8`, `-ctk q8_0`, `-ctv q8_0`, `-fa on`), compatible con ecosistemas que consumen GGUF (Ollama, TGI no soporta GGUF de forma nativa; vLLM requiere conversión). El ejemplo de la model card usa el servidor con 8 ranuras paralelas.
- Latencia y throughput: no se publican. La model card califica IQ4_XS como la opción más rápida en CPU y Q4_K_S como la más rápida en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| feishengmt-v2-1.2B (Q4_K_M) | 1,18B | 13 | Apache-2.0 | GGUF, hub | Enfoque en novelas web, wuxia y xianxia, con pipeline de capítulos y glosario |
| hsilvosa/feishengmt (v2.6, 1.8B) | 1,8B | 13 | Apache-2.0 | GGUF, hub | Mismo autor; mejor fluidez en ruso y árabe, según la model card |
| tencent/Hy-MT2-1.8B | 1,8B | No disponible | Apache-2.0 | Hub | Modelo base del que deriva este; sin poda ni cuantización de este autor |
| Modelos de traducción GGUF genéricos (p. ej. NLLB-200 en GGUF) | No disponible | Variable | Variable | Hub | No comparados en la documentación de este modelo |

La única comparación directa que aporta la model card es con el modelo hermano de 1,8B del mismo autor: el 1.2B es un 32,5–43,2% menor según la cuantización, con 11 de 11 idiomas secundarios mejorados entre v2.5 y v2.6. Para máxima fluidez en ruso y árabe el autor recomienda el hermano de 1,8B.

## Limitaciones y advertencias

- Modelo derivado de tencent/Hy-MT2-1.8B sin respaldo de Tencent; cualquier uso comercial debe atenerse a la licencia Apache-2.0 y a sus obligaciones de atribución (`NOTICE`).
- Diseñado y calibrado específicamente para traducción (y en particular novelas web), por lo que no está pensado para tareas generales ni de razonamiento.
- Riesgo de alucinación no medido en la documentación; no hay datos de tasas de error en dominios ajenos al de calibración.
- La calidad de los 11 idiomas secundarios es menor que la del par chino-inglés; en ruso y árabe el autor recomienda directamente el modelo de 1,8B.
- La versión v2.0 (primera poda del 1,2B) está marcada como apta para chino-inglés; en producciones multilingües conviene usar v2.6.
- La longitud de contexto máxima efectiva no se documenta en la información disponible; el ejemplo de uso despliega 16.384 tokens, pero no se garantiza que el entrenamiento cubra esa ventana.
- El conjunto de glosario (210 términos) es limitado y puede no cubrir terminología especializada fuera de novelas web.
- No hay benchmarks frente a sistemas comerciales ni frente a otros modelos abiertos de traducción, por lo que las comparativas de calidad deben basarse en evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: [hsilvosa/feishengmt-v2-1.2B-GGUF](https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF)
- Modelo base: [hsilvosa/feishengmt-v2-1.2B](https://huggingface.co/hsilvosa/feishengmt-v2-1.2B)
- Modelo de 1,8B recomendado por el autor: [hsilvosa/feishengmt-GGUF](https://huggingface.co/hsilvosa/feishengmt-GGUF)
- Modelo original de Tencent: [tencent/Hy-MT2-1.8B](https://huggingface.co/tencent/Hy-MT2-1.8B)
- Licencia: Apache-2.0 (ver archivo `NOTICE` en el repositorio)
