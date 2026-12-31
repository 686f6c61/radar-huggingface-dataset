# korat-org/Korat-Qwen3-VL-8B

## Resumen

Korat-Qwen3-VL-8B es un paquete de ficheros de pesos derivado de Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario korat-org en Hugging Face bajo licencia Apache 2.0. No se trata de un entrenamiento nuevo ni de un ajuste fino con datos propios: la model card indica que los ficheros son una recodificacion sin perdida de un safetensors intermedio de 9,35 GB (qwen3vl_8b_int8_convrot.safetensors, procedente del repositorio Comfy-Org/Qwen3-VL), de modo que Korat puede reconstruir byte a byte el original.

El interes practico del repositorio es limitado fuera de su ecosistema: los pesos se distribuyen en el formato propietario .korat, que solo la herramienta Korat (github.com/catblob-hash/Korat) sabe leer y que descarga los ficheros por su cuenta cuando un flujo de trabajo los necesita. No hay pesos en safetensors, GGUF ni ningun otro formato estandar, ni pipeline declarado, ni idiomas listados, ni descargas o likes en el momento de la consulta.

Al estar construido sobre Qwen3-VL-8B-Instruct, las capacidades efectivas del modelo subyacente (vision-lenguaje, 8B parametros, contexto largo, soporte de agentes) son las de la familia Qwen3-VL, pero esta ficha solo puede documentar con rigor lo que aparece en la informacion proporcionada; el resto se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Qwen3-VL-8B-Instruct, vision-lenguaje) |
| Parametros totales | 8B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El fichero de origen es int8 (qwen3vl_8b_int8_convrot.safetensors, 9,35 GB); el formato .korat es sin perdida sobre ese int8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | .korat (formato propietario de la herramienta Korat); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura ni entrenamiento en la model card de este repositorio. El unico dato tecnico es que los pesos proceden de Qwen/Qwen3-VL-8B-Instruct y que, antes de la recodificacion, el fichero utilizado era qwen3vl_8b_int8_convrot.safetensors (9,35 GB, SHA-256 8bfd0f6e12abf2d2d697ecc888e5e90b0d6741d6708f05799f53afa560452e8f), publicado en Comfy-Org/Qwen3-VL.

La unica "innovacion" atribuible al repositorio es la codificacion sin perdida: segun el autor, los numeros del original se recodifican para ocupar menos espacio y Korat devuelve cada byte del original. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (vision-lenguaje), no verificadas en este repositorio.
- Generacion de texto y comprension de imagenes: presumible por el modelo base, sin detalle en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Lectura de los pesos: solo mediante la herramienta Korat; no hay pipeline declarado en Hugging Face.

## Casos de uso

- Flujos de trabajo con la herramienta Korat: el caso de uso disenado es que Korat descargue y reconstruya los pesos automaticamente cuando un workflow necesita un codificador de texto Qwen3-VL de 8B en int8. Es el unico escenario soportado de forma nativa.
- Reconstruccion y verificacion de integridad: el repositorio publica el SHA-256 del safetensors original, por lo que puede usarse para comprobar que la reconstruccion con Korat devuelve exactamente el fichero de Comfy-Org/Qwen3-VL.
- Inferencia vision-lenguaje en pipelines ComfyUI: el origen del safetensors (Comfy-Org) sugiere su uso como text encoder en flujos de generacion de imagen/video, aunque este repositorio no documenta la integracion.
- Archivado con menor huella de almacenamiento: al ser una recodificacion sin perdida, sirve para almacenar el int8 de 9,35 GB en menos espacio manteniendo la posibilidad de recuperarlo byte a byte.
- Evaluacion comparativa de codificadores sin perdida: util para medir la relacion entre tasa de compresion y coste de decodificacion frente a formatos estandar como GGUF o safetensors.
- Despliegue en produccion con vLLM, llama.cpp, Ollama o TGI: no es viable directamente, ya que ninguno de estos servidores lee el formato .korat; requeriria reconstruir primero el safetensors original con Korat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el fichero int8 de origen ocupa 9,35 GB, por lo que la carga de pesos en int8 requiere al menos ese orden de memoria, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles. Por tamano de pesos int8, encaja en GPUs con 16 GB o mas (por ejemplo RTX 4090, A100 40/80 GB, H100), pero no hay datos del autor que lo confirmen.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y modelos similares con 16 GB o mas, siempre que se reconstruya antes el safetensors; no confirmado.
- Opciones de despliegue: solo la herramienta Korat (github.com/catblob-hash/Korat). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Korat-Qwen3-VL-8B | 8B (base) | no disponible | .korat (propietario) | Apache 2.0 | Solo via Korat |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | safetensors (estandar) | Apache 2.0 | Hugging Face, transformers |
| Comfy-Org/Qwen3-VL (qwen3vl_8b_int8_convrot) | 8B (int8) | no disponible | safetensors int8 | no disponible | Hugging Face, ComfyUI |

La diferencia clave frente a los dos anteriores no es de rendimiento sino de formato: Korat-Qwen3-VL-8B es una recodificacion sin perdida del fichero int8 de Comfy-Org, legible unicamente por Korat, mientras que el modelo base y el fichero de Comfy-Org se cargan con herramientas estandar.

## Limitaciones y advertencias

- Formato propietario: los pesos .korat no los lee ningun programa salvo Korat; no hay safetensors ni GGUF en el repositorio.
- Sin pipeline declarado en Hugging Face y sin campo de idiomas; la model card no documenta capacidades, contexto ni requisitos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por la comunidad.
- La recodificacion es sin perdida segun el autor, pero no se aporta una verificacion independiente del SHA-256 reconstruido.
- Riesgo de alucinacion, sesgos y limitaciones de contexto o idioma: no disponibles para este repositorio; habria que consultar la documentacion de Qwen3-VL-8B-Instruct.
- Licencia Apache 2.0 declarada en el repositorio; el uso comercial queda sujeto a los terminos de esa licencia y a los del modelo base.
- Para produccion se recomienda usar directamente Qwen/Qwen3-VL-8B-Instruct o el safetensors int8 de Comfy-Org, no este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/korat-org/Korat-Qwen3-VL-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Fichero int8 de origen: https://huggingface.co/Comfy-Org/Qwen3-VL/resolve/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- Herramienta Korat: https://github.com/catblob-hash/Korat
