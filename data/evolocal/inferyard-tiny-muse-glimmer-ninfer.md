# evolocal/inferyard-tiny-muse-glimmer-ninfer

## Resumen

`evolocal/inferyard-tiny-muse-glimmer-ninfer` es un artefacto de inferencia en formato `.ninfer` v3 (48,28 MB) que empaqueta un modelo de lenguaje de tipo causal de arquitectura Muse Glimmer, convertido desde la version GGUF del mismo autor (`evolocal/inferyard-tiny-muse-glimmer-GGUF`) mediante la herramienta oficial `ninfer tools.convert` con la receta `muse_glimmer_gguf` y objetivo CPU. No es un modelo entrenado desde cero por el autor del artefacto, sino un contenedor de distribucion: un unico fichero con los pesos, el tokenizador BPE de 24.576 entradas y la plantilla de chat embebidos.

El modelo es extremadamente pequeno: 4 capas, `hidden_size` de 512 y `vocab_size` de 24.576, lo que lo situa en la categoria de modelos de juguete o de pruebas de infraestructura. Su relevancia no reside en la calidad del texto generado (la evaluacion greedy held-out sobre los pesos Q8_0 de origen es de 26/58), sino en servir como caso de prueba minimo para validar el pipeline de conversion GGUF a `.ninfer` v3, el runtime `ninfer` en CPU y los mecanismos de atencion hibrida con ventana deslizante.

La distribucion se publica bajo licencia Apache 2.0, con soporte declarado de chino y ingles, y con cero descargas y cero likes en el momento de la consulta (creado y actualizado el mismo dia, 24 de diciembre de 2026), lo que indica que es un artefacto recien publicado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (`MuseGlimmerForCausalLM`), transformer causal con atencion hibrida deslizante/completa en 4 capas |
| Parametros totales | No disponibles de forma explicita; con `hidden_size` 512, 4 capas e `intermediate_size` 1024, el orden de magnitud es inferior a 10 millones de parametros (estimacion no confirmada por el autor) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (`max_position_embeddings`), con ventana deslizante de 512 tokens en las capas de atencion deslizante |
| Tipos de cuantizacion | El artefacto `.ninfer` embebe pesos derivados de una conversion desde GGUF; la cuantizacion concreta de los pesos del contenedor no se detalla (la evaluacion de origen se realizo sobre Q8_0) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor unico de 48,28 MB con recursos embebidos); origen GGUF |

Datos de configuracion adicionales relevantes: 16 cabezas de atencion con una sola cabeza KV (`num_key_value_heads` = 1, `head_dim` = 128), `layer_types` alternando `sliding_attention` y `full_attention`, `rope_layers` = [True, False, True, False], `rope_theta` = 500000.0, `rms_norm_eps` = 1e-05, `post_norm_eps` = 1e-08, `qk_scale_factor` = 1.5, `output_multiplier` = 0.70710678, `final_logit_softcapping` = 20.0, `tie_word_embeddings` = False, `bos_token_id` = 24558, `eos_token_id` = 24557, `pad_token_id` = 24550.

## Arquitectura y entrenamiento

La arquitectura declarada es Muse Glimmer, un transformer causal de 4 capas que alterna atencion deslizante de 512 tokens (capas 1 y 3) con atencion completa (capas 2 y 4), lo que reduce el coste del contexto largo limitando el numero de tokens atendidos en la mitad de las capas. El modelo usa una unica cabeza KV para las 16 cabezas de consulta (atencion multi-query), lo que reduce drasticamente el tamano de la cache KV. Emplea RoPE con `theta` de 500000 aplicado solo en las capas marcadas en `rope_layers`, normalizacion RMS con ponderacion post-norm, escalado de QK de 1,5, multiplicador de salida de 0,70710678 y softcapping final del logit a 20,0. Los embeddings de salida no estan atados a los de entrada.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF, DPO u otro tipo de alineamiento. El tokenizador es un BPE de 24.576 entradas descrito como "Chinese-enhanced Muse BPE" con patron de division `STD_QWEN_SPLIT_PATTERN`, lo que sugiere una base de vocabulario orientada al chino heredada de la familia Qwen. La evaluacion reportada por el autor es una comprobacion greedy sobre pesos Q8_0 de origen con resultado de 26 aciertos sobre 58.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 8.192 tokens.
- Conversacion multi-turno mediante plantilla de chat Jinja oficial de Muse Glimmer, con roles `to=self` y `to=user`.
- Llamada a funciones mediante el mecanismo ATEM con la etiqueta `<atem:function_calls>` embebida en la plantilla.
- Soporte bilingue declarado: chino e ingles.
- Capacidad de ejecucion en CPU a traves del runtime `ninfer`, con conversiones desde GGUF a `.ninfer` v3.
- No se declaran capacidades de vision, audio, razonamiento extendido (thinking mode), agentes autonomos ni generacion de codigo especializada.
- Dado su tamano y la puntuacion de 26/58 en la evaluacion greedy, las capacidades linguisticas y de razonamiento son muy limitadas.

## Casos de uso

- Validacion del pipeline de conversion GGUF a `.ninfer` v3: el artefacto sirve como caja de pruebas reproducible (48,28 MB, hash SHA-256 documentado) para verificar que `ninfer tools.convert` genera contenedores correctos con tokenizador, plantilla de chat y configuracion embebidos.
- Pruebas de integracion del runtime `ninfer` en CPU: su tamano reducido permite ejecutar ciclos completos de carga, inspeccion y generacion en maquinas sin GPU, validando la lectura del formato v3 y la ejecucion de la atencion hibrida.
- Test de paridad numerica frente a GGUF: al existir un artefacto GGUF de origen y una evaluacion greedy de referencia (26/58), se puede comparar la salida del contenedor `.ninfer` con la del GGUF para detectar regresiones de conversion.
- Verificacion de plantillas de chat y tool calling ATEM: permite probar en entorno de laboratorio que el renderizado de `to=self`, `to=user` y `<atem:function_calls>` se produce correctamente antes de llevar esas plantillas a modelos mayores de la familia.
- Pruebas de soporte multilingue chino-ingles en pipelines de tokenizacion: el tokenizador BPE de 24.576 entradas con patron Qwen sirve para validar el split de texto chino y la gestion de tokens especiales (BOS 24558, EOS 24557, PAD 24550).
- Banco de pruebas de memoria y cache KV para atencion hibrida: con una sola cabeza KV y ventana deslizante de 512 en la mitad de las capas, es util para medir el ahorro de memoria frente a atencion completa en contextos de hasta 8.192 tokens.
- Demostraciones docentes o de articulo tecnico: por su tamano y licencia permisiva, permite reproducir el flujo completo de publicacion de un modelo en formato propietario de inferencia sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion aportado por el autor es una evaluacion greedy held-out sobre los pesos Q8_0 de origen con resultado de 26/58, sin desglose por tarea ni comparacion con otros modelos.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Greedy held-out (pesos Q8_0 de origen) | 26/58 | Metrica compuesta no detallada por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor completo ocupa 48,28 MB en disco; con menos de 10 millones de parametros estimados, la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU. La cache KV para 8.192 tokens con una sola cabeza KV y `head_dim` de 128 es del orden de unos pocos MB (2 * 4 capas * 8.192 * 1 * 128 * 2 bytes, en torno a 16 MB en FP16), aunque la ventana deslizante de 512 reduce aun mas el uso en las capas pares.
- GPU recomendadas: no se requiere GPU; el autor convirtio el artefacto con `--device cpu`. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) o incluso un portatil sin GPU dedicada es suficiente.
- Cabe en consumer GPU: si, en cualquier modelo actual y en la mayoria de sistemas integrados.
- Opciones de despliegue: runtime `ninfer` (formato nativo `.ninfer` v3); el autor dispone tambien del artefacto GGUF de origen para despliegue con llama.cpp u Ollama, aunque no se documenta compatibilidad explicita de Ollama con este modelo.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una generacion de cientos a miles de tokens por segundo en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma familia ni datos de rendimiento de terceros que permitan establecer una comparativa fiable. Por tamano y funcion (contenedor de prueba para runtime de inferencia), los candidatos habituales serian modelos de juguete de pocos millones de parametros, pero no se dispone de metricas de este artefacto mas alla de la evaluacion greedy 26/58.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| evolocal/inferyard-tiny-muse-glimmer-ninfer | No disponibles (estimacion < 10M) | 8.192 tokens | Apache 2.0 | `.ninfer` v3 | Hugging Face, 0 descargas |
| evolocal/inferyard-tiny-muse-glimmer-GGUF | No disponibles | 8.192 tokens | Apache 2.0 | GGUF | Hugging Face (origen del artefacto) |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Capacidad muy limitada: la evaluacion greedy de origen es de 26/58, lo que indica un rendimiento bajo en tareas generales; no debe usarse para produccion orientada a usuarios.
- Sesgos conocidos: no disponibles; al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos de genero, etnicos o culturales. El vocabulario "Chinese-enhanced" sugiere un sesgo hacia el chino en la cobertura de tokens.
- Riesgo de alucinacion: alto en terminos relativos, dado el reducido numero de capas y parametros; cualquier afirmacion factica generada debe tratarse con cautela.
- Limitaciones de contexto e idioma: la ventana es de 8.192 tokens, pero solo la mitad de las capas atienden contexto completo; las capas con atencion deslizante limitan a 512 tokens. Los idiomas declarados son solo chino e ingles, sin garantia de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion sin restricciones relevantes, siempre que se conserve el aviso de licencia y el fichero de atribucion; no se documentan clausulas adicionales de uso aceptable.
- Caveats para produccion: el artefacto tiene 0 descargas y 0 likes y fue publicado el 24 de diciembre de 2026 sin validacion comunitaria; el formato `.ninfer` v3 es propio del runtime `ninfer`, por lo que requiere esa herramienta concreta (no hay soporte documentado en vLLM, TGI, llama.cpp u Ollama para este contenedor). La cuantizacion exacta de los pesos embebidos no se detalla, lo que dificulta reproducir la evaluacion de referencia sobre el propio artefacto.
- Tokenizador y plantilla: la plantilla de chat usa una sintaxis propia (`to=self`, `to=user`, `<atem:function_calls>`) que debe respetarse literalmente si se quiere obtener una salida coherente; cualquier otro formato de prompt degradara la generacion.
- Trazabilidad: el inspector de artefacto incluido en la model card muestra una ruta local del autor (`/Users/guoxudong/...`), lo que indica una ejecucion de inspeccion en un entorno personal y no un pipeline de CI publico; el `artifact_id` es `d6c375c762354ce3b57ba057823e06e6`.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/evolocal/inferyard-tiny-muse-glimmer-ninfer
- Hugging Face del GGUF de origen: https://huggingface.co/evolocal/inferyard-tiny-muse-glimmer-GGUF
- Perfil del autor: https://huggingface.co/evolocal
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
