# Nanthasit/sakthai-context-3b-merged-v6

## Resumen

SakThai Context 3B — Merged v6 es un ajuste fino de Qwen/Qwen2.5-3B-Instruct desarrollado por Nanthasit (House of Sak) y especializado en tool calling y function calling para agentes. Se distribuye como modelo de pesos completos (full weights) más cuantizaciones GGUF para su uso en Ollama y llama.cpp, tras un proceso de QLoRA r16 con rango 16 y 2 épocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0 en inglés e "zero-leak", seguido de un merge en fp16.

El modelo comparte la arquitectura transformer decoder-only de Qwen2.5-3B (aproximadamente 3.000 millones de parámetros, contexto de 32.768 tokens en el modelo base), pero el autor no documenta cambios arquitectónicos propios en la model card. Su relevancia radica en que es la versión "flagship" de la familia SakThai, con pesos completos y GGUF incluidos, lo que facilita su despliegue tanto en servidores como en entornos locales. Con 4.002 descargas desde su creación el 21 de diciembre de 2026 y actualización el 24 de diciembre, es candidato a evaluación rápida para tareas de selección de herramientas y llamadas estructuradas.

La model card ha sido corregida en diciembre de 2026: la licencia inicialmente declarada como Apache 2.0 es en realidad la Licencia de Investigación de Qwen (no comercial), y el modelo no supera a su base en métricas AST de BFCL v3 (78,1 % frente a 84,1 % del base con su plantilla de chat), aunque sí mejora en abstenciones cuando no aplica ninguna herramienta (76,3 % frente a 64,6 %).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | ~3B (modelo base Qwen/Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0; pesos fp16 |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-research (Licencia de Investigación de Qwen, solo uso no comercial) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un merge de pesos completos combinando Qwen/Qwen2.5-3B-Instruct con Nanthasit/sakthai-context-3b-tools-sft-v6. La base es un transformer decoder-only estándar de Qwen2.5, sin innovaciones arquitectónicas propias documentadas (no se mencionan decodificación especulativa, atención lineal ni MoE). El ajuste se realizó con QLoRA de rango 16 sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0, que incluye 8 tracks, entre ellos parallel_complete con doble sobremuestreo; el entrenamiento fue de 2 épocas y solo en inglés, con un enfoque "zero-leak". El merge se ejecutó en CPU sobre Colab en fp16.

El autor no detalla el número de tokens de entrenamiento ni la composición completa del dataset, ni si hubo fases de RLHF o DPO posteriores al QLoRA. La model card sí menciona que el track de irrelevance_near_miss del dataset contiene nombres de herramientas inspirados en BFCL v3 (19 de sus 33 nombres de herramientas; 15 aparecen solo en el test de irrelevancia de BFCL) y 92 preguntas muy similares a prompts de BFCL, lo que puede inflar la métrica de irrelevancia del modelo.

## Capacidades

- Generación de texto y conversación en inglés.
- Tool calling y function calling estructurado, con soporte para selección de herramientas y generación de argumentos.
- Llamadas paralelas a herramientas (el dataset de entrenamiento incluye el track parallel_complete con sobremuestreo).
- Capacidad de no realizar llamadas cuando ninguna herramienta encaja (abstención), con un 76,3 % en BFCL v3 frente al 64,6 % de su base.
- Uso en agentes y razonamiento multi-paso orientado a herramientas.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Capacidades especiales: etiquetas think mencionadas en la model card, no documentadas como "thinking mode" explícito.

## Casos de uso

- Selección de herramientas en agentes: el modelo puede recibir definiciones de funciones y elegir la adecuada con un 93,12 % de selección macro en BFCL v3 Non-Live, útil para enrutar peticiones hacia APIs concretas en backends de agentes.
- Generación de argumentos para APIs en producción: con un 77,31 % de AST non-live macro en BFCL v3, puede integrarse en pipelines que construyen llamadas JSON estructuradas para servicios internos, aunque conviene validar los argumentos generados.
- Asistentes conversacionales con herramientas en inglés: soporta conversaciones multi-turno con tool calling, adecuado para chatbots que necesitan consultar bases de datos o servicios externos en un contexto empresarial anglófono.
- Integración en entornos locales y edge: al incluir cuantizaciones GGUF Q4_K_M y Q8_0, puede desplegarse con Ollama (ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v6) o llama.cpp en máquinas sin GPU dedicada o con VRAM limitada.
- Ejecución en pipelines de CI/CD para validación de contratos de herramientas: su capacidad de abstención (76,3 % en BFCL v3) permite usar el modelo como verificador de si una herramienta debe invocarse o no ante una petición dada.
- Prototipado de agentes con llamadas paralelas: el entrenamiento con el track parallel_complete facilita escenarios donde varias herramientas deben invocarse simultáneamente, como consultas a varias fuentes de datos.
- Investigación sobre tool calling en modelos pequeños: con resultados publicados en BFCL v3 y un benchmark propio (SakThai Bench v2), sirve como línea base reproducible para comparar modelos de 3B en selección de funciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 | Overall Selection | 89,4 % | No |
| SakThai Bench v2 | Overall Strict | 34,0 % | No |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 % | No |
| SakThai Bench v2 | Partial | 47,8 % | No |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,12 % | No |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 77,31 % | No |
| BFCL v3 (n=1240) | Overall AST (micro) | 78,15 % | No |
| BFCL v3 (n=1240) | Overall Selection | 90,56 % | No |
| BFCL v3 (n=1240) | Irrelevance | 75,4 % (posiblemente inflado) | No |
| Qwen2.5-3B-Instruct (base) | BFCL v3 AST, plantilla propia | 84,1 % | No |
| Qwen2.5-3B-Instruct (base) | BFCL v3 abstención | 64,6 % | No |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras en la información disponible; para un modelo de ~3B en fp16 serían necesarios aproximadamente 6 GB de VRAM (estimación orientativa, no confirmada por el autor), y el repo ocupa 11,4 GB en total incluyendo safetensors y GGUF.
- GPU recomendadas: no indicadas en la model card. El autor entrenó el merge en CPU sobre Colab y realizó la evaluación en un kernel T4 de Kaggle, lo que sugiere que una T4 de 16 GB es suficiente para evaluación.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño del modelo, una RTX 4090 (24 GB) o GPU de 8-12 GB con cuantización Q4_K_M deberían ser suficientes, pero es una estimación no verificada.
- Opciones de despliegue: transformers (AutoModelForCausalLM), Ollama (ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v6), llama.cpp mediante GGUF Q4_K_M y Q8_0, y text-generation-inference (el tag endpoints_compatible y la librería text-generation-inference aparecen en los tags).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | Bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6 | 3B | Full weights | 77,3 % | 89,4 % | qwen-research |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | 65,6 % | 90,6 % | no disponible |
| sakthai-context-0.5b-merged-v8 | 0,5B | Full weights | 47,6 % | 84,4 % | no disponible |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | Full weights | 84,1 % | no disponible | Qwen Research License |

## Limitaciones y advertencias

- Licencia: Licencia de Investigación de Qwen (qwen-research), solo uso no comercial. La versión anterior de la model card declaraba Apache 2.0 por error.
- El modelo no supera a su base Qwen2.5-3B-Instruct en BFCL v3 AST con la plantilla de chat nativa de Qwen (78,1 % frente a 84,1 %), según la corrección del 24 de diciembre de 2026.
- La puntuación de irrelevancia (75,4 %) está probablemente inflada por contaminación del dataset de entrenamiento con nombres y prompts similares a BFCL v3; debe tratarse como cota superior hasta nueva medición con un track descontaminado.
- Solamente soporta inglés; no hay capacidades multilingües declaradas.
- No hay verificación independiente de los benchmarks: todos los valores del model-index tienen verified: false.
- Riesgo de alucinación: no documentado explícitamente, pero al ser un modelo de 3B especializado en tool calling, la precisión estricta en SakThai Bench v2 (34,0 %) es baja, lo que indica errores frecuentes en la generación exacta de argumentos.
- En producción conviene validar los argumentos generados contra esquemas JSON y gestionar las abstenciones, ya que el modelo puede decidir no llamar a una herramienta cuando ninguna encaja.
- El uso comercial está restringido por la licencia qwen-research.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador QLoRA de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluación (calibración BFCL): https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
