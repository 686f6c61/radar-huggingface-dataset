# asher577/focus-nla-qwen3-14b

## Resumen

Focus NLA (Qwen3-14B, capa 26) es un autoencoder en lenguaje natural (NLA, *natural language autoencoder*) desarrollado por el usuario asher577 sobre el modelo base Qwen/Qwen3-14B. No es un modelo conversacional al uso, sino una pareja de modelos de interpretabilidad: un *verbalizer* que traduce una activacion del *residual stream* a cuatro parrafos de texto en lenguaje natural, y un *reconstructor* que hace el camino inverso, convirtiendo esos parrafos en un vector que aproxima la activacion original.

El sistema opera sobre la salida de la capa 26 del decodificador de Qwen3-14B (dimension 5120) y fue entrenado con activaciones extraidas de conversaciones de WildChat. La innovacion principal es que la representacion intermedia es legible por humanos: cada lectura describe procedencia del texto, persona activa del modelo, creencias sobre el autor y objetivos inmediatos, con una fraccion de varianza explicada (FVE) del 70,6 % en el conjunto de validacion.

Es relevante ahora porque ofrece una via practica para auditar y monitorizar el estado interno de un LLM de 14B sin depender de sondas lineales especificas por tarea, con pesos publicados bajo licencia Apache 2.0 y un repositorio de codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-14B) en dos componentes: verbalizer completo y reconstructor truncado a 27 capas con cabeza lineal 5120 -> 5120 |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen3-14B tiene aproximadamente 14.800 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles (entrenado con conversaciones de WildChat) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face) mas `comp_mean_bias.npy` y ficheros de configuracion YAML/JSON |

## Arquitectura y entrenamiento

El sistema se compone de dos redes derivadas de Qwen3-14B. El verbalizer es un Qwen3-14B afinado que recibe un vector de activacion inyectado en su propio *residual stream* en la posicion de un token marcador (`㈎`, token 149705): en la salida de la capa 1 del decodificador, el residual `h` en esa posicion se sustituye por `h + |h| * x / |x|`. El modelo genera entonces cuatro parrafos dentro de etiquetas `<explanation>`, cada uno con un rol fijo: procedencia y contexto del texto, persona activa (prefijada con `Persona:`), creencias sobre quien escribio el texto y objetivos inmediatos. El reconstructor es un Qwen3-14B truncado a sus primeras 27 capas, con una cabeza lineal de 5120 a 5120 (`value_head.safetensors`); procesa cada parrafo envuelto en una plantilla `critic` y su ultimo estado oculto, reescalado a norma sqrt(d), se proyecta a un vector. La reconstruccion final es `x_hat = mu + sum_j AR(paragraph_j)`, donde `mu` es la activacion media del conjunto de entrenamiento.

El entrenamiento parte de activaciones de conversaciones de WildChat, tomando 10 posiciones de token por conversacion, todas en la posicion 50 o posterior. El arranque en caliente consiste en ajuste supervisado del verbalizer sobre descripciones de cuatro parrafos escritas por Claude del texto hasta cada posicion, y del reconstructor en la direccion inversa. Despues se aplica RL con GRPO durante 1.000 pasos (256 activaciones x 8 muestras por paso), con recompensa basada en la calidad de reconstruccion de los parrafos sumados. El verbalizer se entrena como LoRA de rango 128 con penalizacion KL de 0,01 respecto al arranque en caliente, y el reconstructor como LoRA de rango 64; ambos LoRA van fusionados en los pesos publicados. La metrica FVE (fraccion de varianza explicada) se define como `1 - MSE(n(x_hat), n(x)) / 0.526`, con `n` reescalando a norma sqrt(d) y 0,526 la varianza de las activaciones normalizadas del conjunto de entrenamiento.

## Capacidades

- Interpretacion de activaciones del *residual stream* de la capa 26 de Qwen3-14B: dado un vector de 5120 dimensiones, produce cuatro parrafos en lenguaje natural describiendolo.
- Reconstruccion inversa: dado un parrafo de texto, devuelve un vector de 5120 dimensiones que contribuye a aproximar la activacion original.
- Descomposicion semantica en cuatro roles fijos (procedencia, persona, creencias sobre el autor, objetivos inmediatos).
- Lectura condicionada al token: describe el estado del modelo en la posicion del token leido, no una transcripcion del texto.
- Soporte de conversacion mediante la bandera `--chat` del script de inicio rapido, que lee el ultimo token del mensaje en lugar de los tokens que anade la plantilla.
- Aviso automatico en tokens *sink* (activaciones con norma superior a 10 veces la mediana), cuya lectura no es fiable.
- No es un modelo de proposito general: no se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso fuera del protocolo NLA.

## Casos de uso

- Auditoria de representaciones internas en investigacion de interpretabilidad: cargar el verbalizer y leer activaciones de la capa 26 en posiciones concretas de una conversacion para inspeccionar que informacion contextual esta codificada en el estado del modelo.
- Monitorizacion de persona y objetivos del modelo: los parrafos `Persona:` y de objetivos inmediatos permiten detectar cambios de comportamiento o deriva de rol en despliegues de Qwen3-14B sin necesidad de sondas entrenadas por tarea.
- Analisis de robustez ante *prompt injection*: leer la activacion en el token final de un mensaje para comprobar si el modelo interpreta el texto como instruccion, contexto o creencia sobre el autor, util para diagnosticar respuestas anomalas.
- Validacion de reconstruccion como metrica de calidad: usar el reconstructor para medir FVE sobre activaciones propias y comparar con el 70,6 % reportado, verificando si una distribucion de entrada se parece a la del entrenamiento (WildChat).
- Estudio de sesgos y creencias sobre el autor: el tercer parrafo describe lo que el modelo cree sobre quien escribio el texto, lo que permite analizar sesgos demograficos o de estilo codificados en la representacion.
- Depuracion de fallos en cadenas de razonamiento: inspeccionar la activacion en el ultimo token antes de una respuesta erronea para ver si la procedencia o los objetivos descritos son coherentes con el contexto esperado.
- Investigacion comparativa de capas: el mismo protocolo puede aplicarse a otras capas o modelos base, usando este como referencia metodologica con pesos y codigo publicados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| FVE (fraccion de varianza explicada) | 70,6 % | Held-out, ultima evaluacion (paso 990 de 1.000) |
| Varianza de activaciones normalizadas del pool | 0,526 | Conjunto de entrenamiento (denominador de FVE) |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35 GB para el flujo completo del script de inicio rapido, segun la model card.
- Espacio en disco: 49 GB para el repositorio del NLA mas 30 GB para Qwen/Qwen3-14B descargado por separado.
- GPU recomendadas: una GPU con al menos 35 GB de memoria, como A100 40 GB, A100 80 GB, H100 o L40S 48 GB. No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en bf16 con el flujo completo.
- Opciones de despliegue: el repositorio `nla` con `scripts/hf_quickstart.py` (instalacion con `pip install -e . einops`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de carga: al cargar el reconstructor aparece un aviso de que `lm_head.weight` y `model.norm.weight` se inicializan de nuevo; es esperado, porque el reconstructor lee la ultima capa del decodificador directamente y sustituye ambas por identidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Focus NLA (Qwen3-14B, capa 26) | Base Qwen3-14B (~14,8B); reconstructor truncado a 27 capas | No disponible | Autoencoder en lenguaje natural para interpretabilidad | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-14B | ~14,8B | No disponible en esta ficha | LLM generalista, base del NLA | Apache 2.0 | Hugging Face |
| Sondas lineales especificas por tarea | No aplica | No aplica | Clasificadores entrenados sobre activaciones | Variable | Depende del estudio |

No se dispone de datos de benchmarks comparativos entre Focus NLA y otros autoencoders en lenguaje natural o esparsos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Las lecturas solo son fiables en posiciones de token 50 o posteriores; tokens anteriores estan fuera de la distribucion de entrenamiento.
- Los tokens *sink* (norma de activacion superior a 10 veces la mediana, como el salto de linea final de la plantilla de chat de Qwen3-14B en la capa 26) producen lecturas no fiables, y la FVE no lo detecta porque esas activaciones apuntan en direccion casi identica y se reconstruyen bien. El script de inicio rapido avisa en esos tokens.
- Una lectura es la descripcion del verbalizer sobre la activacion, no una transcripcion del texto: las frases entrecomilladas y los detalles concretos pueden ser erroneos y deben contrastarse con la entrada.
- El reconstructor truncado no usa `lm_head` ni `model.norm`; cargarlo produce avisos de inicializacion esperados que pueden confundirse con errores.
- El sistema esta entrenado con activaciones de WildChat; distribuciones de entrada muy distintas pueden reducir la FVE sin aviso explicito.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben respetarse.
- Al ser un modelo de investigacion con 0 descargas y 0 likes, no hay validacion independiente de los resultados reportados (FVE 70,6 %).
- No se documentan idiomas soportados ni longitud de contexto del verbalizer, lo que limita su uso en produccion multilingue sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/focus-nla-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de codigo `nla` (referenciado en la model card, sin URL directa en la informacion disponible): incluye `nla/` con helpers de inferencia y `scripts/hf_quickstart.py`
- Paper, blog o demo: no disponibles en la informacion proporcionada
