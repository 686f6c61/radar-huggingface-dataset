# mradermacher/Qwen4-35B-A3B-i1-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). El nombre indica una arquitectura con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE de activacion dispersa orientados a un equilibrio entre capacidad y coste de inferencia. El modelo base se distribuye bajo licencia Apache 2.0.

La ficha que nos ocupa no es el modelo original, sino una coleccion de cuantizaciones GGUF publicadas por mradermacher bajo el esquema i1 (imatrix), que incluye un amplio abanico de niveles de cuantizacion desde IQ1_S hasta Q6_K. Estas versiones estan pensadas para ejecucion local con llama.cpp y herramientas compatibles, reduciendo el peso en disco desde los 52 GB de Q6_K hasta los 20,8 GB de IQ1_S.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo mediante cuantizacion agresiva, manteniendo la ventaja de los parametros activos reducidos. La model card indica que el modelo base es multimodal (vision), aunque los ficheros mmproj se alojan en el repositorio estatico hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato real del safetensors; el nombre comercial indica 35B) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B); valor exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; incluye fichero imatrix |
| Idiomas soportados | ingles (segun la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts, en la que solo una fraccion de los parametros totales (los expertos enrutados) se activa por token. El dato real de parametros totales en safetensors es de 56.376.690.560, superior a los 35B que sugiere el nombre comercial, lo que puede deberse a la contabilizacion de embeddings, cabezas de salida o capas compartidas. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

Las cuantizaciones publicadas por mradermacher utilizan el esquema i1 con fichero imatrix, que calibra la cuantizacion con estadisticas de activacion para mejorar la calidad en niveles bajos de bits. La model card menciona que el modelo es multimodal (vision) y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico Qwen4-35B-A3B-GGUF. No se detalla ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (la model card etiqueta el modelo como conversational).
- Capacidades multimodales (vision): la model card indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Razonamiento y codigo: no confirmado en la informacion disponible, aunque es esperable en un modelo Qwen de esta generacion; no se aportan datos concretos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles; el resto no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (37 GB) o i1-IQ4_XS (32 GB) permiten ejecutar el modelo en una RTX 4090 de 24 GB solo si se descarga parte en RAM o se usa una configuracion multi-GPU; con i1-IQ2_M (25 GB) es viable en GPUs de 24 GB con offload parcial.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversational y puede usarse para construir chatbots multi-turno en local sin depender de APIs externas, gracias a la licencia Apache 2.0.
- Evaluacion de modelos MoE en investigacion: la disponibilidad de 23 niveles de cuantizacion permite estudiar la degradacion de calidad frente al tamano, comparando IQ frente a Q_K en el mismo modelo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp de forma local, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Tareas de vision en local: si se descargan los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto, util para prototipos de captioning o VQA.
- Fine-tuning y destilacion sobre el modelo base: al ser Apache 2.0, se puede usar el modelo original en safetensors como punto de partida para ajuste supervisado o para generar datos sinteticos.
- Pruebas de integracion con llama.cpp y Ollama: las cuantizaciones i1 son utiles para validar pipelines de inferencia con backend GGUF antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. IQ1_S requiere unos 21 GB, IQ2_M unos 25 GB, IQ3_M unos 28 GB, IQ4_XS unos 32 GB, Q4_K_M unos 37 GB, Q5_K_M unos 42 GB y Q6_K unos 52 GB (tamanos de fichero; la VRAM real es algo superior por el contexto y el estado de inferencia).
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q5_K_M, Q6_K) sin offload; RTX 4090 (24 GB) solo para IQ1/IQ2 con offload parcial a RAM; configuraciones multi-GPU (2x RTX 4090 o 2x RTX 3090) para IQ3/IQ4.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizaciones IQ1/IQ2 y offload parcial; para IQ3 en adelante se recomienda multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no son la via natural para estos ficheros GGUF i1.
- Latencia y throughput estimados: no disponibles. Al ser MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser superior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, cuantizado) | 56,4B (safetensors) | ~3B | no disponible | Apache 2.0 | GGUF i1 |
| Qwen4-35B-A3B (base) | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos alternativos. La comparacion mas directa es con el propio modelo base sin cuantizar, que ofrece mayor fidelidad a costa de un peso mucho mayor (697,8 GB de repositorio frente a 20-52 GB por cuantizacion).

## Limitaciones y advertencias

- Las cuantizaciones de muy baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- El modelo solo declara ingles en la model card; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos de evaluacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar los terminos del modelo base original en Qwen/Qwen4-35B-A3B.
- Los ficheros mmproj para vision no estan en este repositorio; hay que descargarlos del repositorio estatico Qwen4-35B-A3B-GGUF.
- El repositorio ocupa 697,8 GB en total; descargar todas las cuantizaciones no es practico, conviene seleccionar una sola.
- No hay informacion sobre tool calling ni soporte de agentes, por lo que no se recomienda asumir estas capacidades sin validacion previa.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
