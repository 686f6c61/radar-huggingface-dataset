# Animateus/gemma-4-E4B-ru-GGUF

## Resumen

`Animateus/gemma-4-E4B-ru-GGUF` es una distribucion cuantizada en formato GGUF del checkpoint base `google/gemma-4-E4B`, publicada por el usuario Animateus. No se trata de un modelo entrenado desde cero, sino de una conversion a bf16 mediante `convert_hf_to_gguf.py` de llama.cpp (build b11115), seguida de una poda del vocabulario orientada al ruso y una cuantizacion Q6_K con matriz de importancia. El resultado es un fichero de 3,66 GB frente a los 6,22 GB de la version completa del mismo autor.

La innovacion principal de esta ficha es la reduccion del vocabulario: el modelo original dispone de 262.144 tokens y buena parte de sus parametros residen en tablas con una fila por token. Esta version conserva 29.638 tokens (aquellos que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, procedentes de FineWeb y FineWeb-2), ademas de los tokens necesarios para reconstruirlos y todos los de control, byte y ASCII imprimible. Se recortan las filas correspondientes de `token_embd` y `per_layer_token_embd`, se renumeran los ids y se remapean los tokens especiales.

El modelo esta pensado para las sugerencias de texto en dispositivo de TypeSeer. Con 4.422.949.418 parametros totales y licencia Apache 2.0, es relevante para quienes necesitan un modelo base compacto y ligero en CPU, aunque el recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del ruso. No es una release oficial de Google y los encoders de audio y vision no estan incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B); detalles de capas no disponibles |
| Parametros totales | 4.422.949.418 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico fichero publicado) |
| Idiomas soportados | Ruso (optimizado); otros idiomas funcionan con peor rendimiento; lista oficial no disponible |
| Licencia | Apache 2.0, sujeta ademas a Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B`, un checkpoint base (no instruction-tuned) de la familia Gemma 4. Esta distribucion no entrena ni afina pesos: parte del checkpoint original, lo convierte a bf16, poda el vocabulario y cuantiza a Q6_K. Por tanto, las capas y los pesos son identicos a los del modelo original; solo cambian las tablas de embeddings y el tokenizador.

La poda del vocabulario es la intervencion tecnica destacable. Se conservan 29.638 tokens de los 262.144 originales, seleccionados por frecuencia en corpus web (FineWeb y FineWeb-2, aproximadamente 40 millones de caracteres por idioma, con umbral de tres apariciones). Se eliminan las filas sobrantes de `token_embd` y `per_layer_token_embd`, se ajustan las entradas y merges del tokenizador y se renumeran los ids, remapeando los especiales. La cuantizacion Q6_K emplea la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva como modelo base: continuacion de texto libre, no dialogo con formato de chat.
- Prediccion de siguiente token y sugerencias de texto en dispositivo, caso de uso declarado por el autor (TypeSeer).
- Manejo de texto en ruso con vocabulario optimizado; otros idiomas se procesan mediante tokens mas cortos o bytes, con peor prediccion.
- Soporte de tool calling: no disponible (checkpoint base, sin ajuste para function calling).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad afinada.
- Capacidades multilingues: limitadas por el recorte de vocabulario; el ingles pierde calidad de forma medible.
- Vision y audio: los encoders no estan incluidos en este fichero GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Sugerencias de texto en dispositivo: el escenario declarado por el autor; el modelo genera continuaciones cortas con bajo consumo de memoria (379 MB de pico en la prueba de 120 pulsaciones) y es adecuado para integrarse en teclados o editores en local.
- Autocompletado en aplicaciones de escritorio en ruso: al conservar el 100 % de los tokens del test en ruso y el 93,6 % de sugerencias identicas, mantiene la calidad del modelo completo para este idioma con menor huella en disco.
- Inferencia en CPU sin GPU: con llama.cpp y un fichero de 3,66 GB, puede ejecutarse en equipos sin acelerador dedicado; la prueba del autor reporta 4,2 s para 120 pulsaciones con 0,6 s de CPU.
- Prototipado de pipelines de generacion de texto: sirve como checkpoint base ligero para experimentar con decodificacion y evaluacion antes de pasar a modelos mayores.
- Investigacion sobre poda de vocabulario: el repositorio documenta el impacto medible del recorte por idioma, util para estudiar el compromiso entre tamano y calidad.
- Entornos con almacenamiento limitado: la reduccion de 6,22 GB a 3,66 GB facilita el despliegue en dispositivos con poco espacio, siempre que el uso sea mayoritariamente en ruso.
- No se recomienda para atencion al cliente multi-turno, generacion de codigo en produccion ni tareas de agentes, dado que es un modelo base sin ajuste instructivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias de continuacion de texto con TypeSeer:

| Idioma | Poda para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| ru | si | 100,0 % | 93,6 % | 1,39 → 1,40 | 39,5 % → 39,4 % |
| en | no | 10,8 % | 44,6 % | 2,36 → 2,15 | 56,6 % → 52,1 % |

Medicion de latencia y memoria con 120 pulsaciones: version completa 3,3 s (1,1 s de CPU, 537 MB de pico); version podada 4,2 s (0,6 s de CPU, 379 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 3,66 GB y la ejecucion puede hacerse en CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, dado el tamano del fichero, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp (probado con build b11115); otros runners compatibles con GGUF no se mencionan.
- Latencia y throughput: 4,2 s para 120 pulsaciones con 0,6 s de CPU y 379 MB de pico en la prueba del autor; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-ru-GGUF | 4.422.949.418 | no disponible | Q6_K (3,66 GB) | Apache 2.0 + restricciones Gemma | Vocabulario podado a 29.638 tokens, optimizado para ruso |
| Animateus/gemma-4-E4B-GGUF | no disponible | no disponible | GGUF (6,22 GB) | Apache 2.0 + restricciones Gemma | Version completa sin poda de vocabulario |
| google/gemma-4-E4B | no disponible | no disponible | safetensors (original) | Apache 2.0 + restricciones Gemma | Checkpoint base oficial de Google |

No se dispone de datos de rendimiento comparativo con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento fuera del ruso: en ingles solo el 10,8 % de las lineas se tokenizan igual y la primera palabra correcta cae del 56,6 % al 52,1 %.
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni esperar obediencia a instrucciones.
- Riesgo de alucinacion inherente a un modelo base de generacion de texto; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles; el modelo hereda los del checkpoint original de Google.
- Limitaciones de contexto e idioma: la longitud de contexto no se documenta y el soporte multilingue queda reducido por la poda.
- Restricciones de licencia: aunque se distribuye bajo Apache 2.0, siguen aplicandose los Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement de Google.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por la compania.
- Los encoders de vision y audio no estan incluidos, por lo que el modelo solo procesa texto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-ru-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
