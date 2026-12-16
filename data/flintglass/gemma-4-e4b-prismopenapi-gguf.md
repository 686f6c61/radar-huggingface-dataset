# flintglass/Gemma-4-E4B-PrismOpenAPI-GGUF

## Resumen

Gemma-4-E4B-PrismOpenAPI-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismOpenAPI, un ajuste fino especializado en la generacion de especificaciones OpenAPI 3.1 validas y esquemas JSON a partir de descripciones en lenguaje natural. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta disenado para su uso con llama.cpp y Ollama, lo que facilita su despliegue en entornos locales y en pipelines de desarrollo de APIs.

El modelo parte de una base Gemma-4-E4B (7.463.013.674 parametros segun los metadatos del Hub) y ha sido entrenado sobre el corpus flintglass/PrismOpenAPI-Hard-Corpus. Segun la model card, alcanza un 89,60 % de All-Pass@1 en dicha evaluacion, con un 95,80 % de validez OpenAPI 3.1.0 y un 95,80 % en la variante "3.1 Clean", lo que representa una mejora de 87,00 puntos respecto al modelo base en la tarea de generacion de especificaciones.

Su relevancia radica en que cubre una tarea muy concreta (generacion de contratos REST y JSON Schema) con un modelo de tamano medio que cabe en GPU de consumo en cuantizacion Q4_K_M (4,94 GB), y con una licencia permisiva (Apache-2.0) que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; arquitectura de transformer no detallada en la informacion) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en safetensors en flintglass/Gemma-4-E4B-PrismOpenAPI) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo en la informacion proporcionada, mas alla de que deriva de Gemma-4-E4B y que se distribuye en formato GGUF para llama.cpp. El modelo base flintglass/Gemma-4-E4B-PrismOpenAPI es un ajuste fino sobre Gemma-4-E4B, entrenado especificamente para la generacion de especificaciones OpenAPI 3.1 y esquemas JSON.

El entrenamiento se ha realizado sobre el dataset flintglass/PrismOpenAPI-Hard-Corpus, orientado a casos dificiles de generacion de APIs REST. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card destaca que el ajuste consigue una mejora de 87,00 puntos en All-Pass@1 respecto al modelo base, lo que indica un entrenamiento muy focalizado en la tarea de generacion de contratos OpenAPI.

## Capacidades

- Generacion de especificaciones OpenAPI 3.1.0 validas a partir de descripciones en lenguaje natural.
- Generacion de esquemas JSON (JSON Schema) para APIs REST.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidades especiales: especializacion en contratos de API REST; no se mencionan modos de razonamiento, vision ni audio.

## Casos de uso

- Generacion automatica de especificaciones OpenAPI 3.1: a partir de una descripcion funcional de un servicio, el modelo produce un documento OpenAPI valido que puede validarse con herramientas como Spectral o swagger-cli antes de integrarlo en el repositorio.
- Documentacion de APIs existentes: dado un resumen de endpoints y modelos de datos, el modelo genera el contrato OpenAPI correspondiente para publicarlo en un portal de desarrolladores.
- Diseno de APIs en fase de prototipado: los equipos de backend pueden describir en texto los recursos y operaciones y obtener un borrador de especificacion que luego refinan manualmente.
- Generacion de JSON Schema para validacion: el modelo puede producir esquemas JSON para payloads de peticiones y respuestas, utiles en validadores de entrada en servicios REST.
- Integracion en pipelines de CI/CD: al estar en GGUF y ejecutarse con llama.cpp u Ollama, puede invocarse desde scripts para generar o actualizar contratos de API en cada cambio de diseno.
- Asistentes de desarrollo en local: al caber en GPU de consumo en Q4_K_M, puede ejecutarse en la maquina del desarrollador para generar borradores de contratos sin enviar datos a la nube.
- Generacion de codigo cliente a partir de contratos: combinado con generadores como openapi-generator, el modelo puede ayudar a producir especificaciones base para clientes SDK.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card sobre el corpus flintglass/PrismOpenAPI-Hard-Corpus:

| Metrica | Resultado |
|---|---|
| All-Pass@1 | 89,60 % |
| Mejora vs. modelo base | +87,00 puntos |
| Valid OpenAPI 3.1.0 | 95,80 % |
| 3.1 Clean | 95,80 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion Q4_K_M (el archivo GGUF pesa 4,94 GB), mas el overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en Q4_K_M; en 6 GB puede requerir reducir la longitud de contexto.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismOpenAPI-GGUF:Q4_K_M`), llama.cpp; no se mencionan vLLM ni TGI para la version GGUF.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Gemma-4-E4B tiene 7.463.013.674 parametros y el ajuste PrismOpenAPI mejora en 87,00 puntos la metrica All-Pass@1 sobre el corpus de evaluacion, pero no se ofrecen cifras de otros modelos de generacion de OpenAPI para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en OpenAPI |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismOpenAPI-GGUF | 7.463.013.674 | no disponible | Apache-2.0 | GGUF | 89,60 % All-Pass@1 |
| Gemma-4-E4B (base) | 7.463.013.674 | no disponible | no disponible | no disponible | 2,60 % All-Pass@1 (inferido de la mejora de +87,00 pts) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles, su comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir especificaciones OpenAPI sintacticamente validas pero semanticamente incorrectas; se recomienda validacion automatica con herramientas de linting de OpenAPI.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta especificada, lo que limita el tamano de las descripciones de entrada que se pueden procesar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se anaden restricciones adicionales conocidas.
- Caveats para produccion: el modelo esta especializado en OpenAPI 3.1 y JSON Schema, por lo que su uso fuera de esa tarea (chat general, codigo, matematicas) no esta respaldado por los benchmarks publicados. El repo solo incluye una cuantizacion (Q4_K_M), lo que limita la eleccion de precision. El numero de descargas y likes es 0, lo que indica que no hay validacion comunitaria extensa.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOpenAPI-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOpenAPI
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
