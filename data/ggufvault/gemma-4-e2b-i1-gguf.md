# ggufvault/gemma-4-E2B-i1-GGUF

## Resumen

`ggufvault/gemma-4-E2B-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo multimodal `google/gemma-4-E2B`, generadas por el usuario ggufvault con llama.cpp y calibración iMatrix (perfil `sota_protect`, corpus de referencia `bartowski_v6`). El modelo base pertenece a la familia Gemma 4 de Google y emplea la arquitectura `Gemma4ForConditionalGeneration`, con capacidad de entrada imagen-texto (pipeline `image-text-to-text`, etiqueta `any-to-any`) y alrededor de 4.647 millones de parámetros según los metadatos del Hub (la model card indica 5,12B).

El interés de esta publicación radica en que ofrece variantes de cuantización no lineal de 3 y 4 bits (IQ4_NL, IQ4_XS, IQ3_M) en ficheros de entre 3,80 y 4,03 GB, pensadas para ejecutar un modelo multimodal de tamaño medio en GPU de consumo o en portátiles con poca VRAM, usando llama.cpp, Ollama, LM Studio o Jan. La licencia declarada es Apache 2.0 y el repositorio ocupa 11,8 GB en total, incluyendo los distintos ficheros de cuantización.

La ficha se centra en las cuantizaciones publicadas en este repositorio; los datos de entrenamiento, contexto nativo, idiomas y benchmarks del modelo base no están documentados en la información disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (multimodal imagen-texto, transformer) |
| Parametros totales | 4.647.450.147 según metadatos del Hub; la model card indica 5,12B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de configuración usan `num_ctx 8192` / `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); los K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj` |
| Tamano del repositorio | 11,8 GB |
| Tamano de ficheros | IQ4_NL 4,03 GB (~4,50 bpw); IQ4_XS 3,98 GB (~4,25 bpw); IQ3_M 3,80 GB (~3,66 bpw) |
| RAM/VRAM minima indicada | ~4,9 GB (IQ4_NL, IQ4_XS); ~4,6 GB (IQ3_M) |
| Ajustes de generacion por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Tokens de parada | `<turn|>`, `<eos>` |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de la familia Gemma 4 con arquitectura `Gemma4ForConditionalGeneration`, es decir, un transformer condicionado por entradas de imagen y texto (pipeline `image-text-to-text`, con etiqueta `any-to-any`). No se dispone en la información proporcionada de detalles sobre número de capas, dimensión de atención, mecanismo de atención, número de tokens de entrenamiento, composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que sí documenta este repositorio es el proceso de cuantización. Las cuantizaciones se generaron con llama.cpp mediante iMatrix, un método de calibración ponderada por importancia que protege determinados tensores (`sota_protect`) frente a la pérdida de precisión en cuantizaciones bajas. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración indicados son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración. El autor afirma que IQ4_NL supera a Q4_K_S con un tamaño similar y que IQ3_M supera a Q3_K_M gracias a esta calibración por importancia; no se aportan mediciones que respalden esas afirmaciones.

## Capacidades

- Generación de texto y conversación multi-turno con el formato de turnos de Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`, con `<turn|>` y `<eos>` como tokens de parada).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), mediante el proyector multimodal `mmproj` que carga llama.cpp (`--mmproj-auto`).
- Soporte de tool calling / function calling nativo al ejecutar `llama-server` con `--jinja`, según los ejemplos de la model card.
- Compatibilidad con endpoints OpenAI (`/v1`), lo que permite integrarlo en Open WebUI, LM Studio y clientes compatibles.
- Capacidad de seguir cadenas de razonamiento y resolver problemas de matemáticas y código, inferida del corpus de calibración (gsm8k, instrucciones de código Python); no hay evaluación publicada que lo confirme.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de razonamiento extendido, audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Asistente visual local en portátil: con IQ4_XS (3,98 GB, ~4,9 GB de VRAM/RAM) se puede ejecutar un modelo imagen-texto en una GPU de consumo de 6-8 GB mediante llama.cpp u Ollama, útil para descripción de imágenes, extracción de texto de capturas o preguntas sobre diagramas sin enviar datos a la nube.
- Atención al cliente con soporte de imágenes: el modelo acepta entradas de imagen y texto y permite conversaciones multi-turno; con tool calling activado (`--jinja`) puede consultar sistemas internos (estado de pedidos, tickets) y responder con contexto visual del cliente.
- Automatización de documentación técnica: extraer información de capturas de pantalla, diagramas de arquitectura o figuras de papers y generar resúmenes estructurados, aprovechando el formato de turnos y los tokens de parada documentados.
- Generación y revisión de código asistida por capturas: a partir de una imagen de un error de consola o de un fragmento de código, el modelo puede explicar el fallo y proponer una corrección; el corpus de calibración incluye instrucciones de código Python, aunque no hay benchmarks que midan su rendimiento real en esta tarea.
- Despliegue en entornos con VRAM limitada: la variante IQ3_M (3,80 GB, ~4,6 GB de VRAM/RAM) permite ejecutar el modelo en equipos con 6 GB de VRAM o en CPU con RAM suficiente, a costa de mayor pérdida de precisión que las variantes de 4 bits.
- Integración en pipelines con API compatible con OpenAI: levantando `llama-server` con `--jinja` y conectando Open WebUI o cualquier cliente OpenAI, se puede usar el modelo como backend local para prototipos de agentes con visión sin coste de API.
- Clasificación y anotación de imágenes a escala moderada: mediante procesamiento por lotes con llama.cpp o un servidor local, aplicar el modelo a tareas de etiquetado o moderación de contenido visual en conjuntos pequeños o medianos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo afirma cualitativamente que IQ4_NL supera a Q4_K_S y que IQ3_M supera a Q3_K_M, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM/RAM mínima indicada por el autor: ~4,9 GB para IQ4_NL e IQ4_XS; ~4,6 GB para IQ3_M. Son cifras de pesos más overhead mínimo; con contexto de 8192 tokens y el proyector multimodal la memoria real será mayor.
- GPU de consumo: cabe en GPUs con 6 GB o más de VRAM (por ejemplo, RTX 2060 6 GB, RTX 3060 12 GB, RTX 4060 8 GB) usando IQ4_XS o IQ3_M; en GPUs de 8 GB o más hay margen para contexto amplio.
- GPU de datacenter: A100, H100 o L40S no son necesarias para este tamaño; el modelo está pensado para ejecución local, no para servidores de gran escala.
- Despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (Modelfile incluido en la model card), LM Studio, Jan, Open WebUI y llama-swap. El ejemplo oficial es `llama-mtmd-cli -hf ggufvault/gemma-4-E2B-i1-GGUF:IQ4_XS --mmproj-auto -ngl 99`.
- Descarga: `hf download ggufvault/gemma-4-E2B-i1-GGUF --include "gemma-4-E2B.i1-IQ4_XS.gguf" --local-dir ./`. Si el fichero está dividido en shards, se pasa solo el `00001` y llama.cpp carga el resto.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E2B (i1-GGUF, este repo) | ~4,65B (metadatos) / 5,12B (model card) | no disponible | imagen-texto | apache-2.0 | GGUF en Hugging Face; K-quants en `ggufvault/gemma-4-E2B-GGUF` |
| google/gemma-4-E2B (base) | ~4,65B / 5,12B | no disponible | imagen-texto | apache-2.0 | Pesos originales en Hugging Face |
| gemma-4-E2B-GGUF (K-quants de ggufvault) | igual que el base | no disponible | imagen-texto | apache-2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de otros fabricantes (por ejemplo, modelos multimodales pequeños de 2-5B) para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real de las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants o al modelo original no está medido en la información disponible; las afirmaciones del autor sobre superioridad frente a Q4_K_S y Q3_K_M son cualitativas.
- Las cuantizaciones de 3 y 4 bits introducen pérdida de precisión, especialmente en tareas sensibles como matemáticas, código o lectura fina de imágenes; IQ3_M es la más agresiva (~3,66 bpw).
- Discrepancia en el número de parámetros: los metadatos del Hub indican 4.647.450.147 y la model card indica 5,12B; conviene verificar el tamaño real antes de planificar memoria.
- No se documentan idiomas soportados; no se puede asumir buen rendimiento en castellano sin evaluarlo.
- No se documenta la longitud de contexto nativa del modelo base; los ejemplos usan 8192 tokens, pero no se confirma que sea el máximo.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la cuantización y por la ausencia de evaluaciones de fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al repositorio de cuantización; conviene verificar los términos del modelo base `google/gemma-4-E2B` antes de desplegarlo en producción.
- El repositorio tiene 0 likes y unas 2029 descargas en el momento de la ficha; es una publicación reciente (creada el 14 de diciembre de 2026) sin validación comunitaria extensa.
- El proyector multimodal (`mmproj`) debe cargarse junto con los pesos; ejecutar solo el GGUF de texto no habilita la visión.
- La calibración se hizo con un corpus mayoritariamente en inglés (OpenHermes, gsm8k, instrucciones de código); el comportamiento en otros idiomas puede degradarse más que en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF/resolve/main/gemma-4-E2B.i1-IQ3_M.gguf
