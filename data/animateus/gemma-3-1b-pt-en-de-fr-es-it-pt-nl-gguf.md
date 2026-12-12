# Animateus/gemma-3-1b-pt-en-de-fr-es-it-pt-nl-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-en-de-fr-es-it-pt-nl-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No es un modelo nuevo entrenado desde cero, sino una derivacion del Gemma 3 de 1.000 millones de parametros en la que se ha recortado el vocabulario del tokenizador y de la matriz de embeddings para conservar unicamente los tokens utiles en aleman, frances, espanol, italiano, portugues, neerlandes e ingles americano. El resultado es un fichero Q6_K de 0,84 GB frente a los 1,01 GB de la conversion GGUF completa equivalente.

El modelo conserva la arquitectura, las capas y los pesos del Gemma 3 base de Google; lo unico que cambia es la tabla `token_embd` (que se reduce de 262.144 a 125.358 filas) y las entradas correspondientes del tokenizador, con renumeracion de ids y remapeo de tokens especiales. Esta pensado para inferencia en dispositivo (on-device) en la herramienta TypeSeer, de sugerencia de texto, y por tanto prioriza el tamano reducido y la velocidad en CPU sobre la cobertura linguistica universal.

Es relevante porque demuestra una tecnica de compresion poco habitual: en lugar de cuantizar mas agresivamente, elimina filas del embedding y del vocabulario que no se usan en el idioma objetivo, manteniendo intacta la calidad en los idiomas conservados (mediciones del propio autor muestran diferencias nulas o minimas en caracteres ahorrados y acierto de primera palabra en en, de, fr, es, it, pt y nl) a costa de degradar fuertemente idiomas no incluidos, como el polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), derivado de `google/gemma-3-1b-pt` |
| Parametros totales | 842.308.480 (dato de safetensors del modelo base; el GGUF recortado reduce la matriz de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | en, de, fr, es, it, pt, nl (vocabulario recortado para estos); otros idiomas funcionan via tokens mas cortos o bytes, con peor calidad |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (llama.cpp); el base original en safetensors/bf16 |
| Tamano del fichero | 0,84 GB (Q6_K) |
| SHA-256 | `a2311beb9daadb80f1d05921dff669605494e0c020d31a49b61db7b95a77dded` |
| Tokens de vocabulario | 125.358 (frente a 262.144 del original) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 de 1B en su variante base (no instruction-tuned), es decir, un transformer decoder-only con atencion por capas y los pesos originales de Google. No ha habido reentrenamiento ni fine-tuning: el proceso documentado por el autor es la conversion a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), el recorte del vocabulario y de la matriz de embeddings, y la cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

La innovacion tecnica esta en el recorte del vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens que el tokenizador necesita para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y las entradas y merges correspondientes del tokenizador, renumerando ids y remapeando los tokens especiales. Todo lo demas (capas y pesos) queda inalterado. Como el embedding representa aproximadamente un tercio de los parametros del modelo, el ahorro de tamano es sustancial sin tocar el resto de la red.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion de texto (modelo base, sin formato de chat).
- Continuacion y sugerencia de texto en en, de, fr, es, it, pt y nl, con calidad practicamente identica al GGUF completo segun las mediciones del autor.
- Inferencia en CPU y en dispositivo mediante llama.cpp, con huella de memoria reducida (275 MB de pico frente a 334 MB del completo en la prueba de 120 pulsaciones).
- Manejo de texto en otros idiomas mediante tokens mas cortos o bytes, aunque con calidad degradada.
- No incluye tool calling, function calling, modo thinking, vision ni capacidades de agente: es un checkpoint base de 1B sin post-entrenamiento de instrucciones.
- Capacidades multilingues limitadas al conjunto de idiomas para el que se recorto el vocabulario.

## Casos de uso

- Sugerencia de texto en dispositivo (autocompletado de teclado): es el caso de uso original de TypeSeer; el modelo predice continuaciones cortas con baja latencia en CPU y poca memoria, adecuado para movil o escritorio.
- Autocompletado en editores de codigo o texto en varios idiomas europeos: al mantener calidad en en, de, fr, es, it, pt y nl, sirve para sugerencias inline en herramientas de escritura multilingue.
- Prototipado rapido de generacion de texto en local: el fichero de 0,84 GB se carga en cualquier maquina con llama.cpp, util para experimentar sin GPU.
- Aplicaciones de bajo consumo en entornos embebidos o edge: la huella de 275 MB de pico permite integrarlo en dispositivos con RAM limitada.
- Filtrado y clasificacion ligera de texto en pipelines: al ser un modelo base, se puede usar para scoring de continuaciones o generacion de features en tareas de NLP sencillas.
- Educacion e investigacion sobre compresion de vocabularios: sirve como caso de estudio reproducible de recorte de embeddings y su impacto por idioma.

## Benchmarks y rendimiento

El autor publica mediciones propias de continuacion de texto comparando el GGUF completo con el recortado (temperatura 0, longitud media). No son benchmarks estandar (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks en la informacion disponible.

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| en | si | 97,6% | 79,3% | 2,26 → 2,26 | 55,3% → 55,3% |
| de | si | 100,0% | 91,3% | 1,82 → 1,82 | 50,4% → 50,4% |
| fr | si | 100,0% | 97,3% | 1,79 → 1,79 | 47,0% → 46,9% |
| es | si | 100,0% | 97,1% | 1,75 → 1,75 | 45,5% → 45,5% |
| it | si | 100,0% | 99,6% | 1,72 → 1,72 | 44,2% → 44,2% |
| pt | si | 100,0% | 97,4% | 1,47 → 1,47 | 37,5% → 37,6% |
| nl | si | 100,0% | 93,9% | 1,81 → 1,81 | 47,9% → 47,9% |
| pl | no | 1,2% | 18,0% | 1,27 → 0,53 | 35,9% → 17,3% |

Prueba de rendimiento con 120 pulsaciones: completo 1,9 s (0,6 s de CPU, 334 MB de pico); recortado 2,0 s (0,4 s de CPU, 275 MB de pico).

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 0,84 GB; con overhead de llama.cpp se puede ejecutar en menos de 1,5 GB de RAM. La prueba del autor reporta 275 MB de pico en continuacion corta, pero la carga del modelo requiere el tamano completo del fichero.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4090) puede cargarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, etc.), aunque no se documentan configuraciones especificas.
- Latencia y throughput: en la prueba de 120 pulsaciones, 2,0 s de tiempo total con 0,4 s de CPU; no se publican tokens por segundo ni latencia por token en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-en-de-fr-es-it-pt-nl-GGUF | 842 M (embedding recortado) | no disponible | en, de, fr, es, it, pt, nl | Gemma | GGUF Q6_K | 0,84 GB, recorte de vocabulario |
| Animateus/gemma-3-1b-pt-GGUF | 1 B aprox. | no disponible | multilingue completo | Gemma | GGUF | 1,01 GB, vocabulario completo, misma calidad en idiomas conservados |
| google/gemma-3-1b-pt | 1 B aprox. | no disponible | multilingue | Gemma | safetensors/bf16 | Checkpoint base original de Google |

La comparativa con alternativas de otros fabricantes (Qwen, Llama, Phi) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde bien a instrucciones en formato chat; debe usarse para continuar texto.
- Idiomas no incluidos en el recorte (por ejemplo polaco) se degradan severamente: en la prueba del autor, solo el 1,2% de las lineas se tokenizan igual y la primera palabra correcta cae del 35,9% al 17,3%.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; el uso comercial esta sujeto a dichos terminos.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Riesgo de alucinacion inherente a un modelo base de 1B sin post-entrenamiento; no se han publicado evaluaciones de sesgo ni de seguridad.
- No se dispone de datos de longitud de contexto, benchmarks estandar ni rendimiento en GPU en la informacion proporcionada.
- El recorte del vocabulario puede afectar a dominios especializados (codigo, terminologia tecnica) aunque el idioma este incluido, al eliminarse tokens poco frecuentes en texto web.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-en-de-fr-es-it-pt-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
