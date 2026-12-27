# Nanthasit/sakthai-context-3b-tools-sft-v5

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v5 es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-3B-Instruct, desarrollado por Nanthasit (House of Sak), orientado específicamente a la selección e invocación de herramientas (tool calling) en inglés. El modelo no distribuye pesos completos: se publica como adaptador PEFT (QLoRA, 4-bit NF4, r16) de aproximadamente 0,1 GB en el repositorio, que debe combinarse con el modelo base de 3B parámetros.

Su relevancia radica en el objetivo declarado de mejorar la fiabilidad en la selección de funciones, incluyendo llamadas paralelas y casos de irrelevancia (preguntas que no requieren ninguna herramienta), un problema práctico en agentes y pipelines de automatización. Sin embargo, la propia model card del autor advierte de que esta versión está marcada como sustituida y desaconsejada frente a versiones posteriores del mismo autor, y que no supera a su modelo base en BFCL v3 cuando el base se evalúa con su plantilla de chat nativa.

La arquitectura es la del transformer denso de Qwen2.5-3B-Instruct; el repositorio solo contiene los pesos del adaptador. La longitud de contexto heredada del modelo base no se detalla en la información disponible de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 3B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 (r16); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA (4-bit NF4, r16) sobre Qwen/Qwen2.5-3B-Instruct, con la librería TRL y las tecnicas LoRA y rsLoRA/QLoRA. El conjunto de entrenamiento es `sakthai-cycle-suite-v1` en su versión 1.7.0, en inglés y con comprobación de fugas (leak-checked). El entrenamiento se realizó en una sola GPU Kaggle T4, en fp16, con batch size 1x16, secuencia de 1024 tokens, 2 épocas y tasa de aprendizaje 2e-4. Se aplicaron muestreos ×2 para las tareas de llamadas paralelas (incluyendo un tramo `parallel_args_exact` de 500 filas), tareas de irrelevancia sin herramienta y tareas de irrelevancia con caso casi coincidente.

El entrenamiento duró 6 horas y 30 minutos, con pérdida final de entrenamiento de 0,605, precisión de tokens en evaluación de 0,924, 0 NaN y 0 fugas. No se menciona ningún proceso de RLHF o DPO. Un dato relevante que el propio autor publica es que el modelo no mejora a su base en BFCL v3: con la plantilla de chat nativa de Qwen2.5-3B-Instruct, el base alcanza un 84,1 % de AST frente al 71,2 % de este adaptador.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-3B-Instruct.
- Tool calling y selección de funciones: elección de herramienta con una puntuación declarada de 90,0 en Selection en SakThai Bench v2 y 90,19 en BFCL v3 Non-Live Selection.
- Llamadas paralelas y argumentos exactos, con muestreo ×2 de datos de `parallel_args_exact`.
- Detección de irrelevancia (no invocar herramienta cuando la pregunta no lo requiere), con limitaciones declaradas por el autor (ver advertencias).
- Generación de argumentos formateados para funciones (AST), con 71,25 de macro-AST y 72,98 de AST global en BFCL v3.
- No se declaran capacidades de visión, audio, código especializado ni modo razonamiento explícito.

## Casos de uso

- Agentes conversacionales con catálogos de herramientas amplios: el adaptador está entrenado para elegir entre muchas funciones, con una puntuación de selección de 90,0 en SakThai Bench v2, lo que permite orquestar flujos de llamada a APIs en asistentes empresariales.
- Sistemas de atención al cliente que deben decidir entre consultar una base de datos, escalar a un humano o responder directamente: los datos de irrelevancia entrenan al modelo para abstenerse cuando no procede llamar a ninguna herramienta.
- Orquestación de llamadas paralelas, por ejemplo consultar inventario y precios al mismo tiempo: el entrenamiento incluyó 500 filas de `parallel_args_exact` y muestreo ×2 de tareas paralelas.
- Pipelines internos de automatización de tareas con múltiples herramientas y argumentos tipados, desplegados sobre el modelo base Qwen2.5-3B-Instruct en entornos controlados y con cuantización, dado el tamaño de 3B.
- Evaluación comparativa interna de adaptadores en un mismo base: al publicar métricas de BFCL v3 y de un banco propio, sirve como referencia para calibrar la selección de funcion en variantes propias.
- Prototipado de investigación en tool calling con LoRA: el formato de adaptador PEFT (≈0,1 GB) permite cargarlo y cambiarlo rápidamente sobre el base en experimentos de comparación.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card; no verificados):

| Benchmark | Metrica | Valor | Verificacion |
|---|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,0 | no verificada |
| SakThai Bench v2 | Overall Strict | 33,7 | no verificada |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 | no verificada |
| BFCL v3 (n=1240) | Non-Live Selection | 90,19 | no verificada |
| BFCL v3 (n=1240) | Non-Live AST | 71,25 | no verificada |
| BFCL v3 (n=1240) | Overall AST | 72,98 | no verificada |
| BFCL v3 (n=1240) | Irrelevance | 69,58 | no verificada |

Comparación que el propio autor incluye en la model card:

| Benchmark | Este modelo (v5) | Base Qwen2.5-3B-Instruct |
|---|---|---|
| BFCL v3 Non-Live AST | 71,2 | 84,1 (con plantilla de chat nativa) |
| BFCL v3 Irrelevance | 69,6 | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (≈0,1 GB); la inferencia requiere cargar el modelo base Qwen2.5-3B-Instruct.
- VRAM estimada para el base de 3B en fp16: alrededor de 7-8 GB de pesos y activaciones, dependiendo de la longitud de contexto.
- VRAM estimada en 4-bit: aproximadamente 2-3 GB de pesos, dependiendo de la cuantización.
- GPU recomendadas: cualquier GPU con al menos 8 GB para fp16; el entrenamiento del adaptador se realizó en una sola GPU Kaggle T4 (16 GB).
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en fp16 y en entornos con 4 GB en cuantización de 4 bits.
- Opciones de despliegue: el adaptador es PEFT y debe servirse con frameworks que soporten LoRA (por ejemplo vLLM o TGI con adaptadores) o convertirse a GGUF con llama.cpp/Ollama tras el merge. No se aportan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tamano y tipo | BFCL v3 AST | Seleccion bench-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 3B tools-sft-v5 (este) | 3B · adaptador LoRA | 71,2 % | 90,0 % | Qwen Research | HF, sustituido por v6 |
| SakThai 3B merged-v8.1 | 3B · pesos completos | 86,5 % | 86,0 % | Qwen Research | HF |
| SakThai 1.5B tools-sft-v7 | 1,5B · adaptador LoRA | 65,6 % | 90,6 % | no disponible en la informacion | HF |
| SakThai 0.5B merged-v8 | 0,5B · pesos completos | 47,6 % | 84,4 % | no disponible en la informacion | HF |
| Qwen2.5-3B-Instruct (base) | 3B · pesos completos | 84,1 % | no disponible | Qwen Research | HF |

Los datos de la familia SakThai proceden de la tabla recomendada de la model card del autor. No se comparan aquí otros modelos externos porque la información proporcionada no incluye datos de ellos.

## Limitaciones y advertencias

- Licencia Qwen Research: solo uso no comercial. Una versión anterior de la model card indicaba Apache 2.0 por error; el autor ha corregido esto explícitamente.
- Modelo marcado como deprecado/sustituido por el propio autor: recomienda usar `sakthai-context-3b-tools-sft-v6` en su lugar.
- No supera a su modelo base en BFCL v3 AST cuando el base se evalúa con su plantilla de chat nativa (71,2 % frente a 84,1 %).
- La puntuación de irrelevancia del 69,6 % está declarada por el autor como probablemente inflada: el conjunto v1.7.0 contiene 19 nombres de herramientas de 33 que coinciden con funciones de BFCL v3 (15 de ellas solo en pruebas de irrelevancia) y 92 preguntas muy similares a los prompts de BFCL. Debe leerse como cota superior hasta reevaluarla con un track descontaminado.
- El entrenamiento usó secuencias de 1024 tokens; no se detalla el comportamiento en contextos más largos del base.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en argumentos y herramientas no evaluado más allá de las métricas declaradas; la puntuación Overall Strict en SakThai Bench v2 es baja (33,7).
- Métricas declaradas por el autor y marcadas como no verificadas en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada v6: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Version destacada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
