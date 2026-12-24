# huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF es una version "abliterated" (sin filtros de seguridad) del modelo Muse-Glimmer-1.5-30B de 30.000 millones de parametros, publicada por huihui-ai. La ficha corresponde exclusivamente a los ficheros GGUF derivados del repositorio base unsloth/Muse-Glimmer-1.5-30B-GGUF, procesados mediante la tecnica de abliteration implementada en llama.cpp (cvector-generator) sin pasar por Transformers. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (entrada de imagen y texto).

El modelo resuelve el caso de uso de despliegue local de un modelo de 30B multimodal con cuantizacion GGUF en llama.cpp, incluido el contexto ampliado que la model card cita como ejemplo de ejecucion (hasta 262.144 tokens con la opcion `-c 262144`). Su relevancia actual es doble: por un lado, ofrece una alternativa de pesos cuantizados para ejecucion en CPU/GPU consumer; por otro, al eliminar los mecanismos de rechazo del modelo original, permite investigar el comportamiento sin censura de un modelo de este tamano.

No es un modelo entrenado desde cero: es una intervencion mecanica sobre los pesos del modelo de Unsloth. El autor no documenta datos de entrenamiento propios y la model card no aporta detalles sobre arquitectura, dataset ni idiomas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 24 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es multimodal image-text-to-text; la model card de esta ficha no detalla transformer/MoE) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de llama-cli de la model card; no se confirma como maximo oficial) |
| Tipos de cuantizacion | GGUF cuantizado; se cita el fichero UD-Q4_K_XL.gguf del directorio unsloth |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (directorio `unsloth/`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base: se sabe que el pipeline es image-text-to-text y que el modelo tiene 30.000 millones de parametros segun su denominacion, pero no se detallan el tipo de bloque (transformer denso, MoE o hibrido), el numero de capas, la dimension oculta ni el tokenizador. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del corpus ni si el modelo base paso por RLHF o DPO.

La unica intervencion documentada es la abliteration. El autor indica que se realizo integramente sobre el GGUF de llama.cpp, sin Transformers, usando la herramienta cvector-generator del repositorio ggml-org/llama.cpp. La abliteration calcula una direccion en el espacio de activaciones asociada al comportamiento de rechazo y proyecta los pesos ortogonalmente a esa direccion, de modo que se elimina parcialmente la tendencia del modelo a negarse a responder. Los ficheros cuantizados del directorio `unsloth/` provienen del repositorio unsloth/Muse-Glimmer-1.5-30B-GGUF y se reutilizan como base de la version modificada.

## Capacidades

- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de texto condicionada a imagenes; no se documentan capacidades de generacion de imagen.
- Ventana de contexto amplia: el ejemplo de la model card ejecuta llama-cli con `-c 262144`, es decir, 262.144 tokens.
- Respuestas sin filtro de rechazo en mayor medida que el modelo base, al haber aplicado abliteration.
- Cuantizacion en GGUF para ejecucion con llama.cpp, lo que permite el despliegue en CPU o GPU con distintos niveles de precision.
- Tool calling, function calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible (no se listan idiomas en la model card).

## Casos de uso

- Investigacion en seguridad de modelos: se puede comparar la tasa de rechazo y el contenido generado entre el modelo base sin modificar y la version abliterated, usando la misma cuantizacion GGUF y el mismo prompt de evaluacion.
- Despliegue local multimodal en estaciones de trabajo: con el fichero UD-Q4_K_XL.gguf y llama-cli se puede ejecutar un modelo de 30B con entrada de imagen y contexto muy largo sin infraestructura en la nube, reduciendo el coste de inferencia por consulta.
- Procesamiento de documentos e imagenes con contexto extenso: la cifra de 262.144 tokens permite pasar lotes grandes de texto o transcripciones junto a imagenes de referencia en una sola llamada, aunque el coste computacional crece de forma aproximadamente cuadratica con la longitud.
- Prototipado de asistentes visuales internos: pruebas de concepto de un sistema que describa, resuma o extraiga informacion de imagenes, con revision manual de las salidas antes de pasar a produccion.
- Generacion de datos sinteticos para evaluacion: el modelo sin filtros puede producir ejemplos adversarios o de contenido sensible que sirvan para entrenar clasificadores de moderacion o test de robustez.
- Experimentos de cuantizacion comparada: el repositorio incluye cuantizaciones de Unsloth, y la combinacion de abliteration y cuantizacion permite medir el efecto de la precision sobre la calidad de las respuestas en un mismo modelo.
- Analisis forense del comportamiento de seguridad: como el proceso se hizo directamente sobre GGUF sin Transformers, se puede reproducir el flujo en llama.cpp y documentar en que capas (eligiendo el tensor de salida de cvector-generator) tiene mas efecto la eliminacion del rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas, y el repositorio no registra descargas ni likes que sugieran evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. A modo de estimacion segun el tamano, una cuantizacion Q4 de 30B ocupa del orden de 17-19 GB de pesos, por lo que seria necesario un total cercano a 20-24 GB incluyendo la cache KV; la cifra exacta no consta en la informacion proporcionada.
- GPU recomendadas: no se indican en la model card. Por tamano de pesos, las GPU con 24 GB o mas (por ejemplo, RTX 3090 y RTX 4090) encajan en cuantizaciones Q4 con contexto corto; para el contexto de 262.144 tokens citado resulta ineludible mucha mas memoria, no cuantificada en la informacion disponible.
- Cabe en GPU consumer: previsiblemente si con cuantizaciones Q4 y contexto moderado, pero el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp, con el comando de ejemplo `llama-cli -m .../unsloth/Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf -c 262144`. Tambien aparece como compatible con endpoints (`endpoints_compatible` en los tags) y la libreria declarada es transformers. No se documentan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Abliterated |
|---|---|---|---|---|---|
| Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF | 30B | 262.144 tokens citados en ejemplo | apache-2.0 | GGUF | Si |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (modelo base) | 30B | no disponible en esta ficha | apache-2.0 (heredada) | GGUF | No |
| Otras versiones abliterated de huihui-ai | no disponible | no disponibles | apache-2.0 segun ficha | GGUF | Si |

La comparativa es limitada porque la informacion proporcionada no incluye datos de arquitectura, contexto oficial ni benchmarks del modelo base ni de alternativas de terceros. La unica diferencia documentada respecto al modelo base es la abliteration y la reutilizacion de las cuantizaciones de Unsloth.

## Limitaciones y advertencias

- La abliteration reduce significativamente el filtrado de seguridad, lo que puede producir contenido sensible, controvertido o inapropiado; el autor lo advierte de forma explicita.
- No es apto para todos los publicos ni para entornos publicos o usuarios menores de edad, segun la propia model card.
- Sin garantias de seguridad por defecto: el autor declara que no asume responsabilidad por las consecuencias de su uso.
- El uso recomendado es investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- La responsabilidad legal y etica del contenido generado recae sobre el usuario.
- La cuantizacion GGUF introduce perdida de precision frente a los pesos originales; se recomienda usar la ultima version de llama.cpp.
- No hay datos publicados sobre sesgos, idiomas soportados, tasa de alucinacion ni evaluaciones de calidad, por lo que no se puede caracterizar su rendimiento en tareas concretas.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse si la licencia del modelo base o de los ficheros originales impone condiciones adicionales que la model card no detalla.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria ni verificacion de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Documentacion de Unsloth sobre Muse-Glimmer: https://unsloth.ai/docs/models/muse-glimmer
- Herramienta cvector-generator de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Donaciones del autor: https://ko-fi.com/huihuiai
