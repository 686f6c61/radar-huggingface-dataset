# GreenBitAI/Ternary-Bonsai-2.5-27B-gbx

## Resumen
Ternary Bonsai 2.5 27B gbx es un empaquetado del modelo Ternary Bonsai 2.5 27B de Prism ML (revisión aa432fd0) preparado por GreenBitAI para su runtime gbx-lm, con los pesos ternarios de 2 bits, la torre de visión y la cabeza de predicción multi-token (draft head) incluidas en el propio repositorio. El modelo combina texto e imagen (pipeline image-text-to-text), pesa unos 8,6 GB en disco y ocupa aproximadamente 10 GB de memoria junto con la cabeza de borrador, lo que permite ejecutar un modelo de 27B en hardware de escritorio con memoria unificada.

El problema que resuelve es el despliegue local de un modelo grande con razonamiento y visión sobre Apple Silicon y NVIDIA DGX Spark sin necesidad de cuantización adicional ni de Python: gbx-lm es un binario autocontenido que sirve una API compatible con OpenAI (además de los protocolos de Codex y Claude Code) en el puerto 11688. La decodificación especulativa mediante la cabeza de predicción multi-token acelera la generación entre un 20 % y un 40 % según el escenario, con verificación completa de cada token propuesto por el propio modelo.

Es relevante porque demuestra que los pesos ternarios de 2 bits permiten llevar un modelo de 27B a una ventana de contexto de 262 144 tokens en equipos de consumo o de borde, manteniendo licencia Apache 2.0 y capacidades de agente de programación (Codex, Claude Code).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (2 bits), torre de visión y cabeza de predicción multi-token (MTP) tipo Qwen3.5; layout `prism_hadamard_qwen35` |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (según configuración de ejemplo de Codex) |
| Tipos de cuantizacion | Pesos ternarios de 2 bits; forma de 1,6 bits aplicada tras la carga en DGX Spark |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y formato gbx-lm; cabeza MTP en `mtp/mtp.safetensors` |

## Arquitectura y entrenamiento
El modelo parte de Ternary Bonsai 2.5 27B de Prism ML, que comparte arquitectura con Bonsai 2 pero con pesos nuevos. Se trata de un transformer de 27 parámetros en formato ternario de 2 bits, acompañado de una torre de visión que permite entrada image-text-to-text y de una cabeza de predicción multi-token (versión v2) que propone varios tokens futuros en cada paso. El checkpoint base emplea el layout `prism_hadamard_qwen35`, lo que sugiere transformaciones Hadamard sobre pesos cuantizados en un esquema derivado de Qwen3.5.

GreenBitAI no reentrena el modelo: reempaqueta los pesos de Prism ML sin cambios (se omiten archivos de runtime propios de Prism, como `runtime/`, `quickstart.py` y `files.json`) y renombra los tensores de la cabeza MTP para que gbx-lm pueda usarlos. Todos los tokens propuestos por la cabeza se verifican con el modelo principal, de modo que la salida final es la del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento: el modelo razona antes de responder (se recomienda fijar `--max-tokens` generoso).
- Comprensión de imágenes: entrada image-text-to-text mediante la torre de visión de Prism ML, con imágenes enviadas como `image_url` en formato `data:` base64 o con `--images`.
- Razonamiento de varios pasos y uso como agente de programación: el servidor implementa `/v1/chat/completions` (OpenAI), `/v1/responses` (Codex) y `/v1/messages` (Claude Code).
- Conversación multi-turno con contexto largo de hasta 262 144 tokens.
- Decodificación especulativa opcional con la cabeza MTP incluida (`GBX_QWEN35_MTP=on`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no se detalla explícitamente en la información disponible; la compatibilidad con protocolos de agentes de código sugiere soporte implícito.

## Casos de uso
- Agente de programación local: configurar Codex (`codex -p gbx`) o Claude Code con el servidor en `http://127.0.0.1:11688/v1` permite trabajar con un modelo de 27B y contexto de 262 144 tokens sin salir de la máquina, útil en entornos con requisitos de privacidad del código.
- Análisis de documentos largos con imágenes: con 262 144 tokens de contexto y torre de visión, el modelo puede resumir informes extensos combinando texto y figuras, por ejemplo documentación técnica con diagramas.
- Asistente local en Apple Silicon: en un Mac Studio con M2 Ultra se obtienen 86 tokens/s con prompts cortos y 62 tokens/s tras un documento de 16 000 tokens, suficiente para uso interactivo de un solo usuario.
- Inferencia en el borde sobre DGX Spark: el modelo cabe en unos 10 GB de memoria y rinde 62/37/58 tokens/s con la cabeza de borrador activa, adecuado para prototipos de IA en dispositivos GB10.
- Generación de código en pipelines internos: la API compatible con OpenAI facilita integrarlo en scripts de revisión o generación de tests sin dependencias de Python en el servidor.
- Chat multimodal de atención interna: consultas sobre capturas de pantalla o fotografías enviadas como base64, gestionadas por la API OpenAI-compatible expuesta a la red local.
- Evaluación comparativa de modelos ternarios: al incluir la cabeza MTP y el checkpoint base sin modificar, sirve para medir el efecto de la decodificación especulativa en pesos de 2 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican cifras de velocidad de decodificación (tokens por segundo, greedy, thinking off, una petición a la vez), medidas el 2026-12-09 con gbx-lm v0.8.10:

| Modelo | Mac Studio (M2 Ultra): corto / tras 16k / respuesta 2 048 | DGX Spark: corto / tras 16k / respuesta 2 048 |
|---|---|---|
| Bonsai 2.5, draft head on | 86 / 62 / 84 | 62 / 37 / 58 |
| Bonsai 2.5, sin draft head | 61 / 52 / 61 | 31 / 26 / 31 |
| Bonsai 2, su draft head on | 84 / 61 / 75 | 61 / 37 / 49 |

## Requisitos de hardware
- Memoria: aproximadamente 10 GB para el modelo y la cabeza de borrador, más la caché de la conversación. El repo ocupa 8,9 GB en disco (8,6 GB según la model card).
- Mac: macOS 15.0 o superior, Apple Silicon arm64 (no hay build para Intel); probado en Mac Studio con M2 Ultra.
- Linux: únicamente NVIDIA DGX Spark (GB10), arm64 con glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y controlador NVIDIA con soporte CUDA 13; el binario incluye las librerías CUDA.
- GPU de consumo: no se documenta soporte en GPUs de escritorio convencionales (RTX 4090, etc.); el soporte Linux se limita a DGX Spark.
- Despliegue: runtime propietario gbx-lm (binario autocontenido, sin Python) que expone API OpenAI, Codex y Claude Code. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la sección anterior; la cabeza de borrador se activa con `GBX_QWEN35_MTP=on`.

## Comparativa con modelos similares

| Modelo | Parametros / formato | Contexto | Rendimiento de decodificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B gbx | 27B, ternario 2 bits, gbx-lm | 262 144 tokens | 86/62/84 t/s (M2 Ultra), 62/37/58 t/s (DGX Spark) con draft head | Apache 2.0 | Hugging Face + gbx-lm |
| Bonsai 2 27B gbx (GreenBitAI) | 27B, ternario, gbx-lm | No disponible | 84/61/75 t/s (M2 Ultra), 61/37/49 t/s (DGX Spark) con draft head | No disponible en la información | Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit (base) | 27B, ternario 2 bits, MLX safetensors | No disponible | No disponible; requiere runtime de Prism ML | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Restricción de plataforma: gbx-lm solo soporta Apple Silicon (macOS ≥ 15.0) y NVIDIA DGX Spark; otras máquinas Linux no están soportadas todavía.
- El modelo razona antes de responder, por lo que un límite bajo de tokens puede truncar la respuesta; en la documentación se recomienda un `--max-tokens` generoso.
- La cuantización ternaria de 2 bits implica una pérdida de precisión frente al modelo original, aunque no se publican benchmarks de calidad que la cuantifiquen.
- Idiomas soportados no documentados; no hay garantía explícita de calidad en castellano.
- Sesgos y riesgo de alucinación no evaluados en la información disponible.
- En DGX Spark el modelo se mantiene en forma de 1,6 bits tras la carga, lo que puede alterar ligeramente el comportamiento respecto a la forma de 2 bits.
- Licencia Apache 2.0 permite uso comercial, pero la cabeza MTP y los pesos base son de Prism ML (atribución "Created using Bonsai by Prism ML").
- El recuento de parámetros (27B) no está verificado; no debe inferirse el tamaño de memoria a partir de él.
- Al usar Claude Code, todas las variables de nombre de modelo deben apuntar a un modelo servido por este servidor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2.5-27B-gbx
- Repositorio del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Repositorio del modelo Bonsai 2 gbx: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2-27B-gbx
- Runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
