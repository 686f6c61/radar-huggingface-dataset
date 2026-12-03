# Animateus/gemma-3-1b-pt-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-GGUF` es una cuantización en formato GGUF del checkpoint base preentrenado `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de una versión oficial de Google, sino de una conversión comunitaria pensada para su uso con llama.cpp en máquinas con poca memoria. El modelo conserva la arquitectura y el tokenizador originales de Gemma 3 y solo modifica la representación numérica de los pesos.

Se distribuye en una única cuantización Q6_K construida con una matriz de importancia (imatrix) calculada a partir de unos 250 KB de texto en inglés, polaco y alemán (artículos aleatorios de Wikipedia y extractos de novelas de dominio público). El resultado es un fichero de 1,01 GB que ocupa aproximadamente 1,3 GB de memoria en ejecución, lo que lo sitúa en el rango de equipos de consumo e incluso portátiles Apple Silicon.

Es relevante porque ofrece una vía de bajo coste para ejecutar localmente un modelo Gemma 3 de aproximadamente 1.000 millones de parámetros en tareas de continuación de texto, sin necesidad de GPU dedicada. Al ser un checkpoint base y no instruction-tuned, su uso previsto es la continuación de texto en bruto, no el diálogo con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), sin cambios respecto al modelo base |
| Parametros totales | 999.885.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (unica disponible en el repo) |
| Idiomas soportados | no disponibles oficialmente; la imatrix se construyo con ingles, polaco y aleman |
| Licencia | Gemma Terms of Use (uso sujeto a la Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (fichero `gemma-3-1b-pt.Q6_K.gguf`, 1,01 GB; `imatrix.gguf`, 1,5 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 1.000 millones de parametros en su version preentrenada (no instruction-tuned). Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Google, que no se incluye en la informacion disponible.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: los pesos se convirtieron de `google/gemma-3-1b-pt` a GGUF en bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp) y despues se cuantizaron a Q6_K con `llama-quantize` (build b10210), usando una matriz de importancia generada con `llama-imatrix` a partir de unos 250 KB de texto en ingles, polaco y aleman. No se realizo ninguna otra modificacion: arquitectura y tokenizador son identicos al original. El repositorio incluye la imatrix para que el fichero Q6_K pueda reconstruirse a partir de una conversion bf16.

## Capacidades

- Generacion y continuacion de texto en bruto (modelo base, no instruction-tuned).
- Razonamiento y conocimiento general heredados del preentrenamiento de Gemma 3.
- Capacidad multilingue parcial: la imatrix se construyo con ingles, polaco y aleman, y el autor reporta mejor rendimiento en ingles que en el resto de idiomas.
- No soporta de forma nativa tool calling ni function calling (no es instruction-tuned).
- No esta disenado para agentes ni razonamiento multi-paso con formato de chat.
- No incluye modo thinking, vision ni audio en esta publicacion.

## Casos de uso

- Continuacion de texto local en equipos con poca memoria: con 1,3 GB en ejecucion, el modelo puede generar continuaciones de prompts en portatiles Apple Silicon o equipos sin GPU dedicada, usando `llama-cli` o `llama-server`.
- Prototipado rapido de pipelines de generacion: sirve como modelo de referencia para validar integraciones con llama.cpp antes de escalar a modelos mayores.
- Generacion de texto en entornos embebidos o de borde: su huella de memoria reducida permite desplegarlo en dispositivos con recursos limitados.
- Filtrado y autocompletado de texto: al ser un modelo base, puede usarse para completar frases o parrafos en herramientas de escritura asistida.
- Experimentacion academica con cuantizacion: el repositorio incluye la imatrix y las instrucciones para reconstruir el fichero, lo que facilita reproducir el proceso y comparar cuantizaciones.
- Benchmarking de continuacion de texto multilingue: el autor proporciona una comparacion con `gemma-4-E2B` Q6_K en 18 idiomas, util como referencia para evaluaciones propias.
- Base para fine-tuning posterior: al conservar arquitectura y tokenizador originales, puede servir como punto de partida para ajustes especificos antes de cuantizar de nuevo.

## Benchmarks y rendimiento

El autor publica una comparacion en una tarea de continuacion de texto (21 textos en 18 idiomas, 9.367 posiciones, decodificacion greedy) frente a una build Q6_K de `google/gemma-4-E2B` construida de la misma forma:

| Metrica | gemma-4-E2B Q6_K | gemma-3-1b-pt Q6_K |
|---|---|---|
| Caracteres predichos correctamente por posicion | 1,85 | 1,62 |
| Solo ingles | 2,36 | 2,26 |
| Tiempo mediano por continuacion (Apple M5 Pro) | 139 ms | 79 ms |
| Memoria en uso | 4,0 GB | 1,3 GB |

El autor indica que el modelo se acerca a E2B en ingles y pierde mas en otros idiomas, especialmente en hungaro, polaco y checo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB en uso con la cuantizacion Q6_K.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple Silicon (medido en un M5 Pro).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria libre; tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension cualquier frontend compatible con GGUF (por ejemplo, Ollama si se importa el fichero).
- Latencia y throughput estimados: 79 ms medianos por continuacion en Apple M5 Pro segun el autor; no hay datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-GGUF` (esta ficha) | ~1.000 M | no disponible | 1,62 caracteres correctos/posicion; 79 ms/continuacion en M5 Pro | Gemma Terms of Use | GGUF en Hugging Face |
| `google/gemma-4-E2B` Q6_K (referencia del autor) | no disponible | no disponible | 1,85 caracteres correctos/posicion; 139 ms/continuacion en M5 Pro | Gemma Terms of Use | GGUF |
| `google/gemma-3-1b-pt` (original) | ~1.000 M | no disponible | no disponible | Gemma Terms of Use | Safetensors en Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni para seguir instrucciones; hay que alimentarlo con texto en bruto para continuar.
- Riesgo de alucinacion y de generar contenido incoherente o sesgado, inherente a los modelos de lenguaje preentrenados de este tamano.
- Rendimiento multilingue desigual: el autor reporta perdidas notables en hungaro, polaco y checo frente a modelos mayores.
- No se dispone de informacion sobre la longitud de contexto soportada en esta publicacion.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y una politica de usos prohibidos (Gemma Prohibited Use Policy); es necesario revisar ambas antes de desplegar en produccion.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- La cuantizacion Q6_K modifica los pesos originales; puede introducir degradaciones frente al modelo en bf16, especialmente en tareas sensibles a la precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
