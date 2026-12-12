# Animateus/gemma-3-1b-pt-nl-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nl-GGUF` es una adaptacion del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus en formato GGUF para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion a bf16 y posterior cuantizacion a Q6_K del modelo original, con una modificacion sustancial: el vocabulario ha sido recortado de 262.144 tokens a 56.577, conservando unicamente los tokens relevantes para neerlandes, ingles y ASCII imprimible. El resultado es un fichero de 0,75 GB frente a los 1,01 GB de la version sin recortar.

El modelo forma parte de la familia Gemma 3 de Google y conserva la arquitectura y los pesos del checkpoint base de 1B parametros; lo unico que cambia es la matriz de embeddings de entrada (`token_embd`) y el tokenizador asociado. Esta pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, de ahi el recorte agresivo del vocabulario: menos tokens implica menos memoria y menor latencia en CPU, a costa de un peor rendimiento en idiomas distintos del neerlandes.

Es relevante para desarrolladores que necesiten un modelo de generacion de texto extremadamente ligero, ejecutable en CPU, con huella de memoria reducida y licencia Gemma. No es un modelo de instrucciones ni de chat: es un checkpoint base que debe alimentarse con texto plano para continuar la secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 763.072.768 (segun safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Neerlandes (optimizado), ingles (soportado con perdida); otros idiomas funcionan de forma degradada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (fichero `gemma-3-1b-pt-nl.Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-3-1b-pt` es un transformer decoder-only de la familia Gemma 3, con 763 millones de parametros y un vocabulario original de 262.144 tokens. Aproximadamente un tercio de los parametros del modelo corresponden a la tabla de embeddings, un detalle relevante porque explica por que el recorte del vocabulario reduce tanto el tamano del fichero.

El proceso de adaptacion realizado por Animateus consistio en convertir el checkpoint original a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortar el vocabulario conservando los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible, y finalmente cuantizar a Q6_K con la misma importance matrix que la version sin recortar. Los identificadores de token se renumeran y los identificadores de tokens especiales se remapean. Las capas y los pesos restantes no se modifican. No se realizo ningun entrenamiento adicional ni ajuste fino: no hay RLHF ni DPO en esta adaptacion.

## Capacidades

- Generacion de texto por continuacion de secuencia (modelo base, no instruido).
- Prediccion de siguiente token optimizada para neerlandes gracias al vocabulario recortado.
- Soporte de ingles funcional, aunque con degradacion medible (53,0% de lineas con la misma tokenizacion y 65,0% de sugerencias identicas frente al modelo completo).
- Capacidad multilingue residual: los textos en otros idiomas se siguen pudiendo procesar, pero las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, lo que empeora la prediccion.
- Inferencia en CPU con huella de memoria reducida (246 MB de pico frente a 335 MB del modelo completo en la prueba de 120 pulsaciones).
- Compatible con endpoints y con el ecosistema llama.cpp.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa, al ser un checkpoint base sin ajuste instructivo.

## Casos de uso

- Sugerencias de texto en dispositivo para neerlandes: el modelo esta disenado especificamente para el motor de TypeSeer; con 246 MB de pico de memoria y 0,4 s de CPU en 120 pulsaciones, encaja en aplicaciones de escritorio o moviles donde no hay GPU disponible.
- Autocompletado en editores de texto ligeros: al ser un modelo base de 1B en Q6_K, puede integrarse en un editor para predecir la continuacion de una frase a partir del contexto inmediato, con latencia aceptable en CPU.
- Prototipado rapido de pipelines de generacion de texto: sirve para validar arquitecturas de inferencia con llama.cpp antes de escalar a modelos mayores de la familia Gemma.
- Generacion de texto en entornos con restricciones de memoria: el fichero de 0,75 GB y el pico de 246 MB lo hacen viable en dispositivos embebidos o contenedores con limites estrictos de RAM.
- Investigacion sobre recorte de vocabulario: el modelo y sus mediciones publicadas permiten estudiar el impacto del pruning de embeddings en la calidad de la prediccion por idioma.
- Filtrado o clasificacion de texto neerlandes como paso previo: la capacidad de continuacion permite puntuar secuencias y detectar texto anomalo en un idioma concreto.
- Educacion y demos de modelos base: util para explicar la diferencia entre un checkpoint base y uno instruido, y el efecto del vocabulario en el rendimiento multilingue.

## Benchmarks y rendimiento

La model card incluye mediciones comparativas frente a la version sin recortar (`Animateus/gemma-3-1b-pt-GGUF`), no benchmarks estandar como MMLU o HumanEval:

| Metrica | Neerlandes (recortado para nl) | Ingles (no recortado para en) |
|---|---|---|
| Misma tokenizacion | 100,0% | 53,0% |
| Misma sugerencia | 92,3% | 65,0% |
| Caracteres ahorrados por posicion (completo → recortado) | 1,81 → 1,84 | 2,26 → 2,15 |
| Primera palabra correcta (completo → recortado) | 47,9% → 48,5% | 55,3% → 53,6% |

Mediciones de latencia y memoria en 120 pulsaciones: modelo completo 1,9 s de pared y 0,6 s de CPU con 335 MB de pico; modelo recortado 2,1 s de pared y 0,4 s de CPU con 246 MB de pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q6_K ocupa 0,75 GB y el pico de memoria reportado en CPU es de 246 MB.
- GPU recomendadas: no aplica para el caso de uso objetivo; cualquier GPU consumer (RTX 3060 o superior) puede cargarlo, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio.
- Latencia y throughput estimados: 2,1 s de pared y 0,4 s de CPU para 120 pulsaciones en la prueba del autor; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-nl-GGUF | 763 M | no disponible | 56.577 | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 763 M | no disponible | 262.144 | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 763 M | no disponible | 262.144 | Gemma Terms of Use | safetensors |

La comparativa se limita a variantes del mismo checkpoint base porque no se dispone de datos de rendimiento frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruido: no responde a instrucciones en formato chat y debe alimentarse con texto plano para continuar.
- El recorte del vocabulario degrada el rendimiento en ingles (53,0% de misma tokenizacion) y en cualquier idioma distinto del neerlandes; el propio autor lo advierte.
- Riesgo de alucinacion inherente a un modelo base de 1B parametros; no hay evaluacion de fidelidad publicada.
- Sesgos conocidos: no se documentan en la model card, pero al derivar de un modelo entrenado con texto web, hereda los sesgos de esos datos.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero deben revisarse antes de produccion.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- El modelo es especifico para el caso de uso de TypeSeer; no se recomienda como sustituto general de un modelo de chat o instrucciones.
- No se dispone de informacion sobre la longitud de contexto soportada en esta adaptacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- TypeSeer: https://typeseer.com
