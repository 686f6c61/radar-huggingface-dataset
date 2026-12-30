# joserman/sanshodhan-4b

## Resumen

Sanshodhan-4B es un adaptador LoRA publicado por el usuario joserman sobre el modelo base Qwen/Qwen3-4B, especializado en convertir el texto de una ley modificativa en un conjunto de operaciones de edición estructuradas y aplicables por programa (por ejemplo, sustituir «thirty days» por «fifteen days» en una disposición concreta). El adaptador se entrenó con legislación del Reino Unido y de la India para el proyecto «git blame the Constitution», que reconstruye el derecho indio como un historial de git.

El modelo no razona sobre el derecho ni interpreta su alcance: recibe la disposición modificativa y las provisiones candidatas del cuerpo legal y devuelve un JSON con operaciones tipificadas (`SUBSTITUTE_WORDS` y otras siete definidas en `engine/ops.schema.json`). El objetivo es automatizar la extracción de enmiendas para construir historiales versionados de textos legales, algo que las expresiones regulares solo resuelven en los casos formularios.

Su relevancia reside en dos datos: consigue un 69 % de aciertos exactos sobre el conjunto de prueba IndiaAmend-200 (41 % en la mitad difícil) con un modelo de 4B y licencia Apache 2.0, y el adaptador ocupa 0,1 GB, por lo que se puede servir sobre el Qwen3-4B base con vLLM y LoRA habilitado sin multiplicar el coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-4B (transformer decoder-only del modelo base) |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Inferencia probada hasta ~13.500 tokens; entrenamiento con ejemplos de hasta 3.072 tokens; `max-model-len 18432` en el ejemplo de despliegue |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT / LoRA, `library_name: peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango máximo 16 (según el comando `--max-lora-rank 16`) que se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only. La tarea formulada es la transformación de una provisión modificativa en una lista JSON de operaciones de edición; el esquema define ocho operaciones con sus campos (`engine/ops.schema.json`).

El entrenamiento se realizó en una sola pasada sobre 35.472 ejemplos, tras descartar 146 que superaban los 3.072 tokens. La composición descrita en la model card incluye 18.044 ejemplos del Reino Unido procedentes de enmiendas y versiones fechadas de legislation.gov.uk (algunos vía la exportación Lex de i.AI), retenidos solo cuando las operaciones reproducen el texto posterior, y 10.000 ejemplos sintéticos generados por edición aleatoria válida. La información proporcionada está truncada, por lo que no se detalla el resto de la composición ni si hubo RLHF o DPO.

Para obtener los resultados publicados son necesarios tres elementos simultáneos: el prompt exacto del proyecto, las etiquetas think desactivadas (`enable_thinking: false`) y la restricción de objetivos a las provisiones presentes en la entrada.

## Capacidades

- Generacion de operaciones de edicion estructuradas en JSON a partir de texto legal modificativo en inglés.
- Correspondencia entre la redaccion de una enmienda («for the words ... shall be substituted») y una provision identificada dentro del cuerpo legal aportado en la entrada.
- Siete operaciones adicionales a `SUBSTITUTE_WORDS` definidas en el esquema del motor (la model card remite a `engine/ops.schema.json`).
- Salida restringida a los identificadores de provision presentes en la entrada cuando se usa el prompt original del proyecto.
- Sin capacidades multilingues: solo inglés.
- No soporta tool calling ni razonamiento multi-paso de agentes de forma nativa; su unico interfaz es la transformacion texto a JSON.
- Compatible con decodificacion con etiquetas think desactivadas, requisito para reproducir los resultados.

## Casos de uso

- Reconstruccion del historial de versiones del derecho indio: el modelo convierte cada acto modificativo en operaciones aplicables sobre el texto consolidado, lo que permite construir un historial tipo git del cuerpo legal (objetivo declarado del proyecto git-blame-the-constitution).
- Extraccion masiva de enmiendas en corpus legales britanicos e indios: con el 95 % de acierto exacto en items formularios de IndiaAmend-200 y un 100 % en el conjunto UK held-out de 1.119 elementos, sirve como primera pasada automática sobre legislacion con redaccion estandar.
- Triage previo a revision humana: los errores de palabras inexistentes o repetidas en la ley son rechazados por el motor y quedan visibles, de modo que los revisores solo ven un 82 % de salidas aplicables en lugar del total.
- Generacion de conjuntos de entrenamiento o evaluacion: los ejemplos sinteticos de edicion aleatoria, similares a los 10.000 usados en entrenamiento, pueden reutilizarse para ampliar el corpus de enmiendas con datos verificados.
- Integracion en pipelines de gestion documental juridica: el modelo se sirve con vLLM (`--enable-lora`) y expone una API compatible con OpenAI, por lo que puede conectarse a un proceso por lotes que aplique las operaciones y compare el texto resultante con la version publicada.
- Control de calidad de transcripciones legales: aplicando las operaciones extraidas y comprobando si el resultado coincide con la version vigente se detectan discrepancias en las transcripciones del cuerpo legal.
- Comparacion con sistemas basados en expresiones regulares como linea base: el modelo se incorpora al auditor de redaccion formularia donde las regex alcanzan el 100 % en items formularios pero el 0 % en items dificiles.

## Benchmarks y rendimiento

Resultados publicados en la model card (una pasada por conjunto, una semilla de entrenamiento, sin reintentos):

| Conjunto | Items | Exact | Right words | Applies |
|---|---|---|---|---|
| IndiaAmend-200, todos | 194 | 134 (69 %) | 144 (74 %) | 160 (82 %) |
| IndiaAmend-200, dificil | 94 | 39 (41 %) | 48 (51 %) | 61 (64 %) |
| IndiaAmend-200, formularia | 100 | 95 (95 %) | 96 (96 %) | 99 (99 %) |
| UK held-out | 1.119 | 1.119 (100 %) | 1.119 (100 %) | 1.119 (100 %) |
| Desarrollo india | 120 | 96 (80 %) | 98 (81 %) | 111 (92 %) |

Exactitud exacta sobre IndiaAmend-200 frente a otros sistemas en la misma tarea:

| Sistema | Todos (194) | Dificil (94) | Formularia (100) |
|---|---|---|---|
| Expresiones regulares | 52 % | 0 % | 100 % |
| Sanshodhan sobre Qwen3-1.7B | 60 % | 31 % | 87 % |
| Sanshodhan-4B | 69 % | 41 % | 95 % |
| Claude Haiku 5.5 | 69 % | 52 % | 84 % |
| Claude Opus 5.6 | 88 % | 77 % | 99 % |

Notas metodologicas de la propia model card: la particion formularia y la dificil se definen por el comportamiento de las expresiones regulares, por lo que su 0 % y su 100 % se cumplen por construccion; frente a Claude Haiku 5.5 el resultado esta igualado en el total, por delante en formularia y por detras en dificil (39 items frente a 49, p = 0,053); el 100 % del conjunto britanico refleja sobre todo redaccion estandar, aunque ninguno de sus textos esta en entrenamiento (dos items comparten ley con un ejemplo de entrenamiento); el conjunto de desarrollo se uso para elegir este modelo frente al 1.7B, por lo que su 80 % puede ser optimista; y las etiquetas de IndiaAmend-200 fueron redactadas en parte por Claude y revisadas por el mismo, sin revision de juristas.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; la VRAM la determina el modelo base Qwen3-4B, no el adaptador.
- Despliegue de referencia con vLLM 0.36.0: `vllm serve Qwen/Qwen3-4B --enable-lora --lora-modules sanshodhan=joserman/sanshodhan-4b --max-lora-rank 16 --max-model-len 18432`.
- Con el contexto de inferencia probado (~13.500 tokens) la memoria de la cache KV se anade a los pesos del modelo base; no se publican cifras de VRAM concretas para esa configuracion.
- GPU recomendadas: no disponible. Un modelo de 4B en precisión nativa cabe en GPUs de consumo modernas, aunque el valor de 18.432 tokens de `max-model-len` exige margen adicional de memoria; la model card no da cifras.
- Opciones de despliegue citadas: vLLM con LoRA nativo, invocado a traves del codigo del proyecto (`model/sanshodhan.py`) que construye el prompt y restringe los objetivos. No se mencionan llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponible (la model card indica expresamente que el coste por item no se ha medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact IndiaAmend-200 (todos / dificil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sanshodhan-4B (LoRA sobre Qwen3-4B) | 4B base | ~13.500 tokens probados (max-model-len 18.432) | 69 % / 41 % | Apache 2.0 | Hugging Face, pesos del adaptador |
| Sanshodhan sobre Qwen3-1.7B | 1,7B base | no disponible | 60 % / 31 % | no disponible | no disponible |
| Expresiones regulares (linea base) | no aplica | no aplica | 52 % / 0 % | no aplica | implementacion propia |
| Claude Haiku 5.5 | no disponible | no disponible | 69 % / 52 % | propietaria | API |
| Claude Opus 5.6 | no disponible | no disponible | 88 % / 77 % | propietaria | API |

La model card indica ademas que no se probo ningun modelo abierto de 70B. El conjunto de evaluacion IndiaAmend-200 es privado por el momento, por lo que los resultados indios no son reproducibles externamente.

## Limitaciones y advertencias

- 34 de las 194 respuestas indias no son aplicables, en su mayoria porque las palabras citadas no aparecen en la ley o aparecen mas de una vez; el motor las rechaza y quedan visibles.
- 16 de las 194 respuestas son aplicables pero incorrectas: producen texto erroneo sin error de ejecucion. Requiere comparacion humana con el acto modificativo.
- El modelo solo ve la ley incluida en su entrada; no localiza la provision que se modifica ni determina cuando entra en vigor un cambio.
- Solo ingles, y evaluado sobre actos centrales indios, la Constitucion de la India y legislacion britanica.
- El 100 % en UK held-out no es representativo de casos dificiles: es redaccion mayoritariamente formularia.
- El 80 % del conjunto de desarrollo puede estar sesgado porque ese conjunto sirvio para seleccionar el modelo frente al 1.7B.
- Las etiquetas de IndiaAmend-200 no han sido revisadas por un jurista ni un estudiante de Derecho y estan ligadas a Claude, lo que puede favorecer a los modelos de Claude.
- No se midio el coste por item.
- No es una fuente oficial de derecho ni asesoria legal.
- La licencia Apache 2.0 del adaptador no exime de revisar la licencia del modelo base Qwen/Qwen3-4B para uso comercial.
- Los resultados publicados exigen usar el prompt exacto del proyecto, las etiquetas think desactivadas y la restriccion de objetivos; fuera de esa configuracion los numeros no estan garantizados.

## Enlaces

- [Adaptador en Hugging Face](https://huggingface.co/joserman/sanshodhan-4b)
- [Modelo base Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Repositorio git-blame-the-constitution](https://github.com/KurianJose7586/git-blame-the-constitution)
- [Esquema de operaciones](https://github.com/KurianJose7586/git-blame-the-constitution/blob/main/engine/ops.schema.json)
