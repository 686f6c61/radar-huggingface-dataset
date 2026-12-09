# huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el colectivo huihui-ai. La abliteracion es una tecnica que modifica los pesos del modelo para eliminar la direccion de activacion asociada a las respuestas de rechazo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. En este caso, el autor indica que solo se ablacionaron las capas 3 a 31 (indexadas desde 0).

El modelo base es un transformer de tipo MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce del sufijo A3B de su nombre. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La longitud de contexto no se especifica en la informacion disponible, aunque el ejemplo de uso con llama.cpp emplea `-c 262144`, lo que sugiere soporte de hasta 256K tokens de contexto.

La relevancia de esta publicacion es doble: por un lado, ofrece una variante sin censura de un modelo MoE multimodal de ultima generacion para investigacion sobre alineamiento y seguridad; por otro, distribuye pesos en formato GGUF (incluyendo cuantizaciones de unsloth) para inferencia local con llama.cpp. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun sufijo A3B) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 262144`) |
| Tipos de cuantizacion | GGUF, incluye UD-IQ1_S (unsloth dynamic quant) y otras variantes del directorio unsloth |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. El pipeline image-text-to-text indica que incorpora un codificador visual para procesar imagenes junto con texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

La innovacion principal de esta variante es la abliteracion: una modificacion de pesos que elimina la direccion de activacion responsable de los rechazos. El autor indica que solo se ablacionaron las capas 3 a 31 (indexadas desde 0) y describe la implementacion como una prueba de concepto "cruda" basada en el proyecto remove-refusals-with-transformers, sin usar TransformerLens. Las versiones cuantizadas del directorio `unsloth/` provienen de unsloth/Qwen4-35B-A3B-GGUF y no han sido generadas por el autor de la abliteracion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de entrada: pipeline image-text-to-text, es decir, acepta imagenes y texto en la entrada.
- Generacion de codigo y matematicas (capacidad esperable del modelo base, aunque no se detalla en la model card).
- Respuestas sin rechazo ante peticiones que el modelo base rechazaria, como consecuencia de la abliteracion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion afecta a la distribucion de respuestas y a las capacidades del modelo base, comparando ambas versiones en entornos controlados.
- Analisis de robustez de filtros de seguridad: util para evaluar si los clasificadores de contenido de un pipeline detectan correctamente salidas de un modelo sin rechazos.
- Inferencia local con llama.cpp: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo con el binario `llama-cli` y una ventana de contexto configurable (el ejemplo oficial usa 262144 tokens).
- Experimentacion multimodal en laboratorio: el pipeline image-text-to-text permite probar tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos de investigacion.
- Generacion de datos sinteticos para entrenamiento: en entornos controlados, puede emplearse para producir corpus diversos que luego se filtran manualmente antes de su uso.
- Pruebas de red teaming: sirve como modelo adversario para evaluar la resistencia de sistemas de moderacion y de aplicaciones expuestas a entradas maliciosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con UD-IQ1_S (aproximadamente 1 bit por peso) un modelo de 35B requiere del orden de 5-7 GB de pesos, mas overhead de contexto y cache KV; con cuantizaciones de 4 bits (Q4_K_M) se situaria en torno a 20-22 GB.
- GPU recomendadas: para cuantizaciones bajas, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo; para cuantizaciones de 4-5 bits se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1/IQ2/Q3 en GPUs de 12-24 GB, con perdida de calidad asociada a la cuantizacion agresiva.
- Opciones de despliegue: llama.cpp (soporte oficial en la model card), y por extension de formato GGUF, servidores compatibles como Ollama o LM Studio. vLLM y TGI no se mencionan para este repo GGUF.
- Latencia y throughput estimados: no disponibles. El caracter MoE con 3B activos por token favorece el throughput frente a modelos densos del mismo tamano total, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible (ejemplo 262144) | apache-2.0 | GGUF | Variante sin rechazos, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors | Modelo original con alineamiento de seguridad |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Cuantizaciones del modelo base sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La seguridad del modelo esta significativamente reducida: puede generar contenido sensible, controvertido o inapropiado. El propio autor advierte de este riesgo.
- No es apto para todas las audiencias: las salidas pueden ser inadecuadas en entornos publicos, para menores o en aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica del usuario: el contenido generado puede conllevar riesgos legales o eticos y el usuario es el unico responsable de su uso.
- Uso recomendado solo para investigacion, pruebas o entornos controlados; el autor desaconseja el uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- No hay garantias de seguridad por defecto; huihui.ai declina responsabilidad por las consecuencias de su uso.
- La abliteracion solo afecta a las capas 3-31, por lo que el comportamiento puede ser inconsistente entre tipos de peticiones.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Las cuantizaciones del directorio unsloth provienen de un tercero y no han sido validadas por el autor de la abliteracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion de unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Proyecto de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai
