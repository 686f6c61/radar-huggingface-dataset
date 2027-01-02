# ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo `p-e-w/gpt-oss-20b-heretic-ara-v3`, una variante "heretic" (abliterated o decensored) del `openai/gpt-oss-20b`. Lo publica el usuario `ggufvault` y ofrece ficheros estáticos en K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp para su uso local en Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

La arquitectura declarada es `GptOssForCausalLM` (`gpt_oss`) con una ventana de contexto máxima de 131.072 tokens y plantilla de chat Harmony de OpenAI. El metadato del Hub indica 20.914.757.184 parámetros de pesos completos, aunque la model card del repositorio cuantizado indica 1,80B de parámetros (dato inconsistente y a verificar).

Su relevancia práctica es doble: por un lado, la familia GPT-OSS de OpenAI es una referencia en modelos abiertos con licencia Apache 2.0; por otro, esta variante abliterated reduce drásticamente los rechazos declarados (3/100 frente a 98/100 del original) con una divergencia KL de 0,0554 respecto al modelo base, lo que interesa a quienes necesitan modelos sin filtros para investigación de alineamiento o despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `GptOssForCausalLM` (familia `gpt_oss`) |
| Parametros totales | 20.914.757.184 segun metadatos del Hub (la model card declara 1,80B; dato inconsistente) |
| Parametros activos | no disponible (no se confirma si es MoE en la informacion proporcionada) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es `p-e-w/gpt-oss-20b-heretic-ara-v3`, una reduccion de censura ("heretic" / abliterated) del `openai/gpt-oss-20b`. La arquitectura es `GptOssForCausalLM`, con 131.072 tokens de contexto y plantilla de chat Harmony, que admite `reasoning_effort`, herramientas integradas (browser, python) y canales de razonamiento en el prompt. No se detallan en la informacion disponible los datos de entrenamiento originales ni el proceso de abliteracion.

El repositorio actual solo contiene la conversion a GGUF mediante K-Quants estaticos de llama.cpp, calibrada con un corpus híbrido denominado `bartowski_v6` (`Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). Esa mezcla estratificada cubre chat multi-turno, llamada a herramientas, razonamiento matematico de tipo cadena de pensamiento y codigo Python.

## Capacidades

- Generacion de texto conversacional con plantilla Harmony (OpenAI / GPT-OSS).
- Razonamiento con esfuerzo configurable (`reasoning_effort`: medium por defecto).
- Soporte de llamada a funciones y herramientas (`tools` y `builtin_tools`: browser, python).
- Capacidad declarada para uso agentico multi-paso a traves de la plantilla de chat.
- Modo de razonamiento mediante etiquetas think (heredado de la familia GPT-OSS).
- Reduccion drastica de rechazos respecto al original (3/100 frente a 98/100 segun la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de alineamiento y seguridad: la variante abliterated permite medir el efecto de eliminar mecanismos de rechazo sobre evaluaciones de seguridad, comparando contra `openai/gpt-oss-20b` con la misma plantilla Harmony.
- Asistentes locales sin conexion: distribucion en Ollama o LM Studio en un portatil con GPU consumer, usando Q4_K_M/Q5_K_M para reducir huella de memoria.
- Pipelines de generacion de codigo con llamada a herramientas: la plantilla Harmony expone `builtin_tools` (python, browser) y el modelo se integra en flujos donde el agente ejecuta codigo y devuelve resultados.
- Razonamiento de contexto largo: con 131.072 tokens, idoneo para analisis de documentos extensos, informes o bases de codigo completas en una sola pasada.
- Chat conversacional multi-turno en produccion interna: la reduccion de rechazos reduce interrupciones en dominios sensibles (seguridad, medicina, derecho) donde el modelo original se bloquea frecuentemente.
- Evaluacion de cuantizaciones: los cuatro quants publicados permiten medir el impacto de Q8_0, Q6_K, Q5_K_M y Q4_K_M en calidad de salida y latencia sin salir del ecosistema llama.cpp.
- Integracion en vLLM: el repositorio incluye etiquetas de compatibilidad con vLLM y endpoints compatibles, lo que facilita servir el modelo tras una API estilo OpenAI.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantizacion):

| Metrica | Este modelo | Original (`openai/gpt-oss-20b`) |
|---|---|---|
| Divergencia KL | 0.0554 | 0 (por definicion) |
| Rechazos | 3/100 | 98/100 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Las cifras de arriba miden la fidelidad al original y la tasa de rechazos, no la calidad de tareas.

## Requisitos de hardware

- VRAM estimada: segun el tamano del repo (55,3 GB con todos los quants) y los ~20.900 millones de parametros, Q8_0 rondaria ~22 GB, Q6_K ~18-19 GB, Q5_K_M ~15-16 GB y Q4_K_M ~13 GB. Para 131.072 tokens de contexto, la cache KV anade memoria proporcional a la longitud real utilizada.
- GPU recomendadas: A100 80 GB o H100 80 GB para servir Q8_0 con contexto largo; RTX 4090 (24 GB) puede cargar Q8_0 en inferencia corta o Q5_K_M/Q4_K_M con contexto amplio.
- GPUs consumer: cabe en RTX 4090 (24 GB) en todos los quants; en RTX 3090 (24 GB) igual; en GPUs de 16 GB solo Q4_K_M con contexto reducido; en 12 GB seria necesario offload o contextos muy cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos etiquetados), vLLM y transformers con soporte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la model card menciona formato 8-bit y mxfp4 heredados del modelo original; los quants publicados son K-Quants clasicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF` | ~20,9B (metadatos Hub) / 1,80B declarado | 131.072 | Apache 2.0 | GGUF, llama.cpp, Ollama, via vLLM | Version abliterated, K-Quants estaticos |
| `openai/gpt-oss-20b` | 20,9B | 131.072 | Apache 2.0 | Safetensors originales | Modelo oficial sin abliterar, 98/100 rechazos |
| `p-e-w/gpt-oss-20b-heretic-ara-v3` | 20,9B | 131.072 | Apache 2.0 | Safetensors | Base del repo, requeriria conversion propia |
| Otros GPT-OSS 20B abliterated GGUF | no disponible | no disponible | Apache 2.0 (probable) | no disponible | No en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo abliterated: el proceso de reduccion de rechazos puede degradar la utilidad y aumentar salidas inseguras o factualmente incorrectas; la divergencia KL de 0,0554 indica una desviacion mensurable respecto al original.
- Riesgo elevado de alucinacion en temas sensibles al eliminar los mecanismos de rechazo del original.
- La cifra de parametros de la model card (1,80B) contradice al metadato del Hub (20.914.757.184) y al propio sufijo del nombre (`20b`); verificar antes de dimensionar despliegue.
- Idiomas soportados no declarados: no se garantiza calidad en castellano ni en otros idiomas distintos del ingles.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad del contenido generado tras la abliteration; pueden existir restricciones adicionales derivadas de la licencia de uso del modelo original de OpenAI.
- No apta para produccion orientada a usuario final sin mecanismos de moderacion adicionales.
- La model card menciona cuantizaciones 8-bit y mxfp4 heredadas del original, pero este repo solo publica K-Quants; no usar esos formatos desde este repo.
- El repo ocupa 55,3 GB por contener todos los quants; descargar solo el fichero que interese.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF
- Modelo base: https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v3
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Organizacion del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets citados: https://huggingface.co/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
