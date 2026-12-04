# DevQuasar/Qwen.Qwen4-35B-A3B-GGUF

## Resumen

DevQuasar/Qwen.Qwen4-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario DevQuasar bajo su lema "Make knowledge free for everyone". Se trata de un derivado de un modelo multimodal de tipo image-text-to-text de la familia Qwen, orientado a tareas conversacionales y con soporte declarado para endpoints compatibles. El repositorio ocupa 29,3 GB y fue creado el 4 de diciembre de 2026.

El modelo base Qwen4-35B-A3B es, por su nomenclatura, un modelo de arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (patron A3B). Sin embargo, el dato real de parametros reportado en safetensors asciende a 55.518.065.792, lo que no concuerda con la denominacion del modelo y debe tratarse con cautela. La informacion disponible no permite confirmar la arquitectura exacta, el contexto maximo ni los datos de entrenamiento.

La relevancia de esta ficha radica en que documenta una publicacion de cuantizacion de un modelo reciente de Qwen en formato GGUF, lo que habilita su despliegue en entornos con llama.cpp u Ollama. No obstante, la informacion proporcionada es muy escasa: no hay licencia, idiomas, benchmarks ni detalles de entrenamiento, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (inferida de la nomenclatura A3B; no confirmada en la informacion disponible) |
| Parametros totales | 55.518.065.792 (dato real de safetensors); la denominacion del modelo indica 35B |
| Parametros activos | aproximadamente 3B (inferido de "A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 29,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La nomenclatura "35B-A3B" sugiere un transformer con capas Mixture of Experts en el que se activan aproximadamente 3.000 millones de parametros por token, pero no se confirma en la model card. El pipeline image-text-to-text indica capacidades multimodales de entrada de imagen y texto, aunque no se especifica el codificador visual ni el mecanismo de fusion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del repositorio de cuantizacion se limita a indicar que es una version cuantizada del modelo base y a enlazar al repositorio original.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational".
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada (segun pipeline_tag).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar dialogos en los que el usuario adjunta imagenes y formula preguntas sobre ellas, gracias a su pipeline image-text-to-text, adecuado para soporte visual basico.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que facilita prototipado sin infraestructura en la nube.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, formularios o diagramas combinada con texto, integrable en pipelines de automatizacion documental.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de la version GGUF frente al modelo base en tareas de vision-lenguaje.
- Chatbot de atencion al cliente con soporte de imagenes: el usuario puede enviar una foto de un producto o error y el modelo responder en el mismo hilo conversacional.
- Generacion de descripciones y etiquetado de imagenes: util para enriquecer catalogos o datasets con texto generado a partir de imagenes, siempre que se valide la calidad de salida.
- Base para experimentacion con endpoints compatibles: la etiqueta endpoints_compatible permite conectarlo a servidores de inferencia estandar para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 29,3 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) para cargar los pesos en la cuantizacion incluida; las variantes mas agresivas podrian reducir el requisito, pero no se detallan.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio, una GPU con 24 GB de VRAM (RTX 3090/4090) no seria suficiente para cargar el conjunto completo en una sola unidad; se requeririan GPUs de 40-80 GB (A100, H100) o reparto entre varias GPU.
- Cabe en GPU de consumo: no de forma completa con la cuantizacion de 29,3 GB en una GPU de 24 GB; seria necesario usar variantes mas pequenas (no listadas) o descarga parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta endpoints_compatible sugiere servidores de inferencia con API compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DevQuasar/Qwen.Qwen4-35B-A3B-GGUF | 55.518.065.792 (safetensors); denominacion 35B-A3B | no disponible | no disponible | GGUF | Cuantizacion de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (segun nombre) | no disponible | no disponible | safetensors (presumible) | Modelo original sin cuantizar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La discrepancia entre la denominacion "35B-A3B" y el recuento real de parametros (55.518.065.792) no esta explicada; conviene verificar el modelo base antes de usarlo en produccion.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial.
- No se especifican los idiomas soportados ni el contexto maximo, lo que impide garantizar su idoneidad para tareas multilingues o de contexto largo.
- Al ser una cuantizacion, puede presentar degradacion de calidad respecto al modelo base, especialmente en tareas de razonamiento o vision.
- Riesgo de alucinacion: no cuantificado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- La model card es minima y no incluye instrucciones de uso, plantillas de prompt ni advertencias de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/Qwen.Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://devquasar.com
- Repositorio GitHub del autor: https://github.com/csabakecskemeti/devquasar
