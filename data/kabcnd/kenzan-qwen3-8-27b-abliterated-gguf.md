# kabcnd/Kenzan-Qwen3.8-27B-Abliterated-GGUF

## Resumen

Kenzan-Qwen3.8-27B-Abliterated-GGUF es una cuantizacion PTQ (post-training quantization) de tipo ternario publicada por el usuario kabcnd sobre el modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez deriva de la familia Qwen3.8 de Alibaba. El modelo base conserva la arquitectura transformer densa de Qwen3.8 con 26.895.998.464 parametros (aproximadamente 26,9 mil millones), y la version abliterated elimina las direcciones de rechazo del espacio de activaciones, lo que da como resultado un modelo sin censura alineada.

La aportacion principal de esta ficha es el esquema de cuantizacion propietario denominado "kenzan", que combina pesos ternarios (aproximadamente 1,75 bits por parametro) con un codebook y un componente de enrutado (kenzan-router), ademas de soporte para decodificacion especulativa dflash2. El objetivo es reducir el modelo a un tamano de repositorio de 6,9 GB, lo que lo hace viable en hardware de consumo y en Apple Silicon mediante Metal a traves de llama.cpp.

El modelo esta pensado para desarrolladores que necesitan un LLM de ~27B sin restricciones de contenido, con contexto largo y capacidad de ejecucion local en equipos de gama alta. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. El modelo soporta ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8), cuantizacion ternaria híbrida con codebook |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria PTQ (~1,75 bits/param), q4_1, ptq1_0 |
| Idiomas soportados | Ingles, chino, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 6,9 GB |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3.8 con aproximadamente 26,9 mil millones de parametros. Sobre el se aplico el proceso de abliteration por parte de huihui-ai, que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo "uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento original ni sobre la composicion del dataset de Qwen3.8 en la informacion proporcionada.

La capa Kenzan introduce una cuantizacion post-entrenamiento ternaria con pesos de aproximadamente 1,75 bits, apoyada en un codebook y un enrutador (kenzan-router) que asigna los valores cuantizados. El repositorio incluye tambien variantes q4_1 y ptq1_0, y declara soporte para decodificacion especulativa dflash2, orientada a acelerar la generacion en llama.cpp. No se detalla en la informacion disponible si hubo fases de RLHF o DPO adicionales sobre el modelo abliterated, ni las tecnicas exactas de calibracion de la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento general y respuesta a instrucciones (modelo tipo chat).
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3.8.
- Modo sin censura: la abliteration elimina las direcciones de rechazo, por lo que responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Decodificacion especulativa dflash2 declarada en los tags.
- Optimizado para Apple Silicon y Metal mediante llama.cpp.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: gracias a su cuantizacion ternaria (~1,75 bits) y sus 6,9 GB, el modelo puede ejecutarse en Macs con memoria unificada de 16-32 GB usando llama.cpp con backend Metal, sin necesidad de GPU dedicada.
- Investigacion sobre alineacion y seguridad: el caracter abliterated lo hace util para estudiar como se comporta un modelo sin direcciones de rechazo, comparandolo con el Qwen3.8 original en tareas de evaluacion de sesgos y negativas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde el modelo base aplicaria filtros, con la salvedad de las responsabilidades legales del usuario.
- Prototipado rapido en equipos de consumo: al caber en 6,9 GB, permite desplegar un LLM de ~27B en portatiles de gama alta para pruebas de concepto sin infraestructura cloud.
- Procesamiento multilingue EN/ZH/RU: traduccion y generacion de contenido en esos tres idiomas en entornos con recursos limitados.
- Experimentacion con cuantizacion ternaria: el esquema kenzan con codebook y router sirve como banco de pruebas para investigar la relacion entre compresion extrema y calidad de generacion en llama.cpp.
- Despliegue en pipelines de CI/CD para generacion de codigo: siempre que se valide el soporte de tool calling, puede integrarse en tareas de autocompletado o revision en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio GGUF ocupa 6,9 GB, por lo que la inferencia completa requiere del orden de 7-9 GB de memoria considerando overhead de contexto y KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 y H100 para despliegues de mayor throughput.
- Consumer GPU: si, cabe en GPUs de 8-16 GB (RTX 3060 Ti, 4060 Ti, 4070, 4080) y en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp (principal, con backend Metal), Ollama y otros frontends compatibles con GGUF. vLLM y TGI no soportan de forma estandar el formato ternario kenzan.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa dflash2 deberia mejorar el throughput frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Kenzan-Qwen3.8-27B-Abliterated-GGUF | ~26,9B | no disponible | Ternaria ~1,75 bits, q4_1 | Apache 2.0 | Restringido (gated) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~26,9B | no disponible | BF16/FP16 original | Apache 2.0 | Publico |
| Qwen3.8-27B (original) | ~26,9B | no disponible | BF16/FP16 | Apache 2.0 | Publico |
| Modelos GGUF Q4 de ~27B (p. ej. Qwen2.5-32B) | ~27-32B | variable | Q4_K_M (~4 bits) | Apache 2.0 | Publico |

La ventaja del Kenzan es su tamano reducido (~1,75 bits frente a ~4 bits de un Q4_K_M), a costa de una posible perdida de calidad que no se cuantifica en la informacion disponible. Frente al modelo abliterated original, ofrece un despliegue mucho mas ligero; frente a un Q4 convencional, ocupa aproximadamente la mitad de espacio pero con mayor compresion.

## Limitaciones y advertencias

- La cuantizacion ternaria a ~1,75 bits puede degradar la calidad de generacion respecto al modelo BF16; no se publican evaluaciones que cuantifiquen esa perdida.
- Modelo abliterated: elimina los rechazos de seguridad, lo que implica riesgo de generar contenido danino, ilegal o sesgado. El usuario asume la responsabilidad del uso.
- Riesgo de alucinacion inherente a los LLM, agravado potencialmente por la compresion extrema.
- Soporte limitado a ingles, chino y ruso; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en produccion.
- El formato ternario kenzan no es estandar; el soporte depende de versiones concretas de llama.cpp y no es compatible con vLLM o TGI sin adaptaciones.
- Longitud de contexto no documentada en la informacion proporcionada; conviene verificarla antes de usos con documentos largos.
- La licencia Apache 2.0 del modelo no exime del cumplimiento de normativas locales sobre contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen3.8-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
