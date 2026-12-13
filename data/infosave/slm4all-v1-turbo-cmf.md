# infosave/SLM4ALL-v1-Turbo-cmf

## Resumen

SLM4ALL-v1-Turbo-cmf es una cuantizacion del modelo SLM4ALL-v1, un pequeno modelo de lenguaje de 135 millones de parametros especializado en conversacion en ingles, desarrollado por el proyecto SLM4ALL. Lo relevante de esta publicacion no es el modelo en si, sino el formato en que se distribuye: un fichero CMF (Cortiq Model Format) pensado para el motor de inferencia `cortiq`, escrito en Rust sin dependencia de Python ni de frameworks de machine learning. El objetivo declarado es ejecutar un modelo conversacional en servidores con muy poca memoria, manteniendo un consumo de RAM fijo independientemente de la longitud del prompt.

La innovacion principal es la gestion del cache K/V: en lugar de crecer con cada token procesado, cada capa retiene un numero fijo de 1 284 filas exactas (las 4 primeras, las 512 mas recientes, 256 seleccionadas por relevancia semantica junto con las palabras previas y 512 de retorno por cabeza de atencion). Con ello, un prompt de 7 000 tokens ocupa 277 MB en total, pesos incluidos, frente a 564 MB con el cache K/V completo. En GPU (Metal, CUDA, Vulkan) el mismo fichero se ejecuta con el cache K/V completo.

Se ofrecen dos cuantizaciones: q8_2f de 138 MB en 8 bits (la opcion por defecto, con perplejidad 15,96 en WikiText-2) y q4tp de 87 MB en 4 bits con GPTQ y embeddings en 8 bits (perplejidad 17,29). Los pesos originales dan 15,85 en el mismo texto. La licencia es Apache 2.0 y el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SLM4ALL-v1); empaquetado en formato CMF para el motor cortiq |
| Parametros totales | 135 M (modelo base SLM4ALL-v1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como limite nominal; se documentan prompts de hasta 5 950 tokens y el cache K/V se mantiene fijo hasta 8 000 tokens |
| Tipos de cuantizacion | q8_2f (8 bits, por defecto) y q4tp (4 bits con GPTQ, embeddings en 8 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format); ficheros `SLM4ALL-v1-Turbo-q8_2f.cmf` (138 MB) y `SLM4ALL-v1-Turbo-q4tp.cmf` (87 MB) |
| Cache K/V | 1 284 filas exactas por capa (4 iniciales, 512 recientes, 256 de relevancia semantica, 512 de retorno por cabeza) |
| Motor de inferencia | cortiq (Rust, sin Python ni framework ML), version 0.9.42 o superior |
| Aceleracion | CPU, Metal, CUDA, Vulkan, DX12 |

## Arquitectura y entrenamiento

El modelo subyacente, SLM4ALL-v1, es un transformer decoder-only de 135 millones de parametros orientado a conversacion en ingles. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado; esa informacion corresponderia a la model card del modelo base, no incluida en la informacion disponible.

La aportacion tecnica de este artefacto es el formato CMF y la estrategia de retencion del cache K/V. Cada capa conserva un conjunto fijo de 1 284 filas: las 4 primeras posiciones, las 512 mas recientes, 256 filas seleccionadas por su relevancia para los hechos del texto junto con las palabras inmediatamente anteriores, y 512 filas a las que cada cabeza de atencion retorna con mayor frecuencia. La seleccion se realiza durante la lectura del texto, de modo que el pico de memoria es identico para 2 000 y para 8 000 tokens. Segun el autor, las conversaciones de hasta aproximadamente 1 300 tokens se comportan igual que el modelo sin comprimir. En GPU el fichero se ejecuta con el cache K/V completo, sin esta compresion.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas factuales breves (capitales, simbolos quimicos, datos basicos).
- Clasificacion de sentimiento y resumen de textos cortos en una sola frase.
- Generacion de codigo sencillo, con ejemplos de funciones Python (por ejemplo, comprobacion de primalidad).
- Recuperacion de informacion literal (codigos, contrasenas, numeros de habitacion) en textos largos: 43 aciertos de 48 en textos de 2 000 a 5 950 tokens, frente a 42 con el cache K/V completo.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`), con streaming de la respuesta.
- Multiples conversaciones simultaneas compartiendo pesos: cuatro chats de 5 950 tokens ocupan 581 MB en total.
- Procesamiento por turnos con lectura incremental: cada turno nuevo solo procesa los tokens nuevos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en servidores de bajos recursos: el modelo corre en CPU con un consumo de RAM fijo, lo que permite desplegarlo en instancias pequenas o dispositivos embebidos donde un modelo mayor no cabria.
- Extraccion de datos ocultos en documentos largos: recuperacion de codigos, contrasenas o identificadores embebidos en textos de hasta casi 6 000 tokens, con una tasa de acierto documentada de 43/48.
- Resumen de informes y actas: la model card muestra el resumen en una frase de un texto sobre la apertura de una biblioteca; adecuado para preprocesar documentos antes de pasarlos a un modelo mayor.
- Clasificacion de sentimiento en pipelines de moderacion o analisis de opiniones: respuestas de una sola palabra ("Negative.") con temperatura 0, faciles de parsear.
- Servicio local compatible con OpenAI: cualquier cliente de la API de OpenAI puede apuntar a `http://127.0.0.1:8080/v1`, lo que facilita integrarlo en prototipos sin cambiar codigo de aplicacion.
- Generacion de codigo auxiliar en entornos con restricciones: funciones Python simples generadas en CPU, util para autocompletado basico o ejemplos en documentacion.
- Despliegue multiinquilino ligero: con `CMF_SERVE_SLOTS=4`, cuatro conversaciones concurrentes de 5 950 tokens consumen 581 MB, lo que permite atender varias sesiones en un solo servidor modesto.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad y de velocidad en CPU, no de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | q8_2f | q4tp | Pesos originales |
|---|---|---|---|
| Perplejidad, WikiText-2 (4 096 tokens, K/V completo) | 15,96 | 17,29 | 15,85 |
| Tamano del fichero | 138 MB | 87 MB | no disponible |
| Precision de pesos | 8 bits | 4 bits (GPTQ), embeddings en 8 bits | no disponible |

| Metrica de inferencia (CPU, 8 vCPU) | Cache K/V fijo | Cache K/V completo |
|---|---|---|
| RAM con prompt de 7 000 tokens (pesos incluidos) | 277 MB | 564 MB |
| Velocidad de respuesta | 201 tok/s | 86,8 tok/s |
| Recuperacion de codigos ocultos (48 casos) | 43 aciertos | 42 aciertos |

## Requisitos de hardware

- VRAM/RAM estimada: el fichero q8_2f ocupa 138 MB y el q4tp 87 MB; con el cache K/V fijo, un prompt de 7 000 tokens consume 277 MB en total en CPU.
- CPU: funciona en CPU con 8 vCPU documentados, a 201 tok/s con cache fijo y 86,8 tok/s con cache completo.
- GPU: compatible con Metal (macOS), CUDA (compilacion con `--features cuda`), Vulkan y DX12; en GPU se usa el cache K/V completo, por lo que el consumo de memoria crece con el contexto.
- GPU de consumo: al tratarse de un modelo de 135 M de parametros, cabe holgadamente en cualquier GPU de consumo con unos pocos GB de VRAM; no se publican cifras concretas por modelo de GPU.
- Despliegue: motor `cortiq` (instalable con `cargo install cortiq-cli`, binarios precompilados en la pagina de releases), modo servidor con API compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 201 tok/s en CPU con 8 vCPU y cache fijo; no se publican datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion rigurosa con alternativas. La comparacion cualitativa se limita a la categoria de modelos pequenos (menos de 200 M de parametros) ejecutables en CPU:

| Modelo | Parametros | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|
| SLM4ALL-v1-Turbo-cmf | 135 M | hasta 8 000 tokens documentados con cache fijo | Apache 2.0 | CMF / cortiq |
| SLM4ALL-v1 (base) | 135 M | no disponible | no disponible | safetensors (presumiblemente) |
| Alternativas de menos de 200 M | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo muy pequeno (135 M de parametros): el conocimiento factual es limitado y el riesgo de alucinacion en preguntas abiertas es alto; los ejemplos de la model card se limitan a hechos triviales.
- Solo soporta ingles; no se declara capacidad multilingue.
- La compresion del cache K/V introduce perdida de informacion: segun el autor, las conversaciones de hasta unos 1 300 tokens se comportan igual que el modelo sin comprimir, pero mas alla la seleccion de filas puede descartar contexto relevante. La recuperacion de codigos ocultos es 43/48, no perfecta.
- En GPU se pierde la ventaja de memoria fija, ya que se usa el cache K/V completo.
- El servidor, por defecto, escucha en todas las interfaces y no comprueba API key; hay que usar `--host 127.0.0.1` para mantenerlo local.
- Requiere el motor `cortiq` version 0.9.42 o superior; no es compatible con ecosistemas estandar como transformers, llama.cpp u Ollama, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SLM4ALL-v1 deberia verificarse por separado.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos agenticos complejos.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que indica poca validacion externa de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/SLM4ALL-v1-Turbo-cmf
- Modelo base: https://huggingface.co/slm4all/SLM4ALL-v1
- Organizacion SLM4ALL: https://huggingface.co/slm4all
- Repositorio del motor y formato CMF: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Imagen de filas retenidas en memoria: https://huggingface.co/infosave/SLM4ALL-v1-Turbo-cmf/resolve/main/assets/kept_rows_en.png
