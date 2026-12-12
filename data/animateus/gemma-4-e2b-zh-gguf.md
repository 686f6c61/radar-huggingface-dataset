# Animateus/gemma-4-E2B-zh-GGUF

## Resumen

`Animateus/gemma-4-E2B-zh-GGUF` es una adaptacion del checkpoint base `google/gemma-4-E2B` de Google, redistribuida en formato GGUF por el usuario Animateus para su uso con llama.cpp. Se trata de una version con el vocabulario recortado especificamente para chino: de los 262.144 tokens del vocabulario original se conservan 46.636, eliminando las filas correspondientes de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y reasignando los identificadores de token. El resultado es un archivo Q6_K de 1,98 GB frente a los 3,85 GB de la version completa.

El modelo resuelve un problema muy concreto: reducir el peso en disco y en memoria de un modelo de 2.385.478.179 parametros para inferencia en dispositivo (on-device), en este caso para las sugerencias de texto de TypeSeer. Alrededor de la mitad de los parametros de Gemma 4 E2B son tablas con una fila por token, de modo que recortar el vocabulario tiene un impacto directo en el tamano del artefacto.

Es relevante como ejemplo de tecnica de destilacion de vocabulario aplicada a un modelo base pequeno: mantiene la arquitectura y los pesos intactos, pero degrada el rendimiento en idiomas distintos del chino. No es una version oficial de Google y no esta afinado para instrucciones (es un checkpoint base), por lo que se usa para continuacion de texto, no para chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B); no se detalla en la model card |
| Parametros totales | 2.385.478.179 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix); unico archivo publicado |
| Idiomas soportados | Chino (vocabulario recortado para zh); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google aplicandose adicionalmente |
| Formato de pesos | GGUF (llama.cpp, build b11115 para la conversion) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de Gemma 4 E2B mas alla de indicar que es un checkpoint base de Google con 262.144 tokens de vocabulario y que aproximadamente la mitad de sus parametros corresponden a tablas de embeddings con una fila por token. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO; al ser un checkpoint base, se asume entrenamiento de modelado de lenguaje sin ajuste por instrucciones, aunque esto no se confirma explicitamente.

La innovacion tecnica de esta redistribucion es el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que los merges del tokenizer construyan esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes del tokenizer; los ids de token se renumeraron y los ids de tokens especiales se remapearon. El resto de capas y pesos permanece inalterado. La conversion a bf16 se hizo con `convert_hf_to_gguf.py` de llama.cpp, seguida del recorte y de la cuantizacion a Q6_K con la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. Los encoders de audio y vision no estan incluidos.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste de instrucciones).
- Sugerencia de texto en dispositivo (text continuation), que es el caso de uso declarado por el autor.
- Soporte de chino como idioma principal gracias al vocabulario recortado.
- Funcionamiento degradado en otros idiomas: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes.
- Compatible con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- No incluye vision ni audio (los encoders correspondientes no estan en el archivo).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking.

## Casos de uso

- Sugerencias de texto en dispositivo: es el proposito declarado; el modelo completa texto a partir de lo tecleado con una latencia de 2,1 s para 120 pulsaciones y un pico de 226 MB de memoria, lo que lo hace viable en entornos con recursos limitados.
- Autocompletado en aplicaciones de escritorio o moviles con requisitos de memoria estrictos: el archivo Q6_K de 1,98 GB y el recorte de vocabulario reducen el coste frente al checkpoint completo de 3,85 GB.
- Procesamiento de texto en chino en local: al conservar el 100 % de los tokens del test en chino y el 87,8 % de las sugerencias identicas, es adecuado para tareas de continuacion en ese idioma.
- Prototipado con llama.cpp: la instruccion `llama-cli -hf Animateus/gemma-4-E2B-zh-GGUF:Q6_K` permite probar el modelo sin infraestructura adicional.
- Entornos sin GPU: la medicion de 0,4 s de CPU para 120 pulsaciones indica que la inferencia en CPU es practica para cargas ligeras de continuacion.
- Base para experimentos de recorte de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en modelos multilingues pequenos.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones propias de la prueba de continuacion de texto de TypeSeer (longitud media, temperatura 0), comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | si | 100,0 % | 87,8 % | 0,27 → 0,26 | 27,0 % → 26,8 % |
| en | no | 2,4 % | 46,9 % | 2,36 → 2,16 | 56,0 % → 52,1 % |

Rendimiento de ejecucion para 120 pulsaciones:

| Metrica | Completo | Recortado |
|---|---|---|
| Tiempo total | 2,3 s | 2,1 s |
| Tiempo de CPU | 0,9 s | 0,4 s |
| Pico de memoria | 373 MB | 226 MB |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q6_K ocupa 1,98 GB; la inferencia requiere cargar los pesos completos, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM) mas el overhead del contexto.
- Cabe en GPU de consumo: con 1,98 GB de pesos, es viable en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660), aunque no se especifican modelos probados.
- Inferencia en CPU: las mediciones del autor (0,4 s de CPU y 226 MB de pico para 120 pulsaciones) confirman que funciona en CPU sin GPU.
- GPU de datacenter (A100, H100): no se aportan datos de rendimiento para estas GPUs; el modelo es pequeno y no las requiere.
- Opciones de despliegue: llama.cpp (probado, build b11115 para la conversion); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan otros motores como vLLM, TGI u Ollama.
- Latencia y throughput: solo se publican las cifras de la prueba de continuacion (2,1 s totales, 0,4 s de CPU); no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-zh-GGUF | 2.385.478.179 | no disponible | 46.636 tokens (recortado, zh) | Apache 2.0 + restricciones Gemma | GGUF Q6_K (1,98 GB) |
| Animateus/gemma-4-E2B-GGUF | 2.385.478.179 | no disponible | 262.144 tokens (completo) | Apache 2.0 + restricciones Gemma | GGUF Q6_K (3,85 GB) |
| google/gemma-4-E2B | 2.385.478.179 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors (checkpoint original) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es una version oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Es un checkpoint base sin ajuste de instrucciones: debe usarse con texto plano para continuacion, no con formatos de chat.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del chino: en ingles solo el 2,4 % de las lineas se tokenizan igual y la primera palabra correcta cae del 56,0 % al 52,1 %.
- No incluye los encoders de vision ni de audio.
- La licencia Apache 2.0 no exime de las restricciones adicionales de la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto), que siguen aplicandose a estos pesos.
- Riesgo de alucinacion inherente a un modelo base de 2,4 mil millones de parametros; no se documentan evaluaciones de sesgo.
- No se documentan la longitud de contexto ni los idiomas soportados de forma oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-zh-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Version GGUF completa: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
