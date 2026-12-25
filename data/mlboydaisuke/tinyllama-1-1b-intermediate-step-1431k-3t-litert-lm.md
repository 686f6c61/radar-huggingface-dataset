# mlboydaisuke/TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM

## Resumen

TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM es una conversion cuantizada en formato LiteRT-LM del modelo TinyLlama-1.1B-intermediate-step-1431k-3T, publicada por el usuario mlboydaisuke. Su proposito es empaquetar un modelo de lenguaje de 1.100 millones de parametros en un unico fichero `.litertlm` de aproximadamente 651 MB para ejecutarlo en dispositivos moviles Android mediante la libreria LiteRT-LM, el runtime de Google para modelos en el borde.

Se trata de un modelo base derivado de TinyLlama, entrenado originalmente con 3 billones de tokens sobre una arquitectura transformer decoder-only. La conversion aplica una receta de cuantizacion int4, lo que reduce el peso del fichero de ~2,2 GB (pesos en fp16) a unos 651 MB. La unica plataforma verificada por el autor es un Pixel 8a en CPU con LiteRT-LM v0.19.0, con resultados de continuacion de texto coincidentes en 8 de 8 pruebas en movil y 7 de 8 en CPU de Linux.

Es relevante ahora porque demuestra el flujo de conversion de modelos Hugging Face a LiteRT-LM mediante la herramienta hf-to-litertlm, facilitando despliegues locales en terminales Android sin conexion y con requisitos de memoria muy reducidos. La model card subraya que es un modelo base sin plantilla de chat, orientado a continuacion de texto y no a instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama) |
| Parametros totales | 1.100 millones (1.1B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (receta `int4` de hf-to-litertlm) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del fichero | 651.138.512 bytes (~651 MB) |
| sha256 | `5001cdeef814326bb9cccd604e2c8d047304c5921569db8b4556ea7807576645` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de TinyLlama-1.1B, un transformer decoder-only denso con 1.100 millones de parametros. Segun la model card, el modelo original se entreno sobre 3 billones de tokens (step 1431k-3T). No se detalla en la informacion disponible la composicion del dataset, la funcion de perdida ni si se aplicaron tecnicas de alineacion como RLHF o DPO; TinyLlama se publica como modelo base sin ajuste instructivo.

La innovacion de esta publicacion no esta en el entrenamiento, sino en el proceso de conversion: se aplico la herramienta hf-to-litertlm sobre la revision `59f6f375b26b` del modelo base con la receta `int4`, generando un unico fichero compatible con el runtime LiteRT-LM. El autor verifico que las continuaciones coinciden con el modelo original comparando los primeros tokens generados: 7 de 8 pruebas superadas en CPU de Linux y 8 de 8 en CPU del Pixel 8a (se requerian 6). En GPU (`--backend=gpu`) el fichero carga y produce la misma continuacion, aunque solo se puntuaron las continuaciones en CPU.

## Capacidades

- Generacion y continuacion de texto en modo base: completa el texto proporcionado.
- No dispone de plantilla de chat ni de ajuste instructivo: no esta disenado para seguir instrucciones ni para conversaciones multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Idiomas: no disponible (el modelo base TinyLlama se asocia habitualmente al ingles, pero la informacion disponible no lo confirma).
- Capacidades especiales: ejecucion en CPU de Android mediante LiteRT-LM v0.19.0, con decodificacion asincrona opcional (`--async`) y muestreo configurable (`--sampler_top_k`, `--sampler_seed`).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Autocompletado de texto en aplicaciones Android offline: el fichero `.litertlm` de 651 MB puede empaquetarse en una app y ejecutarse en CPU, permitiendo completar frases o sugerir texto sin conexion.
- Prototipado de modelos locales en movil: util para desarrolladores que quieren validar el runtime LiteRT-LM y el flujo de conversion hf-to-litertlm antes de adoptar modelos mas grandes.
- Generacion de texto en entornos con memoria muy restringida: con cuantizacion int4 y ~651 MB de peso, encaja en dispositivos con 2-4 GB de RAM libre.
- Evaluacion de pipelines de decodificacion y sampling: los parametros `--sampler_top_k`, `--sampler_seed` y `--max_output_tokens` permiten estudiar el comportamiento de la generacion con prompts de continuacion.
- Pruebas de regresion de conversion de modelos: las comprobaciones de coincidencia de primeros tokens frente al modelo original sirven como referencia para validar nuevas conversiones a LiteRT-LM.
- Bases para experimentos academicos de LLMs en el borde: apropiado para investigacion sobre costes de inferencia y consumo energetico en Android, al ser un modelo base pequeno y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comprobaciones de coincidencia de continuaciones de texto:

| Comprobacion | Resultado |
|---|---|
| 8 continuaciones en CPU de Linux, primeros tokens frente al modelo original | 7/8 superadas (se requerían 6) |
| 8 continuaciones en CPU del Pixel 8a frente al modelo original | 8/8 superadas (se requerían 6) |
| Carga en GPU (`--backend=gpu`) | Carga correctamente; continuacion igual a la del modelo original |

No se proporcionan cifras de latencia ni de throughput; la model card indica que la velocidad sigue en ajuste.

## Requisitos de hardware

- Peso del fichero: 651.138.512 bytes (~651 MB) en cuantizacion int4.
- Dispositivo probado: Pixel 8a (Android arm64) con backend CPU y LiteRT-LM v0.19.0.
- Backend GPU: soportado (`--backend=gpu`) y verificado para carga y generacion, aunque el autor solo puntuo las continuaciones en CPU.
- Cabe en dispositivos moviles de gama media y en GPU de consumo; no se especifican modelos concretos de GPU de escritorio.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `.litertlm` esta pensado para el runtime LiteRT-LM.
- Despliegue en Android documentado: compilacion de `litert_lm_advanced_main` y sus `.so` para arm64 Android, copia via `adb push` a `/data/local/tmp/llm` y ejecucion con `--model_path`, `--backend=cpu` y `--num_cpu_threads=1`.
- Latencia y throughput: no disponibles (la model card indica que la velocidad sigue ajustandose).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM | 1.1B | `.litertlm` | int4 | Apache-2.0 | Objetivo: Android / LiteRT-LM |
| TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T | 1.1B | safetensors (Hugging Face) | no aplica | Apache-2.0 | Modelo base original, sin cuantizar |
| Otros modelos TinyLlama en formatos de borde (GGUF, etc.) | 1.1B | no disponible | no disponible | Apache-2.0 | No se dispone de datos concretos en la informacion consultada |

No se dispone de resultados de benchmarks comparativos que permitan evaluar el rendimiento relativo frente a alternativas de mayor tamano.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no cumple instrucciones ni mantiene la estructura de una conversacion.
- Riesgo de alucinacion propio de un modelo de 1.1B parametros entrenado en el periodo de desarrollo de TinyLlama; no se han publicado evaluaciones de fidelidad factual.
- Contexto: no se especifica la longitud de ventana soportada en el fichero `.litertlm`; la informacion disponible no permite confirmarla.
- Idiomas: no hay lista oficial de idiomas soportados en esta ficha; el uso en castellano no esta documentado.
- La cuantizacion int4 puede degradar ligeramente la calidad de las continuaciones; el autor solo valida los primeros tokens, no la generacion completa.
- Solo se ha probado en un Pixel 8a (CPU) con LiteRT-LM v0.19.0; otros dispositivos Android, versiones del runtime o backends no estan verificados.
- No se documenta soporte de tool calling ni uso en agentes; no debe asumirse.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos; conservar el fichero `LICENSE`.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/TinyLlama-1.1B-intermediate-step-1431k-3T-LiteRT-LM
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Runtime LiteRT-LM: no disponible (no se incluye enlace en la informacion consultada)
