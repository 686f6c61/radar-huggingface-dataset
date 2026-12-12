# Animateus/gemma-3-1b-pt-fr-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-fr-GGUF` es una adaptacion del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus en formato GGUF para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo original con una modificacion sustancial: el vocabulario del tokenizer y la matriz de embeddings se han recortado para conservar unicamente los tokens relevantes en frances, reduciendo el tamano del fichero de 1,01 GB a 0,75 GB.

El objetivo declarado es el despliegue en dispositivo (on-device) para el sistema de sugerencias de texto TypeSeer. Al eliminar los tokens que no aparecen con frecuencia en corpus web en frances (FineWeb y FineWeb-2), el modelo resultante mantiene practicamente intacta su calidad en frances mientras reduce el uso de memoria y el coste de CPU en inferencia.

Es relevante como ejemplo de tecnica de compresion de vocabulario orientada a idioma: demuestra que recortar la tabla de embeddings de un modelo base puede reducir el peso del fichero y los requisitos de memoria sin degradar de forma significativa la calidad en el idioma objetivo, a costa de un rendimiento notablemente peor en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), checkpoint base no instruction-tuned |
| Parametros totales | 762.560.128 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con importance matrix) |
| Idiomas soportados | Frances (optimizado); otros idiomas funcionan con degradacion |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (un unico fichero `gemma-3-1b-pt-fr.Q6_K.gguf`, 0,75 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 762 millones de parametros en su version base (pre-entrenada, sin ajuste por instrucciones). El autor no ha reentrenado los pesos: parte del checkpoint original, lo convierte a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorta el vocabulario y cuantiza a Q6_K usando la misma importance matrix que la version completa `Animateus/gemma-3-1b-pt-GGUF`.

La innovacion principal es el recorte de vocabulario. El tokenizer original de Gemma 3 tiene 262.144 tokens, y aproximadamente un tercio de los parametros del modelo corresponden a la tabla de embeddings (`token_embd`). El autor conserva 56.132 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para que el tokenizer construya esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizer (y merges), renumerando los ids de token y remapeando los ids de tokens especiales. El resto de capas y pesos permanece inalterado.

No se dispone de informacion sobre el numero de tokens de pre-entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de lo publicado por Google para Gemma 3.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruction-tuned): debe usarse con texto en bruto, no con formato de chat.
- Sugerencia de texto y autocompletado en frances, caso de uso principal declarado (TypeSeer).
- Prediccion de texto en otros idiomas con calidad degradada: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, y el modelo las predice notablemente peor.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (el modelo base no esta ajustado para ello).
- No se documentan capacidades multimodales, de vision ni de audio en esta version (aunque la familia Gemma 3 incluye variantes multimodales, este checkpoint es de texto).
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Autocompletado y sugerencias de texto en frances en dispositivos: el modelo esta disenado para continuar texto en bruto con baja latencia en CPU (1,9 s para 120 pulsaciones, 0,3 s de CPU, 246 MB de pico de memoria), lo que lo hace apto para teclados o editores en movil o escritorio.
- Prediccion de siguiente palabra en editores de texto en frances: al conservar el 100 % de los tokens del test en frances y mantener el 95,5 % de las sugerencias identicas, es adecuado para completado en linea sin conexion.
- Prototipado de modelos de lenguaje en local: su tamano (0,75 GB) y su formato GGUF permiten ejecutarlo en portatiles con llama.cpp sin GPU dedicada.
- Experimentacion con tecnicas de recorte de vocabulario: sirve como referencia para estudiar el impacto de reducir el vocabulario de un modelo base en la calidad por idioma.
- Generacion de texto en frances en entornos con restricciones de memoria: el recorte reduce el pico de memoria de 333 MB a 246 MB en la prueba del autor, util en dispositivos embebidos.
- Filtrado o continuacion de corpus en frances en pipelines de datos: puede usarse para tareas de continuacion de texto sin instrucciones, siempre que no se requiera razonamiento guiado.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la version completa `Animateus/gemma-3-1b-pt-GGUF` en su test de continuacion de texto (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| fr | si | 100,0 % | 95,5 % | 1,79 → 1,80 | 47,0 % → 46,6 % |
| en | no | 22,9 % | 53,1 % | 2,26 → 2,15 | 55,3 % → 53,9 % |

Mediciones de rendimiento con 120 pulsaciones: version completa 1,8 s, 0,6 s de CPU, 333 MB de pico; version recortada 1,9 s, 0,3 s de CPU, 246 MB de pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q6_K ocupa 0,75 GB, por lo que en GPU la VRAM necesaria ronda ese tamano mas el overhead de contexto.
- GPU recomendadas: no disponible; al ser un modelo de 762 M de parametros en Q6_K, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder alojarlo con holgura.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs consumer actuales dado el tamano del fichero.
- Opciones de despliegue: llama.cpp (probado por el autor, build b11115); tambien deberia funcionar con otros runners compatibles con GGUF, aunque no se documenta.
- Latencia y throughput: 1,9 s para 120 pulsaciones en la prueba del autor, con 0,3 s de CPU y 246 MB de pico de memoria; no se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-fr-GGUF | 762.560.128 | no disponible | GGUF Q6_K | Gemma Terms of Use | Vocabulario recortado a frances, 0,75 GB |
| Animateus/gemma-3-1b-pt-GGUF | no disponible | no disponible | GGUF | Gemma Terms of Use | Version completa, 1,01 GB, mismo modelo base |
| google/gemma-3-1b-pt | 762.560.128 | no disponible | safetensors (original) | Gemma Terms of Use | Checkpoint base original de Google, vocabulario completo de 262.144 tokens |

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no debe usarse con formato de chat ni esperar que siga instrucciones; hay que alimentarlo con texto en bruto para continuacion.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del frances: en ingles solo el 22,9 % de las lineas se tokenizan igual y la primera palabra correcta baja del 55,3 % al 53,9 %.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un modelo base de 762 M de parametros, cabe esperar limitaciones propias de su escala.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la ficha.
- Licencia: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (seccion 3.2); es necesario revisar las restricciones antes de un uso comercial.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni patrocinado por Google.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-fr-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa GGUF: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
