# hamedmagnator1/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-4B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y requantizado aqui por el usuario hamedmagnator1. El repositorio contiene dos ficheros sin modificar extraidos de ggml-org/Qwen3.5-4B-GGUF: el propio modelo cuantizado en Q4_K_M (3,03 GB) y un proyector multimodal `mmproj` en Q8_0 (0,37 GB) que habilita la entrada de imagenes. El modelo base tiene 4.205.751.296 parametros segun los metadatos del Hub y su pipeline declarado es image-text-to-text, es decir, soporta conversacion con texto e imagenes.

La relevancia practica de esta ficha es acotada: se trata de una reempaquetado de una cuantizacion oficial ya publicada por ggml-org, con 0 descargas y 0 likes en el momento de la consulta y sin model card tecnica propia. Aporta valor a quien busque un fichero GGUF unico reproducible con verificacion SHA-256 y un `mmproj` para llama.cpp, pero no anade entrenamiento, evaluacion ni innovacion sobre el modelo original. La licencia es Apache 2.0, la misma que el modelo base.

El modelo esta pensado para ejecucion local en hardware de consumo o en servidores con poca VRAM, mediante llama.cpp, y cubre tareas de generacion de texto y comprension de imagen-texto. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni resultados de benchmarks en la documentacion facilitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B, familia Qwen; no se detalla en la informacion disponible) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y Q8_0 (proyector multimodal `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `Qwen3.5-4B-Q4_K_M.gguf` y `mmproj-Qwen3.5-4B-Q8_0.gguf` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Qwen3.5-4B en la documentacion disponible: no se detalla si es un transformer denso o una variante hibrida, ni la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO. El unico dato estructural derivable es el pipeline declarado (image-text-to-text) y la existencia de un proyector multimodal `mmproj` en Q8_0, lo que indica que el modelo admite entrada de imagenes junto con texto bajo el formato de llama.cpp.

El proceso realizado en este repositorio es exclusivamente de distribucion: se copian sin modificar dos ficheros del repositorio oficial ggml-org/Qwen3.5-4B-GGUF, con hashes SHA-256 publicados para verificacion de integridad. No hay cuantizacion propia, ajuste fino ni evaluacion publicada por el autor del repositorio. El modelo original pertenece a Alibaba Cloud y este repositorio no cuenta con su respaldo.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Comprension de imagen-texto: el fichero `mmproj-Qwen3.5-4B-Q8_0.gguf` habilita entrada de imagenes mediante el parametro `--mmproj` de llama-server.
- Ejecucion local via llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- Cuantizacion Q4_K_M, orientada a reducir el peso en disco y VRAM manteniendo una perdida controlada de precision.
- Capacidad de tool calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: idiomas no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, vision extendida): no disponibles, salvo la entrada de imagen indicada por el pipeline.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo con llama.cpp y responder en multi-turno sin salida a internet, lo que encaja en escenarios de privacidad de datos.
- Descripcion y analisis de imagenes: con `llama-server -m Qwen3.5-4B-Q4_K_M.gguf --mmproj mmproj-Qwen3.5-4B-Q8_0.gguf` se pueden hacer preguntas sobre capturas, diagramas o fotos, util en triaje de soporte tecnico con capturas de pantalla.
- Prototipado rapido de pipelines multimodal: por su tamano de 3,4 GB en total y su licencia Apache 2.0, es adecuado para validar un flujo de imagen-texto en entornos de desarrollo antes de migrar a un modelo mayor.
- Automatizacion documental en local: extraccion de resumenes o respuestas a partir de documentos escaneados acompanados de instrucciones de texto, sin depender de APIs externas.
- Evaluacion de cuantizacion: el repositorio sirve para comparar el comportamiento de Q4_K_M frente a cuantizaciones de mayor precision del mismo modelo base en tareas de percepcion de imagen.
- Empaquetado reproducible en contenedores: los hashes SHA-256 publicados permiten fijar la version exacta de los pesos en imagenes Docker o artefactos de build, evitando cambios silenciosos en produccion.
- Inferencia en CPU o GPU de gama media: el bajo consumo de VRAM del Q4_K_M permite desplegar el modelo en servidores sin aceleradores dedicados para tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: del orden de 3 a 4 GB para los pesos; a esto se anaden las necesidades de la cache KV, cuyo tamano depende de la longitud de contexto, dato no disponible.
- Proyector multimodal Q8_0: unos 0,37 GB adicionales en disco y VRAM si se habilitan imagenes.
- GPU recomendadas: no se especifican en la documentacion disponible. Cualquier GPU con 4-6 GB de VRAM es candidata probable, pero no hay datos del autor que lo confirmen.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con al menos 6 GB de VRAM (por ejemplo series RTX xx60 o superiores), y tambien en inferencia solo CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), y por el tag `endpoints_compatible`, servidores compatibles con la API de OpenAI. No hay constancia de soporte declarado para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| hamedmagnator1/Qwen3.5-4B-GGUF (esta ficha) | 4.205.751.296 | no disponible | Apache 2.0 | GGUF (Q4_K_M + mmproj Q8_0) | 0 descargas, 0 likes | Copia sin modificar de ggml-org |
| ggml-org/Qwen3.5-4B-GGUF | 4.205.751.296 | no disponible | Apache 2.0 | GGUF | Repositorio de origen | Fuente de los dos ficheros copiados |
| Qwen/Qwen3.5-4B | 4.205.751.296 | no disponible | Apache 2.0 | no disponible | Modelo base original | Publicado por el equipo Qwen (Alibaba Cloud) |

Los tres repositorios comparten parametros y licencia; la diferencia es de formato y trazabilidad. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Repositorio no oficial: el autor indica explicitamente que no esta hecho ni respaldado por el equipo Qwen. Para uso en produccion conviene tomar los ficheros del repositorio de origen ggml-org y verificar los hashes SHA-256.
- Riesgo de alucinacion: no cuantificado en la documentacion disponible; al ser un modelo de 4B y estar cuantizado a Q4_K_M, es previsible una mayor propension a errores que en versiones de mayor tamano o precision.
- Perdida de precision por cuantizacion: Q4_K_M introduce degradacion en tareas sensibles frente a pesos en mayor precision; no se han publicado evaluaciones que midan dicho impacto.
- Longitud de contexto desconocida: no hay dato disponible, por lo que no puede planificarse el uso en tareas de contexto largo sin comprobarlo con el modelo base.
- Idiomas no declarados: no se especifica cobertura linguistica; resultados en castellano no estan verificados.
- Uso comercial: la licencia Apache 2.0 lo permite con las obligaciones habituales de atribucion y aviso de cambios, pero el autor del repositorio no ofrece ninguna garantia sobre el rendimiento.
- Soporte de herramientas y modo agente: no confirmado; no asumir tool calling sin probarlo.
- Ausencia de traccion: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues conocidos.
- El modelo base Qwen3.5-4B no viene con documentacion tecnica en la informacion facilitada, lo que impide validar arquitectura, tokens de entrenamiento y regimen de evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hamedmagnator1/Qwen3.5-4B-GGUF
- Repositorio de origen de los GGUF: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
