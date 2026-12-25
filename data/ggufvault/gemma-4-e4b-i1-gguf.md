# ggufvault/gemma-4-E4B-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo multimodal `google/gemma-4-E4B`, publicado por el usuario ggufvault el 14 de diciembre de 2026. No es un modelo entrenado desde cero: es una conversión a formato llama.cpp de los pesos oficiales de Google, generada mediante cuantización iMatrix con perfil de protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`).

El modelo resuelve el problema de ejecutar un modelo multimodal de aproximadamente 7.500 millones de parámetros (etiquetado como 8,00B en la model card) en hardware de consumo, sin depender de infraestructura en la nube. Incluye archivos `mmproj` para procesar imagen junto con texto, por lo que cubre el pipeline `image-text-to-text` y el etiquetado `any-to-any`.

Su relevancia inmediata es práctica: las cuantizaciones iMatrix `IQ4_NL`, `IQ4_XS` e `IQ3_M` ocupan entre 5,56 GB y 6,05 GB, con requisitos mínimos de RAM/VRAM de entre 6,8 GB y 7,3 GB, lo que permite inferencia local en GPU de gama media y en equipos con 8 GB de memoria unificada. El repositorio se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (multimodal imagen-texto) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; 8,00B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de configuracion usan `num_ctx 8192` |
| Tipos de cuantizacion | GGUF iMatrix: IQ4_NL, IQ4_XS, IQ3_M (los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en otro repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj` |
| Tamano del repositorio | 17,5 GB en total |
| Parametros de generacion por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Tokens de parada | `<turn|>`, `<eos>` |
| Formato de prompt | Gemma 4 Turn Format (`<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`) |
| Descargas / likes | 4662 descargas, 0 likes (a 24-12-2026) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, la clase multimodal de la familia Gemma 4, orientada a tareas de imagen-texto y `any-to-any`. El repositorio no documenta detalles internos de la arquitectura base (numero de capas, dimensiones, mecanismo de atencion, codificador de vision) ni el proceso de entrenamiento del modelo original: no hay informacion sobre volumen de tokens, composicion del dataset, RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica documentada pertenece a la cuantizacion, no al entrenamiento. Los archivos se generan con llama.cpp aplicando iMatrix (importancia por tensor) sobre un corpus de calibracion estratificado denominado `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuta con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens, combinando chat multi-turno, function calling, razonamiento matematico con cadena de pensamiento y codigo. El perfil `sota_protect` protege determinados tensores sensibles durante la cuantizacion. El resultado son pesos de 4,50 bpw (IQ4_NL), 4,25 bpw (IQ4_XS) y 3,66 bpw (IQ3_M).

## Capacidades

- Generacion de texto y conversacion multi-turno con el formato de turnos de Gemma 4.
- Comprension de imagenes: el pipeline declarado es `image-text-to-text` y los archivos `mmproj` permiten entrada de imagen junto con texto.
- Flujo `any-to-any` segun los etiquetados del repositorio (no se detalla que combinaciones adicionales de modalidades estan soportadas).
- Soporte de function calling / tool calling nativo a traves de `--jinja` en `llama-server`, exponiendo una API compatible con OpenAI.
- Razonamiento y matematicas: el corpus de calibracion incluye `gsm8k`, lo que indica que el modelo base trabaja problemas aritmeticos con cadena de pensamiento.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo en Python (`python_code_instructions_18k_alpaca`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible; no se menciona en la model card.

## Casos de uso

- Atencion al cliente automatizada local: el modelo puede gestionar conversaciones multi-turno con plantilla de turnos estandarizada y tokens de parada definidos (`<turn|>`, `<eos>`), desplegado con `llama-server` detras de un frontend compatible con OpenAI como Open WebUI.
- Asistentes de documentacion con imagenes: al aceptar imagen y texto, sirve para describir capturas de pantalla, diagramas de arquitectura o graficos en una herramienta interna de soporte tecnico, ejecutandose con `llama-mtmd-cli` y `--mmproj-auto`.
- Automatizacion de extraccion de datos de capturas: por ejemplo, leer tablas o formularios en imagenes y devolver JSON estructurado, aprovechando el soporte de tool calling con `--jinja` para forzar el esquema de salida.
- Generacion de codigo en pipelines internos: el modelo puede integrarse como servicio local en un editor o en un flujo de revision de parches; la cuantizacion IQ4_XS (5,93 GB) permite correrlo junto al resto del entorno de desarrollo en una sola GPU.
- Razonamiento matematico asistido: util para prototipos educativos o de analisis de problemas aritmeticos con cadena de pensamiento, al haber sido calibrado con muestras de `gsm8k`.
- Agente de escritorio con llamadas a herramientas: mediante un servidor compatible con OpenAI (`http://127.0.0.1:8080/v1`) y `llama-swap`, el modelo actua como backend de un agente de varios pasos que invoca funciones locales.
- Despliegue en equipos sin conexion o con requisitos de privacidad: inferencia completamente local en ~7 GB de memoria, adecuada para entornos donde no se pueden enviar imagenes ni texto a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe comparaciones cualitativas entre cuantizaciones (por ejemplo, que IQ4_NL supera a Q4_K_S con tamano similar y que IQ3_M supera a Q3_K_M), pero no aporta metricas numericas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para esta conversion ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la model card:
  - IQ4_NL: 6,05 GB de pesos, minimo ~7,3 GB de RAM/VRAM.
  - IQ4_XS: 5,93 GB de pesos, minimo ~7,2 GB de RAM/VRAM (recomendado como equilibrio general).
  - IQ3_M: 5,56 GB de pesos, minimo ~6,8 GB de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. Con ~7 GB de requisito minimo cabe en GPU de consumo con 8 GB de VRAM y superiores; el repositorio no cita A100, H100 ni RTX 4090 de forma explicita.
- Cabe en GPU de consumo: si, en el rango de 8 GB de VRAM en adelante, segun los minimos declarados. Para contextos superiores a 8192 tokens habria que sumar la memoria de la cache KV, no cuantificada en la model card.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (via Modelfile), LM Studio, Jan, Open WebUI y llama-swap. El repositorio esta marcado como `endpoints_compatible`.
- Ajuste de capas a GPU: el ejemplo oficial usa `-ngl 99`, es decir, descarga completa del modelo en GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-i1-GGUF (este repo) | ~7,5B (8,00B segun model card) | no disponible | GGUF IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | Sin benchmarks publicados |
| google/gemma-4-E4B | ~7,5B (8,00B segun model card) | no disponible | Pesos originales (transformers) | Apache 2.0 (segun este repo) | Sin benchmarks publicados en la informacion disponible |
| ggufvault/gemma-4-E4B-GGUF | ~7,5B | no disponible | GGUF K-quants: Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Sin benchmarks publicados en la informacion disponible |
| Otras alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada con cifras es frente a los K-quants del propio autor (IQ4_NL se declara superior a Q4_K_S en tamano equivalente; IQ3_M superior a Q3_K_M), sin cifras de evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion en la model card; al ser una cuantizacion del modelo base, hereda los sesgos de `google/gemma-4-E4B`, no evaluados en este repositorio.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad; la calibracion con `OpenHermes-2.5` y `gsm8k` no equivale a una evaluacion independiente.
- Perdida de calidad por cuantizacion: IQ3_M (3,66 bpw) e IQ4_XS (4,25 bpw) degradan la precision respecto a los pesos originales; el autor recomienda IQ4_XS o IQ4_NL frente a IQ3_M. No se cuantifica la degradacion con metricas.
- Contexto: la model card no declara la longitud de contexto maxima del modelo; los ejemplos usan `num_ctx 8192`. Usar valores mayores implicaria riesgo de degradacion no verificado.
- Idiomas: no disponibles; no se puede asumir soporte multilingue a partir de este repositorio.
- Licencia: Apache 2.0 segun la model card y los metadatos del Hub, lo que permite uso comercial, pero conviene verificar los terminos del modelo base `google/gemma-4-E4B` antes de produccion, ya que las licencias de la familia Gemma han variado historicamente.
- Formato de prompt: es imprescindible respetar el Gemma 4 Turn Format y declarar los tokens de parada `<turn|>` y `<eos>`; de lo contrario, el modelo puede continuar generando texto fuera de turno.
- Tool calling: requiere activar `--jinja` en `llama-server`; sin ese flag no hay llamadas a funciones nativas.
- Vision: necesita el proyector `mmproj` correspondiente; los comandos de ejemplo usan `--mmproj-auto`, que debe comprobarse que descarga el proyector correcto.
- Soporte de shards: si algunos archivos se reparten en `00001-of-0000N.gguf`, hay que descargar todos los fragmentos y pasar solo el primero al runtime.
- Repositorio de terceros: no es un lanzamiento oficial de Google; la cuantizacion la mantiene ggufvault y cuenta con 0 likes y 4662 descargas en el momento de la consulta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_NL.gguf
- Archivo IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_XS.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
