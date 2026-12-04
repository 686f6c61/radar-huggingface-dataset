# CodeImageGen/CIG-27B-PR

## Resumen

CIG-27B-PR (publicado en la model card como Pictor-27B-ablation-PR) es un modelo de generacion de imagenes basado en codigo, desarrollado por CodeImageGen. No es un modelo de difusion: dado un prompt textual, escribe un programa JavaScript que, renderizado en un Chrome headless, produce la imagen final. El modelo parte de Qwen/Qwen3.8-27B y se entrena con SFT seguido de GRPO, empleando una recompensa PR (program-only) en la que el juez evalua unicamente el programa generado, sin ver la imagen renderizada.

Se trata de una ablacion de comparacion del paper "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434), no del modelo principal publicado (Pictor-27B). Su interes es metodologico: permite aislar el efecto de la recompensa PR frente a otras variantes (IR, avgR). Cuenta con 26.895.998.464 parametros, se distribuye en safetensors y fp16 con pesos fusionados, y su licencia es Apache-2.0.

La relevancia actual radica en el enfoque de generacion visual via codigo ejecutable, que ofrece control programatico y verificabilidad frente a los modelos de difusion clasicos, aunque con las limitaciones propias de un modelo de ablacion y de un pipeline que depende de un renderizador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, familia qwen3_5_text); no disponible el detalle exacto de capas |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye `model-mtp.safetensors` opcional para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.8-27B, un transformer de 26,9 mil millones de parametros. El entrenamiento consta de dos fases: primero SFT (supervised fine-tuning) y despues GRPO (Group Relative Policy Optimization) hasta el paso 250, con una recompensa PR en la que el juez ve solo el programa JavaScript generado y no la imagen resultante. Los pesos se publican en fp16 y fusionados (merged weights).

La innovacion principal no esta en la arquitectura del lenguaje, sino en el paradigma: la salida del modelo es codigo JavaScript que se ejecuta en un Chrome headless para renderizar la imagen. Se incluye una cabeza MTP (multi-token prediction) opcional para decodificacion especulativa. El dataset de entrenamiento asociado es Pictor-SFT-35k, aunque la model card no detalla su composicion ni el numero de tokens.

## Capacidades

- Generacion de imagenes mediante codigo: produce programas JavaScript a partir de prompts textuales, renderizados en Chrome headless.
- Generacion de codigo JavaScript orientada a dibujo y composicion visual.
- Generacion de texto conversacional (heredada del modelo base Qwen).
- Decodificacion especulativa opcional mediante la cabeza MTP incluida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Generacion programatica de ilustraciones: el modelo escribe JavaScript que dibuja la escena pedida, lo que permite versionar y auditar el codigo generado frente a una imagen opaca de difusion.
- Prototipado de assets para desarrollo web: al producir codigo ejecutable, el resultado puede integrarse directamente en un canvas o SVG de una aplicacion.
- Investigacion en recompensas para RL: al ser una ablacion con recompensa PR, sirve para estudiar como afecta la evaluacion solo del programa al resultado visual, comparandolo con las variantes IR y avgR.
- Reproducibilidad de experimentos: su publicacion junto al resto de la familia Pictor permite replicar las comparaciones del paper con pesos abiertos.
- Generacion de diagramas y graficos simples: prompts que describen formas geometricas o composiciones se traducen a codigo de dibujo deterministico.
- Evaluacion de pipelines code-to-image: util como baseline para medir la calidad del renderizado en Chrome headless y el impacto de la decodificacion especulativa con MTP.

## Benchmarks y rendimiento

| Benchmark | Metrica | CIG-27B-PR |
|---|---|---|
| GenEval2 | GM | 47.0 |
| GenEval2 | AM | 76.4 |

No se han publicado en la informacion disponible resultados comparativos con otras variantes ni con modelos de difusion de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 54 GB solo para pesos (26,9 mil millones de parametros), mas overhead de activaciones y cache KV.
- Cuantizacion: no se documentan pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors.
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; con cuantizacion a 8 bits podria intentarse en GPUs de 48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en fp16; requeriria cuantizacion agresiva no publicada.
- Despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Dependencia adicional: el pipeline requiere un renderizador Chrome headless y el repositorio de entorno (anunciado como "coming soon").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-27B-PR | 26,9 mil millones | no disponible | Code-based image generation (ablacion PR) | Apache-2.0 | Hugging Face |
| Pictor-27B | no disponible | no disponible | Code-based image generation (modelo principal) | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-IR | no disponible | no disponible | Code-based image generation (ablacion IR) | Apache-2.0 | Hugging Face |
| Pictor-27B-ablation-avgR | no disponible | no disponible | Code-based image generation (ablacion avgR) | Apache-2.0 | Hugging Face |
| Pictor-9B | no disponible | no disponible | Code-based image generation (variante pequena) | Apache-2.0 | Hugging Face |

Los datos de parametros y contexto de las variantes Pictor no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de ablacion de comparacion, no el modelo principal del paper; no se recomienda como modelo de produccion.
- La calidad de la imagen depende del renderizador Chrome headless y del entorno de ejecucion, cuyo repositorio aun no esta publicado.
- No se documentan sesgos conocidos; al derivar de Qwen3.8-27B, podria heredar sesgos del modelo base y de los datos de SFT.
- Riesgo de alucinacion en el codigo generado: programas JavaScript invalidos o que no renderizan la escena pedida.
- No se especifican idiomas soportados ni longitud de contexto; el comportamiento multilingue es incierto.
- Requiere recursos considerables (aproximadamente 54 GB en fp16) y no hay pesos cuantizados publicados.
- La licencia Apache-2.0 permite uso comercial, pero el pipeline completo depende de componentes externos (Chrome headless) con sus propias condiciones.
- No hay datos de benchmarks mas alla de GenEval2 (GM 47.0, AM 76.4), sin comparaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-27B-PR
- Modelo principal Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Pictor-27B-SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
