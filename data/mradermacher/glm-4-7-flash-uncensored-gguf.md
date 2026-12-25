# mradermacher/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo hletrd/GLM-4.7-Flash-Uncensored, una variante "abliterated" (sin las capas de rechazo tipicas de los modelos alineados) de la familia GLM-4.7-Flash de Zhipu AI, con arquitectura MoE (mixture of experts) segun los tags del repositorio (glm4-moe). El trabajo de cuantizacion lo realiza mradermacher, un autor conocido en el ecosistema de modelos cuantizados para llama.cpp, y el modelo base es un derivado modificado por el usuario hletrd.

El modelo cuenta con aproximadamente 31.220 millones de parametros totales segun los metadatos del Hub, aunque al ser una arquitectura MoE el numero de parametros activos por token es menor (dato no disponible en la informacion proporcionada). Se distribuye bajo licencia MIT y esta etiquetado unicamente para ingles. Su relevancia practica radica en que ofrece cuantizaciones estaticas desde Q2_K (11,6 GB) hasta Q8_0 (33,3 GB), lo que permite ejecutar un modelo de ~31B en hardware de consumo o en servidores con VRAM limitada, a costa de una perdida de calidad progresiva en las cuantizaciones mas agresivas.

Al tratarse de una version "uncensored", el modelo no aplica los filtros de seguridad habituales, lo que lo hace interesante para investigacion sobre alineacion, red teaming y generacion de contenido sin restricciones, pero tambien lo convierte en una opcion arriesgada para despliegues de produccion orientados al publico general sin capas de moderacion adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tags: glm4, glm4-moe) |
| Parametros totales | 31.221.488.576 (~31,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas, sin imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia GLM-4.7-Flash con arquitectura MoE (mixture of experts), lo que implica que solo una fraccion de los 31,2 B de parametros se activa por token durante la inferencia, reduciendo el coste computacional frente a un modelo denso del mismo tamano. El modelo base es hletrd/GLM-4.7-Flash-Uncensored, que a su vez deriva de un modelo GLM-4.7-Flash de Zhipu AI al que se le ha aplicado una tecnica de "abliteration" para eliminar el comportamiento de rechazo aprendido durante el alineamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (como decodificacion especulativa o atencion lineal) en la informacion proporcionada. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1), generadas sin pesos ponderados ni imatrix, segun indica la propia model card del cuantizador.

## Capacidades

- Generacion de texto conversacional en ingles (tag: conversational).
- Razonamiento y generacion de codigo: capacidades esperables de la familia GLM-4.7, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Modo "uncensored": el modelo no aplica rechazos de seguridad tipicos, lo que permite generar contenido que modelos alineados bloquearian.
- Compatibilidad con vLLM y endpoints compatibles (tags: vllm, endpoints_compatible).
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y red teaming: el modelo permite estudiar como responde un modelo sin capas de rechazo ante prompts sensibles, comparandolo con la version alineada para analizar el efecto de la abliteration en el comportamiento.
- Evaluacion de cuantizaciones GGUF: la coleccion de 10 cuantizaciones (Q2_K a Q8_0) permite medir empiricamente la degradacion de calidad frente al modelo base, util para calibrar que nivel de cuantizacion es aceptable en un despliegue concreto.
- Inferencia local en hardware de consumo: las cuantizaciones Q2_K (11,6 GB) y Q3_K_S (13,7 GB) caben en GPUs de 16 GB como la RTX 4080/4090 o en configuraciones con RAM de sistema suficiente, permitiendo ejecutar un modelo de ~31B en un equipo personal.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros de seguridad de modelos alineados resultan demasiado restrictivos, siempre que el usuario asuma la responsabilidad del contenido generado.
- Prototipado de asistentes conversacionales en ingles: el modelo puede servir como base para experimentar con pipelines de chat multi-turno usando llama.cpp o servidores compatibles con la API de OpenAI.
- Despliegue en entornos aislados sin conexion: al ser archivos GGUF autocontenidos, pueden ejecutarse en infraestructura on-premise sin dependencias de servicios en la nube, util para entornos con requisitos de privacidad.
- Benchmarking de rendimiento de llama.cpp: las distintas cuantizaciones permiten comparar throughput y latencia entre niveles de compresion en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~11,6 GB de pesos, ~13-14 GB de VRAM total con overhead de contexto.
  - Q4_K_M: ~19,0 GB de pesos, ~21-22 GB de VRAM total.
  - Q8_0: ~33,3 GB de pesos, ~35-36 GB de VRAM total.
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 24 GB o mas (RTX 3090, RTX 4090, A6000, L40S); para Q8_0, A100 40 GB o H100. Para Q2_K/Q3_K, GPUs de 16 GB (RTX 4080, RTX 4090 con margen) o configuraciones con offload parcial a CPU.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q4_K_S en GPUs de 16-24 GB; las cuantizaciones Q5 y superiores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (tag vllm), servidores compatibles con endpoints OpenAI (tag endpoints_compatible). El modelo base en transformers/safetensors puede servirse con TGI o vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-GGUF (este) | ~31,2 B (MoE) | no disponible | MIT | GGUF | Abliterated, solo ingles, 10 cuantizaciones |
| hletrd/GLM-4.7-Flash-Uncensored | ~31,2 B (MoE) | no disponible | MIT | safetensors | Modelo base sin cuantizar del que deriva este |
| GLM-4.7-Flash (original, Zhipu AI) | no disponible | no disponible | no disponible | no disponible | Version alineada de la que parte la cadena de derivacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- Al ser una version "uncensored"/abliterated, el modelo no aplica filtros de seguridad y puede generar contenido danino, ilegal o eticamente problematico; no es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo de lenguaje, puede inventar hechos, especialmente en cuantizaciones agresivas como Q2_K o Q3_K_M (marcada como "lower quality" en la model card).
- Limitacion de idioma: etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitacion de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar despliegues con ventanas largas.
- Restricciones de licencia: MIT permite uso comercial, pero la cadena de derivacion (GLM-4.7-Flash de Zhipu AI -> hletrd -> mradermacher) podria estar sujeta a terminos adicionales del modelo original que no se detallan; conviene verificar antes de un uso comercial.
- Cuantizaciones estaticas sin imatrix: la model card indica que no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede implicar mayor perdida de calidad en niveles bajos frente a alternativas con imatrix.
- Repositorio recien creado (0 descargas, 0 likes en los metadatos): no hay evidencia de uso en comunidad ni validacion independiente de calidad.
- El tamano del repo (212,4 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#GLM-4.7-Flash-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
