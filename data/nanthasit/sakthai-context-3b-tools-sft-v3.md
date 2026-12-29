# Nanthasit/sakthai-context-3b-tools-sft-v3

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v3 es un adaptador LoRA (no un modelo completo) para tool calling, desarrollado por Nanthasit (House of Sak) y construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El adaptador se entrenó con QLoRA de 4 bits (NF4, rango 16) usando el conjunto de datos sakthai-cycle-suite-v1 v1.4.0 en inglés y verificado contra fugas de datos. El repositorio ocupa 0,1 GB y se distribuye en formato PEFT/safetensors, por lo que requiere cargar el modelo base de 3B parámetros para su uso.

El modelo busca mejorar la precisión en la generación de llamadas a herramientas (selección de función y construcción de argumentos) en un tamaño de 3B parámetros, y explora si un tercer epoch de entrenamiento mejora la precisión de los argumentos. Es relevante ahora, sobre todo, por la transparencia del propio autor: la model card corrige una afirmación anterior y advierte de que este adaptador **no supera a su modelo base** en BFCL v3 cuando el base usa su plantilla de chat nativa (84,1% AST frente al 74,3% de este adaptador). Además, el modelo está marcado como obsoleto (deprecated) y sustituido por sakthai-context-3b-tools-sft-v6, y su licencia es la Qwen Research License, solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen2.5-3B-Instruct; QLoRA (4-bit NF4, rango 16) |
| Parametros totales | 3B (parametros del modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (secuencia de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen2.5-3B-Instruct, un transformer de 3B parámetros. El ajuste se realizó con QLoRA en 4 bits (NF4) con rango 16, utilizando TRL y la librería PEFT. Los hiperparámetros declarados son: GPU Kaggle T4, 3 epochs (frente a los 2 de la versión v2), batch size 1x16, longitud de secuencia 1024 y tasa de aprendizaje 2e-4. El objetivo del experimento (Ep3) era comprobar si un epoch adicional mejora la precisión en los argumentos de las llamadas a herramientas en un modelo de 3B.

El conjunto de datos de entrenamiento es sakthai-cycle-suite-v1 v1.4.0, solo en inglés y con verificación de fugas de datos. No se informa en la información disponible del número de tokens de entrenamiento, de la composición del dataset ni de si se empleó RLHF o DPO. El adaptador está marcado como obsoleto y sustituido por sakthai-context-3b-tools-sft-v6.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de herramienta y generación de argumentos en formato estructurado.
- Evaluación específica de llamadas paralelas y de preguntas sin llamada (la versión merged v8.1 declara 78,8% en preguntas no-call).
- Capacidad de generalización a herramientas no vistas durante el entrenamiento (78% en 41 herramientas held-out según el bench v2).
- No se informan capacidades de visión, audio, razonamiento matemático avanzado ni modo de pensamiento en la información disponible.
- Modo multi-step reasoning y soporte de agentes: no disponible explícitamente; la evaluación se limita a tool calling de un paso.

## Casos de uso

- Enrutamiento de consultas a funciones: seleccionar la herramienta correcta entre un catálogo de API descritas en el prompt. El adaptador declara 94,44% de selección en BFCL v3 Non-Live, lo que lo hace adecuado para clasificación de intenciones sobre catálogos cerrados.
- Asistentes de desarrollo con llamadas a herramientas, en un contexto experimental y no comercial: integrar herramientas como linters o consultas a repositorios mediante esquemas JSON.
- Evaluación y prototipado de pipelines de tool calling en investigación: útiles como punto de partida para comparar estrategias de prompts, formatos de esquema y decodificación restringida.
- Generación de argumentos estructurados para RPA interno: convertir instrucciones en inglés en llamadas con parámetros tipados, con la salvedad de la precisión de argumentos (34,7% strict en bench v2).
- Experimentos de destilación o comparativas de ajuste: el adaptador sirve para reproducir pruebas de epochs y QLoRA sobre un base pequeño en GPU de 16 GB.
- Educación y demos de function calling: el modelo se carga con PEFT sobre el base y cabe en GPU de consumo, lo que facilita talleres y demos en notebooks.

## Benchmarks y rendimiento

Todos los resultados siguientes son **declarados por el autor** y no están verificados (`verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,6 |
| SakThai Bench v2 | Overall Strict | 34,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 (n=1240) | Non-Live Selection | 94,44 |
| BFCL v3 (n=1240) | Non-Live AST | 74,31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 73,39 |

Advertencia publicada en la propia model card (25 de diciembre de 2026): el modelo base Qwen2.5-3B-Instruct, con su plantilla de chat nativa, obtiene **84,1% AST** en BFCL v3, frente al **74,3%** de este adaptador; las puntuaciones del base que había en tarjetas anteriores se midieron con el prompt SakThai, que penaliza aproximadamente 16 puntos a Qwen sin ajustar.

## Requisitos de hardware

- Se necesita ejecutar el modelo base Qwen2.5-3B-Instruct (3B parámetros) más el adaptador de 0,1 GB; el adaptador por sí solo no es utilizable.
- VRAM estimada para inferencia en FP16: aproximadamente 6-8 GB incluyendo overhead de contexto; en cuantización 4-bit, alrededor de 2-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente en FP16; en 4-bit cabe en GPU de consumo con 4 GB, como RTX 3050; también en T4 (usada en el entrenamiento) y en GPUs de datacenter (A100, H100) con mucho margen.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base), vLLM y TGI con soporte de LoRA, o fusión del adaptador y conversión a GGUF para llama.cpp/Ollama (el autor publica versiones merged con GGUF, no de este adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano / tipo | BFCL v3 AST | bench-v2 seleccion | bench-v2 strict | Licencia |
|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v3 (este) | 3B, adaptador LoRA | 74,3% | 88,6% | 34,7% | Qwen Research (no comercial) |
| sakthai-context-3b-tools-sft-v6 (recomendado) | 3B, adaptador LoRA | 77,3% | 89,4% | 34,0% | Qwen Research (no comercial) |
| sakthai-context-3b-merged-v8.1 (flagship) | 3B, pesos completos + GGUF | 86,5% | 86,0% | 30,3% | Qwen Research (no comercial) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B, adaptador LoRA | 65,6% | 90,6% | no disponible | Qwen Research (no comercial) |
| Qwen2.5-3B-Instruct (base, plantilla nativa) | 3B, pesos completos | 84,1% | no disponible | no disponible | Qwen Research (no comercial) |

## Limitaciones y advertencias

- No supera a su modelo base en BFCL v3 cuando el base usa su plantilla nativa (84,1% frente a 74,3%), según la corrección del propio autor.
- Marcado como obsoleto (deprecated) y sustituido por sakthai-context-3b-tools-sft-v6.
- Baja precisión estricta: 34,7% en bench-v2 strict, lo que indica alto riesgo de errores en argumentos y formato exacto.
- Licencia Qwen Research License: solo uso no comercial. Tarjetas anteriores indicaban Apache 2.0 por error; la versión vigente es no comercial.
- Solo inglés; no se declara soporte de otros idiomas.
- Riesgo de alucinación y de invención de parámetros: los resultados de tool calling dependen del formato del esquema y del prompt; la puntuación del base se penalizó unos 16 puntos con el prompt SakThai, lo que sugiere sensibilidad fuerte a la plantilla.
- Entrenado con secuencia de 1024 tokens y en una Kaggle T4: no hay garantía de comportamiento más allá de esa longitud.
- Resultados de benchmarks declarados por el autor y no verificados.
- Requiere el modelo base Qwen2.5-3B-Instruct; no es un paquete autónomo.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada (flagship): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version sucesora (v6): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function-Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
