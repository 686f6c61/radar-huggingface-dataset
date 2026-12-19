# beileng/rewrite4-flash-in-brpo-q4km

## Resumen

rewrite4-flash-in-brpo-q4km es una cuantizacion GGUF Q4_K_M del checkpoint intermedio Wave 29 de rewrite4-flash, un modelo de reescritura de texto en chino derivado de Qwen/Qwen4-35B-A3B y desarrollado por el usuario beileng. Su proposito concreto es eliminar el llamado "sabor a IA" (八股, formulas repetitivas tipicas de texto generado por modelos) en novelas web, ficcion china y textos de rol, no la creacion ni la continuacion de historias.

El modelo parte de una arquitectura MoE de Qwen4-35B-A3B y se ha alineado mediante aprendizaje por refuerzo (etiquetas brpo y divpo en el nombre del repositorio) en un proceso de entrenamiento en linea que ha alcanzado la iteracion Wave 29. El checkpoint publicado es un punto intermedio de ese proceso, no la version final.

La relevancia practica del repositorio esta en su empaquetado: incluye una tabla de busqueda PLE (per_layer_token_embd) de unos 11,5 GiB cuantizada a IQ4_NL que puede descargarse a CPU con `-ot "per_layer_token_embd=CPU"`, dejando el nucleo MoE y de atencion en unos 19,5 GiB de VRAM. Esto permite ejecutar un modelo de 35B parametros totales (56.376.690.560 pesos segun metadatos del Hub) en tarjetas consumer de 24 GiB, y de forma completa en GPUs de 48 GiB o mas. Ademas incorpora una capa nativa de decodificacion especulativa MTP y una matriz de importancia (imatrix) calculada con trayectorias reales de la Wave 29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en llama.cpp), con capa MTP nativa para decodificacion especulativa y tabla PLE `per_layer_token_embd` |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el autor cita 35B-A3B en el modelo base y una PLE de 20,5B parametros |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3B activos, pero el repositorio no lo confirma de forma explicita) |
| Longitud de contexto | Contexto de entrenamiento no disponible; el autor recomienda configurar `-c 16384` (minimo 14336) y `max_tokens` de 10240 |
| Tipos de cuantizacion | Q4_K_M (este repositorio); Q3_K_M y NVFP4 en repositorios hermanos; la PLE se cuantiza a IQ4_NL |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los terminos de Qwen para el modelo base) |
| Formato de pesos | GGUF (llama.cpp), con imatrix `imatrix_w29.dat` |
| Tamano del repositorio | 33,9 GB en el Hub; el autor indica aproximadamente 31,2 GiB para el archivo GGUF |
| Libreria | gguf / llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) basado en Qwen/Qwen4-35B-A3B, con dos particularidades tecnicas relevantes para el despliegue. La primera es la tabla PLE `per_layer_token_embd`, de unos 20,5B parametros, que en esta cuantizacion ocupa aproximadamente 11,5 GiB en formato IQ4_NL y solo se consulta de forma dispersa: no participa en operaciones matriciales, por lo que puede residir en RAM del sistema sin penalizacion apreciable de velocidad. La segunda es una capa MTP (multi-token prediction) nativa que actua como mecanismo de decodificacion especulativa dentro de llama.cpp.

El entrenamiento combina un punto de partida SFT con una fase de aprendizaje por refuerzo en linea, identificada en el nombre del repositorio como BRPO/DIVPO. El checkpoint corresponde a la Wave 29 de ese proceso, con una matriz de importancia calculada sobre trayectorias reales de esa misma iteracion. El autor indica que el alineamiento se realizo con `temperature = 0.85` y `min_p = 0.08`, y que las configuraciones de temperatura mas alta degradan la coherencia de persona gramatical y provocan la reaparicion de formulas indeseadas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en sentido estricto.

Un elemento funcional importante es que el modelo espera, junto a cada frase del texto de entrada, una etiqueta de probabilidad de "sabor a IA" en el rango `【0.000】`-`【1.000】`, generada por el modelo auxiliar `jevnovel3 0.8B` (beileng/jev-novel-3-0.8b-fp8). Si no se dispone de ese modelo, puede sustituirse por `【NA】` y el modelo sigue funcionando. La entrada se construye concatenando el archivo `INSTRUCTION.txt` del repositorio con el texto marcado, en un unico mensaje de rol `user` sin mensaje de sistema. La salida se divide en dos bloques separados por la etiqueta de cierre think: primero el razonamiento de diagnostico y despues el texto reescrito.

## Capacidades

- Reescritura de texto en chino para eliminar formulas y muletillas tipicas de texto generado por IA, con diagnostico previo por frase.
- Modo de razonamiento explicito: el modelo emite un bloque de analisis (etiquetas think) sobre personajes, punto de vista y segmentos a modificar antes de producir el texto final.
- Consistencia de persona gramatical y de estilo narrativo, optimizada para textos de ficcion y novela web.
- Procesamiento de textos largos por segmentos: el autor recomienda entradas de 800 a 3000 caracteres y contexto de 14336 a 16384 tokens.
- Uso de etiquetas de puntuacion de "sabor a IA" por frase (`【0.000】`-`【1.000】`) o el marcador neutro `【NA】`.
- Compatibilidad con la API OpenAI a traves de `llama-server` (campo `extra_body` para `min_p`, `top_k` y `repeat_penalty`).
- Decodificacion especulativa nativa mediante la capa MTP incluida en el GGUF.
- Soporte de conversacion de un solo turno; no se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue: solo chino (etiqueta de idioma `zh`).

## Casos de uso

- Limpieza de manuscritos de novela web: el modelo recibe capitulos marcados con probabilidades de "sabor a IA" por frase y devuelve una version reescrita que conserva la trama pero elimina giros repetitivos. Es su proposito principal y el escenario para el que fue entrenado.
- Control de calidad editorial automatizado: integrado en un pipeline que primero pasa el texto por `jevnovel3 0.8B` para puntuar cada frase y despues por rewrite4-flash para reescribir solo los segmentos con puntuacion alta, reduciendo el coste frente a reescribir todo el capitulo.
- Localizacion y adaptacion de ficcion china: para editores que traducen o adaptan novelas web chinas, el modelo normaliza el estilo antes de pasar el texto a traduccion automatica, lo que reduce artefactos de estilo en el resultado final.
- Escritura asistida para autores: el bloque de razonamiento previo (etiquetas think) sirve como informe de diagnostico que el autor puede revisar para entender que frases se consideran formularias y por que.
- Despliegue local en estacion de trabajo: con 24 GiB de VRAM y la PLE descargada a CPU via `-ot "per_layer_token_embd=CPU"`, un editor o estudio pequeno puede ejecutar el modelo en una RTX 4090 sin depender de servicios en la nube, manteniendo los manuscritos en local.
- Servicio de reescritura por lotes en servidor: con 48 GiB o mas de VRAM y carga completa del modelo, `llama-server` expone una API compatible con OpenAI que permite procesar capitulos en cola con contexto de 16384 tokens.
- Generacion de texto de rol con estilo natural: el modelo puede reescribir dialogos y descripciones de sesiones de rol para eliminar formulas, manteniendo la voz de cada personaje gracias al analisis previo de punto de vista.
- Evaluacion comparativa de modelos de escritura: el checkpoint intermedio sirve como referencia en experimentos de investigacion sobre alineamiento por refuerzo aplicado a estilo de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a `TECHNICAL_REPORT.md` y `EXAMPLES.md` para los datos de evaluacion a doble ciego y las comparativas de reescritura, pero esas cifras no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa aproximadamente 31,2 GiB. De ellos, unos 11,5 GiB corresponden a la PLE (IQ4_NL), que puede descargarse a RAM del sistema; el nucleo MoE y de atencion requiere unos 19,5 GiB de VRAM.
- GPU de 24 GiB (RTX 3090, RTX 4090): ejecucion recomendada por el autor con `-ngl 99 -ot "per_layer_token_embd=CPU"`, dejando la PLE en memoria del sistema. El autor afirma que se obtiene velocidad completa en este modo.
- GPU de 48 GiB o mas (A6000, A100 80GB, H100): carga completa del modelo en VRAM, incluida la PLE, sin necesidad de offload.
- GPU de 16 GiB: el autor ofrece el repositorio hermano Q3_K_M como variante ligera para este rango.
- Opciones de despliegue: `llama.cpp` / `llama-server` en version main reciente con soporte para la arquitectura `qwen4exp`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de ejecucion recomendados: `-c 16384`, `--temp 0.85`, `--min-p 0.08`, `--top-p 1.0`, `--top-k 0`, `--repeat-penalty 1.0`, `max_tokens` de 10240.
- Latencia y throughput: no disponible. La decodificacion especulativa MTP esta incluida, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-q4km | 56,4B totales (MoE, base 35B-A3B) | 16384 recomendado | Reescritura en chino, GGUF Q4_K_M | Apache-2.0 | Hugging Face, llama.cpp |
| rewrite4-flash-in-brpo-nvfp4 | Mismo modelo base | 16384 recomendado | Reescritura en chino, formato NVFP4 para alta concurrencia | Apache-2.0 | Hugging Face |
| rewrite4-flash-in-brpo-q3km | Mismo modelo base | 16384 recomendado | Reescritura en chino, GGUF Q3_K_M para 16 GiB | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | No disponible | Modelo generalista chino | Segun Qwen | Hugging Face |

Las variantes q3km y nvfp4 son del mismo autor y del mismo checkpoint Wave 29, por lo que la comparativa real se reduce a la eleccion de formato segun la VRAM disponible. Frente al modelo base Qwen4-35B-A3B, rewrite4-flash anade el alineamiento por refuerzo especifico para reescritura y el protocolo de etiquetas de "sabor a IA", a costa de perder generalidad: no esta pensado para creacion ni continuacion de texto. No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas opciones.

## Limitaciones y advertencias

- Es un checkpoint intermedio (Wave 29) de un proceso de RL en linea, no una version final; el comportamiento puede cambiar en checkpoints posteriores.
- Modelo especializado: no esta disenado para crear ni continuar texto, solo para reescribirlo. Usarlo fuera de ese proposito puede dar resultados pobres.
- Solo chino (zh). No se documenta rendimiento en otros idiomas.
- Requiere un protocolo de entrada muy especifico: `INSTRUCTION.txt` concatenado con texto marcado por frase y un unico mensaje `user` sin `system`. Ignorar el formato degrada la calidad.
- La configuracion de muestreo no es opcional: el autor advierte que temperaturas mas altas provocan incoherencias de persona gramatical y reaparicion de formulas. `top_p = 1.0`, `top_k = 0` y `repetition_penalty = 1.0` son obligatorios en la practica.
- Riesgo de alucinacion y de alteracion de contenido: al reescribir, el modelo puede modificar detalles de la trama o de los dialogos. En produccion conviene revisar el resultado o limitar la reescritura a segmentos con puntuacion alta.
- La licencia Apache-2.0 del repositorio queda sujeta a los terminos de Qwen para el modelo base; conviene revisar las condiciones de uso comercial del modelo original antes de desplegarlo en producto.
- El autor declara que el modelo es solo para fines de investigacion y prohibe usos ilegales o inapropiados.
- Requiere una version main reciente de `llama.cpp` con soporte para la arquitectura `qwen4exp`; versiones antiguas no cargaran el modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria amplia del comportamiento en produccion.
- La evaluacion de calidad depende de un modelo auxiliar (`jevnovel3 0.8B`) para generar las etiquetas por frase; sin el, el modo `【NA】` es funcional pero menos preciso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km/blob/main/EXAMPLES.md
- Coleccion de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo auxiliar de puntuacion: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
