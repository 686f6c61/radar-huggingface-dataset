# liodon-ai/Ultra-360M-Instruct-FP8

## Resumen

Ultra-360M-Instruct-FP8 es una cuantizacion en FP8 dinamico del modelo ultra-labs/Ultra-360M-Instruct, publicada por Liodon AI. Se trata de un modelo de generacion de texto de tipo transformer con 361.821.120 parametros (aproximadamente 362 millones), derivado de la familia Llama segun las etiquetas del repositorio. La operacion realizada es exclusivamente de compresion numerica: no se ha reentrenado ni ajustado el modelo original, sino que los pesos se han convertido a FP8 (formato E4M3) por canal, mientras que las activaciones se cuantizan de forma dinamica por token en el momento de la inferencia.

El interes practico de esta publicacion es la reduccion de huella: el modelo pasa de 0,7 GB a 0,4 GB, lo que facilita su despliegue en entornos con memoria limitada y permite servirlo con motores de inferencia de alto rendimiento como vLLM, TGI o SGLang. Al emplear el esquema FP8_DYNAMIC de llm-compressor, no requiere conjunto de calibracion, de modo que los pesos cuantizados son una conversion directa de los originales, sin sesgo introducido por datos de calibracion.

Es relevante para desarrolladores que necesiten un modelo pequeno de instrucciones para tareas acotadas, prototipado rapido o despliegues de bajo coste en GPU con capacidad de computo igual o superior a 8.9 (Ada, Hopper o Blackwell). La informacion publicada no detalla el contexto maximo, los idiomas soportados ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta llama; detalles no disponibles) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones FP8 por token); lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint ultra-labs/Ultra-360M-Instruct, del que no se proporcionan detalles arquitectonicos mas alla de la etiqueta llama. La intervencion de Liodon AI se limita a la conversion numerica mediante llm-compressor con el esquema FP8_DYNAMIC: los pesos se convierten a FP8 E4M3 por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token durante la inferencia. La cabeza de salida (lm_head) se mantiene en precision original, practica habitual por su tamano reducido y su impacto desproporcionado en la calidad si se cuantiza.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base. Tampoco se documentan mecanismos como decodificacion especulativa o atencion lineal. La ejecucion en FP8 requiere GPU NVIDIA con capacidad de computo 8.9 o superior; en hardware anterior, los motores de inferencia dekuantizan los pesos, perdiendo las ventajas de velocidad y memoria.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Ajuste para instrucciones (modelo Instruct), orientado a seguir indicaciones del usuario.
- Compatible con pipelines de text-generation de transformers y con text-generation-inference.
- Despliegue en vLLM, TGI y SGLang segun los ejemplos de la model card.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Prototipado de asistentes conversacionales: con 362 millones de parametros y 0,4 GB de pesos, el modelo puede servirse en una unica GPU pequena para validar flujos de chat antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion en texto: su tamano reducido permite procesar lotes grandes de documentos cortos con baja latencia en GPU Ada o Hopper.
- Generacion de respuestas en entornos de borde o recursos limitados: la cuantizacion FP8 reduce la memoria necesaria, lo que facilita desplegarlo en instancias L4 o L40S con presupuesto ajustado.
- Servicio de bajo coste con vLLM: el soporte nativo de FP8 en vLLM permite aprovechar el throughput del motor sin necesidad de calibracion adicional.
- Experimentacion en investigacion: util como linea base pequena y reproducible para comparar tecnicas de cuantizacion frente al modelo original de 0,7 GB.
- Generacion de texto auxiliar en pipelines: resumenes breves, reformulaciones o respuestas plantilla donde no se requiere razonamiento complejo ni contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB solo para pesos en FP8; el consumo real depende de la longitud de contexto y del tamano de lote, por lo que conviene reservar margen adicional para cache KV.
- GPU recomendadas: NVIDIA con capacidad de computo 8.9 o superior, como RTX 40-series, L4, L40S, H100, H200, B100, B200 o GB10.
- Cabe en GPU de consumo: si, en tarjetas RTX 40-series compatibles con FP8; en GPUs anteriores el motor dekuantizara los pesos y se perdera la ventaja de memoria y velocidad.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (imagen oficial de TGI), SGLang (`sglang.launch_server`) y transformers.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ultra-360M-Instruct-FP8 (este) | 361.821.120 | no disponible | safetensors FP8 | other | Cuantizacion FP8 dinamica del modelo base |
| ultra-labs/Ultra-360M-Instruct | 361.821.120 (aproximado) | no disponible | safetensors | other | Modelo original sin cuantizar, 0,7 GB |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion |

## Limitaciones y advertencias

- Al tratarse de una cuantizacion FP8, puede existir una degradacion de calidad respecto al modelo original, aunque el esquema dinamico sin calibracion reduce el riesgo de sesgo por conjunto de calibracion.
- La licencia es "other": es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinacion; con 362 millones de parametros es esperable una fiabilidad limitada en tareas de razonamiento complejo.
- No hay informacion sobre longitud de contexto ni idiomas soportados, lo que impide garantizar un comportamiento adecuado en contextos largos o en castellano.
- El rendimiento FP8 exige GPU con capacidad de computo 8.9 o superior; en hardware anterior se pierde la ventaja de velocidad y memoria.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- No se han publicado benchmarks que permitan verificar la calidad tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Ultra-360M-Instruct-FP8
- Modelo base: https://huggingface.co/ultra-labs/Ultra-360M-Instruct
- Perfil del autor: https://huggingface.co/liodon-ai
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
