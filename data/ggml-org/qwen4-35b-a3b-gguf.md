# ggml-org/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba). Con 55.518 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, emplea 256 expertos enrutados mas un experto compartido por capa, junto con una capa MTP (multi-token prediction) para decodificacion especulativa. Su pipeline es image-text-to-text, lo que indica capacidad de procesar imagenes ademas de texto.

El repositorio ggml-org/Qwen4-35B-A3B-GGUF es una conversion y cuantizacion del modelo base Qwen/Qwen4-35B-A3B al formato GGUF, optimizada para su ejecucion en llama.cpp y en la aplicacion Llama. Incluye una tabla PLE (probablemente positional/lookup embedding) de 20.000 millones de parametros en formato n-gram, cargada de forma perezosa desde disco, y un mmproj Q8_0 para el codificador de vision.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B con solo 3B activos en hardware de consumo mediante cuantizaciones agresivas (Q2_K, Q4_K_M, Q8_0), manteniendo el codificador de vision y la decodificacion especulativa. La licencia Apache 2.0 facilita su uso comercial, y sus mas de 1,1 millones de descargas reflejan una adopcion notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados + 1 compartido por capa, capa MTP y tabla PLE n-gram |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q2_K (con expertos down en Q4_K), IQ4_NL para tabla PLE; sidecars MTP en BF16, Q8_0 y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 256 expertos enrutados y un experto compartido por capa, lo que resulta en unos 3.000 millones de parametros activos por token sobre un total de 55,5B. Incorpora una capa MTP (multi-token prediction) que habilita decodificacion especulativa, y una tabla PLE n-gram de 20.000 millones de parametros que se carga de forma perezosa desde disco con `--lazy-mode auto`, evitando su residencia en RAM. El pipeline image-text-to-text indica la presencia de un codificador de vision, empaquetado en el repositorio como mmproj en Q8_0.

La conversion a GGUF la realiza la herramienta ggml-org/convert. Las cuantizaciones Q8_0 y Q4_K_M se generan sin imatrix; la tabla PLE de 20B se almacena en IQ4_NL. En Q2_K, los expertos gate/up enrutados se cuantizan a Q2_K mientras que los expertos down permanecen en Q4_K, y los tensores gate/up de Q2_K se calibran con la imatrix de pcuenq/qwen4-imatrix. Los tensores pequenos no-expertos (embeddings, atencion, expertos compartidos, PLE) se mantienen en Q8_0, y las hyper-connections en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el codificador de vision incluido en mmproj Q8_0.
- Decodificacion especulativa mediante la capa MTP y los sidecars BF16/Q8_0/Q4_0, que aceleran la generacion.
- Ejecucion eficiente en llama.cpp gracias a los 3B parametros activos del esquema MoE.
- Carga perezosa de la tabla PLE n-gram para reducir el uso de RAM.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede mantener conversaciones multi-turno combinando texto e imagenes, aprovechando el codificador de vision y la ventana de contexto del modelo base para tareas como descripcion de imagenes o preguntas sobre capturas.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a la cuantizacion Q4_K_M y a los 3B parametros activos, es viable ejecutarlo en GPUs consumer con VRAM limitada mediante llama.cpp, sirviendo como asistente personal sin conexion.
- Prototipado rapido de aplicaciones multimodales: el comando `llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF` permite levantar un endpoint compatible con la API de OpenAI (tag endpoints_compatible) para integrar el modelo en aplicaciones existentes sin infraestructura dedicada.
- Generacion aumentada por recuperacion (RAG) sobre documentos con imagenes: el modelo puede procesar paginas escaneadas o diagramas junto con texto recuperado, siendo util en asistentes documentales internos.
- Evaluacion e investigacion de arquitecturas MoE: la disponibilidad de multiples cuantizaciones (Q2_K, Q4_K_M, Q8_0) y sidecars MTP permite estudiar el impacto de la cuantizacion y la decodificacion especulativa en calidad y latencia.
- Servicio de inferencia economico en CPU/GPU mixto: la carga perezosa de la tabla PLE y la cuantizacion de los expertos reducen los requisitos de memoria, permitiendo servir el modelo en servidores con RAM limitada para tareas de baja concurrencia.
- Fine-tuning o destilacion sobre el modelo base: al estar disponible el modelo original en safetensors con licencia Apache 2.0, se puede adaptar a dominios especificos y luego cuantizar a GGUF para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q8_0 ronda los 55-60 GB; Q4_K_M aproximadamente 30-35 GB; Q2_K en torno a 18-22 GB. La tabla PLE de 20B en IQ4_NL se carga de forma perezosa desde disco y no reside en RAM por defecto.
- GPU recomendadas: A100 80GB o H100 para Q8_0; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M; GPUs con 16-24 GB pueden intentar Q2_K, aunque con posible offload a CPU.
- Cabe en GPU consumer: si, en RTX 4090 con Q4_K_M o Q2_K; en GPUs de 16 GB probablemente requiera offload parcial a CPU.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4_moe`, PR #33626), aplicacion Llama (`llama serve`), y cualquier frontend compatible con GGUF y endpoints OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 55,5B | ~3B | no disponible | Apache 2.0 | GGUF / safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; como modelo entrenado con datos web, es probable que herede sesgos, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; el modelo puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento o con imagenes ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la tabla imatrix de pcuenq/qwen4-imatrix.
- Requiere una build especifica de llama.cpp con soporte `qwen4_moe` (PR #33626); versiones anteriores no cargaran el modelo.
- Las cuantizaciones Q2_K pueden degradar la calidad de forma notable; Q4_K_M y Q8_0 son las opciones recomendadas para produccion.
- La carga perezosa de la tabla PLE depende de `--lazy-mode auto`; configuraciones incorrectas pueden aumentar el uso de RAM o ralentizar la inferencia.
- Los sidecars MTP deben coincidir con la cuantizacion elegida para que la decodificacion especulativa funcione correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imatrix de calibracion: https://huggingface.co/pcuenq/qwen4-imatrix
- Herramienta de conversion: https://github.com/ggml-org/convert
- PR de soporte `qwen4_moe` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Aplicacion Llama: https://llama.app
