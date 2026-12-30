# FrodoBagginz/Ministral-3-3B-DGT-GGUF

## Resumen

Ministral-3-3B-DGT-GGUF es una conversion a formato GGUF de un ajuste fino sobre Ministral 3B, un modelo de lenguaje de tipo vision-language (VLM) de la familia Mistral. El repositorio lo publica el usuario FrodoBagginz y se presenta como un modelo conversacional orientado a despliegue local mediante llama.cpp. Los pesos completos declarados en los metadatos del Hub son 3.429.006.336 parametros, lo que lo situa en la categoria de modelos de 3B.

El modelo se ha ajustado y convertido con la libreria Unsloth, segun indica su model card, y se distribuye en variantes cuantizadas Q8_0 y Q4_K_M junto a un proyector multimodal en BF16. Esta pensado para ejecutarse en inferencia local con `llama-cli` (texto) o `llama-mtmd-cli` (multimodal), lo que lo hace util para entornos con recursos limitados. Su relevancia actual reside en que permite desplegar un VLM de 3B en hardware de consumo, aunque el repositorio no documenta datos de entrenamiento, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como Mistral 3 y vision-language-model) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (texto); BF16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en el repositorio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni la composicion de los datos de entrenamiento. Por las etiquetas del repositorio (`mistral3`, `vision-language-model`) y la presencia de un fichero `mmproj-ministral_3b_stage2_domain_merged16bit.BF16.gguf`, se trata de un modelo multimodal con un proyector de vision separado, empaquetado para llama.cpp. El nombre del fichero sugiere un ajuste por etapas ("stage2_domain_merged") sobre Ministral 3B, pero no se especifican el numero de tokens de entrenamiento, la mezcla del dataset ni el uso de RLHF o DPO.

El proceso de ajuste y conversion se realizo con Unsloth, que segun la model card acelero el entrenamiento 2x. Tambien se indica que el comportamiento del token BOS se ajusto para compatibilidad con GGUF. No hay informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de entrada visual: el repositorio incluye un proyector multimodal (`mmproj`) y el ejemplo de uso emplea `llama-mtmd-cli`, por lo que soporta imagenes junto con texto.
- Ejecucion local mediante llama.cpp, con los comandos `llama-cli` y `llama-mtmd-cli` indicados en la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja`.
- Tool calling, agentes, cadena de pensamiento y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de escritorio: al caber en un formato 3B cuantizado Q4_K_M, permite conversaciones interactivas en equipos personales mediante `llama-cli`, sin depender de API en la nube.
- Analisis basico de imagenes en local: con el fichero `mmproj` y `llama-mtmd-cli`, el modelo puede describir o responder preguntas sobre imagenes en un entorno de escritorio.
- Prototipado de aplicaciones multimodales: util para iterar en pipelines de vision-lenguaje antes de invertir en modelos mayores, gracias a su tamano reducido y formato GGUF.
- Despliegue en dispositivos con recursos limitados: la variante Q4_K_M reduce el peso del fichero y facilita la ejecucion en portatiles o mini-PC.
- Integracion en demos via llama.cpp: el soporte de plantillas Jinja simplifica la adopcion en proyectos que usen el ecosistema llama.cpp/llama-cpp.
- Clasificacion de imagenes o etiquetado asistido: un VLM de 3B puede generar descripciones y etiquetas preliminares para conjuntos de datos modestos.
- Experimentacion academica sobre ajuste fino: el repositorio documenta un pipeline de stage2 domain merge con Unsloth, util como referencia para replicar procesos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,6 GB en total, incluyendo varias variantes. La variante Q4_K_M de un modelo de 3,4B suele situarse en el rango de 2-3 GB de pesos; la Q8_0 en torno a 3,5-4 GB; el proyector mmproj BF16 anade aproximadamente 0,3-1 GB segun el encoder de vision (valores estimados, no publicados en la model card).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, encaja en GPU de gama media y consumer. No se indica compatibilidad concreta con A100, H100 o RTX 4090.
- Dispositivos consumer: si, el modelo en Q4_K_M esta disenado para GPU consumer y ejecucion en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal). vLLM, TGI y Ollama no estan confirmados en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Ministral-3-3B-DGT-GGUF | 3,43B | no disponible | no disponible | GGUF | Ajuste comunitario con proyector multimodal |
| Ministral 3B original | no disponible | no disponible | no disponible | safetensors | Modelo base de Mistral; datos no confirmados en esta ficha |
| Otros VLM 3B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos especificos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un ajuste comunitario sin informacion de entrenamiento, no se puede evaluar la composicion del dataset.
- Riesgo de alucinacion inherente a modelos de 3B sin benchmarks publicados que lo acoten.
- No se especifica la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.
- No se indica la licencia: no se recomienda uso comercial sin verificar previamente los terminos del modelo base y del ajuste.
- El comportamiento del token BOS fue modificado para compatibilidad con GGUF, lo que podria introducir diferencias frente al modelo original.
- Ausencia de benchmarks y de licencia hacen de este modelo un candidato para experimentacion, no para produccion sin evaluacion previa.
- Solo se han verificado las variantes Q8_0, Q4_K_M y mmproj BF16; otras cuantizaciones no estan disponibles.

## Enlaces

- [Hugging Face: FrodoBagginz/Ministral-3-3B-DGT-GGUF](https://huggingface.co/FrodoBagginz/Ministral-3-3B-DGT-GGUF)
- [Unsloth (repositorio)](https://github.com/unslothai/unsloth)
- [llama.cpp (referenciado en los comandos de uso)](https://github.com/ggml-org/llama.cpp)

No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
