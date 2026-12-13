# Jundot/Qwen4-35B-A3B-oQ2h-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El checkpoint lo publica el usuario Jundot en formato oQh trellis v2, disenado especificamente para el motor oMLX, y esta pensado para ejecutar el modelo en hardware Apple Silicon con un consumo de memoria muy reducido. El modelo combina el transformer MoE original con un modulo de prediccion multi-token (MTP) y una tabla de embeddings n-gram de 20.000 millones de parametros logicos.

La relevancia de esta ficha radica en que demuestra una via practica para llevar un MoE de 35B parametros (3B activos) con vision a un portatil o estacion Mac, manteniendo una divergencia KL relativamente baja respecto al modelo BF16 original. El checkpoint ocupa 27,4 GB en disco y, con la opcion de offload de la tabla n-gram a SSD, reduce los pesos en memoria a 14,6 GB. La licencia Apache 2.0 y la inclusion del encoder de vision y del cabezal MTP lo hacen atractivo para experimentacion local y prototipado multimodal.

Es importante senalar que este no es un modelo original sino un artefacto de cuantizacion: depende de oMLX 0.8.6rc2 o superior y requiere Trust Remote Code por incluir codigo Python para tokenizer y renderizado de chat. No debe confundirse con el modelo base Qwen4-35B-A3B, cuyas capacidades y benchmarks son los que hereda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye encoder de vision y cabezal MTP |
| Parametros totales | 35.038B (modelo base); 56.823B logicos en el checkpoint (incluye 20.480B de embeddings n-gram y 0.859B de MTP); 26.092.251.867 parametros reales almacenados en safetensors |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis 2, 2.5, 3 y 6 bits; affine 4 bits (grupo 64) y 8 bits (grupo 64 y 128); BF16; n-gram affine 4 bits (grupo 32); media efectiva de 3.205 bits/peso sin tabla n-gram y 3.852 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh trellis v2 para MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros con 3B activos por token que combina capas de atencion con Gated DeltaNet (un mecanismo de estado recurrente lineal) y Qwen Sparse Attention (QSA), ademas de flujos residuales con compuertas (Gated Residual streams). Incluye un encoder de vision, lo que lo convierte en un modelo image-text-to-text, y un modulo de prediccion multi-token (MTP) que permite decodificacion especulativa interna. El checkpoint anade una tabla de embeddings n-gram de 20.480B parametros logicos que actua como memoria asociativa de recuperacion.

El proceso de cuantizacion es el elemento diferencial de esta ficha: el planificador oQ asigna bits por tensor segun su sensibilidad, y el formato oQh almacena la mayoria de pesos como codigos trellis en lugar de niveles equiespaciados, lo que mejora la relacion calidad/bits a costa de un decodificado unos pocos por ciento mas lento que el formato oQe. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision incluido.
- Prediccion multi-token (MTP) para acelerar la decodificacion mediante especulacion interna.
- Recuperacion asistida por tabla n-gram de 20.480B parametros logicos, con opcion de offload a SSD.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada para este checkpoint.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el checkpoint permite ejecutar un MoE de 35B con vision en un Mac con 16-24 GB de memoria unificada usando offload de la tabla n-gram a SSD, algo inviable con el modelo BF16.
- Prototipado de asistentes que describen imagenes: el encoder de vision incluido permite tareas de captioning y VQA en local sin depender de API externa.
- Experimentacion con decodificacion especulativa: el cabezal MTP permite medir ganancias de throughput frente a decodificacion autoregresiva clasica en oMLX.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que comparan oQh trellis frente a oQe u otros esquemas MLX midiendo divergencia KL sobre Aya y codigo Python.
- Despliegue de bajo consumo en estaciones de trabajo Mac: con 14,6 GB de pesos en memoria, cabe en MacBook Pro de gama alta para tareas de generacion y razonamiento moderado.
- Investigacion sobre recuperacion n-gram: la tabla de 20.480B parametros permite estudiar el impacto de memorias asociativas externas en la calidad de generacion.
- Fine-tuning o evaluacion comparativa de modelos Qwen4 en entornos sin GPU NVIDIA: el formato MLX permite trabajar integramente en el ecosistema Apple.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K) sino divergencia KL respecto al modelo BF16 en oMLX, con thinking desactivado. Se reproduce a continuacion:

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL Codigo, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61%) | 0.0455 -> 0.0205 (-55%) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60%) | 0.0438 -> 0.0159 (-64%) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42%) | 0.0179 -> 0.00912 (-49%) |
| oQ4 | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23%) | 0.00963 -> 0.00673 (-30%) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3%) | 0.0049 -> 0.0044 (-10%) |

El conjunto Aya son 304 documentos en 7 idiomas y el de codigo son 64 documentos Python. Los tamanos excluyen la tabla n-gram y el cabezal MTP. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Pesos en memoria con SSD N-gram Offload activado: 14,6 GB (13,6 GiB), mas cache KV y buffers de ejecucion.
- Tabla n-gram de 12,8 GB que puede permanecer en SSD leyendo solo las filas necesarias por token.
- Tamano total del repositorio en disco: 27,4 GB.
- GPU: requiere Apple Silicon (MLX); no compatible con CUDA ni ROCm de forma nativa. No se especifican modelos de chip concretos.
- Cabe en consumer hardware Apple: Mac con memoria unificada de 16 GB o superior usando offload; sin offload se necesitan aproximadamente 25,5 GiB mas cache KV.
- Motor de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el decodificado es unos pocos por ciento mas lento que oQe al mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-mtp (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | oQh trellis v2 / oMLX | Cuantizacion 2 bits mixta con MTP y n-gram |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 / varios | Modelo original sin cuantizar; requiere mucha mas memoria |
| Qwen4-35B-A3B oQe (mismo autor, otro formato) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX estandar / cualquier motor MLX | Mayor compatibilidad, calidad inferior a igual tamano segun KL |
| Otros MoE de ~30-40B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: versiones anteriores no pueden cargar el checkpoint.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que supone un riesgo de seguridad si no se audita.
- La cuantizacion a 2 bits introduce degradacion medible: la divergencia KL frente a BF16 es de 0.206 en Aya y 0.0205 en codigo, muy superior a la de niveles oQ3 u oQ4.
- El decodificado es unos pocos por ciento mas lento que el formato oQe equivalente.
- Sin soporte CUDA, ROCm ni motores como vLLM o llama.cpp: el uso queda restringido al ecosistema Apple MLX.
- La tabla n-gram de 12,8 GB exige offload a SSD en equipos con memoria limitada, lo que anade latencia de E/S.
- Idiomas soportados no documentados en la informacion disponible; el modelo base puede tener sesgos no especificados.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva a 2 bits.
- No se publican benchmarks estandar, por lo que la calidad real en tareas downstream debe validarse por el usuario.
- Licencia Apache 2.0 permite uso comercial, pero el codigo Python embebido y la dependencia de oMLX deben revisarse antes de desplegar en produccion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
