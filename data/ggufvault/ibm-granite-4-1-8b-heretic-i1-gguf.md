# ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF

## Resumen

IBM-granite-4.1-8b-heretic-i1-GGUF es una coleccion de cuantizaciones GGUF de tipo IQ4_NL e IQ4_XS generadas con llama.cpp sobre el modelo heretic-org/IBM-granite-4.1-8b-heretic, a su vez derivado de ibm-granite/granite-4.1-8b. Lo publica el usuario ggufvault y esta pensado para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con soporte de plantilla Jinja2 embebida en el propio archivo.

El modelo base tiene 8.380.551.168 parametros, arquitectura GraniteForCausalLM y una ventana de contexto maxima de 131.072 tokens. La variante heretic aplica una modificacion de tipo abliteration orientada a reducir rechazos (el propietario de la model card reporta una caida de 409/416 a 5/416 rechazos sobre 416 prompts, con divergencia KL de 0,0285 respecto al modelo original).

La relevancia practica de esta ficha es doble: por un lado permite desplegar en hardware de consumo un modelo de 8,38B con contexto de 128K; por otro, conviene ser consciente de que las cuantizaciones IQ4 no lineales con proteccion de tensores Q8_0 en embeddings y cabeza de salida introducen una degradacion adicional sobre un modelo que ya llega modificado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer denso) |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS con proteccion de tensores Q8_0 en embeddings/salida; los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en el repo separado ggufvault/IBM-granite-4.1-8b-heretic-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con metadatos de transformers |
| Modelo base | heretic-org/IBM-granite-4.1-8b-heretic |
| Linaje upstream | ibm-granite/granite-4.1-8b |
| Tamano del repo | 9,8 GB |
| Plantilla de chat | Jinja2 embebida en el GGUF (compatible con --jinja), copiada del tokenizador del modelo base (6.099 caracteres) |
| Token EOS | `<|end_of_text|>` |

## Arquitectura y entrenamiento

La arquitectura subyacente es GraniteForCausalLM, un transformer denso de 8,38B parametros perteneciente a la familia Granite 4.1 de IBM. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento del modelo original ni si hubo fases de RLHF, DPO o RL verificable; esa informacion no esta disponible en los datos proporcionados.

La modificacion "heretic" del modelo base (abliteration) se aplica para reducir el comportamiento de rechazo. Segun las cifras que el propio autor copia del modelo base, el resultado son 5 rechazos sobre 416 prompts frente a 409/416 del modelo original, a cambio de una divergencia KL de 0,0285 respecto a granite-4.1-8b, lo que indica una alteracion medible de la distribucion de probabilidades.

Las cuantizaciones se generan con llama.cpp aplicando un perfil iMatrix ("i1-GGUF") denominado `sota_protect` y calibrado con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Ademas de los tensores IQ4, se fijan en Q8_0 las matrices de embedding y de salida para reducir el error de cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Jinja2 y contexto de hasta 131.072 tokens.
- Razonamiento y matematicas: el corpus de calibracion incluye gsm8k; la model card lista una seccion de benchmarks copiada del modelo base con metrica de rechazos y KL, pero no cifras de MMLU o GSM8K.
- Codigo: el dataset de calibracion incluye python_code_instructions_18k_alpaca, lo que sugiere cobertura de generacion de codigo en la calibracion, aunque no hay evaluacion de HumanEval en los datos.
- Tool calling y function calling: la plantilla de chat embebe un sistema de herramientas con etiquetas XML `<tools>` y `<tool_call>` y devolucion en JSON con `name` y `arguments`.
- Uso con documentos: la plantilla define un bloque `<documents>` con la instruccion de responder alineado con los hechos del documento.
- Modo conversacional con reduccion de rechazos: la variante heretic rebaja de 409/416 a 5/416 prompts rechazados.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (el tag y pipeline indican text-generation).

## Casos de uso

- Atencion al cliente local: con 131.072 tokens de contexto se pueden mantener conversaciones multi-turno largas e incluso historicos recortados en una sola peticion, con la plantilla Jinja2 cargada en Ollama o llama.cpp y sin salir de la infraestructura local.
- Agente con herramientas en intranet: la plantilla de chat define el formato `<tools>` / `<tool_call>` con argumentos JSON, por lo que se puede conectar el modelo a funciones internas (busqueda, bases de datos, ticketing) y parsear las llamadas de forma determinista.
- Asistente de pregunta-respuesta sobre documentacion: la plantilla ofrece un bloque `<documents>` con instruccion de ceñirse a los hechos suministrados, adecuado para RAG con presupuesto de contexto amplio.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en un servidor compatible con la API de OpenAI vía llama.cpp u Ollama, y usarse para autocompletar o explicar codigo dentro de un entorno de CI o de un IDE, sin dependencia de API externa.
- Evaluacion de modelos abliterated: como artefacto de investigacion, esta ficha permite comparar el efecto de IQ4_NL frente a K-quants del mismo modelo heretic sobre la tasa de rechazos y la calidad percibida en benchmarks propios.
- Prototipado en estacion de trabajo con GPU de consumo: la variante IQ4_XS cabe en GPUs de 8 a 12 GB, lo que sirve para iterar en prototipos de asistentes internos antes de pasar a un despliegue en servidor.
- Educacion y documentacion tecnica: la plantilla de chat con bloque de documentos hace viable un tutor local que responda ciñendose a apuntes o manuales cargados en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo copia dos metricas del modelo base heretic respecto al modelo original:

| Metrica | Este modelo (heretic) | Modelo original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definicion) |
| Rechazos | 5/416 | 409/416 |

No hay cifras de evaluacion especificas de las cuantizaciones IQ4_NL o IQ4_XS frente a los K-quants en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: un modelo de 8,38B en IQ4_XS ocupa aproximadamente 4,5-5 GB de pesos, mas overhead de contexto KV. En IQ4_NL el tamano sube ligeramente. Con 131.072 tokens de contexto la cache KV crece de forma significativa, por lo que en GPUs de consumo conviene recortar el contexto efectivo a 8K-32K.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) permiten IQ4 con contexto amplio; RTX 4070 Ti / 4080 (12-16 GB) funcionan con IQ4_XS y contexto moderado; A100 u H100 solo tienen sentido si se necesita servir multiples instancias o contexto maximo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con IQ4_XS y contexto limitado; en 6 GB es recomendable bajar a K-quants Q3/Q2 o tirar de CPU.
- Opciones de despliegue: llama.cpp (binario o servidor), Ollama, LM Studio, Jan, Open WebUI. Para servidor con API compatible con OpenAI, llama.cpp server con `--jinja` y la plantilla embebida.
- Latencia y throughput: no se han publicado cifras en la informacion disponible.
- Nota: la model card indica soporte de los K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/IBM-granite-4.1-8b-heretic-GGUF, utiles si se prioriza fidelidad frente a tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF (este) | 8,38B | 131.072 | IQ4_NL / IQ4_XS con iMatrix `sota_protect`; modelo base heretic (reduccion de rechazos) | apache-2.0 | GGUF en Hugging Face |
| ggufvault/IBM-granite-4.1-8b-heretic-GGUF | 8,38B | 131.072 | K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M; mismo modelo base heretic | apache-2.0 | GGUF en Hugging Face |
| heretic-org/IBM-granite-4.1-8b-heretic | 8,38B | 131.072 | Pesos completos sin cuantizar; es el modelo base de esta ficha | apache-2.0 | Hugging Face |
| ibm-granite/granite-4.1-8b | 8,38B | 131.072 | Modelo original de IBM, con comportamiento estandar frente a rechazos | apache-2.0 | Hugging Face |

Los datos de rendimiento comparativos entre cuantizaciones y frente al modelo original no estan disponibles mas alla de la divergencia KL y la tasa de rechazos copiadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos: no hay evaluacion publicada de sesgos en la informacion proporcionada; la modificacion abliteration reduce los rechazos, lo que puede aumentar la generacion de contenido sensible o inapropiado sin filtro.
- Alucinacion: el modelo puede inventar datos en ausencia de fuentes; la plantilla de chat proporciona un bloque de documentos para mitigar esto en RAG, pero no lo elimina.
- Limitaciones de contexto e idioma: no hay datos sobre idiomas soportados distintos del tag generico `language`; no se ha verificado el comportamiento en castellano.
- Licencia: apache-2.0 en el repo y en la model card, pero conviene verificar las condiciones del modelo base heretic-org/IBM-granite-4.1-8b-heretic y las politicas de uso aceptable de IBM Granite antes de un despliegue comercial.
- Efecto acumulado de dos intervenciones: al caracter heretic se suma la cuantizacion IQ4 no lineal; la divergencia KL reportada (0,0285) es respecto al modelo original y no mide la degradacion adicional introducida por IQ4.
- Contexto maximo real: 131.072 tokens es una capacidad nominal; en hardware de consumo la memoria KV limita el contexto operativo.
- Fecha de creacion muy reciente (diciembre de 2026) y solo 2023 descargas: la comunidad aun no ha publicado validaciones independientes.
- Plantilla Jinja2 extensa y especifica: requiere `--jinja` en llama.cpp y puede no ser interpretada igual por todos los runtimes; verificar el formateo de `<tool_call>` en el entorno de despliegue elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Modelo base (heretic): https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original upstream: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repo hermano con K-quants: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
