# mangaba-ai/Mangaba-GPT-OSS-20B-GGUF

## Resumen

Mangaba-GPT-OSS-20B-GGUF es una cuantizacion en formato GGUF del modelo openai/gpt-oss-20b, publicada por mangaba-ai (Mangaba AI, Brasil) dentro de su coleccion de modelos GGUF orientados a inferencia local. El modelo base es un transformer de 20.914.757.184 parametros (~20,9 B) desarrollado por OpenAI, y esta version cuantizada se distribuye con licencia Apache 2.0.

El proposito de este repositorio es ofrecer pesos listos para ejecutar con llama.cpp, LM Studio, Ollama o el Mangaba Gateway en CPU y Apple Silicon, sin necesidad de GPU dedicada. La model card esta escrita en portugues de Brasil y etiqueta el modelo como orientado a conversacion y generacion de texto en pt y en, con enfasis en el mercado brasileno y despliegue on-premises.

Es relevante ahora porque permite desplegar un modelo de ~21 B parametros con licencia permisiva (Apache 2.0) en hardware de consumo, algo que facilita la adopcion en entornos empresariales con requisitos de soberania de datos. La cuantizacion GGUF deriva del trabajo del equipo Unsloth, con atribucion mantenida segun la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (quantizado; niveles concretos no disponibles) |
| Idiomas soportados | pt (portugues de Brasil), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del modelo base openai/gpt-oss-20b, un transformer de aproximadamente 20,9 mil millones de parametros. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones) ni si emplea tecnicas como mixture of experts, atencion lineal o decodificacion especulativa; estos datos no estan disponibles en la informacion proporcionada.

Tampoco se documentan en la model card los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas especificas. La unica informacion sobre el proceso de produccion es que la cuantizacion GGUF se deriva del trabajo del equipo de Unsloth, con atribucion mantenida conforme a la licencia. El modelo base pertenece a OpenAI y conserva la licencia Apache 2.0 original.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles, segun los idiomas etiquetados.
- Inferencia local en CPU y Apple Silicon mediante llama.cpp, LM Studio, Ollama o el Mangaba Gateway.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub), lo que facilita su integracion como servidor de texto.
- Uso como modelo de texto base para tareas de generacion en entornos con requisitos de privacidad y on-premises.
- Capacidades concretas de razonamiento, codigo, matematicas, tool calling, uso de agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno en entornos on-premises con datos en datacenter propio, gracias a su formato GGUF ejecutable sin GPU dedicada.
- Despliegue de chatbots internos en empresas brasilenas: al soportar llama.cpp y Ollama, se puede integrar en infraestructura local sin exponer datos a la nube, con la licencia Apache 2.0 permitiendo uso comercial.
- Generacion de texto y redaccion asistida en portugues: adecuado para elaborar borradores, resumenes o respuestas en un entorno de escritorio con LM Studio.
- Pruebas y desarrollo de aplicaciones de IA generativa en hardware de consumo: la cuantizacion permite iterar en portatiles o estaciones sin GPU, reduciendo el coste de prototipado.
- Procesamiento de texto en dispositivos con CPU o Apple Silicon: la inferencia local evita latencias de red y costes de API cuando el volumen o la confidencialidad lo justifican.
- Servidor modelo compatible con API de endpoints: al estar etiquetado como endpoints_compatible, puede conectarse a clientes que esperen la interfaz de endpoints para tareas genericas de text-generation.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de distintas cuantizaciones GGUF del modelo base gpt-oss-20b en tareas en pt y en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 11,9 GB, por lo que se estima un requisito de memoria del orden de 12-16 GB para cargar los pesos cuantizados, dependiendo del nivel de cuantizacion y de la ventana de contexto (valor orientativo; no documentado por el autor).
- Puede ejecutarse en CPU y Apple Silicon mediante llama.cpp y LM Studio, segun la model card.
- GPU consumer: apto para GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090) si se usa el formato GGUF; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli -hf mangaba-ai/Mangaba-GPT-OSS-20B-GGUF`), LM Studio, Ollama y Mangaba Gateway; tambien descarga directa con `hf download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-GPT-OSS-20B-GGUF | 20,9 B | GGUF | no disponible | Apache 2.0 | Hugging Face (784 descargas) |
| openai/gpt-oss-20b | 20,9 B | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| Otras cuantizaciones GGUF de gpt-oss-20b (por ejemplo, Unsloth) | 20,9 B | GGUF | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta la longitud de contexto soportada, lo que impide planificar aplicaciones que dependan de ventanas largas sin pruebas previas.
- Al ser una cuantizacion, el modelo puede sufrir perdida de calidad respecto a los pesos originales de openai/gpt-oss-20b; el autor no publica datos de degradacion.
- Solo se declaran idiomas pt (portugues de Brasil) e en; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se documentan medidas de mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial; sin embargo, la propiedad intelectual de la cuantizacion y del card se atribuye a Mangaba AI, y la titularidad se registra a nombre del fundador, con cesion prevista a la empresa.
- Para produccion, conviene verificar la compatibilidad de los niveles de cuantizacion publicados y validar el rendimiento real con el hardware objetivo, dado que el autor no aporta metricas.

## Enlaces

- [Repositorio Hugging Face: mangaba-ai/Mangaba-GPT-OSS-20B-GGUF](https://huggingface.co/mangaba-ai/Mangaba-GPT-OSS-20B-GGUF)
- [Modelo base: openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [Coleccion de modelos GGUF de Mangaba AI](https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6)
- [Perfil de Mangaba AI en Hugging Face](https://huggingface.co/mangaba-ai)
- [Sitio web de Mangaba AI](https://www.mangaba.ia.br)
- [Banner del repositorio](https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-gguf.png)
