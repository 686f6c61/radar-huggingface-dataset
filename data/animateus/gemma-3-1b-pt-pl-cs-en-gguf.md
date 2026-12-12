# Animateus/gemma-3-1b-pt-pl-cs-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-pl-cs-en-GGUF` es una conversion a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso en llama.cpp. No es una version oficial de Google: se trata de una derivacion tecnica que parte del modelo original y aplica una modificacion sustancial sobre el vocabulario. El modelo conserva la arquitectura y los pesos de Gemma 3 1B, pero reduce la tabla de embeddings de 262.144 tokens a 105.514, eliminando las filas correspondientes a idiomas que el autor no necesita.

El objetivo declarado es el uso en dispositivo (on-device) para sugerencias de texto del producto TypeSeer, limitado a polaco, checo e ingles (britanico y americano). El recorte del vocabulario reduce el tamano del fichero de 1,01 GB a 0,82 GB en cuantizacion Q6_K y disminuye el consumo de CPU y memoria en inferencia. Es, por tanto, un modelo especializado y de proposito muy concreto, no un modelo generalista.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica poco habitual (poda del vocabulario con preservacion de tokens frecuentes y remapeo de ids); por otro, sirve como ejemplo de las limitaciones que introduce esa poda cuando se sale del dominio linguistico previsto. El checkpoint es base (no instruction-tuned), por lo que debe usarse con texto plano para continuacion, no con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), segun el checkpoint base de Google |
| Parametros totales | 819.448.192 (dato real del checkpoint en safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Polaco, checo e ingles (britanico y americano) de forma optima; otros idiomas funcionan con degradacion notable |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (fichero `gemma-3-1b-pt-pl-cs-en.Q6_K.gguf`, 0,82 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion directa del checkpoint base `google/gemma-3-1b-pt`, sin entrenamiento adicional ni fine-tuning. La arquitectura es la de Gemma 3 1B (transformer decoder-only con atencion por capas y las innovaciones propias de la familia Gemma 3), aunque la informacion proporcionada no detalla la configuracion exacta de capas, cabezas ni mecanismos de atencion. Los pesos se convirtieron a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), se podaron y despues se cuantizaron a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

La innovacion tecnica principal es la poda del vocabulario. El tokenizer original tiene 262.144 tokens y aproximadamente un tercio de los parametros del modelo corresponde a la tabla de embeddings. El autor conserva 105.514 tokens aplicando tres criterios: todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que el tokenizer construya esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizer (y merges cuando existen), con remapeo de ids de tokens especiales. El resto del modelo queda intacto: mismas capas y mismos pesos. No se documenta en la informacion proporcionada ningun proceso de RLHF, DPO ni ajuste por instrucciones; es un checkpoint base.

## Capacidades

- Generacion de texto por continuacion: al ser un modelo base, la forma natural de uso es completar texto a partir de un prefijo, no seguir instrucciones en formato de chat.
- Prediccion de siguiente token optimizada para polaco, checo e ingles, con vocabulario recortado especificamente para esos idiomas.
- Sugerencia de texto en dispositivo: el caso de uso declarado es la continuacion de texto en TypeSeer, con latencia y memoria reducidas frente al modelo completo.
- Manejo degradado de otros idiomas: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes, lo que permite generar texto pero con peor calidad de prediccion.
- Soporte de tool calling / function calling: no disponible; el modelo base no incorpora entrenamiento para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay ajuste para ello.
- Capacidades multimodales, de vision o audio: no disponibles en este checkpoint (es la variante `pt`, solo texto).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Sugerencias de texto en dispositivo para polaco, checo e ingles: el modelo esta disenado para continuar texto tecleado por el usuario en un editor o campo de entrada, con un consumo medido de 269 MB de pico y 0,4 s de CPU para 120 pulsaciones en la prueba del autor. Es adecuado porque el vocabulario recortado reduce el coste de la capa de embeddings sin tocar el resto de pesos.
- Autocompletado en aplicaciones de escritorio o moviles sin conexion: al caber en 0,82 GB y ejecutarse en CPU con llama.cpp, se puede empaquetar en una aplicacion local sin depender de un servidor. La degradacion en idiomas no cubiertos debe asumirse como limitacion.
- Prototipado rapido de funciones de continuacion de texto en entornos con recursos limitados: sirve para validar interfaces y flujos de sugerencia antes de invertir en un modelo mayor o en un servicio en la nube.
- Generacion de texto auxiliar en herramientas de escritura para los tres idiomas soportados: por ejemplo, completar frases en un corrector o editor, aceptando que no sigue instrucciones y que solo continua el texto dado.
- Evaluacion comparativa de tecnicas de poda de vocabulario: el repositorio incluye mediciones de tokens identicos, sugerencias iguales, caracteres ahorrados y acierto de primera palabra frente al modelo completo, lo que lo convierte en un caso de estudio reproducible para investigacion sobre tokenizers reducidos.
- Filtrado o clasificacion ligera por continuacion de texto: usando el modelo como estimador de probabilidad de secuencias cortas en los idiomas cubiertos, aunque sin garantias de calidad fuera del dominio de entrenamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de la poda del vocabulario frente al modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | si | 100,0% | 93,3% | 1,27 → 1,26 | 35,9% → 35,9% |
| cs | si | 100,0% | 90,3% | 1,01 → 1,01 | 32,9% → 33,0% |
| en | si | 100,0% | 76,8% | 2,26 → 2,29 | 55,3% → 55,2% |
| de | no | 0,0% | 28,3% | 1,82 → 1,18 | 50,4% → 37,1% |

Mediciones de rendimiento en la prueba de continuacion de texto del autor (120 pulsaciones): modelo completo 2,6 s de tiempo total, 0,7 s de CPU y 335 MB de pico de memoria; modelo recortado 2,3 s, 0,4 s de CPU y 269 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,82 GB y el autor reporta un pico de 269 MB de memoria en su prueba de continuacion, lo que sugiere que puede ejecutarse integramente en CPU.
- GPU recomendadas: no disponibles; el caso de uso declarado es on-device en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede alojar el modelo sobradamente si se desea aceleracion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, dado el tamano del fichero.
- Opciones de despliegue: llama.cpp (el autor da el comando `llama-cli -hf Animateus/gemma-3-1b-pt-pl-cs-en-GGUF:Q6_K`), y por extension cualquier runtime compatible con GGUF. vLLM, TGI u Ollama no estan documentados en la informacion proporcionada para este fichero.
- Latencia y throughput: el autor reporta 2,3 s de tiempo total y 0,4 s de CPU para 120 pulsaciones en su prueba de continuacion en CPU; no se proporcionan datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pl-cs-en-GGUF | 819.448.192 | no disponible | pl, cs, en (optimos) | Gemma | GGUF Q6_K | Vocabulario podado a 105.514 tokens; 0,82 GB |
| Animateus/gemma-3-1b-pt-GGUF | mismo checkpoint base | no disponible | multilingue (vocabulario completo) | Gemma | GGUF | Referencia de comparacion del autor; 1,01 GB en Q6_K |
| google/gemma-3-1b-pt | mismo checkpoint base | no disponible | multilingue (vocabulario completo) | Gemma | safetensors | Checkpoint original de Google, sin poda |

La comparacion principal es contra el propio modelo completo del que deriva: la poda reduce el tamano en unos 0,19 GB y mejora el coste de inferencia, a cambio de una perdida de calidad en idiomas no cubiertos (en aleman, la primera palabra correcta cae del 50,4% al 37,1%). No se dispone de datos para comparar con otros modelos de 1B de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni esperar que siga instrucciones; solo continua texto.
- La poda del vocabulario degrada la calidad en cualquier idioma distinto de polaco, checo e ingles. En la medicion del autor, el aleman pierde mas de 13 puntos de acierto en la primera palabra y los caracteres ahorrados bajan de 1,82 a 1,18.
- El ingles muestra la menor tasa de sugerencias identicas al modelo completo (76,8%), aunque conserva los caracteres ahorrados y el acierto de primera palabra.
- Riesgo de alucinacion: inherente a un modelo base de 1B; no hay evaluacion de fidelidad en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de un modelo entrenado con datos web (FineWeb y FineWeb-2 en la parte de seleccion de tokens), es previsible que herede sesgos de esos corpus.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (seccion 3.2); es necesario revisar ambas antes de un uso comercial.
- No es una release oficial de Google y no esta afiliado, respaldado ni patrocinado por Google; "Gemma" es marca de Google LLC.
- El remapeo de ids de tokens y la eliminacion de entradas del tokenizer implican que el fichero no es intercambiable con el tokenizer original; cualquier integracion debe usar el tokenizer incluido en el GGUF.
- No hay informacion sobre la longitud de contexto soportada en esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pl-cs-en-GGUF
- Modelo completo de referencia del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Checkpoint base de Google: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
