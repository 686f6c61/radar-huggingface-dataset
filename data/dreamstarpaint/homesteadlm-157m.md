# DreamStarPaint/HomesteadLM-157M

## Resumen

HomesteadLM-157M es un modelo de lenguaje de 157,10 millones de parametros totales desarrollado por el autor DreamStarPaint (bajo el alias 玄曦雪) y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 8 expertos y enrutamiento Top-K=2, disenado explicitamente para entrenamiento e inferencia en hardware de consumo, concretamente una GPU RTX 3050 con 4 GB de VRAM. El proyecto, con nombre en clave MiniMoE-Tiny, se presenta como una demostracion de que es posible completar preentrenamiento y SFT desde cero en hardware de gama de entrada.

El modelo emplea 8 capas transformer con atencion GQA (8 cabezas de consulta, 4 de clave-valor), RMSNorm con QK-Norm, una dimension oculta de 512 y una longitud de contexto muy limitada de 256 tokens. El vocabulario es un BBPE de solo 3.270 tokens, lo que reduce drasticamente el coste computacional del head de salida. El entrenamiento reportado suma 34.647 pasos (30.000 de preentrenamiento y 4.647 de SFT) en aproximadamente 22 horas, con una perdida final de 0,049 en preentrenamiento y 0,06 en SFT.

Su relevancia es fundamentalmente experimental y educativa: es un caso de estudio de entrenamiento MoE a pequena escala con fines de investigacion sobre eficiencia y despliegue en hardware modesto, no un modelo listo para produccion. La model card incluye scripts de entrenamiento, tokenizador, dataset y un modulo de "conocimiento por grafo" (knowledge graph) para conversacion aumentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas MoE (8 capas, hidden_size 512, GQA 8Q/4KV, RMSNorm + QK-Norm) |
| Parametros totales | 157,10 M |
| Parametros activos | ~13 M por token (MoE con 8 expertos, Top-K=2) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (la model card menciona "optimizacion de cuantizacion" como plan futuro, no como capacidad existente) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: `minimoe_final.pt`, `step_34500.pt`) |
| Vocabulario | BBPE, 3.270 tokens |
| Dimension oculta | 512 |
| Dimension FFN | 2.048 |
| Cabezas de atencion | 8 Q / 4 KV |
| Numero de expertos | 8 (Top-K=2) |
| Frameworks | PyTorch 2.5.1+ (CUDA 12.1) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 8 bloques con atencion de consulta agrupada (GQA) para reducir el coste de memoria de la cache KV, RMSNorm y QK-Norm para estabilidad del entrenamiento. Las capas feed-forward se sustituyen por capas MoE con 8 expertos y enrutamiento Top-K=2, de modo que solo ~13 M de los 157,10 M de parametros totales se activan por token. El vocabulario BBPE de 3.270 tokens y el contexto de 256 tokens son extremadamente reducidos en comparacion con modelos contemporaneos, lo que explica que el entrenamiento completo quepa en 4 GB de VRAM.

El entrenamiento reportado consta de 30.000 pasos de preentrenamiento (loss 0,049) seguidos de 4.647 pasos de SFT sobre un conjunto de 6.189 pares pregunta-respuesta (`combined_sft.jsonl`). El dataset de preentrenamiento (`all_dataset.jsonl`) ocupa 867,7 MB, pero la model card no detalla su composicion ni el numero total de tokens procesados. La configuracion de entrenamiento usa batch_size 4, seq_len 256, learning rate 2e-4 y 100 pasos de warmup. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El proyecto incluye ademas un grafo de conocimiento (`daily_chat_knowledge_graph.json`) que se usa en el script `chat_with_kg.py` para aumentar las respuestas conversacionales.

## Capacidades

- Generacion de texto conversacional en chino, orientada a tareas de chatbot (unica tarea declarada en los metadatos).
- Razonamiento y codigo: no hay evidencia ni evaluacion publicada; el contexto de 256 tokens y el vocabulario de 3.270 tokens limitan severamente estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el contexto de 256 tokens impide cadenas de razonamiento largas.
- Capacidades multilingues: solo chino (zh) segun los metadatos; no se declara soporte de ingles ni de otros idiomas.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision y audio: no disponible.
- Conversacion aumentada con grafo de conocimiento: el repositorio incluye `chat_with_kg.py` y un fichero JSON de grafo de conocimiento para complementar las respuestas del modelo.

## Casos de uso

- Investigacion educativa sobre arquitecturas MoE a pequena escala: el modelo sirve para reproducir y estudiar el comportamiento de enrutamiento Top-K=2 y la relacion entre parametros totales y activos en un entorno de 4 GB de VRAM, con scripts de entrenamiento incluidos.
- Prototipado de chatbots en chino de dominio muy acotado: con 256 tokens de contexto y un vocabulario de 3.270 tokens, es adecuado solo para respuestas cortas y conversaciones de uno o dos turnos, como demuestran los ejemplos de la model card.
- Experimentos de entrenamiento continuado o fine-tuning en GPU de consumo: el script `train_streaming.py` soporta reanudacion desde checkpoint (`--resume`, `--resume-from step_34500`) y fine-tuning SFT con `--epochs`, lo que permite iterar en una RTX 3050.
- Estudio de tecnicas de aumento con grafos de conocimiento: el modulo `chat_with_kg.py` y el grafo `daily_chat_knowledge_graph.json` permiten experimentar con recuperacion estructurada de conocimiento para compensar la limitada capacidad parametrica del modelo.
- Benchmarking de tokenizadores extremadamente reducidos: el BBPE de 3.270 tokens es un caso de estudio sobre como afecta un vocabulario minimo a la longitud efectiva de las secuencias y al rendimiento en chino.
- Base para proyectos de investigacion sobre eficiencia energetica: el entrenamiento completo en ~22 horas en una RTX 3050 ofrece una referencia reproducible de coste computacional para modelos MoE diminutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (loss de preentrenamiento 0,049 y loss de SFT 0,06) y no incluye evaluaciones estandar como MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 4 GB en precision completa (el modelo se entreno en una RTX 3050 de 4 GB); los pesos en float32 ocuparian aproximadamente 0,63 GB, y en float16 unos 0,31 GB, sin contar la cache KV ni el overhead de PyTorch.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor cita explicitamente la RTX 3050 como hardware de entrenamiento.
- Cabe en GPU de consumo: si, incluida la RTX 3050 de 4 GB y practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: los scripts proporcionados (`chat.py`, `chat_with_kg.py`) usan PyTorch directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es `.pt` de PyTorch, no GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks del modelo que permitan una comparativa de rendimiento fiable. A continuacion se comparan caracteristicas estructurales con alternativas de escala similar o proposito educativo, indicando solo datos verificables de la informacion disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| HomesteadLM-157M | 157,10 M (MoE, ~13 M activos) | 256 | zh | MIT | PyTorch (.pt) |
| SmolLM-135M (HuggingFace) | 135 M (denso) | 2.048 | en (principal) | Apache 2.0 | safetensors |
| Qwen2.5-0.5B | 0,5 B (denso) | 32.768 | multilingue | Apache 2.0 | safetensors |
| TinyLlama-1.1B | 1,1 B (denso) | 2.048 | en | Apache 2.0 | safetensors |

Los datos de SmolLM-135M, Qwen2.5-0.5B y TinyLlama-1.1B se incluyen como referencia de categoria; no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Contexto de solo 256 tokens: impide tareas que requieran documentos largos, conversaciones multi-turno extensas o razonamiento en cadena.
- Vocabulario de 3.270 tokens: muy inferior al de modelos estandar (tipicamente 32.000-150.000), lo que penaliza la eficiencia de codificacion y limita la cobertura lexica.
- Solo chino: no se declara ni evalua soporte de otros idiomas.
- Riesgo de alucinacion elevado: con ~13 M de parametros activos y un dataset de SFT de 6.189 pares, la fidelidad factual es baja; los ejemplos de la model card muestran respuestas genericas.
- Sin evaluaciones publicadas: no hay benchmarks que permitan estimar su calidad frente a alternativas.
- Licencia MIT: permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- Formato de pesos PyTorch (.pt): requiere cargar codigo Python del repositorio; no hay pesos en safetensors ni GGUF, lo que complica el despliegue con herramientas estandar.
- Sin soporte documentado de tool calling, agentes, vision ni cuantizacion: la cuantizacion aparece solo como plan futuro.
- Fecha de creacion del repositorio (2026-12-18) y autoria unica: proyecto de un solo desarrollador sin proceso de revision externo.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/HomesteadLM-157M
- Documentacion del proyecto incluida en el repositorio: `HomesteadLM-157M论文_中文版.md` (paper en chino), `training_curves.png` (curvas de entrenamiento), `train_streaming.py`, `chat.py`, `chat_with_kg.py`, `tokenizer.py`
- No se han encontrado otros enlaces (papers externos, blogs, repositorios o demos) en la informacion disponible.
