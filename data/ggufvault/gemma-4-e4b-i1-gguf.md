# ggufvault/gemma-4-E4B-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo multimodal `google/gemma-4-E4B`, publicada por el usuario ggufvault. El modelo base es un modelo de generacion de texto a partir de imagen y texto (`image-text-to-text`, etiquetado tambien como `any-to-any`) con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 7.518.069.290 parametros segun los metadatos del Hub (la model card indica 8.00B). La licencia declarada es Apache 2.0.

La relevancia de este repositorio es practica: ofrece pesos GGUF listos para ejecutar en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo soporte de vision mediante `mmproj`. Las cuantizaciones emplean calibracion iMatrix (`i1`) con un corpus estratificado de chat, tool calling, matematicas y codigo, lo que permite ejecutar un modelo multimodal de ~8B en GPUs de consumo con 7-8 GB de VRAM.

El repositorio ocupa 17.5 GB en total y acumula 3814 descargas. No se dispone de informacion sobre la longitud de contexto nativa del modelo base, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); 8.00B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de configuracion usan `num_ctx 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4.50 bpw), IQ4_XS (~4.25 bpw), IQ3_M (~3.66 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 y se distribuye bajo la clase `Gemma4ForConditionalGeneration`, lo que indica una arquitectura transformer condicional con torre de vision y proyector multimodal (`mmproj`) para tareas de imagen-texto y `any-to-any`. Los detalles concretos de la arquitectura interna (atencion, capas, dimensiones) no se especifican en la informacion disponible.

El proceso de cuantizacion documentado es el siguiente: se parte de `google/gemma-4-E4B` y se generan ficheros GGUF mediante llama.cpp con calibracion iMatrix ponderada (`i1`), usando el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + codigo + CoT). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion son `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). Se aplica una proteccion de tensores (`sota_protect`) para preservar las capas mas sensibles a la cuantizacion. No hay informacion sobre el entrenamiento original del modelo base (tokens, RLHF/DPO, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen y texto (`image-text-to-text`), con soporte de vision a traves del proyector `mmproj`.
- Clasificacion `any-to-any` segun las etiquetas del repositorio.
- Soporte de tool calling / function calling nativo mediante plantilla Jinja (`--jinja` en llama-server).
- Formato de prompt Gemma 4 Turn Format con tokens especiales `<bos>`, `<|turn>`, `<turn|>` y `<eos>`.
- Capacidades multilingues: no disponible.
- No se documentan modos de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imagenes y preguntas en texto para describir, resumir o extraer informacion de capturas, diagramas o documentos escaneados, ejecutandose en una GPU de consumo con el fichero IQ4_XS (5.93 GB).
- Atencion al cliente automatizada: con el formato de turnos Gemma 4 y una ventana configurable (por ejemplo, `num_ctx 8192`), puede gestionar conversaciones multi-turno con system prompt personalizado en llama-server u Ollama.
- Generacion de codigo asistida en local: el corpus de calibracion incluye codigo Python y el modelo admite tool calling, lo que permite integrarlo en editores o pipelines mediante una API compatible con OpenAI (`http://127.0.0.1:8080/v1`).
- Agentes con function calling: el soporte `--jinja` de llama-server habilita tool calling nativo, adecuado para flujos de varios pasos donde el modelo decide que funcion invocar.
- Procesamiento de documentos con OCR ligero: al combinar vision y generacion de texto, puede extraer texto estructurado de imagenes en entornos sin conexion a la nube.
- Despliegue en entornos con recursos limitados: la cuantizacion IQ3_M (5.56 GB, ~6.8 GB de RAM/VRAM) permite ejecutar el modelo en portatiles con GPU de 8 GB o en CPU con suficiente RAM.
- Razonamiento matematico basico: el dataset de calibracion incluye GSM8K, lo que orienta la cuantizacion a preservar capacidades aritmeticas en tareas de cadena de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion: IQ4_NL 6.05 GB de pesos y ~7.3 GB minimos; IQ4_XS 5.93 GB de pesos y ~7.2 GB minimos; IQ3_M 5.56 GB de pesos y ~6.8 GB minimos.
- Cabe en GPU de consumo: si, en GPUs con 8 GB de VRAM o mas (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090). Con IQ3_M puede ajustarse en equipos con 6-7 GB efectivos.
- GPU recomendadas: no se especifican modelos concretos en la informacion; el repo esta orientado a despliegue local en consumer GPU y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (Modelfile incluido), LM Studio, Jan, Open WebUI y llama-swap.
- Parametros de generacion por defecto del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`; la configuracion de ejemplo de Ollama usa `temperature 0.7` y `num_ctx 8192`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-i1-GGUF (este) | ~7.5B-8B | no disponible | Si (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| ggufvault/gemma-4-E4B-GGUF (K-quants) | ~7.5B-8B | no disponible | Si (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B (base) | ~7.5B-8B | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de rendimiento comparado ni de otros modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo de ~8B, debe validarse en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto nativa y los idiomas soportados no se indican; los ejemplos usan `num_ctx 8192`, que puede ser inferior al maximo real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B`.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto a los pesos originales; para tareas sensibles se recomienda IQ4_NL o los K-quants del repositorio hermano.
- El soporte de vision requiere descargar y cargar el fichero `mmproj`; sin el, el modelo funciona solo como texto.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ3_M.gguf
