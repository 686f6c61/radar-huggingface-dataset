# EctoSpace/Qwen3.5-9B-EctoQuant

## Resumen

Qwen3.5-9B-EctoQuant es una version cuantizada a 4 bits del modelo Qwen/Qwen3.5-9B, publicada por el usuario EctoSpace bajo licencia Apache 2.0. El archivo principal ocupa 4,67 GiB y almacena los pesos a una media de 4,46 bits por peso, lo que reduce el modelo original de 17,98 GiB en BF16 a un tamano apto para GPU de 8 a 16 GB de VRAM y para Macs con 16 GB de memoria unificada. La cuantizacion utiliza el formato propietario EctoQuant, con rotaciones previas al redondeo (signos aleatorios, Hadamard por bloques y una placa de Givens en dos etapas a angulo cero) y GPTQ rotado para los pesos de atencion y DeltaNet.

El modelo base Qwen3.5-9B emplea una arquitectura hibrida de tres capas Gated DeltaNet seguidas de una capa de atencion completa con compuerta, repetida a lo largo de la red, con una longitud de contexto de 32.768 tokens. La segunda compilacion (2026-12-19) recuantizo con GPTQ los 104 lineales de atencion y DeltaNet, lo que redujo la brecha de perplejidad frente a BF16 de +10,5% a +3,9% y mejoro HumanEval y GSM8K en 5 y 6,5 puntos respectivamente. El modelo esta pensado para inferencia local en GPUs RTX 50, GPUs de 8-16 GB y Apple silicon, con runners CUDA y Metal propios que exponen APIs compatibles con OpenAI y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 3 capas Gated DeltaNet + 1 capa de atencion completa con compuerta, repetido |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4,46 bits por peso de media; MLP 4-bit (grupos de 128), atencion y DeltaNet 3-bit/4-bit (grupos de 128), cabeza de salida 4-bit, embeddings 8-bit por fila |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | EctoQuant (.ecqf), archivo unico de 4,67 GiB con hashes SHA-256 por tensor |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B comparte la arquitectura de texto de Qwen3.8-27B: una repeticion de tres capas Gated DeltaNet (atencion lineal con estado recurrente) seguidas de una capa de atencion completa con compuerta. Esta combinacion reduce el coste de atencion a contexto largo manteniendo la capacidad de recuperacion de la atencion completa. La cuantizacion EctoQuant aplica rotaciones antes del redondeo para evitar valores atipicos: signos aleatorios, Hadamard por bloques y una placa de Givens de dos etapas con strides 64 y 1 en bloques de 4 dimensiones, a angulo cero. El runner rota el vector de entrada en lugar de los pesos.

La segunda compilacion recuantizo los 104 lineales de atencion y DeltaNet con GPTQ rotado a partir de los pesos BF16 originales (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), con calibracion de 64 ventanas de WikiText-2 y 32 ventanas de codigo Python de la biblioteca estandar (384 tokens cada una). El resto de tensores se copiaron byte a byte. Cada capa supero una puerta de conversion con coseno de salida por bloque de 0,990 o superior y error relativo de 0,14 o inferior. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (thinking mode), con parametros de muestreo recomendados de temperature 1.0, top_p 0.95 y top_k 20.
- Generacion de codigo: la model card reporta respuestas correctas a prompts de codigo, JSON estricto y explicaciones breves en decodificacion greedy.
- Razonamiento matematico: se reportan mejoras de 6,5 puntos en GSM8K tras la recuantizacion con GPTQ.
- Soporte de APIs compatibles con OpenAI y Ollama mediante los runners CUDA y Metal del proyecto EctoQuant.
- Carga de cartuchos (cartridges) para modificar pesos en tiempo de carga mediante placas de Givens.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo de 4,67 GiB cabe en GPUs de 8 a 16 GB y en Macs de 16 GB, lo que permite ejecutar un modelo de 9B en hardware de sobremesa sin cuantizacion adicional.
- Servidor local compatible con OpenAI: el runner CUDA expone una API compatible con OpenAI y Ollama, lo que permite sustituir llamadas a la nube por inferencia local en aplicaciones existentes.
- Generacion de codigo asistida en el editor: el modelo produce respuestas correctas a prompts de codigo y JSON estricto en decodificacion greedy, adecuado para autocompletado y generacion de funciones en un flujo local.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite analizar documentos extensos o conversaciones multi-turno sin truncar el contexto.
- Razonamiento matematico en entornos educativos o de prototipado: el rendimiento en GSM8K tras la recuantizacion lo hace util para resolver problemas aritmeticos de varios pasos en local.
- Pruebas de cuantizacion y experimentacion: el formato EctoQuant incluye hashes SHA-256 por tensor y un cartucho de identidad que permite verificar la integridad del archivo y probar la carga de cartuchos.
- Despliegue en Apple silicon: el runner Metal ejecuta el mismo archivo en Macs con 16 GB o mas, con 38,3 tokens por segundo en escritura y 266 tokens por segundo en lectura de un prompt de 982 tokens en un M4 Pro de 48 GB.

## Benchmarks y rendimiento

| Metrica | Este archivo | BF16 original |
|---|---|---|
| Tamano | 4,67 GiB | 17,98 GiB (incluye torre de vision) |
| Perplejidad WikiText-2 (primeros 1.024 tokens de test, ventanas de 512) | 9,725 (+8,7%) | 8,944 |
| Memoria GPU con el modelo cargado | 4,71 GiB | No disponible |
| Brecha de perplejidad frente a BF16 (segunda compilacion) | +3,9% | Referencia |
| HumanEval (mejora tras GPTQ) | +5 puntos | Referencia |
| GSM8K (mejora tras GPTQ) | +6,5 puntos | Referencia |

Rendimiento medido en RTX 5080: lectura de prompts a 1.270-1.430 tokens por segundo y escritura a 112-125 tokens por segundo, con unos 6 GiB de memoria GPU a contexto de 32.768 tokens. En M4 Pro de 48 GB: 38,3 tokens por segundo en escritura y 266 tokens por segundo en lectura de un prompt de 982 tokens, con 7,3 GiB residentes a contexto de 32.768 tokens (primera compilacion).

## Requisitos de hardware

- VRAM estimada: 4,71 GiB con el modelo cargado; unos 6 GiB en GPU a contexto de 32.768 tokens en RTX 5080.
- GPU recomendadas: NVIDIA RTX 50 series (runner CUDA probado en RTX 5080); GPUs de 8 a 16 GB de VRAM segun la model card.
- Cabe en GPU de consumo: si, en GPUs de 8 a 16 GB; tambien en Apple silicon con 16 GB o mas (7,3 GiB residentes en M4 Pro de 48 GB a contexto de 32.768).
- Opciones de despliegue: runners CUDA y Metal del proyecto EctoQuant (chat, servidor con API compatible con OpenAI y Ollama, carga de cartuchos). No se documenta soporte para vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 112-125 tokens por segundo en escritura y 1.270-1.430 tokens por segundo en lectura en RTX 5080; 38,3 tokens por segundo en escritura en M4 Pro de 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-EctoQuant | 9B | 32.768 | 4,46 bits/peso (EctoQuant) | Apache 2.0 | Hugging Face, runner EctoQuant |
| Qwen/Qwen3.5-9B (BF16) | 9B | 32.768 | BF16 (17,98 GiB) | Apache 2.0 | Hugging Face |
| Baselines GGUF de unsloth (Qwen3.5-9B) | 9B | 32.768 | GGUF (llama.cpp) | Apache 2.0 | Hugging Face, llama.cpp |

La model card compara el archivo frente a los GGUF de unsloth ejecutados en llama.cpp (build 12359) sobre el split de test completo de WikiText-2 (289.618 token ids, 567 ventanas de 512), con intervalos del 95% por bootstrap pareado sobre ventanas, pero no se proporcionan los valores numericos de esa comparacion en la informacion disponible.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La perplejidad en WikiText-2 empeora un 8,7% frente a BF16 en la primera compilacion y un 3,9% en la segunda, lo que implica una perdida de calidad medible.
- El codigo fuente de HS-OS v3, usado para construir el archivo, no esta publicado: el archivo se puede verificar y ejecutar desde el repositorio de GitHub, pero no reconstruir.
- `provenance.hf_revision` es `null` en el manifiesto porque la conversion original no registro el hash del commit base.
- Los hashes SHA-256 prueban que el archivo esta intacto, no quien lo publico.
- El modelo base no incluye `generation_config.json`; los valores de muestreo estan fijados por la cuantizacion.
- El archivo no incluye la torre de vision del modelo original (17,98 GiB frente a 4,67 GiB), por lo que no hay capacidades de vision.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face, sin validacion de la comunidad.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EctoSpace/Qwen3.5-9B-EctoQuant
- Repositorio GitHub del formato y los runners: https://github.com/EctoSpace/EctoQuant
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
