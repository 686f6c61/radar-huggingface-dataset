# guicybercode/Qwen3.5-4BPTBR-GGUF

## Resumen

Qwen3.5-4BPTBR-GGUF es la version cuantizada en formato GGUF de Qwen3.5-4BPTBR, un ajuste fino de Qwen/Qwen3.5-4B realizado por el usuario guicybercode para que el modelo responda siempre en portugues de Brasil, incluido el razonamiento interno (etiquetas think). El unico caso en que el modelo cambia de idioma es cuando el usuario solicita explicitamente una respuesta, traduccion o fragmento en otra lengua.

El modelo original tiene 4.000 millones de parametros y esta orientado a generacion de texto conversacional. Esta publicacion concreta ofrece dos cuantizaciones (Q4_K_M y Q8_0) listas para ejecutar en llama.cpp y Ollama, lo que permite desplegar un modelo afinado en pt-BR en hardware de consumo sin necesidad de GPU de datacenter. Es relevante ahora porque el repositorio se creo el 26 de diciembre de 2026 y cubre la demanda de modelos conversacionales en portugues de Brasil con licencia Apache 2.0.

Hay que tener en cuenta que esta ficha se basa en la informacion de la model card y de los metadatos de Hugging Face; el autor no publica datos de entrenamiento, benchmarks ni detalles del proceso de cuantizacion mas alla de la herramienta usada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el modelo base Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4 mil millones (segun el nombre del modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card usa `-c 8192` como ejemplo de configuracion en llama-server, no como limite arquitectural) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Portugues de Brasil (pt-BR), con cambio a otros idiomas solo bajo peticion explicita |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto; la torre de vision no se incluye en el GGUF) |
| Tamano de archivos | Q4_K_M: 2,82 GB (2.815.896.032 bytes); Q8_0: 4,61 GB (4.610.589.152 bytes) |
| Libreria | gguf (llama.cpp, Ollama) |
| Modelo base | guicybercode/Qwen3.5-4BPTBR (a su vez ajuste de Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna mas alla de lo que se deduce del nombre: se trata de un transformer de la familia Qwen3.5 con 4.000 millones de parametros, ajustado por guicybercode para forzar respuestas en portugues de Brasil, incluyendo el razonamiento interno. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO en el ajuste.

La publicacion GGUF se genero convirtiendo los pesos safetensors del repositorio de origen con `convert_hf_to_gguf.py` de llama.cpp y cuantizando despues con `llama-quantize`. El template de chat que incluye el prompt de sistema en pt-BR del modelo de origen esta embebido dentro de cada archivo GGUF. La model card advierte de que el GGUF contiene unicamente la parte de texto: la torre de vision del modelo original no se incluye.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil, con preferencia explicita por responder en ese idioma.
- Razonamiento interno en pt-BR a traves de un modo de pensamiento (etiquetas think), segun la model card.
- Cambio controlado de idioma: responde en otra lengua solo si el usuario lo pide de forma explicita.
- Uso como asistente conversacional multi-turno mediante template de chat embebido.
- Ejecucion local en llama.cpp y Ollama, con API compatible con OpenAI en llama-server.
- Capacidades de vision: no disponibles en esta publicacion (la torre de vision no se incluye en el GGUF).
- Tool calling, function calling, agentes, capacidades multilingues adicionales y otras caracteristicas avanzadas: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo mantiene conversaciones multi-turno en pt-BR de forma consistente, con un template de chat ya configurado, y puede levantarse como servicio HTTP en llama-server para integrarlo en un backend de soporte.
- Generacion de contenido local en pt-BR: redaccion de descripciones, correos o respuestas para mercados brasileños, ejecutandose en un portatil con GPU de consumo gracias a la cuantizacion Q4_K_M de 2,82 GB.
- Asistente personal offline en Ollama: mediante `ollama run hf.co/guicybercode/Qwen3.5-4BPTBR-GGUF:Q4_K_M`, un usuario puede disponer de un chatbot en pt-BR sin conexion y sin enviar datos a terceros.
- Prototipado de chatbots para PYMEs brasileñas: la licencia Apache 2.0 permite uso comercial, y el coste de inferencia se reduce al ejecutarse en hardware propio.
- Filtrado de idioma y normalizacion de salida: el modelo puede emplearse en pipelines donde se necesita que toda la salida generada, incluso la parte de razonamiento, este en pt-BR salvo peticion contraria.
- Educacion y tutoria en pt-BR: explicaciones y ejercicios en portugues de Brasil con un modelo de 4.000 millones de parametros que cabe en una GPU de 8 GB en Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de calidad en pt-BR, y tampoco se aportan mediciones de velocidad o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,2-3,6 GB para Q4_K_M (archivo de 2,82 GB mas overhead de contexto) y aproximadamente 5,0-5,5 GB para Q8_0 (archivo de 4,61 GB).
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para Q4_K_M y en tarjetas con 8-12 GB para Q8_0 (por ejemplo RTX 3060, RTX 4060, RTX 4070). Con 8 GB de VRAM el Q4_K_M puede ejecutarse con contexto amplio.
- GPU de datacenter recomendadas: A100, H100 o L40S si se busca alto throughput o concurrencia; tambien funciona en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (build reciente con soporte de la arquitectura Qwen3.5), llama-server con API compatible con OpenAI en `http://localhost:8080/v1`, Ollama (version con soporte de Qwen3.5) y despliegue directo desde Hugging Face con `llama-cli -hf` o `llama-server -hf`.
- Latencia y throughput estimados: no disponibles. La model card solo muestra `-c 8192` como ejemplo de contexto configurado en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| guicybercode/Qwen3.5-4BPTBR-GGUF | 4B | No disponible | pt-BR | Apache 2.0 | GGUF | No disponible |
| guicybercode/Qwen3.5-4BPTBR | 4B | No disponible | pt-BR | Apache 2.0 | safetensors | No disponible |
| Qwen/Qwen3.5-4B | 4B | No disponible | Multiidioma (no detallado) | Apache 2.0 | safetensors | No disponible |

Los tres modelos comparten base y licencia; la diferencia es el ajuste a pt-BR y el formato GGUF en esta publicacion. No hay datos de benchmarks que permitan comparar rendimiento numerico entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos del ajuste a pt-BR. Al estar entrenado solo para responder en portugues de Brasil, puede forzar el idioma en situaciones en que el usuario espera otro.
- Riesgo de alucinacion: no hay evaluaciones publicadas; como cualquier modelo de 4.000 millones de parametros, es susceptible de generar contenido impreciso, especialmente en datos actuales o dominios tecnicos.
- Contexto: no se especifica la longitud de contexto real del modelo. La unica referencia es `-c 8192` como ejemplo de configuracion, no como validacion del limite.
- Idiomas: el uso fuera del pt-BR queda restringido por diseño a peticiones explicitas del usuario, lo que puede ser un problema si se integra en sistemas multilingues.
- Vision: la torre de vision no esta incluida en el GGUF; cualquier caso de uso multimodal no es viable con esta publicacion.
- Licencia: Apache 2.0 permite uso comercial sin regalias, pero conviene revisar los terminos de las dependencias (llama.cpp, Ollama) y del modelo base Qwen3.5-4B.
- Produccion: no se publican benchmarks ni pruebas de calidad; conviene realizar evaluaciones propias antes de desplegar. La model card depende de builds recientes de llama.cpp y Ollama con soporte de la arquitectura Qwen3.5, lo que puede suponer problemas si la version instalada no la soporta.
- Repositorio: creado el 26 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guicybercode/Qwen3.5-4BPTBR-GGUF
- Modelo base (ajuste pt-BR): https://huggingface.co/guicybercode/Qwen3.5-4BPTBR
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
