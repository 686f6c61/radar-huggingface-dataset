# Gabt123/Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090 es un artefacto de inferencia en formato `.ninfer` v3 del modelo multimodal Qwen4-35B-A3B, en su variante abliterated publicada por huihui-ai y cuantizada con la receta Dynamic UD-IQ3_XXS de unsloth. El autor del artefacto es Gabt123, que lo empaqueta para el motor NInfer-3090, una build del motor NInfer orientada a GPUs con arquitecturas `sm_70`, `sm_80`, `sm_86` y `sm_89` (Ampere y Ada Lovelace). El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35 000 millones de parametros totales y 3000 millones de parametros activos por token, con torre de vision y un drafter MTP integrado.

El problema que resuelve es el despliegue de un MoE multimodal de gran tamano en hardware consumer: el artefacto empaqueta los bancos de expertos en bloques enteros de 4 bits (entre 3,06 y 4,25 bits por peso) que el motor decodifica mediante las rutas `dp4a`/MMA de Ampere, con la torre de vision en BF16 activable de forma opcional en tiempo de servicio. No es un artefacto NVFP4: ese formato pertenece a la linea separada para Blackwell (`sm_120a`).

La relevancia es doble. Por un lado, la variante abliterated elimina el comportamiento de rechazo mediante la ablacion de 78 proyecciones de escritura del flujo residual en las capas 3 a 31, lo que interesa a quien necesita un modelo sin filtros de rechazo. Por otro, el artefacto esta disenado para ejecutarse en una RTX 3090 (24 GB), con soporte de residencia parcial en RAM del host cuando los expertos no caben en VRAM. El estado de validacion es, sin embargo, muy limitado: solo se probo carga y generacion con una GPU `sm_120` mediante JIT de PTX, sin mediciones en hardware `sm_86` real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con drafter MTP y capas GDN y hyper-connections |
| Parametros totales | 35B (aproximado, segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun el nombre A3B) |
| Longitud de contexto | Hasta 32 768 tokens en la configuracion de servicio documentada; contexto largo mas alla de 32K no probado |
| Tipos de cuantizacion | UD-IQ3_XXS (mezcla dinamica por capa: IQ3_XXS + IQ3_S, IQ3_S + IQ4_XS, IQ4_XS + Q4_K, Q4_K + Q4_K); atencion, GDN, expertos compartidos y MTP en Q8_0/Q6_K; torre de vision en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.ninfer` v3 (contenedor propietario del motor NInfer), mas volumen separado `.ninfer.ngram`; origen GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de tipo fine-grained: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por token a costa de mantener todos los pesos en memoria. Incluye componentes adicionales sobre el transformer estandar: capas GDN (probablemente un mecanismo de atencion o mezcla lineal), hyper-connections en el flujo residual, un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision con su proyector multimodal. La variante abliterated de huihui-ai aplica ablacion direccional sobre 78 proyecciones de escritura del flujo residual en las capas 3 a 31, lo que suprime el comportamiento de rechazo sin reentrenar.

El artefacto en si no es un reentrenamiento ni una recuantizacion: es una importacion del GGUF de huihui-ai (tier `unsloth/UD-IQ3_XXS` mas el proyector `mmproj-BF16.gguf`) al contenedor `.ninfer` v3, conservando los bancos de expertos exactamente como los escribio llama.cpp. La conversion tarda 37,2 s en CPU y produce 1198 objetos. Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El shard 2 del GGUF de origen es byte-identico al de la release `UD-Q4_K_XL` de SC117, lo que indica que la parte independiente del modelo (probablemente embeddings y componentes compartidos) es comun entre cuantizaciones.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision va incluida en el artefacto y se activa con el flag `--vision` en tiempo de servicio; desactivada no consume recursos.
- Prediccion multi-token (MTP) mediante el drafter integrado, que acelera la decodificacion especulativa.
- Capacidad de mezcla de expertos con enrutamiento dinamico por token.
- Modo sin rechazo (abliterated): el modelo no aplica las negativas tipicas de los modelos alineados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local en RTX 3090 con residencia parcial en RAM: el artefacto esta pensado para ejecutarse en una GPU de 24 GB usando `--partial-ram-residency` y una cache de expertos de 3800 MiB, de modo que los expertos que no caben en VRAM se mantienen en RAM del host fijada (pinned). Es adecuado para laboratorios que quieran un MoE de 35B en hardware consumer.
- Generacion de texto sin filtros de rechazo: la ablacion de las 78 proyecciones residuales permite usar el modelo en tareas creativas, de investigacion o de red teaming donde los rechazos del modelo alineado resultan un obstaculo.
- Procesamiento de documentos con imagen y texto: con `--vision` activado, el modelo puede describir, extraer y razonar sobre imagenes junto a texto, util para pipelines de digitalizacion o analisis de capturas.
- Prototipado de asistentes en ingles y chino: el soporte bilingue cubre casos de atencion al cliente o traduccion entre ambos idiomas en entornos de desarrollo.
- Evaluacion de tecnicas de cuantizacion: el artefacto documenta con detalle la mezcla UD por capa (IQ3_XXS, IQ3_S, IQ4_XS, Q4_K), lo que lo hace util para estudiar el impacto de la cuantizacion mixta en un MoE.
- Experimentacion con decodificacion especulativa: el drafter MTP integrado permite medir la ganancia de la prediccion multi-token en el motor NInfer, aunque el autor advierte que el drafting DFlash2 no se probo.
- Inferencia en GPUs Ada Lovelace (`sm_89`): el motor soporta tambien esa arquitectura, por lo que el artefacto puede usarse en tarjetas como la RTX 4090, aunque no se han medido velocidades en ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se midieron perplejidad, contexto largo mas alla de 32K, serving por lotes ni el drafting DFlash2, y que no habia hardware `sm_70`/`sm_80`/`sm_86`/`sm_89` disponible para medir velocidad, memoria o comportamiento de planificacion en una 3090 real.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 18,7 GB en disco; con residencia parcial en RAM y cache de expertos de 3800 MiB esta pensado para caber en una GPU de 24 GB (RTX 3090). En una tarjeta de 8 GB el autor indica que los expertos no caben y el motor mantiene una parte en VRAM y el resto en RAM fijada.
- GPU recomendadas: RTX 3090 (24 GB, `sm_86`) es el objetivo declarado; tambien soportadas arquitecturas `sm_70`, `sm_80` y `sm_89` (A100, RTX 4090, etc.). La unica prueba real se hizo en una RTX PRO 4500 Blackwell (`sm_120`, 32 GB) mediante JIT de PTX.
- Cabe en GPU consumer: si, en RTX 3090 con residencia parcial; en tarjetas de 8 GB solo con volcado a RAM del host y rendimiento degradado.
- Opciones de despliegue: exclusivamente el motor NInfer-3090 (`ninfer-serve`), revision `76f53100f`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este contenedor; para esos motores habria que usar el GGUF de origen.
- Latencia y throughput: no disponibles. No se han medido en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated IQ3_XXS (este) | 35B | 3B | 32K (probado) | Apache-2.0 | `.ninfer` v3 | Abliterated, vision opt-in, solo motor NInfer |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF | Modelo base del artefacto; compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | safetensors (presumible) | Modelo original alineado, sin ablacion |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de validacion muy limitado: carga y generacion solo se verificaron con una build `sm_86` ejecutada en una GPU `sm_120` mediante JIT de PTX. No se ha comprobado la correccion a nivel SASS ni el comportamiento real en una 3090.
- Sin mediciones de perplejidad, contexto largo (>32K), serving por lotes ni drafting DFlash2.
- El autor distribuye el artefacto "tal cual", sin garantia de ningun tipo, y recomienda validarlo en la propia tarjeta antes de confiar en el.
- La ablacion elimina el comportamiento de rechazo, lo que puede producir contenido inapropiado o danino sin aviso; no es apto para aplicaciones orientadas al publico sin moderacion externa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje de esta escala.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- El flag `--ngram-volume` se rechaza para este modelo: pasarlo aborta el arranque. El volumen `.ninfer.ngram` debe mantenerse junto al artefacto en la misma ubicacion.
- Dependencia de un motor propietario (NInfer) y de una revision concreta (`76f53100f`); no hay portabilidad a otros runtimes sin reconvertir desde el GGUF.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo original Qwen4 no se detallan en la informacion proporcionada.
- El shard 2 del GGUF de origen es byte-identico al de la release `UD-Q4_K_XL` de SC117, lo que sugiere que los pesos abliterated residen solo en el shard 1; conviene verificar la integridad de los checksums antes de usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090
- Modelo base (GGUF): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
