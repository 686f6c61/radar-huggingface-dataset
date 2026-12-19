# Nanthasit/sakthai-context-7b-merged

## Resumen

SakThai Context 7B Merged es un modelo de generacion de texto de 7.615.616.512 parametros derivado de Qwen/Qwen2.5-7B-Instruct mediante fusion de pesos (merged) y ajuste sobre tres datasets propios del autor: sakthai-combined-v6, v7 y v8. Lo publica el usuario Nanthasit dentro de la familia SakThai, orientada especificamente a tool calling y function calling en ingles, con enfasis en contexto largo y uso conversacional con agentes.

El modelo se distribuye en safetensors y GGUF, con licencia MIT, y esta etiquetado para inferencia local en CPU y Ollama, ademas de ser compatible con text-generation-inference y endpoints. Su relevancia practica es limitada: la propia model card lo marca como DEPRECATED y lo declara superado por la generacion Zero-Leak SakThai de diciembre de 2026, con puntuaciones sustancialmente superiores en los mismos benchmarks.

Conviene leerlo, por tanto, como una release historica de la familia SakThai mas que como un candidato para produccion. El repositorio ocupa 23.3 GB, acumula 947 descargas en los ultimos 30 dias y no tiene likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (qwen2.5) |
| Parametros totales | 7.615.616.512 (7.62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (etiquetado como "long-context") |
| Tipos de cuantizacion | no disponible (export GGUF disponible; niveles concretos no especificados) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sobre el que el autor ha realizado una fusion de pesos (modelo "merged"). No se detalla en la informacion disponible la tecnica exacta de fusion, ni si hubo mezcla de checkpoints, DPO o RLHF adicionales sobre el modelo base.

El entrenamiento reportado se apoya en tres datasets del propio autor: Nanthasit/sakthai-combined-v6, v7 y v8, orientados a conversacion y tool calling. No se especifican el numero de tokens, la composicion del dataset ni la mezcla de etapas. Las etiquetas del repositorio indican soporte de contexto largo y capacidad de agente, pero no se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Tool calling y function calling, con seleccion de herramienta y generacion de argumentos (rendimiento medido en su propio benchmark, ver seccion de benchmarks).
- Uso como agente con razonamiento multi-paso, segun las etiquetas del repositorio.
- Soporte de contexto largo declarado en las etiquetas ("long-context"), sin longitud concreta publicada.
- Compatibilidad con text-generation-inference y endpoints.
- Exportacion a GGUF para inferencia local en CPU y Ollama.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del modelo.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado de agentes de tool calling en ingles: el modelo puede recibir definiciones de funciones y devolver llamadas estructuradas, util para validar un esquema de herramientas antes de pasar a un modelo superior de la misma familia.
- Enrutado de herramientas en pipelines internos: con 7.62B parametros y licencia MIT, se puede desplegar en un servidor modesto para decidir que funcion invocar en flujos de automatizacion.
- Inferencia local en CPU con GGUF y Ollama: su exportacion GGUF y las etiquetas cpu-inference y local-ai permiten ejecutarlo en portatiles o equipos sin GPU dedicada para tareas de baja concurrencia.
- Asistente conversacional de dominio acotado en ingles: el ajuste sobre datasets conversacionales lo hace adecuado para dialogos multi-turno simples donde no se exija precision estricta en argumentos.
- Evaluacion comparativa de la familia SakThai: util como linea base historica frente a las versiones Zero-Leak (3B y 0.5B) documentadas en la model card.
- Investigacion sobre fusion de pesos: el repositorio documenta el modelo base, los datasets y los resultados declarados, lo que permite reproducir o auditar el proceso de merge.
- Generacion de texto general en ingles con despliegue via text-generation-inference, aprovechando la compatibilidad declarada con endpoints.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Tool-Calling | SakThai Bench v2 (500 filas, scorer multiset-selection-v2) | Selection Accuracy | 56.4 |
| Tool-Calling | SakThai Bench v2 | Arguments Accuracy | 12.3 |
| Tool-Calling | SakThai Bench v2 | Strict Accuracy | 12.3 |
| Tool-Calling | SakThai Bench v2 | Held-Out Tool Accuracy | 53.7 |
| Tool-Calling | SakThai Bench v2 | Degenerate Outputs | 0 |

La propia model card advierte de que, en benchmarks BF16 verificados de diciembre de 2026, esta release obtuvo un 5.7 % de strict en sakthai-bench-v2 y un 0.6 % de AST en BFCL v3, y recomienda migrar a los modelos Zero-Leak de la familia. Existe una discrepancia entre las cifras del model-index (56.4 de seleccion) y las cifras verificadas citadas en el aviso (5.7 % strict), que el lector debe tener en cuenta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 15-16 GB solo para pesos, mas cache KV; en la practica se recomienda una GPU de 24 GB.
- Cuantizacion GGUF: el repositorio incluye exportacion GGUF, lo que permite reducir el consumo por debajo de los 8 GB en cuantizaciones de 4 bits, aunque los niveles concretos no se detallan.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090 o 4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en BF16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference, Ollama, llama.cpp (via GGUF) y endpoints compatibles.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 7B Merged (este) | 7.62B | no disponible | 56.4 selection / 12.3 strict en SakThai Bench v2 (no verificado) | MIT | Deprecated |
| SakThai Context 3B Merged v1 | 3B | no disponible | 89.0 % bench-v2 selection / 68.8 % BFCL v3 AST | MIT (familia) | Recomendado |
| SakThai Context 0.5B Merged v4 | 0.5B | no disponible | 83.2 % bench-v2 selection / 48.1 % BFCL v3 AST | MIT (familia) | Recomendado |
| Qwen2.5-7B-Instruct (base) | 7.62B | 128K (segun documentacion de Qwen, no incluida en la informacion proporcionada) | no disponible en esta ficha | Apache 2.0 (segun Qwen, no incluido en la informacion proporcionada) | Activo |

La comparativa relevante es interna a la familia SakThai: las versiones Zero-Leak de 3B y 0.5B superan ampliamente a este 7B en los benchmarks citados por el propio autor, con menor huella de memoria.

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el autor: no se recomienda su uso en produccion.
- Discrepancia entre las metricas del model-index (56.4 selection) y las cifras verificadas citadas en el aviso de la model card (5.7 % strict en bench-v2, 0.6 % BFCL v3 AST).
- Precision muy baja en generacion de argumentos (12.3 % en Arguments Accuracy), lo que limita su uso real en tool calling.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto efectiva pese a la etiqueta "long-context".
- Riesgo de alucinacion y de llamadas a herramientas mal formadas en flujos de agente.
- Licencia MIT: permite uso comercial, pero el estado deprecated y el bajo rendimiento verificado desaconsejan hacerlo.
- No se documentan sesgos conocidos ni datos de composicion del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-combined-v8: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v8
- Dataset sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset sakthai-cycle-suite-v1: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Sucesor recomendado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Version 3B merged v3: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Version 1.5B tools SFT v3: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Version 0.5B merged v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
