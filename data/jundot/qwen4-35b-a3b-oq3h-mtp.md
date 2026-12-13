# Jundot/Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario Jundot dentro del ecosistema oMLX, empleando el formato propietario oQh trellis (oQh format v2), disenado para exprimir la calidad a bajos bits en hardware Apple Silicon.

El modelo base combina 35 000 millones de parametros totales con 3000 millones activos por token, e incorpora un codificador de vision, una cabeza de prediccion multi-token (MTP) y una tabla de embeddings n-grama de 20 000 millones de parametros. La arquitectura del modelo base auna Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual), lo que lo situa en la frontera de los modelos hibridos attention-SSM.

La relevancia de este checkpoint radica en que reduce el peso del modelo de lenguaje a unos 16,8 GB con una divergencia KL frente al BF16 de 0,106 en el conjunto Aya, un 42 % mejor que la cuantizacion oQe equivalente. No obstante, requiere oMLX 0.8.6rc2 o superior y ejecucion de codigo remoto de confianza, por lo que su uso esta acotado al ecosistema MLX en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual; incluye vision encoder, MTP y n-gram embedding |
| Parametros totales | 35,038B (modelo de lenguaje) + 20,480B (n-gram embedding) + 0,447B (vision) + 0,859B (MTP) = 56,823B logicos; 27.023.387.355 parametros reportados en safetensors |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 3-bit, trellis 3.5-bit, affine 4-bit grupo 64, trellis 4-bit, affine 6-bit grupo 64, trellis 6-bit, affine 8-bit grupo 128 y 64, BF16, n-gram affine 4-bit grupo 32; media efectiva 3,997 bits/peso sin n-gram y 4,358 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis v2 para MLX; requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros con 3B activos que combina capas de atencion con Gated DeltaNet, un mecanismo de estado recurrente con decaimiento, y Qwen Sparse Attention (QSA). Ademas incorpora Gated Residual streams, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y un codificador de vision para entrada image-text-to-text. El checkpoint aqui descrito no introduce entrenamiento nuevo: es una cuantizacion del modelo original.

La cuantizacion se realizo con la herramienta oQ de oMLX en modo mixto de precision, empleando el formato oQh trellis. Este formato almacena la mayoria de pesos como codigos trellis en lugar de niveles equiespaciados, lo que preserva mas calidad por bit. El planificador de oQ decide el numero de bits por tensor. La distribucion resultante asigna el 36 % de los pesos logicos al n-gram embedding en affine 4-bit, el 31 % a trellis 3.5-bit y el 14 % a trellis 4-bit, con solo el 0,8 % en BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multietapa, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al vision encoder incluido en el checkpoint.
- Prediccion multi-token (MTP) para decodificacion especulativa y aceleracion de inferencia.
- Recuperacion aumentada mediante tabla de embeddings n-grama de 20 000 millones de parametros, con opcion de offload a SSD.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo thinking: la model card menciona etiquetas think en la evaluacion (evaluacion con thinking off), lo que sugiere soporte de modo de razonamiento, aunque no se detalla.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta pensado para oMLX y permite ejecutar un MoE de 35B con vision en equipos con memoria unificada, usando el offload del n-gram a SSD para mantener 18,2 GB en memoria.
- Asistentes multimodales en escritorio: al aceptar entrada image-text-to-text, puede integrarse en aplicaciones macOS que requieran describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin salir del equipo.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en flujos multi-paso, util para experimentar con pipelines de razonamiento antes de desplegar en servidor.
- Evaluacion de cuantizaciones de baja precision: investigadores que comparen oQe frente a oQh pueden usar este checkpoint como referencia reproducible con las metricas KL publicadas (Aya y Code).
- Generacion de codigo en local: el checkpoint reporta KL de 0,00912 en el conjunto Code con oQ3, adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Investigacion en arquitecturas hibridas: sirve para estudiar el comportamiento de Gated DeltaNet y QSA en un modelo cuantizado, comparando la degradacion por capa frente al BF16.
- Despliegue en estaciones de trabajo con memoria unificada limitada: con 16,8 GB para el modelo de lenguaje, cabe en equipos de 32 GB o 64 GB de memoria unificada junto con cache KV y buffers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta divergencia KL frente al modelo BF16:

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL Code, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

El conjunto Aya comprende 304 documentos en 7 idiomas y el conjunto Code, 64 documentos Python, ambos evaluados con thinking off. Los tamanos excluyen el n-gram embedding y la cabeza MTP.

## Requisitos de hardware

- VRAM/memoria estimada: 18,2 GB (16,9 GiB) de pesos en memoria con SSD N-gram Offload activado; el modelo de lenguaje ocupa 16,77 GB y el n-gram embedding 12,8 GB adicionales si se mantiene en memoria.
- El cache KV y los buffers de ejecucion se suman a esas cifras y no se cuantifican en la informacion disponible.
- GPU recomendadas: exclusivamente Apple Silicon mediante oMLX; no se soportan CUDA ni ROCm con este formato.
- Cabe en equipos consumer Apple con memoria unificada de 32 GB o superior, especialmente con el offload del n-gram a SSD.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (unica opcion confirmada); no es compatible con llama.cpp, vLLM, TGI ni Ollama por el formato oQh trellis.
- Latencia y throughput: la model card indica que la decodificacion es "unos pocos por ciento mas lenta" que oQe; no se aportan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-mtp (este) | 35B MoE (3B activos) + 20B n-gram + 0,45B vision + 0,86B MTP | no disponible | Apache 2.0 | MLX via oMLX | Cuantizacion oQh trellis, 16,77 GB LM |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Apache 2.0 | HF, safetensors BF16 | Referencia de calidad, mucho mayor peso |
| oQe equivalente (mismo nivel oQ3) | 35B MoE | no disponible | Apache 2.0 | MLX estandar | Compatible con cualquier motor MLX; KL Aya 0,182 frente a 0,106 de oQh |

No se dispone de datos de benchmarks para comparar el rendimiento absoluto frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh v2.
- Exige activar Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita la fuente.
- La cuantizacion a ~4 bits introduce degradacion medible: KL de 0,106 en Aya y 0,00912 en Code frente al BF16, con impacto potencial en tareas sensibles a la precision.
- El formato oQh trellis es propietario de oMLX y no es portable a otros motores de inferencia, lo que limita su uso a macOS con Apple Silicon.
- El offload del n-gram a SSD depende de la lectura por filas de cada token y puede degradar la latencia si el almacenamiento es lento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el uso de codigo remoto de confianza y la dependencia de oMLX deben evaluarse en produccion.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
