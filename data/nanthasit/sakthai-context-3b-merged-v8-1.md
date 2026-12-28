# Nanthasit/sakthai-context-3b-merged-v8.1

## Resumen

SakThai Context 3B merged v8.1 es un modelo de lenguaje de 3B parámetros derivado de Qwen2.5-3B-Instruct mediante fine-tuning con QLoRA y posterior merge de pesos, desarrollado por el usuario Nanthasit bajo el proyecto House of Sak. Su propósito es especializar el modelo base en tool calling y function calling para agentes conversacionales, mejorando especialmente la capacidad de decidir cuándo NO invocar ninguna herramienta.

El modelo se publica en float16 (repo de 10.6 GB) junto a versiones GGUF cuantizadas Q6_K y Q4_K_M para portátiles. Está entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 y declara resultados en BFCL v3 (Non-Live AST 86.5, Irrelevance 78.75) que superan al Qwen2.5-3B-Instruct base, aunque el autor reconoce que el conjunto de evaluación no es completamente independiente del entrenamiento.

Su relevancia radica en ofrecer un modelo pequeño de 3B parámetros con buen comportamiento en detección de irrelevancia (78.8 frente a 64.6 del base), un punto crítico en agentes que no deben llamar herramientas innecesariamente. La licencia es no comercial (Qwen Research License), lo que limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (según nombre y base model; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Float16 (pesos completos), GGUF Q6_K y Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (other, uso no comercial) |
| Formato de pesos | Safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, una arquitectura transformer decoder-only estándar con 3B parámetros densos. Sobre esta base se aplicó un fine-tuning con QLoRA, cuyos adaptadores se fusionaron posteriormente con los pesos originales (merged), de ahí el sufijo "merged". El resultado se publica en float16.

Los datos de entrenamiento provienen del dataset propio Nanthasit/sakthai-cycle-suite-v1. Según la model card, los ejemplos de entrenamiento se redactaron tras analizar errores de BFCL del modelo SakThai v8, con el objetivo de corregir hábitos de llamada equivocados; no se empleó ninguna pregunta de BFCL en el entrenamiento. No se dispone de información sobre el número de tokens totales, la composición detallada del dataset ni sobre el uso de RLHF o DPO. El modelo no introduce innovaciones arquitectónicas propias respecto al base: la mejora es puramente de ajuste fino conductual para tool calling.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling con soporte de schemas de herramientas.
- Detección de irrelevancia: capacidad entrenada específicamente para no llamar a ninguna herramienta cuando ninguna encaja.
- Manejo de escenarios con una herramienta, selección entre varias, múltiples llamadas a la misma herramienta y combinación de varias herramientas.
- Uso orientado a agentes conversacionales con templates tipo chat.
- Compatibilidad con text-generation-inference y endpoints estándar de Hugging Face.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio ni reasoning extendido.

## Casos de uso

- Agentes de chat con herramientas corporativas: el modelo puede gestionar conversaciones multi-turno donde debe decidir cuándo buscar en APIs, consultar bases de datos o responder directamente sin invocar herramientas, gracias a su puntuación de 78.75 en BFCL Irrelevance frente a 64.6 del base.
- Asistentes de soporte automatizado: útil en escenarios donde modificar un estado mediante una herramienta es costoso o irreversible y es crítico evitar llamadas innecesarias.
- Prototipado rápido en portátil: las versiones GGUF Q4_K_M (1.9 GB) y Q6_K (2.5 GB) permiten ejecutar el modelo en GPUs de consumo con 3.5 a 4.2 GB de memoria aproximada.
- Pipelines de function calling en backends de chat: puede desplegarse vía TGI o llama.cpp y consumirse con templates de chat estándar, sirviendo como capa barata de extracción de intenciones y parámetros.
- Enrutamiento de herramientas en agentes multi-herramienta: útil en flujos donde hay que decidir entre varias herramientas disponibles antes de enviar la petición real a un modelo mayor.
- Evaluación y experimentación académica: al estar bajo Qwen Research License, encaja en investigación sobre optimización de fine-tuning con QLoRA para agentes pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor en BFCL v3 (Python, 1.240 filas) con decoding greedy y float16:

| Modelo | Tool calls (AST) | Irrelevance |
|---|---:|---:|
| **v8.1 (este modelo)** | 86.5 | 78.8 |
| SakThai v8 | 83.6 | 80.4 |
| Qwen2.5-3B-Instruct | 84.1 | 64.6 |
| SakThai v6 | 78.1 | 76.3 |
| xLAM-2-3b | 87.0 | 67.5 |
| Qwen3-4B-Instruct-2507 (4B) | 91.4 | 89.6 |

Desglose por tipo de pregunta (v8.1):

| Tipo | Una herramienta | Elegir herramienta | Misma herramienta, varias llamadas | Varias herramientas |
|---|---:|---:|---:|---:|
| v8.1 | 92.5 | 90.5 | 81.5 | 81.5 |
| SakThai v8 | 90.5 | 87.5 | 78.5 | 78.0 |
| Qwen2.5-3B-Instruct | 94.0 | 90.0 | 72.5 | 80.0 |
| Qwen3-4B-Instruct-2507 | 95.0 | 92.5 | 91.0 | 87.0 |

Otros datos declarados:

- 62 preguntas manuales con herramientas no vistas en entrenamiento: 38 aciertos de llamada sobre 46 y 15 de no-llamada sobre 16 (sesgo favorable al modelo, según el autor).
- sakthai-bench-v2 (500 preguntas): 86.0 con prompt de Qwen y 88.0 con prompt SakThai en elección de herramienta; 30.3 y 30.0 de argumentos exactos sobre 300; 95.4 en argumentos exactos sobre las 87 preguntas consideradas justas.
- Con repetition penalty desactivado: 87.6 AST y 75.8 irrelevance.
- Checker oficial BFCL: 87.1 para v8.1, 84.7 para Qwen2.5 base y 92.3 para Qwen3-4B.

El propio autor advierte que estos números no son comparables con el leaderboard público de BFCL, que incluye más categorías, y que BFCL no es un test plenamente independiente para v8.1.

## Requisitos de hardware

- Inferencia con pesos completos float16: el repo ocupa 10.6 GB y los pesos declaran 6.2 GB, por lo que se necesita, como referencia, al menos 8 a 12 GB de VRAM en GPU.
- Versiones GGUF: Q6_K (2.5 GB) con consumo aproximado de 3.5 a 4.2 GB de memoria; Q4_K_M (1.9 GB) con el mismo rango de memoria estimado.
- GPUs recomendadas: no especificadas por el autor; el formato GGUF indica intención de soporte en portátiles y GPUs de consumo.
- Cabe en GPUs de consumo con 4 GB o más de VRAM para las variantes cuantizadas.
- Opciones de despliegue: transformers, text-generation-inference (endpoints_compatible), llama.cpp, Ollama y otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | BFCL AST | BFCL Irrelevance | Licencia | Contexto |
|---|---|---:|---:|---|---|
| SakThai v8.1 | 3B | 86.5 | 78.8 | Qwen Research (no comercial) | No disponible |
| Qwen2.5-3B-Instruct | 3B | 84.1 | 64.6 | Apache 2.0 | No disponible |
| xLAM-2-3b | 3B | 87.0 | 67.5 | No disponible en esta ficha | No disponible |
| Qwen3-4B-Instruct-2507 | 4B | 91.4 | 89.6 | Apache 2.0 | No disponible |

El autor señala explícitamente que para nuevos proyectos conviene partir de Qwen3-4B-Instruct-2507, que supera a v8.1 en ambas métricas y permite uso comercial.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso no comercial únicamente; restringe integraciones en productos.
- Solo inglés; no se declara soporte multilingüe.
- Posible sesgo de evaluación: los ejemplos de entrenamiento se diseñaron tras revisar errores de BFCL de v8, por lo que la evaluación en BFCL no es completamente independiente.
- Las 62 preguntas de validación manual están sesgadas a favor del modelo según el propio autor.
- El 71 % de las preguntas de argumentos exactos en sakthai-bench-v2 (213 de 300) se consideran no respondibles de forma justa, lo que reduce la fiabilidad de esa métrica.
- En la tarea de elección de herramienta de sakthai-bench-v2, SakThai v6 obtiene 89.4 frente a 86.0 de v8.1, por lo que v8.1 no es mejor en todas las dimensiones frente a sus predecesores.
- Dependencia de repetition penalty: desactivarla cambia resultados (87.6 AST y 75.8 irrelevance), lo que implica sensibilidad a la configuración de decodificación.
- Riesgo de alucinación: no se han publicado mediciones específicas en la información disponible.
- Longitud de contexto no documentada, pese a que el nombre del modelo incluye "context".

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Versiones GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bench-v2-fairness
- Licencia: LICENSE en el repositorio del modelo
