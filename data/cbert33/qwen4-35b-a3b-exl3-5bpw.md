# cbert33/Qwen4-35B-A3B-EXL3-5bpw

## Resumen

Qwen4-35B-A3B-EXL3-5bpw es una cuantizacion EXL3 de 5 bits por peso (bpw) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario cbert33. Se trata de un checkpoint derivado, no de un modelo original: el trabajo consiste en asignar la tasa de bits por tensor segun una pasada de sensibilidad medida, en lugar de aplicar una tasa uniforme. El resultado es un artefacto de 40,8 GB en formato safetensors que requiere la libreria exllamav3 para su carga.

El modelo base pertenece a la arquitectura Qwen4 MoE (mezcla de expertos dispersa) con capacidades multimodales de imagen a texto, segun el pipeline declarado image-text-to-text. El checkpoint cuantizado conserva la torre de vision a 6 bpw, la cabeza de prediccion multi-token (MTP) a 4 bpw y el lm_head a 6 bpw, mientras que la mayoria de los expertos enrutados se situan a 5 bpw.

La relevancia de esta ficha es doble: documenta una tecnica de cuantizacion no uniforme guiada por sensibilidad y advierte de una dependencia critica de parcheo, ya que la version estable de exllamav3 (v1.6.6) no incluye la arquitectura `Qwen4MoeForConditionalGeneration` que este checkpoint necesita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`Qwen4MoeForConditionalGeneration`), hibrido de atencion lineal y dispersa, con torre de vision |
| Parametros totales | 12.185.230.976 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw de media (rango 4-8 bpw por familia de modulos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con un diseno hibrido que combina atencion lineal (los modulos GDN qkv/z y out_proj aparecen en el reparto de bits) con atencion completa (q/k/v y o_proj). Incluye una torre de vision (`qwen4_moe_vision`) y una cabeza MTP (multi-token prediction), lo que lo situa como modelo multimodal con decodificacion especulativa integrada. La model card original menciona un diseno de "hibrido de atencion lineal y dispersa" orientado a eficiencia de inferencia, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

El proceso de cuantizacion de esta ficha es el elemento tecnico destacable. Se realizo una pasada de sensibilidad medida (`sc_measure`, con ruido en forma LDLQ, 2x512 filas y dos niveles) seguida de un solver de presupuesto exacto (`sc_optimize`) a 5,0000 bpw. La calibracion uso 250 filas de 2048 tokens sobre una mezcla de wikitext-2. La asignacion resultante concentra bits en los tensores mas sensibles: atencion o_proj a 7,60 bpw medio, gate/up de expertos compartidos a 7,95 bpw, mientras que los expertos enrutados bajan a 4,90 bpw medio. El optimizador estima una divergencia KL de 0,0223 frente a 0,0489 de una linea base de mismo presupuesto con criterio ends-first.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el ejemplo de uso con plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision cuantizada a 6 bpw.
- Razonamiento y decodificacion multi-token gracias a la cabeza MTP incluida en el checkpoint.
- Arquitectura MoE dispersa, lo que reduce el coste de computo por token respecto a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local multimodal en una sola GPU de gran capacidad: el checkpoint ocupa 40,8 GB, por lo que encaja en tarjetas de 48 GB o superiores (A6000, L40S, RTX 6000 Ada) para inferencia con exllamav3 y contexto moderado.
- Prototipado de asistentes conversacionales con vision: la combinacion de torre de vision y plantilla de chat permite construir demos de descripcion de imagenes y dialogo sobre ellas sin depender de APIs externas.
- Investigacion en cuantizacion: el reparto por familia de modulos y las metricas de validacion (KL 0,004697, coseno 0,991809) sirven como referencia para estudiar tecnicas de asignacion de bits guiadas por sensibilidad en modelos MoE.
- Evaluacion de arquitecturas Qwen4 en local: util para equipos que quieran medir el comportamiento de la familia Qwen4 MoE antes de comprometerse con el modelo completo en bf16.
- Generacion de codigo asistida: el modelo base esta orientado a tareas de agente y codigo segun la model card original, aunque este checkpoint no documenta resultados especificos.
- Benchmarking de pipelines exllamav3: sirve para validar el parche de soporte de `qwen4_moe` y la lectura de tablas n-gram en distintos sistemas operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de validacion de la cuantizacion frente al modelo fuente en bf16:

| Metrica | Valor |
|---|---|
| KL(cuantizado ‖ fuente) | 0,004697 |
| Similitud coseno media de logits | 0,991809 |
| Solapamiento top-5 de tokens | 91,2 % |
| SQNR por modulo | 49-53 dB |
| KLD estimada por el optimizador | 0,0223 (frente a 0,0489 de la linea base) |

Estas cifras son metricas de sanidad del proceso de cuantizacion, no resultados de evaluacion de capacidades.

## Requisitos de hardware

- VRAM estimada: 40,8 GB de pesos mas cache KV; con contexto de 8192 tokens conviene reservar al menos 44-48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB, A6000 48 GB.
- Cabe en GPU de consumo: no en tarjetas de 24 GB (RTX 4090, 3090) sin recurrir a offload o tensor-parallel, rutas que el autor no probo para esta release.
- Opciones de despliegue: exclusivamente exllamav3 con el parche `exllamav3-qwen4moe-support.patch` aplicado; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | apache-2.0 | Hugging Face |
| cbert33/Qwen4-35B-A3B-EXL3-5bpw | 12.185.230.976 (safetensors) | no disponible | EXL3 5,0 bpw | apache-2.0 | Hugging Face, requiere parche |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la familia Qwen4 MoE ni de cuantizaciones alternativas del mismo checkpoint en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica de parcheo: exllamav3 v1.6.6 no incluye la arquitectura `Qwen4MoeForConditionalGeneration`; sin aplicar el parche del repositorio, el checkpoint no carga.
- La ruta de offload y tensor-parallel no fue ejercitada por el autor, por lo que el despliegue en GPUs de menos de 40,8 GB no esta validado.
- El pipeline de receta medida esta marcado como experimental upstream y no probado en modelos dispersos; la asignacion de bits es una estimacion del solver, no un optimo demostrado.
- La tabla n-gram se almacena con filas de 128 dimensiones rellenadas a anillos de 160, lo que eleva su tasa efectiva a ~5,1 bpw.
- Riesgo de alucinacion y sesgos: no documentados para este checkpoint; heredados del modelo base, sin evaluacion publicada.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de benchmarks impide avalar su calidad en produccion sin evaluacion propia.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/cbert33/Qwen4-35B-A3B-EXL3-5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
