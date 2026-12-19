# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2-PTQ1_0-MoTE es un modelo de lenguaje multimodal de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium, derivado del modelo base Qwen/Qwen4-35B-A3B (Apache-2.0) mediante destilacion secuencial y entrenamiento consciente de cuantizacion (QAT). El modelo emplea una representacion ternaria de pesos (formato PTQ1_0, tipo GGUF 143) con rotacion Walsh-Hadamard por bloques de 512 y aproximadamente 1,75 bits por peso en los expertos enrutados, lo que reduce el peso en GPU a unos 8,81 GiB manteniendo una ventana de contexto de hasta 1 millon de tokens.

El modelo esta disenado como solucion "flagship de estacion de trabajo" para codificacion agentica diaria, tool calling estilo OpenAI, vision nativa mediante proyector mmproj y decodificacion especulativa sin perdida con cabezas MTP (Multi-Token Prediction). Incluye ademas un artefacto podado de 128 expertos (5,49 GiB en GPU) orientado a portatiles con 12 GB de VRAM y proyectores visuales en Q8_0 y F16.

Su relevancia actual radica en que demuestra que un modelo MoE de 35B puede ejecutarse en una unica GPU de consumo (RTX 5090) con contexto de 1M tokens, vision integrada y velocidades de 86-90 tok/s en batch=1, lo que lo posiciona como alternativa local a APIs propietarias para flujos agenticos y de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), transformer con expertos enrutados cuantizados a ternario (PTQ1_0) |
| Parametros totales | 39.401.452.672 (segun metadatos del Hub) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1.016.167 tokens (1M+) |
| Tipos de cuantizacion | PTQ1_0 (GGUF tipo 143, ~1,75 bpw en expertos enrutados), Q5_0 para Per-Layer Embeddings, Q8_0 y F16 para proyectores visuales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta ficha) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y se somete a un proceso de dos etapas: destilacion secuencial a nivel de secuencia mediante SFT y, posteriormente, QAT con profesor congelado y divergencia KL simetrica, con dropout estocastico de router (p = 0,08) y exportacion a escala entrenada. La cuantizacion ternaria PTQ1_0 aplica rotacion Walsh-Hadamard por bloques de 512 sobre los expertos enrutados, alcanzando aproximadamente 1,75 bits por peso. Los Per-Layer Embeddings se almacenan en Q5_0 (13,11 GiB en RAM del host), lo que permite que los pesos en GPU ocupen 8,81 GiB.

El modelo incorpora cabezas MTP de una capa (blk.40 v2 de 236,08 MiB y v1 de 252,58 MiB) para decodificacion especulativa sin perdida, con 0 diferencias greedy verificadas en RTX 5090 y DGX Spark hasta 16K de contexto. La parte multimodal se resuelve con un ViT de 27 capas y un merger espacial 2x2, disponible en proyectores Q8_0 (580,7 MiB) y F16 (855,9 MiB) de VRAM. El modelo tambien soporta LoRAs intercambiables en caliente de 25-36 MiB.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles.
- Codificacion agentica y edicion de codigo JSON/codigo con tool calling estilo OpenAI (5/5 segun la model card).
- Vision nativa image-text-to-text: OCR de planos de ingenieria y de calibradores (4/4 en las pruebas reportadas).
- Razonamiento multi-paso y soporte de agentes con enrutado de herramientas (tool_reach=0,9333, workflow=0,9333, routing_model=0,9333 en AitherBench).
- Contexto largo de hasta 1M+ tokens con 24/24 aciertos entre 36K y 1.016.167 tokens.
- Decodificacion especulativa mediante cabezas MTP (2,8-4,3 tok/step en v2; hasta 179,33 tok/s en v1).
- Soporte de LoRAs intercambiables en caliente para adaptacion por tarea.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- **Codificacion agentica diaria en estacion de trabajo**: el modelo puede ejecutar bucles de edicion de codigo con tool calling y 1M de contexto, manteniendo 73,8% en la suite agentica AitherBench de 345 tareas y velocidades de 86,9-90,1 tok/s en batch=1 sobre una RTX 5090.
- **Atencion al cliente automatizada multi-turno**: la ventana de 1M+ tokens permite mantener historiales extensos y documentacion de producto en contexto sin truncamiento, con TTFT en cache de 116-218 ms.
- **Analisis de documentos tecnicos con vision**: los proyectores mmproj Q8_0/F16 habilitan OCR de planos de ingenieria y calibradores con 4/4 aciertos y codificacion de 118-127 ms en caliente, adecuado para pipelines de inspeccion documental.
- **Generacion y edicion de codigo en produccion**: soporta tool calling estilo OpenAI y puede integrarse en pipelines CI/CD para generar, revisar y modificar codigo JSON o parches con hasta 179,33 tok/s usando la cabeza MTP v1.
- **Despliegue en portatiles de 12 GB**: la variante podada de 128 expertos (5,49 GiB en GPU) ofrece 55-73 tok/s en un solo flujo, adecuada para asistentes locales en portatiles con GPU de gama media.
- **Agentes autonomos con enrutado de herramientas**: el modelo alcanza 0,9333 en tool_reach y workflow, lo que lo hace apto para orquestadores que seleccionan entre APIs y funciones en tareas multi-paso.
- **Investigacion con adaptadores LoRA**: los LoRAs de 25-36 MiB intercambiables en caliente permiten especializar el modelo por dominio sin recargar los pesos base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AitherBench 345 tareas (23 dimensiones) | 0,7377 +/- 0,0029 | 345/345 evaluadas; tool_reach=0,9333, workflow=0,9333, routing_model=0,9333 |
| AitherBench 65 items (v2.1, referencia) | 0,8894 | Modelo hermano v2.1, no este artefacto |
| Contexto largo 36K-1.016.167 tokens | 24/24 (100%) | RTX 5090, batch=1 |
| Velocidad decode batch=1 | 86,9-90,1 tok/s | RTX 5090, KV en tq2 (4,805 GiB) |
| TTFT en cache | 116-218 ms | RTX 5090 |
| MTP v2 (blk.40) | 2,8-4,3 tok/step | 0 diferencias greedy en RTX 5090 y DGX Spark |
| MTP v1 | 168,17 tok/s (codigo) / 179,33 tok/s (JSON/codigo) | 18/18 paridad greedy hasta 16K |
| Vision encode en caliente | 118,14-126,82 ms | Proyectores Q8_0 y F16 |
| Vision decode | 57,11-57,66 tok/s (132,93 tok/s E2E) | RTX 5090 |
| OCR planos y calibradores | 4/4 (100%) | Pruebas reportadas por el autor |
| Variante 128E podada | 66,7% (228/345) en AitherBench | 55-73 tok/s en portatil de 12 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia**: 8,81 GiB para pesos en GPU del modelo principal (21,93 GiB totales en GGUF incluyendo 13,11 GiB de Per-Layer Embeddings en RAM del host); 5,49 GiB en GPU para la variante podada 128E (18,61 GiB totales).
- **KV cache**: 4,805 GiB en tq2 para contexto de 1M tokens.
- **Proyectores visuales**: 580,7 MiB (Q8_0) o 855,9 MiB (F16) adicionales de VRAM.
- **GPU recomendadas**: RTX 5090 como referencia principal; DGX Spark verificado para MTP v2; portatiles de 12 GB para la variante 128E.
- **Cabe en GPU de consumo**: si, en RTX 5090 y en portatiles de 12 GB con la variante podada.
- **Opciones de despliegue**: GGUF con llama.cpp y derivados compatibles; la model card menciona endpoints_compatible y libreria gguf; no se detallan vLLM, TGI ni Ollama en la informacion disponible.
- **Latencia y throughput**: 86,9-90,1 tok/s batch=1 en RTX 5090; 116-218 ms TTFT en cache; 168-179 tok/s con MTP v1; 55-73 tok/s en portatil de 12 GB con la variante 128E.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-PTQ1_0-MoTE (este) | 39,4B totales / 3B activos | 1M+ | 0,7377 en AitherBench 345; 86,9-90,1 tok/s RTX 5090 | Apache-2.0 | Hugging Face (GGUF) |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 39,4B totales / 3B activos | 1M+ | 0,8894 en AitherBench 65; 128-145 tok/s RTX 5090 | Apache-2.0 | Hugging Face (GGUF) |
| AitherZeal-35B-v2-128E-PTQ1_0-MoTE | 39,4B totales / 3B activos (128 expertos) | no disponible | 66,7% (228/345) en AitherBench; 55-73 tok/s portatil 12 GB | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza rendimiento multilingue.
- La cuantizacion ternaria PTQ1_0 (1,75 bpw) introduce perdida de precision frente al modelo base; el rendimiento en tareas ajenas a AitherBench no esta verificado.
- Los benchmarks reportados (AitherBench, OCR, contexto largo) proceden del autor y no de evaluaciones independientes.
- El modelo puede alucinar en tareas de razonamiento abierto; no se han publicado tasas de alucinacion.
- La variante 128E pierde aproximadamente 7 puntos porcentuales respecto al modelo completo en AitherBench (66,7% frente a 73,8%).
- Los Per-Layer Embeddings requieren 13,11 GiB de RAM del host adicionales a la VRAM, lo que debe considerarse en despliegues con memoria limitada.
- El contexto de 1M tokens consume 4,805 GiB de KV en tq2; contextos menores reducen este requisito pero no se detallan cifras.
- Aunque la licencia es Apache-2.0, el modelo base Qwen/Qwen4-35B-A3B impone sus propios terminos que deben revisarse antes de uso comercial.
- La decodificacion especulativa MTP requiere cargar cabezas adicionales (236-252 MiB) y solo se ha verificado paridad greedy hasta 16K de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Modelo frontier AitherApex-552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- AitherBits-4B-v2-PTQ1_0: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- Aitherium pool: https://aitherium.com/pool
- Repositorio aitherkvcache (GHA #49525330899): https://github.com/Aitherium/aitherkvcache/actions/runs/49525330899
- Paper referenciado (arxiv:2504.11651): https://arxiv.org/abs/2504.11651
