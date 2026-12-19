# an80x86/gemma-4-E2B-it-tr-GGUF

## Resumen

`gemma-4-E2B-it-tr-GGUF` es una version del modelo Gemma 4 E2B instruct de Google con el vocabulario podado especificamente para turco, publicada por el usuario an80x86. Mantiene intactos los pesos de atencion y MLP del modelo original y unicamente recorta las filas de las tablas de embeddings y de salida correspondientes a tokens practicamente nunca usados en turco, reduciendo el vocabulario de 262.144 a 80.801 tokens y los merges BPE de 514.906 a 204.400.

El resultado es un archivo GGUF cuantizado en Q4_K_M que pasa de 2,88 GiB a 1,70 GiB (un 41% menos) y reduce el uso de RAM en ejecucion en aproximadamente 1,5 GB, manteniendo salidas identicas en texto turco. El modelo esta pensado para despliegue en dispositivo (movil y escritorio) con llama.cpp, en concreto para la aplicacion de contabilidad offline Ulak. Es un caso representativo de una tecnica creciente: la poda de vocabulario como via para reducir el peso en disco y memoria sin reentrenar el transformer.

El modelo base tiene 2.744.074.019 parametros completos y esta distribuido bajo la licencia Gemma. No incluye los encoders de vision ni de audio del modelo original: es un archivo solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, 35 capas; pesos de atencion y MLP sin modificar) |
| Parametros totales | 2.744.074.019 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Turco (tr); otros idiomas codifican por byte fallback pero con peor tokenizacion |
| Licencia | Gemma Terms of Use (con Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 80.801 tokens (original: 262.144) |
| Merges BPE | 204.400 (original: 514.906) |
| Tamano del archivo | 1.822.252.992 bytes (1,70 GiB) |
| SHA-256 | `abd69bc7dbe510066eb90866e580053c5c570fdc11386ecea1626628b2f42fcd` |

## Arquitectura y entrenamiento

El modelo es una poda de vocabulario sobre `google/gemma-4-E2B-it`, no un reentrenamiento. El autor parte de `unsloth/gemma-4-E2B-it-GGUF` (archivo `gemma-4-E2B-it-Q4_K_M.gguf`, SHA-256 `740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8`) y elimina filas de dos tensores: `per_layer_token_embd` (Q5_K, 8960 x 262144, 1.540 MiB, 52,2% del archivo) y `token_embd` (Q4_K, 1536 x 262144, compartido con la capa de salida, 216 MiB, 7,3%). El 59,5% del peso del archivo original crece con el vocabulario; las 35 capas de atencion y MLP suman 1.192 MiB, el 40,5%.

El metodo consta de tres pasos. Primero se construye el conjunto de tokens a conservar tokenizando 2,35 millones de tokens del dominio de la aplicacion (system prompt, gramatica, esquemas de herramientas, datos de entrenamiento y casos de prueba) mas Wikipedia en turco, y se retienen todos los tokens que aparecen. Segundo, se conservan siempre los primeros 1.024 ids (tokens especiales, cuyos ids no cambian), todos los tokens no normalizados (control y bytes) y la clausura de merges: para cada token retenido, las partes de todos los merges BPE que lo producen, no solo la primera ruta, para evitar que un token se fragmente por falta de una pieza intermedia (por ejemplo `▁laptop` -> `▁l` `apt` `op`). Tercero, se reescriben las tablas de tokens, scores, tipos y merges del GGUF; los bloques cuantizados se copian tal cual, sin recuantizar.

## Capacidades

- Generacion de texto conversacional en turco, heredada de Gemma 4 E2B instruct.
- Soporte de tool calling y function calling mediante plantilla Jinja (`--jinja` en llama-server) y gramaticas; el autor valida un agente con 207 frases de prueba.
- Razonamiento multi-paso y uso como agente dentro de la aplicacion Ulak (agente de contabilidad offline).
- Tokenizacion identica al original en el dominio de la aplicacion: 2,35 millones de tokens tokenizados de forma identica.
- Codificacion de otros idiomas por byte fallback, aunque con fragmentacion mucho mayor.
- Sin capacidades de vision ni audio en este archivo (los encoders no estan incluidos).
- Compatible con LoRA: el adaptador `an80x86/ulak-lora` funciona sin cambios porque no toca las tablas de embeddings.

## Casos de uso

- Contabilidad offline en movil: el modelo esta disenado para la aplicacion Ulak, que ejecuta Gemma completamente en el telefono con llama.cpp; la poda reduce la descarga de 2,88 GiB a 1,70 GiB y el RAM en reposo en Android 15 arm64 de 5,55 GB a 4,03 GB, lo que hace viable la inferencia local en dispositivos de 8 GB.
- Asistentes de voz o texto en turco en dispositivo: al mantener la tokenizacion identica en texto turco, se puede sustituir el modelo original en pipelines existentes sin revalidar la calidad de las salidas.
- Clasificacion y extraccion de entidades en turco: el modelo conserva los tokens del dominio de la aplicacion (gramatica, esquemas de herramientas, JSON), lo que permite generar salidas estructuradas con llama-server y gramaticas.
- Agentes de tool calling en turco: con el adaptador LoRA de Ulak y `--jinja`, el modelo ejecuta llamadas a herramientas en un bucle de varios pasos; el autor reporta 207/207 aciertos en el conjunto de prueba del agente en Mac con seed 42.
- Despliegue en entornos con RAM limitada (Raspberry Pi, moviles, contenedores pequenos): la reduccion de 1,52 GB de RAM en reposo permite ejecutar el modelo en dispositivos donde el original no cabe.
- Generacion de texto turco en aplicaciones de escritorio con llama.cpp: el tiempo medio de respuesta en Mac M3 baja de 474 ms a 437 ms con el mismo hardware.
- Prototipado rapido de aplicaciones turcas sin GPU: el archivo Q4_K_M de 1,70 GiB cabe en portatiles con CPU y 8 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas comparativas entre el modelo original y el podado:

| Metrica | Original | Podado |
|---|---|---|
| Tamano del archivo | 2,88 GiB | 1,70 GiB |
| Vocabulario / merges | 262.144 / 514.906 | 80.801 / 204.400 |
| Tokenizacion de textos de la app (2,35 M tokens) | — | identica |
| Wikipedia turca no vista (1,14 M tokens) | — | sin perdida de bytes; 0,14% mas de splits en palabras extranjeras raras |
| Test de agente Ulak (207 frases, Mac, seed 42, con LoRA) | 207/207 | 207/207, todas las salidas identicas caracter a caracter |
| Respuesta media, Mac M3 | 474 ms | 437 ms |
| RAM en reposo (PSS), Android 15 arm64, 8 GB | 5,55 GB | 4,03 GB (-1,52 GB, -27%) |

En el emulador Android el modelo podado obtuvo 206/207; el unico fallo (un argumento vacio) es un accidente de muestreo que tambien aparece con el modelo original. El autor advierte que la velocidad y la memoria absoluta en el emulador no representan un telefono real y que las mediciones en dispositivos fisicos estan pendientes.

## Requisitos de hardware

- VRAM/RAM estimada: 1,70 GiB en disco; unos 4,03 GB de RAM en reposo en Android 15 arm64 (PSS) segun el autor, frente a 5,55 GB del modelo original.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en CPU con llama.cpp.
- Cabe en GPU de consumo: si, al ser un GGUF Q4_K_M de 1,70 GiB; cabe en cualquier GPU con 4 GB o mas de VRAM, aunque el autor no reporta pruebas en GPU.
- Opciones de despliegue: llama.cpp (probado con el commit `4b77dee`, v0.9.0-55), llama-server con `--jinja`, Ollama (via importacion de GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput: respuesta media de 437 ms en Mac M3 con el adaptador LoRA; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `an80x86/gemma-4-E2B-it-tr-GGUF` | 2,744 B | no disponible | Gemma | GGUF Q4_K_M, 1,70 GiB | Vocabulario podado a 80.801 tokens para turco; solo texto |
| `google/gemma-4-E2B-it` | 2,744 B | no disponible | Gemma | safetensors | Modelo base original; vocabulario completo de 262.144 tokens; incluye vision y audio |
| `unsloth/gemma-4-E2B-it-GGUF` | 2,744 B | no disponible | Gemma | GGUF Q4_K_M, 2,88 GiB | Cuantizacion del original sin poda de vocabulario |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo turco: el texto en otros idiomas sigue codificando por byte fallback, pero se fragmenta en muchos mas tokens pequenos de los que el modelo vio en entrenamiento; el rendimiento fuera de turco, letras latinas, digitos y JSON sera peor y mas lento.
- No es un benchmark general de calidad en turco: la equivalencia se verifico sobre los textos y el conjunto de prueba de la aplicacion y sobre la tokenizacion de Wikipedia turca, no sobre tareas generales.
- Los ids de token por encima de 1.024 estan renumerados: los adaptadores LoRA que no tocan las tablas de embeddings (como `an80x86/ulak-lora`) funcionan sin cambios, pero cualquier cosa que dependa de ids de token (listas de logit bias, adaptadores con filas de embedding) debe remapearse.
- Licencia Gemma Terms of Use con Prohibited Use Policy; el archivo es una version modificada de Gemma y se distribuye bajo los mismos terminos.
- Sin vision ni audio: los encoders no forman parte de este archivo.
- Mediciones en emulador Android no representan un telefono real; faltan mediciones en dispositivos fisicos.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recien publicado con validacion limitada al dominio de una aplicacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/an80x86/gemma-4-E2B-it-tr-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GGUF de origen: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Adaptador LoRA de Ulak: https://huggingface.co/an80x86/ulak-lora
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
