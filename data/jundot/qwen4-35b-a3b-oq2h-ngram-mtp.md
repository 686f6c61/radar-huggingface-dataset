# Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-ngram-mtp es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La cuantizacion la firma Jundot, autor del motor de inferencia oMLX, y emplea el formato propietario oQh trellis (oQh format v2), disenado para exprimir calidad a muy bajos bits. El checkpoint resultante pesa 55,5 GB en disco pero solo requiere 14,6 GB de pesos residentes en memoria cuando se activa la descarga de la tabla n-gram a SSD.

El modelo base combina 35 000 millones de parametros totales con 3000 millones activos por token, e incorpora un codificador de vision, una cabeza de prediccion multi-token (MTP) y una tabla de embeddings n-gram de 20 480 millones de parametros que actua como memoria asociativa externa. La arquitectura del lenguaje auna Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams), una combinacion hibrida pensada para contextos largos y eficiencia en decodificacion.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B con vision puede ejecutarse en hardware de consumo con solo 2 bits efectivos por peso (3,205 bits/weight excluyendo la tabla n-gram), manteniendo una divergencia KL de 0,203 frente al modelo BF16 en el conjunto Aya. Es, por tanto, una pieza clave para quienes quieran desplegar modelos multimodales grandes en Macs con memoria unificada sin renunciar a la calidad del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention (QSA), con Gated Residual streams; incluye vision encoder, MTP head y n-gram embedding |
| Parametros totales | 26 092 251 867 (segun safetensors); 56 823 millones logicos incluyendo tabla n-gram y MTP |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis 2-bit, 2.5-bit, 3-bit y 6-bit; affine 4-bit grupo 64; affine 8-bit grupos 64 y 128; BF16 para tabla n-gram; media efectiva 3,205 bits/weight (sin n-gram) y 7,817 bits/weight (total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere oMLX 0.8.6rc2 o superior y Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token. Su capa de atencion combina Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con Qwen Sparse Attention (QSA), lo que permite manejar secuencias largas con coste subcuadratico. Ademas incorpora Gated Residual streams, que modulan la contribucion de cada bloque residual. El checkpoint incluye cuatro componentes diferenciados: el modelo de lenguaje (35 038 millones de pesos logicos), el codificador de vision (447 millones), la cabeza MTP (859 millones) y una tabla de embeddings n-gram de 20 480 millones de parametros.

La cuantizacion oQh reemplaza los niveles equiespaciados del formato affine estandar por codigos trellis, que retienen mas informacion por bit. El planificador oQ decide la precision de cada tensor de forma individual: el 39,68% de los pesos logicos se almacena a 2,5 bits trellis y el 14,17% a 3 bits, mientras que la tabla n-gram se mantiene en BF16 original (36,87% de los pesos logicos, 39 GB en disco) para no degradar la calidad de la memoria asociativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el modelo de lenguaje subyacente.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision de 447 millones de parametros.
- Prediccion multi-token (MTP) mediante cabeza dedicada, lo que acelera la decodificacion especulativa.
- Memoria asociativa n-gram de 20 480 millones de parametros que actua como recuperacion de patrones de tokens, con soporte de descarga a SSD en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona que las metricas se midieron con thinking desactivado, lo que implica que el modelo base soporta un modo de razonamiento extendido, aunque no se detalla su funcionamiento.

## Casos de uso

- Despliegue local en Mac con memoria unificada: con la descarga de la tabla n-gram a SSD, el modelo ocupa 14,6 GB de pesos residentes, por lo que cabe en un MacBook Pro con 24 GB o 32 GB de memoria unificada y permite ejecutar un MoE multimodal de 35B en local.
- Asistente multimodal de escritorio: la combinacion de vision encoder y modelo de lenguaje permite responder preguntas sobre capturas de pantalla, documentos escaneados o fotografias sin enviar datos a la nube, algo relevante para entornos con requisitos de privacidad.
- Prototipado de agentes con contexto largo: la atencion hibrida Gated DeltaNet + QSA esta pensada para secuencias largas, lo que facilita mantener historiales extensos en tareas de agente multi-paso.
- Generacion asistida por recuperacion n-gram: la tabla n-gram de 20B puede usarse como capa de memoria asociativa para completar patrones frecuentes en dominios especializados (codigo, literatura tecnica) sin reentrenar el modelo.
- Investigacion en cuantizacion extrema: sirve como referencia para estudiar el impacto de codigos trellis frente a affine a 2 bits, con metricas KL publicadas frente al BF16 (Aya KL 0,203; code KL 0,0217).
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite probar tecnicas de prediccion multi-token en pipelines de generacion, midiendo aceleracion frente a decodificacion autoregresiva clasica.
- Evaluacion comparativa de motores MLX: util para equipos que comparan oMLX con otros runtimes MLX (mlx-lm, mlx-vlm) en terminos de calidad y latencia a bajos bits.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar ofrece divergencia KL frente al modelo BF16 en oMLX, que es la metrica que usa el autor para evaluar la cuantizacion:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

El conjunto Aya son 304 documentos en 7 idiomas y el de codigo son 64 documentos Python, con thinking desactivado. Para este build concreto (tabla n-gram en BF16), las metricas son Aya KL 0,203 y code KL 0,0217, ligeramente distintas a las del oQ2h-mtp con tabla n-gram de 4 bits (0,206 y 0,0205).

## Requisitos de hardware

- VRAM/pesos en memoria: 14,6 GB (13,6 GiB) con SSD N-gram Offload activado; el resto de la tabla n-gram (41,0 GB) permanece en SSD. El KV cache y los buffers de runtime se suman a esa cifra.
- GPU recomendadas: al ser un checkpoint MLX, esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada). No se indica soporte para CUDA.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. No se especifica compatibilidad con RTX 4090 ni otras GPUs NVIDIA.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior (motor del mismo autor). Requiere activar Trust Remote Code porque el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio. No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: la model card indica que la decodificacion es "unos pocos por ciento mas lenta" que el formato oQe, pero no ofrece cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-ngram-mtp (este) | 35B MoE (3B activos) + 20B n-gram + 2B MTP | no disponible | Apache 2.0 | MLX safetensors (oQh trellis) | Solo oMLX; 14,6 GB residentes con offload |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad; requiere ~70 GB en BF16 |
| Jundot/Qwen4-35B-A3B-oQ2h-mtp | 35B MoE + 2B MTP | no disponible | Apache 2.0 | MLX safetensors (oQh trellis) | Variante con tabla n-gram a 4 bits; Aya KL 0,206 |
| Otros checkpoints oQe del mismo modelo | 35B MoE | no disponible | Apache 2.0 | MLX safetensors (formato MLX estandar) | Compatibles con cualquier motor MLX; calidad inferior a igual tamano |

No se dispone de datos de benchmarks estandar para comparar rendimiento bruto con alternativas de otros fabricantes; la comparativa se limita a tamano, formato y divergencia KL publicada.

## Limitaciones y advertencias

- Dependencia total de oMLX 0.8.6rc2 o superior: no carga en versiones anteriores ni en otros motores MLX (mlx-lm, mlx-vlm) por usar el formato oQh trellis v2.
- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita el codigo antes de cargarlo.
- Solo Apple Silicon: no hay soporte CUDA ni ROCm documentado; el checkpoint no es portable a GPUs NVIDIA o AMD.
- Cuantizacion agresiva a 2 bits: aunque la divergencia KL es baja (0,203 en Aya), sigue siendo superior a la del BF16 y puede degradar tareas de razonamiento complejo o generacion de codigo largo.
- La tabla n-gram en BF16 ocupa 41 GB en SSD; sin SSD N-gram Offload, el modelo no cabe en la mayoria de equipos de consumo.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera de los 7 idiomas del conjunto Aya usado para medir KL.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K): la evaluacion se limita a divergencia KL, insuficiente para comparar con modelos de otros fabricantes.
- Riesgo de alucinacion y sesgos: inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de oMLX y del codigo Python embebido debe revisarse antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis v2: https://github.com/jundot/omlx/pull/6211
