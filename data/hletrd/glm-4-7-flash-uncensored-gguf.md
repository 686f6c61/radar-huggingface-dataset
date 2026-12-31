# hletrd/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, una variante de la familia GLM-4 de arquitectura Mixture of Experts (MoE). La publica el usuario hletrd en Hugging Face con dos modificaciones sobre el modelo original: una cuantizacion a GGUF para inferencia en llama.cpp y un proceso de "abliteration" que elimina las capas de rechazo (refusal) del modelo, de modo que responde sin las restricciones de contenido habituales.

El modelo base lo desarrolla zai-org (Z.ai, el laboratorio asociado a Zhipu AI). Con aproximadamente 31.200 millones de parametros totales segun los metadatos del Hub, es un MoE de gran tamano disenado para generacion de texto conversacional. La relevancia de esta publicacion radica en que permite ejecutar un modelo de esta escala en hardware local mediante cuantizacion GGUF con matrices de importancia (imatrix), y en que el autor ha retirado los filtros de seguridad del modelo base para casos de uso donde el usuario necesita respuestas sin censura editorial.

El repositorio ocupa 170,6 GB, lo que indica que incluye multiples variantes de cuantizacion con distintos niveles de compresion. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face antes de descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia GLM-4 |
| Parametros totales | 31.221.488.576 (31,2 B aprox.) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (derivado de safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7-Flash emplea una arquitectura Mixture of Experts dentro de la familia GLM-4, segun los tags del repositorio (glm4-moe). Se trata de una variante "Flash", es decir, una version optimizada para inferencia con menor coste computacional que las variantes completas de la misma generacion. Con unos 31.200 millones de parametros totales, un diseno MoE permite activar solo una fraccion de la red por token, reduciendo el coste de inferencia frente a un modelo denso del mismo tamano. El numero exacto de parametros activos y expertos por capa no esta disponible en la informacion proporcionada.

Sobre el entrenamiento del modelo base no se dispone de datos en la informacion disponible: no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineamiento. La modificacion de este repositorio consiste en dos pasos: (1) un proceso de abliteration que identifica y suprime las direcciones de activacion responsables de los comportamientos de rechazo del modelo alineado, y (2) la cuantizacion a GGUF utilizando matrices de importancia (imatrix), una tecnica que pondera los canales de forma que los pesos mas criticos conservan mayor precision tras el redondeo.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Razonamiento y generacion de codigo y contenido tecnico propios de la familia GLM-4.
- Ejecucion local en llama.cpp, dado el formato GGUF.
- Compatibilidad con endpoints de servidores de inferencia (tag "endpoints_compatible").
- Comportamiento sin filtros de rechazo: el abliteration elimina las respuestas de negativa del modelo alineado, lo que permite respuestas directas ante solicitudes que el modelo base rechazaria.
- Capacidades multilingues: no disponibles (no se listan idiomas en el repo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Escritura creativa sin restricciones editoriales: el valor principal del abliteration es que el modelo no aplica rechazos automaticos ante temas sensibles o violentos en un contexto de ficcion, lo que lo hace adecuado para autores que necesitan dialogos o escenas sin intervencion del filtro de alineamiento.
- Investigacion en seguridad de IA y red-teaming: los investigadores pueden usar una contraparte sin rechazo de un modelo alineado para medir cuanto de la seguridad del modelo base depende de los filtros de RLHF frente a la propia capacidad generativa, comparando salidas entre el modelo original y la version uncensored.
- Evaluacion de alineamiento y jailbreaks: como referencia controlada en experimentos que comparan tasas de respuesta ante prompts adversarios entre modelos con y sin abliteration.
- Inferencia local en hardware propio: con formato GGUF y llama.cpp u Ollama, el modelo puede ejecutarse en estaciones de trabajo sin dependencia de APIs externas, util cuando la privacidad de las conversaciones es un requisito.
- Generacion de datos sinteticos para entrenamiento: al no rechazar solicitudes, puede producir datasets con tematica amplia, incluidos dominios donde el modelo alineado generaria rechazos, siempre que el uso final cumpla con la licencia MIT y la legislacion aplicable.
- Prototipado de aplicaciones conversacionales: integracion en prototipos de chatbots internos mediante servidores compatibles con la API de OpenAI (tag endpoints_compatible), evaluando calidad del GLM-4 Flash antes de invertir en el modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en concreto, ya que no se detallan los niveles de cuantizacion. Como referencia orientativa para un MoE de 31,2 B parametros en GGUF: en Q4 el peso de los archivos suele rondar los 18-20 GB, en Q5 en torno a 22-24 GB y en Q8 aproximadamente 33-35 GB; estos valores son estimaciones de la categoria y no datos del repositorio.
- GPU recomendadas: para las cuantizaciones mas grandes, GPUs con 24 GB o mas de VRAM (RTX 4090, RTX 5090, A6000) o multiples GPUs; para cuantizaciones reducidas puede ser posible en GPUs de 12-16 GB con offloading parcial a CPU.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 / 3090 (24 GB) con cuantizaciones Q4 o menores, condicionado al tamano real de los archivos que no se detalla.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros servidores GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo API de OpenAI.
- Latencia y throughput: no disponibles. Al ser un MoE, el throughput por token depende del modelo base y del hardware, pero no se han publicado numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/GLM-4.7-Flash-Uncensored-GGUF | 31,2 B (MoE) | no disponible | MIT | Gated en HF | Abliterated, GGUF con imatrix |
| zai-org/GLM-4.7-Flash (base) | 31,2 B (MoE) | no disponible | no disponible | HF | Modelo original alineado, sin abliteration |
| Otras versiones uncensored del mismo base | no disponible | no disponible | no disponible | no disponible | No identificadas en la informacion disponible |

La comparativa con otras familias (Qwen3 MoE, DeepSeek, Mistral) no esta disponible en la informacion proporcionada; no se han facilitado datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El abliteration no elimina la responsabilidad del usuario: el modelo respondera sin rechazos a solicitudes que pueden ser ilegales o daninas en su jurisdiccion; el uso debe ajustarse a la legislacion aplicable y a las politicas de la plataforma donde se despliegue.
- Riesgo elevado de alucinacion: es un caveat comun a los LLM y no hay datos especificos sobre la familia GLM-4 Flash en la informacion disponible; la supresion de capas de rechazo puede ademas reducir la calibracion de la confianza del modelo.
- El proceso de abliteration puede degradar capacidades: suprimir direcciones de activacion afecta tambien a otras funciones del modelo, por lo que es esperable cierta perdida de calidad frente al modelo base; no se han publicado evaluaciones cuantitativas del impacto.
- Sesgos conocidos: no documentados en el repositorio; el modelo base GLM-4 puede heredar sesgos de sus datos de entrenamiento, y el abliteration no los corrige.
- Idiomas soportados: no especificados; no se garantiza un rendimiento equivalente en castellano frente a chino o ingles (idiomas habituales de los modelos GLM).
- Contexto: la longitud de contexto no esta documentada en el repositorio, por lo que no debe asumirse una ventana concreta en produccion sin verificar el modelo base.
- Acceso restringido: el repo es gated y requiere aceptar condiciones; la licencia MIT no exime de cumplir los terminos de uso del modelo base zai-org/GLM-4.7-Flash, cuyas condiciones conviene revisar antes de un uso comercial.
- Repositorio de terceros: es una modificacion no oficial de un usuario independiente (hletrd), sin respaldo del autor original; la integridad y reproducibilidad de la cuantizacion no estan verificadas por zai-org.
- El repositorio de 170,6 GB contiene multiples archivos; descargar solo la cuantizacion necesaria para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Paper referenciado en los tags (arXiv 2508.06471): https://arxiv.org/abs/2508.06471
- llama.cpp (runtime recomendado para GGUF): https://github.com/ggml-org/llama.cpp
