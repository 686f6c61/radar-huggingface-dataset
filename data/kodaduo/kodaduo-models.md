# kodaduo/kodaduo-models

## Resumen

`kodaduo/kodaduo-models` es un repositorio agregador de builds GGUF publicados por el usuario kodaduo en Hugging Face. No se trata de un modelo individual con una model card tecnica propia, sino de un contenedor centralizado donde se alojan distintas variantes cuantizadas (formato GGUF) de modelos orientados a generacion de texto, compatibles con llama.cpp, Ollama y LM Studio. Los builds se organizan en subdirectorios por modelo dentro de la pestana "Files and versions".

El repositorio declara un total de 7.615.616.512 parametros en los metadatos del Hub (aproximadamente 7,6 mil millones) y un tamano de 25,7 GB, lo que sugiere la presencia de varias cuantizaciones de un modelo base de escala 7B-8B, aunque la model card no identifica explicitamente el modelo origen ni la arquitectura subyacente. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

Su relevancia es limitada desde el punto de vista de evaluacion tecnica: al carecer de model card detallada, benchmarks, arquitectura documentada y licencia explicita, no es posible recomendarlo para produccion sin verificar primero el modelo base subyacente y sus condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.615.616.512 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no listadas en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 25,7 GB |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |
| Etiquetas | gguf, quantized, kodaduo, llama.cpp, ollama, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura del modelo subyacente. El repositorio se limita a distribuir pesos en formato GGUF, un formato de serializacion disenado para inferencia eficiente en CPU y GPU con llama.cpp. No se especifica si el modelo base es un transformer denso, MoE o hibrido, ni se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Cualquier afirmacion sobre estas caracteristicas requeriria consultar el modelo original a partir del cual se generaron estos builds GGUF, dato que no aparece en la model card.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Inferencia local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad declarada con endpoints compatibles (`endpoints_compatible`), lo que sugiere uso via API estilo OpenAI en infraestructura de inferencia.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: descargar una cuantizacion GGUF concreta desde la pestana "Files and versions" y ejecutarla con llama.cpp o LM Studio para generar texto en local sin depender de la nube. Adecuado si se dispone de RAM/VRAM suficiente para una cuantizacion de un modelo de ~7,6B parametros.
- Despliegue con Ollama: la model card indica que para `ollama run hf.co/...` se deben usar los repositorios individuales bajo el perfil `kodaduo`, por lo que este repositorio sirve como punto de descubrimiento de builds antes de tirar del repositorio especifico.
- Prototipado rapido de chatbots: la etiqueta `conversational` sugiere uso en dialogos multi-turno, aunque sin contexto documentado no se puede planificar una ventana concreta.
- Integracion via API compatible con OpenAI: la etiqueta `endpoints_compatible` permite conectar el modelo a clientes que hablan el protocolo de endpoints, util en entornos de pruebas internas.
- Evaluacion comparativa de cuantizaciones: al alojar multiples variantes GGUF, el repositorio permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.
- Seleccion de build segun recursos: el usuario puede inspeccionar el listado de ficheros GGUF via `HfApi.list_repo_files` y elegir el tamano que encaje en su hardware, como ilustra el snippet de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de ~7,6B parametros en GGUF, las cuantizaciones tipicas (Q4_K_M, Q5_K_M, Q8_0) suelen requerir del orden de 4-5 GB, 5-6 GB y 8-9 GB respectivamente, pero estos valores son estimaciones generales no confirmadas por la model card.
- GPU recomendadas: no disponibles. Por el tamano del modelo, cabria esperar ejecucion en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100, pero no hay confirmacion en la informacion proporcionada.
- Compatibilidad con GPU consumer: probable para cuantizaciones bajas, no confirmada.
- Opciones de despliegue: llama.cpp, Ollama (via repositorios individuales del perfil `kodaduo`), LM Studio, y servidores compatibles con endpoints OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base subyacente, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria (por ejemplo, familias Llama, Mistral o Qwen de ~7B-8B). Cualquier comparacion requeriria primero determinar el modelo origen de los builds GGUF alojados.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base subyacente antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados; no se puede asumir un buen rendimiento en castellano sin pruebas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- La arquitectura, el contexto maximo y los datos de entrenamiento son desconocidos, lo que impide planificar integraciones que dependan de ventanas largas o de capacidades especificas (tool calling, agentes, vision).
- El repositorio agrupa multiples builds en subdirectorios; es necesario inspeccionar la pestana "Files and versions" para saber exactamente que modelos y cuantizaciones estan disponibles en cada momento.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Para usar con Ollama, la model card remite a los repositorios individuales del perfil `kodaduo`; ejecutar directamente desde este repositorio agregador puede no funcionar como se espera.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kodaduo/kodaduo-models
- Perfil del autor: https://huggingface.co/kodaduo
- Documentacion de llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentacion de Ollama: https://ollama.com
- Documentacion de LM Studio: https://lmstudio.ai
