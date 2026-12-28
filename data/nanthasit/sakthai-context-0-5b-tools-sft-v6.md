# Nanthasit/sakthai-context-0.5b-tools-sft-v6

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v6 es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Nanthasit (House of Sak), especializado en tool calling y function calling en inglés. Resuelve el problema de dotar a un modelo de 0,5B parámetros de capacidad fiable para seleccionar herramientas y emitir llamadas estructuradas, algo crítico en flujos de agentes donde el presupuesto de cómputo es reducido. La arquitectura subyacente es un transformer decoder-only de la familia Qwen2.5 (0,5B parámetros totales, ventana de contexto no disponible en la información proporcionada) sobre el que se aplica QLoRA con rango 16 y rslora.

El modelo se entrenó con 8.351 pares de entrenamiento y 494 de evaluación procedentes del dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con limpieza de fugas de datos de benchmark, durante 54 minutos en una Tesla T4 de Google Colab en fp16 (batch 2x8, secuencia 1536, 2 épocas, LR 2e-4). Alcanzó una precisión de token en evaluación del 87,47% y obtiene un 83,6% de selección de herramienta en sakthai-bench-v2 y un 79,56% de selección Non-Live AST en BFCL v3.

Es relevante ahora por dos motivos: el autor lo marca explícitamente como obsoleto y recomienda usar la versión posterior sakthai-context-0.5b-tools-sft-v8 (47,6% en BFCL v3 AST, 84,4% en bench-v2 selection, 32,0% strict), y su posición como versión experimental intermedia dentro de una familia activa de modelos de tool calling de 0,5B, 1,5B y 3B con evaluación pública. El nivel de argumentos correctos (34,7% strict en bench-v2; 43,38% AST en BFCL v3 Non-Live) lo limita a tareas de selección de herramienta más que a ejecución completamente fiable de llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA/QLoRA (rango 16, rslora) |
| Parametros totales | 0.5B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (secuencia de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | No disponible de forma explicita; el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones de Qwen2.5 (GGUF, entre otras) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT: adapter_model.safetensors y adapter_config.json (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El adaptador se entrenó con QLoRA, rango 16 y rslora, usando la librería TRL con supervisión de SFT. Respecto al entrenamiento, se emplearon 8.351 pares de entrenamiento (con sobremuestreo x2 de pares paralelos/simples) y 494 pares de evaluación, procedentes de Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en inglés y con limpieza de huellas de benchmark y de conjuntos held-out para evitar fuga de datos. La configuración fue Tesla T4 en Google Colab, fp16, batch 2x8, longitud de secuencia 1536, 2 épocas, LR 2e-4; 54 minutos de duración y 0 eventos NaN. La mejor precisión de token en evaluación fue del 87,47% en el checkpoint-452.

Como innovación técnica destacable, el entrenamiento enfatiza la selección de herramienta frente a la generación exacta de argumentos: en la comparación que publica el autor, v6 sacrifica ligeramente selección respecto a v5.3 (86,0 en v5.3 frente a 83,6 en v6 en sakthai-bench-v2) a cambio de mejor generalización en herramientas held-out (87,8% con n=41). No consta el uso de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto conversacional y tool calling / function calling en inglés.
- Selección de herramientas: 83,6% de acierto global en sakthai-bench-v2 (500 muestras) y 79,56% en BFCL v3 Non-Live Selection.
- Generalización a herramientas no vistas en entrenamiento: 87,8% en el conjunto held-out (n=41).
- Detección de irrelevancia y preguntas sin llamada, dentro de BFCL v3 Non-Live (AST + Irrelevance, n=1240).
- Salida estructurada de argumentos: 34,7% strict y 46,1% partial en sakthai-bench-v2; 43,38% AST en BFCL v3 Non-Live.
- Ejecución dentro de flujos de agentes simples con un único paso de selección de herramienta.
- Soporte exclusivo de inglés según los metadatos (language: en).
- Capacidades de visión, audio, modo thinking o multi-step reasoning avanzado: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de intenciones en un asistente de voz o chat: el modelo elige entre un conjunto pequeño de herramientas (buscar, reservar, consultar estado) con un 83,6% de selección en bench-v2, suficiente para decidir el siguiente paso en un pipeline que valida los argumentos aguas abajo.
- Agentes de bajo coste en el borde (edge): al ser un adaptador de 0,5B sobre Qwen2.5, se puede desplegar en dispositivos con poca memoria (en torno a 1 GB en las versiones merged de la familia) y delegar únicamente la selección de herramienta al modelo mientras el servicio real de ejecución corre en el servidor.
- Clasificación de consultas de API: en un gateway que expone decenas de endpoints, el modelo actúa como enrutador de function calling; su 87,8% en herramientas held-out indica que tolera endpoints nuevos no presentes en el entrenamiento.
- Detección de consultas sin herramienta aplicable: BFCL v3 incluye preguntas de irrelevancia; el modelo puede filtrar peticiones que no requieren llamada antes de invocar un backend, reduciendo llamadas innecesarias.
- Prototipado de agentes en notebooks: el adaptador se carga sobre el modelo base en entornos de investigación sin GPU dedicada (Tesla T4, fp16), lo que permite iterar en prompt y catálogo de herramientas antes de mover el pipeline a un modelo mayor de la familia (1,5B o 3B).
- Generación de borradores de llamadas que se revisan con un parser estricto: con 34,7% strict en argumentos, es viable cuando el sistema destino valida el esquema JSON y recurre a un fallback (o a un modelo 3B) si la validación falla, manteniendo el coste bajo en el caso común.
- Evaluación comparativa de adaptadores: al ser una versión experimental con métricas publicadas (sakthai-bench-v2 y BFCL v3), sirve como baseline en estudios de ablación de QLoRA/rslora en modelos sub-1B, aunque el autor ya recomienda v8 como referencia actual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 83.6 |
| SakThai Bench v2 (multiset-selection-v2) | Overall Strict / Args | 34.7 |
| SakThai Bench v2 (multiset-selection-v2) | Partial Arguments | 46.1 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87.8 |
| BFCL v3 Non-Live AST + Irrelevance (n=1240) | Non-Live Selection (macro) | 79.56 |
| BFCL v3 Non-Live AST + Irrelevance (n=1240) | Non-Live AST (macro) | 43.38 |
| BFCL v3 (n=1240) | Overall Selection (micro) | 76.05 |
| BFCL v3 (n=1240) | Overall AST (micro) | 46.85 |

Comparaciones internas que cita el autor: v5.3 (Kaggle T4) obtuvo 86,0 / 35,7 / 47,0 / 85,4 en las cuatro métricas de sakthai-bench-v2; el autor señala que v6 cede algo de selección a cambio de mejor generalización held-out. La familia posterior (v8 merged) alcanza 47,6% en BFCL v3 AST y 32,0% strict en bench-v2; v10 se rechazó en el tramo 0,5B con 44,4% BFCL v3 AST. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa pocos megabytes (tamaño del repo 0.0 GB en Hugging Face), pero requiere cargar el modelo base Qwen2.5-0.5B-Instruct (en torno a 1 GB en fp16).
- VRAM estimada para inferencia con el modelo base cargado en fp16: aproximadamente 1-2 GB; en cuantizaciones de 4-8 bits el requisito baja de 1 GB, aunque no se especifican cuantizaciones concretas en la información disponible.
- GPU recomendadas: funciona en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en tarjetas de datacenter (A100, H100) sin necesidad de optimizaciones; el entrenamiento publicado se realizó en una Tesla T4.
- Cabe en GPU consumer de gama baja y en equipos con memoria unificada (portátiles Apple Silicon, placas integradas con GPU).
- Opciones de despliegue: el formato es PEFT, por lo que necesita cargarse con la librería `peft` sobre Transformers; no es directamente compatible con llama.cpp/Ollama salvo que se fusione el adaptador con el modelo base y se convierta a GGUF. Para servidores se puede usar vLLM o TGI tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | BFCL v3 AST | bench-v2 selection / strict | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v6 (este) | Adaptador LoRA 0.5B | 43.38% (Non-Live macro) | 83.6% / 34.7% | Apache-2.0 | Experimental, obsoleto |
| sakthai-context-0.5b-merged-v8 | Pesos completos 0.5B | 47.6% | 84.4% / 32.0% | Apache-2.0 | Recomendado 0.5B |
| sakthai-context-0.5b-tools-sft-v8 | Adaptador LoRA 0.5B | 47.6% | 84.4% / 32.0% | Apache-2.0 | Adaptador aceptado |
| sakthai-context-1.5b-tools-sft-v7 | Adaptador LoRA 1.5B | 65.6% | 90.6% / no disponible | Apache-2.0 | Referencia 1.5B |
| sakthai-context-3b-merged-v8.1 | Pesos completos 3B | 86.5% | 86.0% / no disponible | Apache-2.0 | Flagship de la familia |

Dentro de la misma categoría (0,5B orientados a tool calling), el autor no publica comparaciones con modelos externos como Qwen2.5-0.5B-Instruct original (sin adaptador) en BFCL v3, por lo que la mejora exacta frente a la línea base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor marca v6 como obsoleto y recomienda migrar a sakthai-context-0.5b-tools-sft-v8 (47,6% BFCL v3 AST, 84,4% bench-v2 selection, 32,0% strict); v10 fue rechazado en el tramo 0,5B, por lo que no debe usarse como destino de actualización.
- Rendimiento de argumentos limitado: 34,7% strict en bench-v2 y 43,38% AST en BFCL v3 Non-Live implican que, aproximadamente una de cada dos llamadas, tiene argumentos incorrectos o incompletos; es necesario validación aguas abajo o modelos mayores para producción de ejecución directa.
- Solo inglés: aunque el nombre "SakThai" sugiera tailandés, los metadatos declaran exclusivamente `en`; no hay soporte multilingüe declarado.
- Los resultados de benchmark son declarados por el autor y están marcados como `verified: false`; no hay verificación independiente en el model-index.
- Riesgo de alucinación de herramientas o argumentos propios de modelos de 0,5B, agravado por el uso de un adaptador que debe cargarse correctamente sobre Qwen2.5-0.5B-Instruct.
- Licencia Apache-2.0, sin restricciones comerciales conocidas, pero hereda cualquier condición de la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Al ser un adaptador PEFT, no se puede usar directamente con runtimes que solo aceptan pesos completos (llama.cpp, Ollama) sin fusionar y convertir previamente.
- El modelo se entrenó con 8.351 pares en 54 minutos en T4; la cobertura de herramientas y dominios es acotada y su comportamiento fuera del conjunto de entrenamiento depende de la generalización observada en el held-out (n=41), una muestra pequeña.
- En la información disponible no constan límites de contexto específicos del adaptador; la secuencia de entrenamiento fue de 1536 tokens, pero la ventana efectiva del modelo base debe consultarse en la documentación de Qwen2.5-0.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Alternativa recomendada (adaptador 0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Alternativa recomendada (pesos completos 0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
