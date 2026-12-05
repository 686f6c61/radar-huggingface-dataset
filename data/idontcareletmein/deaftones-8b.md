# IDONTCARELETMEIN/deaftones-8B

## Resumen

deaftones-8B es un modelo de lenguaje especializado en diseno de sonido y sintesis musical. Desarrollado por el usuario IDONTCARELETMEIN, parte del modelo OpenMOSS-Team/MOSS-Music-8B-Instruct (que combina un modelo de lenguaje Qwen3-8B con un codificador de audio musical) y se afina para una tarea muy concreta: dado un sintetizador y una descripcion textual del sonido deseado, generar el preset completo en formato textual `.idc`, precedido de un razonamiento explicito sobre como construirlo.

El modelo cubre tres sintetizadores de software: Serum 2 (Xfer Records, 5.055 presets en entrenamiento), Vital (Vital Audio, 2.766 presets) y Diva (u-he, 1.108 presets). La salida `.idc` es texto plano, no un fichero de preset binario, por lo que requiere un conversor especifico por sintetizador para obtener los formatos `.SerumPreset`, `.vital` o `.h2p` finales.

Es relevante porque aborda una tarea de nicho con formato estructurado y razonamiento intermedio: no se limita a generar texto libre, sino que produce parametros con unidades reales (Hz, dB, ms, semitonos) y una matriz de modulacion, lo que lo hace directamente convertible en presets reproducibles por el sintetizador. Con 9.052 millones de parametros y licencia Apache 2.0, es un ejemplo de fine-tuning de proposito especifico sobre un modelo multimodal de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B como modelo de lenguaje) con codificador de audio musical (Whisper) |
| Parametros totales | 9.052.463.488 (9,05 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, bnb-nf4 (7,3 GiB), bnb-int8 (10,4 GiB), GGUF Q8_0 (8,7 GB), GGUF Q4_K_M (5,0 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MOSS-Music-8B-Instruct: un modelo de lenguaje Qwen3-8B acoplado a un codificador de audio musical basado en Whisper. El fine-tuning se realizo sobre 9.111 presets (8.929 para entrenamiento, 182 reservados para validacion), cada uno renderizado tocando un patron de prueba fijo. Para cada preset, un modelo profesor genero tres peticiones en palabras de un oyente, un razonamiento y las notas `//` que acompanan cada seccion del preset, a partir de los ajustes del preset y de mediciones de su render.

La innovacion principal es el formato de salida `.idc`: una linea por seccion del sintetizador, valores en las unidades que muestra el sintetizador (Hz, dB, ms, semitonos), la matriz de modulacion al final y una linea `//` antes de cada seccion explicando por que se ajusta asi. Solo se escriben los ajustes que cambian el sonido; lo omitido permanece en el patch inicial del sintetizador. Las respuestas ocupan entre 1.000 y 4.000 tokens, con una media de unos 1.500. El modelo fue entrenado tambien con una grabacion del preset junto a la peticion (16 kHz mono, a traves del procesador de MOSS-Music), aunque la forma solo-texto es la probada tras el entrenamiento.

El codigo de modelado es el propio de MOSS-Music (commit `ad107c7` en `src/`) con dos correcciones para transformers 5.x: una capa del codificador Whisper devuelve un tensor en lugar de una tupla, y la generacion lee la longitud de cache de `past_key_values`.

## Capacidades

- Generacion de presets de sintetizador en formato textual `.idc` para Serum 2, Vital y Diva.
- Razonamiento explicito previo a la generacion del preset (etiquetas think), con justificacion de cada ajuste.
- Interpretacion de peticiones en lenguaje natural que describen timbre, registro, movimiento y sensacion del sonido.
- Generacion de parametros con unidades reales del sintetizador (Hz, dB, ms, semitonos).
- Construccion de matrices de modulacion (por ejemplo, envolvente a corte de filtro).
- Procesamiento opcional de una grabacion de audio del preset junto a la peticion (16 kHz mono, via procesador de MOSS-Music).
- Generacion de texto en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Diseno de pads y texturas: el modelo genera presets completos de pad polifonico con osciladores detuneados, filtro paso bajo con barrido lento y cadena de efectos, partiendo de una descripcion como "pad calido y lush en registro medio-alto".
- Creacion de bajos Reese y subs: a partir de una peticion de bajo mono con glide suave, produce la configuracion de osciladores, filtro y envolventes adecuada para generos como drum and bass o dubstep.
- Prototipado rapido de sonidos para produccion musical: un productor describe el sonido que busca y obtiene un preset convertible a `.SerumPreset`, `.vital` o `.h2p` mediante los conversores del repositorio, reduciendo el tiempo de diseno manual.
- Educacion y aprendizaje de sintesis: las notas `//` y el razonamiento explican por que cada parametro se ajusta de una forma, lo que sirve como material didactico sobre construccion de sonidos.
- Generacion de variaciones sobre un sonido de referencia: usando la grabacion de audio del preset junto a la peticion, el modelo puede inspirarse en un sonido existente para producir un preset nuevo.
- Integracion en herramientas locales: el repositorio incluye una pagina local que ejecuta el modelo, convierte su respuesta y reproduce el preset a traves del sintetizador, lo que permite un flujo de trabajo cerrado sin servicios externos.
- Automatizacion de bibliotecas de presets: generar lotes de presets etiquetados por categoria (evolving, pluck, bass, lead) para poblar bancos de sonidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 17 GB de memoria de GPU.
- La version bnb-nf4 (7,3 GiB) cabe en una tarjeta de 12 GB.
- La version bnb-int8 ocupa 10,4 GiB.
- Para llama.cpp en modo solo texto: GGUF Q8_0 de 8,7 GB y Q4_K_M de 5,0 GB.
- GPU recomendadas: no se especifican modelos concretos; por memoria, una RTX 4090 (24 GB) o A100/H100 cubren bf16 con holgura, y una GPU de 12 GB cubre la version nf4.
- Opciones de despliegue: transformers (con `trust_remote_code=True`, escrito contra transformers 5.15), llama.cpp (solo texto), y las versiones cuantizadas publicadas en Hugging Face.
- Latencia y throughput: no disponibles. La generacion requiere reservar hasta 4.800 tokens nuevos, con temperature 0.7 y top_k 45.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deaftones-8B | 9,05 mil millones | no disponible | Presets de sintetizador (Serum 2, Vital, Diva) | Apache 2.0 | Hugging Face (bf16, nf4, int8, GGUF) |
| OpenMOSS-Team/MOSS-Music-8B-Instruct | no disponible en la informacion | no disponible | Modelo base multimodal de musica (texto y audio) | no disponible en la informacion | Hugging Face |
| Alternativas especificas de generacion de presets | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables especializados en generacion de presets de sintetizador.

## Limitaciones y advertencias

- La salida `.idc` es texto, no un fichero de preset: requiere un conversor por sintetizador (disponible en el repositorio del autor) para obtener `.SerumPreset`, `.vital` o `.h2p`.
- Solo soporta ingles; no se documenta soporte de otros idiomas.
- Cubre exclusivamente tres sintetizadores (Serum 2, Vital, Diva); no generaliza a otros.
- Riesgo de alucinacion en parametros: el modelo puede generar valores fuera de rango o combinaciones no validas que el sintetizador rechace o interprete de forma inesperada.
- Las respuestas pueden superar los 4.800 tokens en algunos casos, lo que exige reservar espacio de generacion suficiente.
- El entrenamiento se basa en peticiones generadas por un modelo profesor, lo que puede introducir sesgos en el estilo de descripcion y en las notas de razonamiento.
- La forma con audio (grabacion del preset) fue parte del entrenamiento, pero la forma solo-texto es la unica probada tras el entrenamiento; el rendimiento con audio de entrada no esta verificado.
- El codigo de modelado requiere transformers 5.15 y `trust_remote_code=True`; versiones distintas pueden fallar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los sintetizadores de destino y de los presets originales usados en el entrenamiento.
- Modelo con 111 descargas y 0 likes en el momento de la ficha: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B
- Version bnb-nf4: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-bnb-nf4
- Version bnb-int8: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-bnb-int8
- Version GGUF: https://huggingface.co/IDONTCARELETMEIN/deaftones-8B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Music-8B-Instruct
- Repositorio con conversores y pagina local: https://github.com/whatanaiceguy/deaftones
