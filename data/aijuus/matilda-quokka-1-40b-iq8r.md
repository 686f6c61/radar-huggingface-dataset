# Aijuus/Matilda-Quokka-1-40B-IQ8R

## Resumen

Matilda-Quokka-1-40B-IQ8R es una cuantizacion del modelo base Maincode/Matilda-Quokka-1-40B, un modelo de 40.000 millones de parametros, publicada por el usuario Aijuus. Se distribuye como un contenedor Radiance (`.rad`) de 38 GiB en lugar de los formatos habituales safetensors o GGUF, y emplea una cuantizacion de pesos y activaciones a 8 bits (w8a8) con transformada FWHT128 y codigos `i8` agrupados en bloques de 256 (128 en la cabeza de salida).

El metodo de cuantizacion es IQ8R RTN (round-to-nearest) puro: sin GPTQ, sin calibracion y sin descenso por coordenadas, lo que simplifica la reproducibilidad pero puede implicar una perdida de calidad mayor que en esquemas con ajuste fino de pesos. El modelo esta pensado para servirse exclusivamente con el motor Radiance 2.10.1 y el plugin de arquitectura `quokka_fp8.so`, lo que restringe su portabilidad frente a alternativas en GGUF o safetensors.

La relevancia de esta ficha es limitada: el repositorio no registra descargas ni interacciones, no declara idiomas soportados ni pipeline, y la model card se centra en el proceso de cuantizacion y no en las capacidades o el rendimiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (heredada del modelo base Matilda-Quokka-1-40B) |
| Parametros totales | 40B (segun el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ8R RTN, w8a8 con FWHT128; codigos `i8`, grupo 256 (cabeza de salida grupo 128), escalas `u8` + `scale2` en `bf16`, clamp simetrico, busqueda de escala por grupo (`rule=search`) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (38 GiB, `quokka-40b-iq8r-rtn.rad`); tamano del repo 40,7 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Maincode/Matilda-Quokka-1-40B: no se detalla si es un transformer denso, un MoE o un modelo hibrido, ni se indican datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. La model card unicamente menciona que ciertos tensores (normas, embeddings, "relay" y tensores pequenos de GDN) permanecen sin cuantizar y conservan su codificacion original del checkpoint.

La innovacion tecnica documentada reside en el proceso de cuantizacion: IQ8R RTN con transformada FWHT128 aplicada a los pesos emparejados, codigos enteros de 8 bits con escalas por grupo de 256 elementos, clamp simetrico y busqueda de escala por grupo. El proceso se ejecuta con la herramienta `rad-convert` a partir del checkpoint bf16 del modelo base, aplicando la receta `quokka-40b-iq8r-rtn.recipe` y fijando `quantization_config.quant_method=w8a8` y `quantization_config.fmt=fwht128`. La receta es identica en reglas a `quokka-40b-iq8r.recipe`.

## Capacidades

- Generacion de texto: no hay documentacion de capacidades especificas en la informacion disponible, pero el modelo base es un modelo de lenguaje de 40B.
- Razonamiento: la plantilla de chat `quokka.jinja` menciona un modo de pensamiento ("thinking"), lo que sugiere soporte de razonamiento extendido, aunque no se detallan resultados.
- Llamada a herramientas: la plantilla de chat describe llamadas a herramientas con XML etiquetado ("Tagged XML tool calls"), por lo que el formato de tool calling esta soportado a nivel de plantilla.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la combinacion de modo thinking y tool calling en XML es compatible con flujos de agente.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales: modo thinking y tool calling XML segun la plantilla de chat; no se documenta vision ni audio.

## Casos de uso

- Servicio de inferencia con Radiance: el contenedor `.rad` esta disenado para cargarse con el motor Radiance 2.10.1 y el plugin `quokka_fp8.so` mediante la imagen `juupp/radiance:2.10.1-quokka`, por lo que su caso de uso principal es el despliegue en ese entorno concreto.
- Flujos de agente con tool calling: la plantilla `quokka.jinja` incluye llamadas a herramientas en XML etiquetado, lo que permite integrar el modelo en pipelines de agentes que invocan funciones externas.
- Razonamiento extendido: el modo thinking de la plantilla de chat permite usar el modelo en tareas que requieren cadenas de razonamiento antes de la respuesta final.
- Evaluacion de tecnicas de cuantizacion: al ser una cuantizacion IQ8R RTN sin calibracion, resulta util como referencia para comparar la perdida de calidad frente a esquemas con GPTQ o calibracion sobre el mismo modelo base.
- Reproduccion de pipelines de conversion: la receta y el comando `rad-convert` documentados permiten reproducir la conversion desde el checkpoint bf16, util en entornos de investigacion sobre formatos de cuantizacion.
- Despliegue en memoria contenida: el contenedor de 38 GiB reduce el espacio frente al checkpoint bf16 de 40B (que rondaria los 80 GB), lo que facilita cargar el modelo en GPUs de 48 GB o en configuraciones multi-GPU con menos memoria por dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 38 GiB en disco; en memoria se requiere al menos esa cantidad mas el overhead del motor Radiance, por lo que se necesitan GPUs con 48 GB o mas, o reparto multi-GPU.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encajan A100 80 GB, H100 80 GB o configuraciones de dos GPUs de 24-48 GB con reparto de capas.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en una sola unidad; en configuraciones multi-GPU de consumo el soporte depende del motor Radiance, no documentado.
- Opciones de despliegue: exclusivamente el motor Radiance 2.10.1 con el plugin `quokka_fp8.so` (imagen `juupp/radiance:2.10.1-quokka`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aijuus/Matilda-Quokka-1-40B-IQ8R | 40B | No disponible | Radiance `.rad` (w8a8 IQ8R RTN) | apache-2.0 | Requiere Radiance 2.10.1 + plugin Quokka |
| Maincode/Matilda-Quokka-1-40B | 40B | No disponible | Checkpoint bf16 del autor original | No disponible en esta ficha | Modelo base sin cuantizar |
| Alternativas de 40B en GGUF/safetensors | No disponible | No disponible | GGUF / safetensors | Variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de una cuantizacion RTN sin calibracion, la degradacion de calidad respecto al modelo base no esta cuantificada.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero la licencia del modelo base Maincode/Matilda-Quokka-1-40B no se detalla en esta ficha y conviene verificarla antes de produccion.
- Dependencia de motor propietario: el contenedor `.rad` solo se carga con Radiance 2.10.1 y el plugin `quokka_fp8.so`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Ausencia de validacion externa: el repositorio registra 0 descargas y 0 likes, sin benchmarks ni evaluaciones publicadas.
- Plantilla de chat minima: `quokka.jinja` es una plantilla de solo texto; no se documenta soporte multimodal.
- Fecha de creacion futura en los metadatos (2026-12-17), lo que sugiere que el repositorio es reciente o que los metadatos no son fiables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aijuus/Matilda-Quokka-1-40B-IQ8R
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Imagen del motor Radiance: `juupp/radiance:2.10.1-quokka` (referenciada en la model card; no se proporciona URL)
