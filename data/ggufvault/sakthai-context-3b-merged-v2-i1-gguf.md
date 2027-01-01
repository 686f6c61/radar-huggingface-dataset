# ggufvault/sakthai-context-3b-merged-v2-i1-GGUF

## Resumen

`sakthai-context-3b-merged-v2-i1-GGUF` es una recopilación de cuantizaciones GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v2`, publicado por el usuario `ggufvault`. El modelo base es un ajuste de Qwen2.5-3B-Instruct orientado a llamadas a herramientas (tool calling), agentes y conversaciones multi-turno, con una ventana de contexto de 32 768 tokens y 3 085 938 688 parámetros (3,09B).

La relevancia de esta publicación reside en el formato de cuantización: frente a los K-Quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`), que se distribuyen en otro repositorio, aquí se ofrecen variantes no lineales compactas `IQ4_NL`, `IQ4_XS` e `IQ3_M` generadas con iMatrix y con protección de tensores de embedding y salida en `Q8_0`. El resultado son ficheros pensados para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI en hardware de consumo, manteniendo el formato de prompt ChatML y el soporte de tool calling del modelo original.

La licencia Apache 2.0 y el hecho de estar calibrado con un corpus mixto de chat, herramientas, código y razonamiento matemático lo sitúan como una opción práctica para prototipos de agentes en máquinas sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, familia Qwen2.5) |
| Parametros totales | 3 085 938 688 (3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, perfil `sota_protect`, protección Q8_0 de embeddings y salida); el repositorio hermano ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5 (clase `Qwen2ForCausalLM`), con 3 085 938 688 parámetros y una ventana de contexto máxima de 32 768 tokens. La plantilla de chat es ChatML, copiada del modelo base `Nanthasit/sakthai-context-3b-merged-v2`, con 2 506 caracteres y compatible con `--jinja`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo en `generation_config.json` son `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.05`.

La cuantización se realizó con llama.cpp usando iMatrix y un corpus de calibración denominado GGUFVault v6 Hybrid (chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización es `sota_protect` con corpus de referencia `bartowski_v6`. No se indica en la información disponible el procedimiento de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Se menciona la etiqueta `zero-leak` y el origen `house-of-sak`, sin detalle técnico asociado.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Llamada a herramientas y funciones (tool calling / function calling) con salida JSON dentro de etiquetas `<tool_call>`.
- Uso como agente con razonamiento multi-paso, según los resultados del modelo base en BFCL v3 y en el benchmark propio `sakthai-bench-v2`.
- Selección de herramientas y generación de argumentos, incluyendo detección de irrelevancia (casos sin herramientas o con herramientas no pertinentes).
- Razonamiento matemático y resolución de problemas tipo CoT, reforzado en el corpus de calibración con `gsm8k`.
- Generación de código Python, reforzada en la calibración con `python_code_instructions_18k_alpaca`.
- Contexto largo de hasta 32 768 tokens para conversaciones multi-turno y prompts con muchas definiciones de herramientas.
- Compatibilidad con endpoints y runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32 768 tokens de contexto, suficiente para incluir historial, política de la empresa y catálogo de acciones, y su plantilla ChatML con herramientas permite invocar consultas de pedidos o devoluciones.
- Agentes locales en escritorio: al distribuirse en GGUF cuantizado IQ4/IQ3, se puede ejecutar en portátiles con LM Studio u Ollama y actuar como agente que decide qué función invocar sobre ficheros, APIs locales o scripts.
- Automatización de pipelines de CI/CD en el puesto de desarrollo: al soportar function calling, puede resolver tareas de selección de herramientas y generación de argumentos en flujos de automatización de bajo riesgo sin depender de la nube.
- Enrutado de consultas a herramientas en un asistente interno: el 100 % de acierto en la categoría `irrelevance_no_tools` (50/50) del modelo base y el 82,7 % en `irrelevance_tools` lo hacen útil para decidir cuándo NO llamar a una herramienta, evitando invocaciones espurias.
- Generación y revisión de código Python en entornos sin conexión: el modelo está calibrado con instrucciones de código Python y puede asistir en autocompletado, explicación y generación de funciones sencillas en un IDE local integrado vía llama.cpp.
- Prototipado de agentes con muchas herramientas: la selección simple alcanza 94,7 % (142/150) y la paralela 84,0 % (126/150) en el benchmark propio, lo que permite probar arquitecturas de tool calling con 41 herramientas mantenidas fuera de entrenamiento (85,4 % de acierto).
- Tutoría de problemas matemáticos de nivel escolar: el modelo está calibrado con GSM8K y puede resolver problemas verbales de varios pasos en local, con coste cero por token y sin enviar datos a terceros.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base `Nanthasit/sakthai-context-3b-merged-v2` antes de cuantizar, según la model card del repositorio GGUF.

| Benchmark | Descripción | Tamaño | Scorer / subset | Ejecución |
|---|---|---|---|---|
| sakthai-bench-v2 | selección de herramientas, argumentos, irrelevancia, 41 herramientas held-out | 500 | multiset-selection-v2 | 2026-12-18, Kaggle Tesla T4 float16 |
| BFCL v3 | function calling externo (no-live AST + irrelevancia) | 1 240 | AST match | 2026-12-18, Kaggle Tesla T4 float16 |

Desglose de `sakthai-bench-v2`:

| Categoría | Selección | Argumentos |
|---|---|---|
| simple | 142/150 (94,7 %) | 48/150 (32,0 %) |
| parallel | 126/150 (84,0 %) | 51/150 (34,0 %) |
| irrelevance_tools | 124/150 (82,7 %) | — |
| irrelevance_no_tools | 50/50 (100,0 %) | — |
| held-out tools | 35/41 (85,4 %) | — |

Resultados globales citados en la model card: eval-bench 88,4 % y BFCL 93,4 / 70,4. No se han publicado resultados de benchmarks propios de esta cuantización GGUF concreta (las cifras anteriores son las del modelo base en float16).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 5,3 GB repartido entre las tres cuantizaciones; cada fichero individual ronda los 1,4–1,8 GB según variante. Un IQ4_NL o IQ4_XS de 3,09B suele ocupar entre 1,8 y 2,2 GB en memoria en ejecución, y un IQ3_M entre 1,4 y 1,7 GB, más overhead de contexto KV (crece linealmente con los tokens en uso).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para ejecución completamente en GPU con contexto largo; A100, H100 o L4 para despliegues servidos con múltiples usuarios concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en cuantización IQ4 o IQ3 para contexto moderado; para contextos completos de 32K en GPU hace falta más VRAM por la caché KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. vLLM y TGI no se mencionan; el formato GGUF es nativo de llama.cpp y compatible con los frontends anteriores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakthai-context-3b-merged-v2 (este GGUF) | 3,09B | 32 768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Especializado en tool calling y agentes; en inglés; 88,4 % eval-bench y 93,4/70,4 BFCL en el modelo base |
| Qwen2.5-3B-Instruct | 3,09B | 32 768 | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba Cloud; multilingüe (29+ idiomas), contexto de 128K en versiones posteriores de la familia |
| Qwen2.5-3B-Instruct cuantizado estándar (Q4_K_M) | 3,09B | 32 768 | Apache 2.0 | GGUF | Disponible en el repositorio hermano `ggufvault/sakthai-context-3b-merged-v2-GGUF`; cuantización K-Quant clásica |
| Llama-3.2-3B-Instruct | 3,21B | 131 072 | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto y multilingüe; licencia más restrictiva que Apache 2.0 |

## Limitaciones y advertencias

- Idioma: la model card solo declara inglés (`en`), aunque la plantilla ChatML incluye el texto por defecto de Qwen en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Argumentos de tool calling: en `sakthai-bench-v2` la generación de argumentos es baja (32 % en simple, 34 % en paralelo); la selección es muy buena pero la construcción de argumentos necesita validación en producción.
- Alucinación: no hay documentación sobre mitigaciones; como modelo de 3B, la probabilidad de inventar nombres de funciones o argumentos en tool calling es relevante cuando el prompt es ambiguo.
- Sesgos: no disponibles en la información proporcionada; al estar entrenado mayoritariamente en inglés y en corpus de código y matemáticas, puede presentar sesgos propios de esos dominios.
- Cuantización IQ3_M: sacrifica calidad frente a IQ4_XS/IQ4_NL; para uso productivo con tool calling se recomienda IQ4_NL o Q4_K_M del repositorio hermano.
- Licencia: Apache 2.0 permite uso comercial; hay que conservar la atribución y no retirar avisos de copyright. Verificar las obligaciones derivadas del modelo base `Nanthasit/sakthai-context-3b-merged-v2`.
- Contexto largo: los 32 768 tokens son el máximo declarado; el rendimiento real con tool calling en prompts muy largos con muchas herramientas puede degradarse y no está medido en la model card.
- Fecha de referencia: la información está tomada a fecha de 2026-12-29 (última actualización del repositorio); posibles cambios posteriores no están reflejados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Repositorio del autor: https://huggingface.co/ggufvault
- Repositorio de K-Quants estándar: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de benchmark propio: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
