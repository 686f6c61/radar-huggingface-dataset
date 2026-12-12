# Animateus/gemma-4-E2B-da-GGUF

## Resumen

`Animateus/gemma-4-E2B-da-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y optimizada especificamente para el idioma danes. No es una version oficial de Google: se trata de un derivado comunitario con la licencia Apache 2.0 del modelo original, aunque sujeto adicionalmente a los terminos de uso de la familia Gemma. El modelo esta pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, no para uso general como asistente conversacional.

La innovacion principal de esta publicacion no reside en el modelo en si, sino en el recorte del vocabulario: el Gemma 4 E2B original dispone de 262.144 tokens y aproximadamente la mitad de sus parametros corresponden a tablas de embeddings con una fila por token. Esta version conserva solo 49.676 tokens, los relevantes para el danes, lo que reduce el fichero de 3,85 GB a 2,00 GB y rebaja el uso de CPU y memoria en inferencia. El resto de la arquitectura y los pesos permanece intacto.

Con 2.417.386.019 parametros totales y un unico fichero Q6_K de 2,00 GB, el modelo esta disenado para ejecutarse en CPU mediante llama.cpp. Al ser un checkpoint base (sin ajuste por instrucciones), debe utilizarse para continuacion de texto en bruto, no con formato de chat. Los codificadores de audio y vision del modelo original no estan incluidos en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), con embeddings por token y por capa |
| Parametros totales | 2.417.386.019 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Danes (optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, sujeta ademas a los terminos de uso de Gemma |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 49.676 tokens (recortado desde 262.144) |
| Tamano del fichero | 2,00 GB |
| Modelo base | google/gemma-4-E2B |
| Codificadores incluidos | Solo texto (sin audio ni vision) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.417 millones de parametros totales. Una caracteristica estructural relevante es que aproximadamente la mitad de los parametros corresponden a tablas de embeddings con una fila por token (`token_embd` y `per_layer_token_embd`), lo que hace que el vocabulario tenga un impacto enorme en el tamano del modelo. Esta publicacion no reentrena el modelo: parte del checkpoint original, lo convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta el vocabulario y cuantiza a Q6_K usando la misma importance matrix que la version completa de Animateus.

El recorte del vocabulario se realizo con scripts propios de TypeSeer y conserva: todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que las merges del tokenizer construyan esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de las tablas de embeddings y las entradas y merges correspondientes del tokenizer, renumerando los ids y remapeando los ids de tokens especiales. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion y continuacion de texto en bruto (modelo base, sin ajuste por instrucciones).
- Prediccion de siguientes tokens optimizada para danes, con vocabulario recortado a ese idioma.
- Sugerencias de texto en dispositivo (autocompletado) con baja latencia y bajo consumo de memoria.
- Inferencia en CPU mediante llama.cpp, sin necesidad de GPU.
- Capacidad residual multilingue: palabras ausentes del vocabulario se deletrean con tokens mas cortos o bytes, aunque la prediccion empeora notablemente.
- No incluye capacidades de vision ni audio (codificadores no incluidos en la conversion).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en dispositivos de escritura en danes: el modelo esta disenado para el motor TypeSeer, que sugiere continuaciones de texto mientras el usuario teclea; su vocabulario recortado y su tamano de 2 GB lo hacen viable en hardware modesto.
- Sugerencias de texto en CPU sin GPU: con un pico de 373 MB de memoria en la version completa y 237 MB en la recortada para 120 pulsaciones, es adecuado para portatiles y equipos de bajos recursos.
- Procesamiento de texto danes a gran escala en local: continuacion y generacion de texto en danes sin dependencia de servicios en la nube.
- Prototipado de aplicaciones de escritura asistida: al ser un modelo base pequeno, sirve para experimentar con continuacion de texto antes de pasar a modelos mayores.
- Filtrado y normalizacion de texto en danes: tareas de prediccion de siguiente token que se beneficien de un vocabulario compacto y de inferencia rapida.
- Educacion e investigacion sobre cuantizacion y recorte de vocabulario: el repositorio documenta el proceso y las mediciones de degradacion por idioma, util para estudiar el impacto del recorte en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones propias de su test de continuacion de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| da | si | 100,0% | 82,3% | 1,65 → 1,65 | 46,9% → 46,6% |
| en | no | 53,0% | 60,5% | 2,36 → 2,30 | 56,0% → 54,3% |

Mediciones de rendimiento en 120 pulsaciones: version completa 2,2 s de tiempo total, 0,9 s de CPU y 373 MB de pico de memoria; version recortada 2,1 s, 0,4 s de CPU y 237 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta pensado para CPU; el fichero Q6_K ocupa 2,00 GB en disco.
- Memoria RAM: el autor reporta un pico de 237 MB durante el test de continuacion de 120 pulsaciones, lo que indica un consumo muy contenido para ese escenario.
- GPU recomendadas: no se especifican; al ser un GGUF para llama.cpp, puede ejecutarse en GPU compatibles, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: previsiblemente si en cualquier GPU con al menos 2-3 GB de VRAM, aunque no se aportan mediciones.
- Opciones de despliegue: llama.cpp (probado, build b11115), con `llama-cli`; tambien compatible con el ecosistema GGUF (Ollama, etc.) aunque no se documenta explicitamente.
- Latencia y throughput: 2,1 s de tiempo total y 0,4 s de CPU para 120 pulsaciones en el test del autor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-da-GGUF | 2.417 M | no disponible | 49.676 | 2,00 GB (Q6_K) | Apache 2.0 + terminos Gemma | Recortado para danes |
| Animateus/gemma-4-E2B-GGUF | 2.417 M | no disponible | 262.144 | 3,85 GB | Apache 2.0 + terminos Gemma | Version completa, multilingue |
| google/gemma-4-E2B | 2.417 M | no disponible | 262.144 | no disponible | Apache 2.0 + terminos Gemma | Checkpoint base original |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se aportan datos de modelos de otros autores.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse con formato de chat ni como asistente; hay que alimentarlo con texto en bruto para continuar.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del danes; en ingles, solo el 53,0% de las lineas se tokenizan igual y la primera palabra correcta baja del 56,0% al 54,3%.
- No incluye codificadores de vision ni audio, por lo que no puede procesar imagenes ni audio.
- Riesgo de alucinacion y de continuaciones incoherentes inherente a un modelo base pequeno; no se documentan mitigaciones.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al derivar de texto web (FineWeb y FineWeb-2) puede heredar sesgos de esas fuentes.
- Restricciones de licencia: aunque la licencia es Apache 2.0, los terminos de uso de Gemma, la politica de uso prohibido y la declaracion de uso previsto de Google siguen aplicandose a estos pesos y no quedan anulados por la etiqueta Apache.
- No es una version oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre la longitud de contexto soportada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-da-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
