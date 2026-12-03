# AtomicChat/Lumine2-GGUF

## Resumen

Lumine2 es un modelo multimodal de tipo image-text-to-text desarrollado por LumineResearch. Esta ficha documenta la version cuantizada en formato GGUF publicada por AtomicChat, pensada para ejecucion local y offline mediante llama.cpp. El modelo base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales de atribucion mas alla de las habituales de dicha licencia.

La relevancia de esta publicacion radica en que traslada un modelo multimodal a un formato ejecutable en hardware de consumo mediante cuantizacion, empleando tecnicas de imatrix para preservar la calidad en precisiones reducidas. Sin embargo, la propia model card advierte de que el proceso de cuantizacion se detuvo durante la fase de publicacion por una cancelacion, por lo que el conjunto de ficheros puede estar incompleto o no cubrir todas las variantes previstas.

La informacion disponible sobre arquitectura interna, numero de parametros, longitud de contexto y datos de entrenamiento del modelo base es muy limitada en la documentacion proporcionada. Los datos que figuran a continuacion se limitan a lo verificado en la model card y en los metadatos de Hugging Face; cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (variantes concretas no detalladas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Lumine2 es un modelo multimodal que acepta entrada de imagen y texto (pipeline image-text-to-text), lo que implica un componente de codificacion visual acoplado a un modelo de lenguaje. No se dispone en la informacion proporcionada de detalles sobre el tipo de transformer, el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui documentada es una cuantizacion realizada por AtomicChat con llama.cpp en el commit `76500211950d` y tecnicas de imatrix, orientada a reducir el peso del modelo para inferencia en local. La model card indica que el proceso de publicacion se detuvo por una cancelacion, lo que sugiere que el conjunto de cuantizaciones puede no estar completo.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como conversacional y orientado a dialogos multi-turno.
- Procesamiento de imagen y texto: pipeline image-text-to-text, por lo que puede recibir imagenes junto con instrucciones textuales.
- Inferencia local mediante llama.cpp y el ecosistema GGUF.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no confirmadas en la informacion disponible.
- Soporte multilingue: no disponible.
- Modo thinking, vision avanzada o audio: no confirmado mas alla de la entrada de imagen.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede desplegarse con llama.cpp en equipos de sobremesa para mantener conversaciones multi-turno sin conexion a internet, gracias a su formato GGUF.
- Descripcion y analisis de imagenes en local: al aceptar entrada image-text-to-text, permite generar descripciones o responder preguntas sobre imagenes en entornos con requisitos de privacidad, sin enviar datos a servicios externos.
- Prototipado rapido de aplicaciones multimodales: desarrolladores que quieran integrar vision y lenguaje en una app de escritorio pueden usar la cuantizacion GGUF con llama.cpp como backend ligero.
- Integracion en Atomic Chat: la publicacion esta pensada para la aplicacion Atomic Chat, que ejecuta modelos open-weight de forma local y offline, por lo que encaja como modelo integrado en dicha app.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar las variantes imatrix para medir la degradacion de calidad frente al modelo base en tareas de vision y lenguaje.
- Educacion y experimentacion: util para estudiar el comportamiento de modelos multimodales cuantizados en hardware de consumo sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el numero de parametros del modelo base.
- GPU recomendadas: no disponibles; depende del tamano real del modelo.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF permite ejecucion en CPU y en GPU de consumo si el tamano lo permite, pero no se puede verificar sin datos de parametros.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lumine2 (AtomicChat GGUF) | no disponible | no disponible | Apache 2.0 | GGUF | Cuantizacion imatrix; publicacion incompleta por cancelacion |
| LumineResearch/Lumine2 (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original multimodal |
| Alternativas multimodales GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card indica que el proceso de publicacion se detuvo por una cancelacion, por lo que el repositorio puede contener un conjunto incompleto de cuantizaciones o ficheros sin verificar.
- La cuantizacion introduce perdida de calidad respecto al modelo base; el grado de degradacion no esta documentado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de idioma del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de cualquier componente visual asociado.
- No hay datos publicados de benchmarks que permitan validar el rendimiento en produccion.
- El repositorio registra 0 descargas en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Commit de llama.cpp utilizado: https://github.com/ggml-org/llama.cpp/commit/76500211950d5337bc5750df4dd98e8584ed1384
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
