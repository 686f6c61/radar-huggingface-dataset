# inferdyne/Qwen4-35B-A3B-INT8

## Resumen

Qwen4-35B-A3B-INT8 es una cuantizacion en INT8 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario inferdyne. Se trata de una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B parametros activos, segun se deduce del identificador del modelo base, aunque el autor no detalla las especificaciones completas en la model card. La cuantizacion cubre pesos y activaciones de los expertos MoE, el experto compartido, la atencion, la atencion lineal y la cabeza MTP (multi-token prediction).

La relevancia de esta ficha es fundamentalmente como advertencia: el autor indica explicitamente que estos pesos **no funcionan fuera de su motor de inferencia propietario** (inferdyne engine), que no es publico. Los tensores INT8 estan almacenados en una forma transformada que requiere una transformacion inversa en tiempo de ejecucion; motores como vLLM, SGLang, transformers o llama.cpp pueden cargar el modelo sin errores pero producir resultados incorrectos. Para uso real se recomienda acudir a los pesos oficiales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun el identificador del modelo base; detalles de capas no disponibles |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos y activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato personalizado (custom-format), etiquetado como compressed-tensors pero con transformacion propietaria |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, e incluye atencion estandar, atencion lineal y una cabeza MTP (multi-token prediction), segun se desprende de la descripcion de la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la cuantizacion INT8 realizada por inferdyne para su propio motor: los tensores INT8 se almacenan en una forma transformada y el motor aplica la transformacion correspondiente en tiempo de ejecucion. Ademas, se incluyen ficheros `ip_kv_scales.0.json` e `ip_kv_scales.1.json` con escalas de cache KV en INT8, medidas con tensor parallelism 2 (uno por GPU). El autor advierte que la version actual es `v1` y que el formato puede cambiar en versiones posteriores.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no detalladas en la model card.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Cabeza MTP (multi-token prediction): presente en la arquitectura del modelo base y cuantizada en esta version.
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion de motores de inferencia propietarios: el unico caso de uso directo de estos pesos es su carga en el motor inferdyne, no publico, para el que fueron cuantizados. No es adecuado para despliegues con vLLM, SGLang, transformers o llama.cpp.
- Referencia para investigacion en cuantizacion INT8 de MoE: los ficheros de escalas KV (`ip_kv_scales.0.json`, `ip_kv_scales.1.json`) y la estructura de tensores transformados pueden servir como estudio de caso sobre cuantizacion de expertos MoE, atencion lineal y cabezas MTP.
- Benchmarking de robustez de motores: util para probar como distintos motores de inferencia manejan formatos personalizados que cargan sin error pero producen salidas incorrectas.
- Desarrollo de transformaciones compatibles: un equipo que quisiera implementar la transformacion inversa en un motor abierto podria partir de estos pesos como referencia, aunque el autor no documenta la transformacion.
- Uso en produccion: no recomendado. Para cualquier aplicacion real debe utilizarse el modelo base oficial o su version FP8.
- Reproduccion de escalas KV con tensor parallelism 2: los ficheros de escalas permiten reproducir la configuracion de dos GPU empleada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El tamano del repositorio es de 58,9 GB, lo que da una cota inferior aproximada del espacio en disco necesario para los pesos. No se debe inferir el tamano real de los pesos ni la VRAM a partir del recuento de parametros, que figura como no verificado.
- GPU recomendadas: no disponible. El autor menciona tensor parallelism 2 para medir las escalas KV, lo que sugiere un despliegue en dos GPU, pero no especifica modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor inferdyne (no publico). vLLM, SGLang, transformers y llama.cpp pueden cargar los pesos sin error pero producen resultados incorrectos segun el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inferdyne/Qwen4-35B-A3B-INT8 | 35B totales / 3B activos (segun modelo base) | no disponible | safetensors, formato personalizado INT8 | Apache 2.0 | Solo motor inferdyne (no publico) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors oficial | no disponible en esta ficha | Publico en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | safetensors FP8 | no disponible en esta ficha | Publico en Hugging Face |

El modelo base oficial y su version FP8 son las alternativas recomendadas por el propio autor para cualquier uso real, ya que funcionan en motores de inferencia estandar.

## Limitaciones y advertencias

- Los pesos no funcionan fuera del motor inferdyne, que no es publico ni se incluye en el repositorio. Cargarlos en vLLM, SGLang, transformers o llama.cpp puede no dar error pero producir salidas incorrectas.
- Los tensores INT8 estan en forma transformada y la transformacion inversa no esta documentada.
- El formato puede cambiar en versiones futuras: el autor recomienda fijar la etiqueta `v1` y no usar `main`.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni sobre capacidades concretas del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero la imposibilidad practica de ejecutar los pesos fuera del motor propietario limita su utilidad en produccion.
- El numero de descargas (54) y likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/inferdyne/Qwen4-35B-A3B-INT8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
