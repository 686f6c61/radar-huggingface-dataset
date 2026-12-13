# DanyaVoredom/DanyLLM-0.8B-GGUF

## Resumen

DanyLLM-0.8B-GGUF es una adaptación experimental del modelo Qwen3.5-0.8B, publicada por el desarrollador independiente DanyaVoredom. Se trata de un fine-tune orientado a respuestas en ruso, llamadas estructuradas a herramientas (tool calling) y consultas técnicas sobre Linux y Android. El ajuste se realizó con QLoRA sobre el decodificador de lenguaje durante una época, fusionando después el adaptador en los pesos base y convirtiendo el resultado a GGUF de solo texto.

El modelo conserva la plantilla de chat y el tokenizador originales de Qwen3.5-0.8B, y no requiere ni incluye system prompt. Con 772.845.888 parámetros reales (aproximadamente 0,8B), está pensado para inferencia en CPU con llama.cpp, lo que lo sitúa en la categoría de modelos ultraligeros para despliegues con recursos muy limitados.

Su relevancia actual radica en el enfoque práctico: el autor publica 15 cuantizaciones distintas con métricas de rendimiento medidas en un CPU x86_64 (tokens por segundo y RSS máximo), además de una verificación determinista de llamadas a herramientas en ruso. Es un caso de estudio de fine-tuning pequeño y especializado sobre una base reciente, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B), fine-tune QLoRA del decodificador de lenguaje |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas se ejecutaron con `-c 2048`) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S (IQ3_S, IQ3_M), IQ4_XS, IQ4_NL |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. El autor aplicó un fine-tune con QLoRA únicamente sobre el decodificador de lenguaje, durante una sola época, y fusionó el adaptador resultante en los pesos originales. Posteriormente convirtió el modelo fusionado a GGUF de solo texto, descartando cualquier componente multimodal que pudiera tener la base.

Las cuantizaciones nuevas se generaron a partir del archivo `DanyLLM-F16.gguf` publicado, utilizando una imatrix construida sobre registros rusos de agentes y tool calling. Cada archivo se verificó en un CPU x86_64 con llama.cpp b13104 bajo los parámetros `-ngl 0 -t 2 -c 2048 -b 2048 -ub 512 -ctk q8_0 -ctv q8_0 -fa on --jinja`. Los archivos F16 y Q4_K_M conservan sus bytes originales de la versión v1. No se documenta el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con la plantilla de chat original de Qwen3.5.
- Tool calling estructurado: el autor verifica llamadas exactas con argumentos, incluido el caso `get_temperature` para Moscú y el uso del valor devuelto (17) en la respuesta final.
- Manejo de casos sin llamada a herramienta (missing-call cases) y rechazos, según el conjunto interno de 22 tareas.
- Consultas técnicas sobre Linux y Android, área hacia la que se orientó el fine-tune.
- Funcionamiento sin system prompt: el modelo no lo requiere ni lo incluye.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.
- No se documentan capacidades de visión, audio, modo thinking ni razonamiento multi-paso avanzado.

## Casos de uso

- Asistente de soporte técnico en ruso para Linux y Android: el fine-tune se entrenó específicamente en este dominio, por lo que puede responder dudas de configuración, comandos y diagnóstico con terminología adecuada, desplegado en un servidor ligero con llama-server.
- Agente de tool calling en entornos con CPU: gracias al soporte de llamadas estructuradas y a su tamaño reducido (547 MB en Q4_K_M), puede integrarse en un pipeline que consulte APIs (por ejemplo, meteorología) y componga la respuesta final con el valor devuelto.
- Despliegue en dispositivos de borde o contenedores sin GPU: con un RSS máximo medido de 865-1152 MiB según cuantización, cabe en instancias pequeñas o en una Raspberry Pi de gama alta con llama.cpp.
- Prototipado rápido de chatbots en ruso: la licencia Apache 2.0 y la ausencia de requisito de system prompt simplifican la integración en demos y pruebas de concepto.
- Generación de texto en inglés y ruso para tareas de clasificación o extracción simple, aprovechando la ventana de 2048 tokens usada en las pruebas.
- Evaluación de fine-tunes pequeños sobre bases Qwen3.5: sirve como referencia para comparar el efecto de un ajuste QLoRA de una época en tareas de tool calling multilingüe.

## Benchmarks y rendimiento

El autor publica métricas de inferencia en CPU x86_64 (llama.cpp b13104, `-ngl 0 -t 2`) y una prueba determinista interna de 22 tareas. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | Tokens/s | RSS maximo (MiB) | Smoke test |
|---|---:|---:|---:|---|
| Q8_0 | 834 MB | 9,759 | 1152 | superado |
| Q5_K_M | 595 MB | 10,113 | 933 | superado |
| Q6_K | 647 MB | 12,843 | 979 | superado |
| Q4_0 | 514 MB | 12,721 | 1117 | superado |
| Q3_K_M | 481 MB | 14,163 | 955 | superado |
| IQ4_XS | 521 MB | 6,780 | 865 | superado |
| IQ3_M | 468 MB | 7,671 | 912 | superado |
| Q5_K_S | 578 MB | 12,360 | 917 | superado |
| Q4_K_S | 518 MB | 12,359 | 1109 | superado |
| Q4_1 | 545 MB | 10,720 | 885 | superado |
| Q3_K_L | 511 MB | 7,475 | 857 | superado |
| IQ4_NL | 532 MB | 7,597 | 1058 | superado |
| IQ3_S | 465 MB | 6,996 | 897 | superado |
| F16 | 1,56 GB | 6,725 | 1824 | superado |
| Q4_K_M | 547 MB | 8,677 | 1087 | superado |

Prueba interna de 22 tareas (llamadas exactas, argumentos, casos sin llamada, ruso y rechazos): F16 obtuvo 17/22 y Q4_K_M 16/22. El propio autor advierte que estos conjuntos deterministas pequeños no miden precisión general.

## Requisitos de hardware

- VRAM: no aplica para las pruebas publicadas (inferencia en CPU con `-ngl 0`). Para GPU, el tamaño del archivo marca el mínimo: desde 465 MB (IQ3_S) hasta 1,56 GB (F16).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de memoria libre puede alojar el modelo completo en F16; una RTX 3060 o superior es más que suficiente. Para CPU, basta con 2 GB de RAM.
- Consumer GPU: sí, cabe holgadamente en cualquier GPU de consumo actual, e incluso en iGPU y SBC.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), y por extensión Ollama u otros frontends compatibles con GGUF. Compatible con endpoints.
- Latencia y throughput: medidos en CPU x86_64 con 2 hilos, entre 6,7 y 14,2 tokens/s según cuantización; el pico de RSS oscila entre 857 y 1824 MiB. En GPU el throughput sería sustancialmente mayor, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| DanyLLM-0.8B | 772,8 M | no disponible | ru, en | Apache 2.0 | GGUF |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible en la informacion | multilingue | Apache 2.0 | safetensors y otros |
| Qwen2.5-0.5B-Instruct | ~0,5 B | 32k (según model card oficial) | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | ~1,2 B | 128k (según model card oficial) | multilingue | Llama 3.2 Community License | safetensors, GGUF |

La comparación de rendimiento con alternativas no está disponible: el autor solo publica métricas internas de 22 tareas y no hay benchmarks estándar que permitan situar DanyLLM frente a la base o a otros modelos pequeños.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como tal; el conjunto de evaluación es determinista y pequeño (22 tareas), insuficiente para estimar precisión general.
- Riesgo de alucinación alto por su tamaño (menos de 800 M de parámetros) y por un fine-tune de una sola época; no debe usarse como fuente de verdad en dominios críticos.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Contexto efectivo no documentado; las pruebas se hicieron con 2048 tokens, por lo que no hay garantías más allá de esa ventana.
- Sesgos: no se documenta ninguna evaluación de sesgos; al derivar de Qwen3.5 y de un dataset de agentes en ruso, puede heredar sesgos de ambos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar el archivo `LICENSE` del repositorio.
- Requiere `--jinja` en llama.cpp para usar la plantilla de chat embebida; sin ella, el formato de tool calling puede romperse.
- El repositorio ocupa 9,3 GB por incluir 15 cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanyaVoredom/DanyLLM-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Checksums de los archivos: `SHA256SUMS` dentro del repositorio de Hugging Face
