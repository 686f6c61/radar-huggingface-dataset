# AdamLangePL/Swift-Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ4h-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicada por el usuario AdamLangePL en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ de oMLX v0.8.6rc1, que aplica cuantizacion de precision mixta: combina capas en 4, 6 y 8 bits con tensores que permanecen en BF16 e incluso en U32. El resultado es un checkpoint de 29.384 millones de parametros logicos almacenado en 35,2 GB.

El modelo subyacente, segun la nomenclatura, seria un Qwen4 con arquitectura MoE (la etiqueta "A3B" sugiere 3 mil millones de parametros activos sobre un total nominal de 35B), aunque no se dispone de la model card original ni de documentacion oficial que confirme esta interpretacion. La ficha se limita, por tanto, a los datos verificables del repositorio de cuantizacion.

La relevancia de esta publicacion es acotada: se trata de un artefacto de cuantizacion para inferencia local en hardware Apple, sin descargas ni interacciones registradas, y sin informacion publicada sobre licencia, idiomas o resultados de evaluacion. Es util como referencia tecnica del esquema de cuantizacion mixta de oQ, pero no como fuente de especificaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen4_moe); detalles no disponibles |
| Parametros totales | 29.384.309.395 |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, N-gram affine 4-bit grupo 32; tensores en BF16 y U32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El repositorio no contiene informacion sobre el entrenamiento del modelo base. Lo que si documenta es el esquema de cuantizacion aplicado sobre el checkpoint original. La distribucion de bits es heterogenea: el 69,699% de los pesos logicos (20.480B) corresponde a una tabla de embeddings N-gram cuantizada a 4 bits con grupo 32, que ocupa 11,921 GiB. El modelo de lenguaje propiamente dicho suma 7.599B de pesos logicos en 20,978 GB, con mezcla de 4, 6 y 8 bits. Hay ademas 4.270B de pesos en U32 (15,906 GiB) y 0.973B en BF16 (1,813 GiB), presumiblemente componentes sensibles a la precision como normas o cabezas.

El checkpoint incluye tres componentes adicionales: una torre de vision de 0.447B de pesos (0,893 GB), una cabeza MTP (multi-token prediction) de 0.859B (0,510 GB) y la tabla N-gram ya mencionada. La presencia de MTP sugiere soporte de decodificacion especulativa o prediccion multi-token, aunque no se detalla su implementacion. El ratio efectivo declarado es de 20,110 bits por peso excluyendo la tabla N-gram, o 9,578 bits por peso considerando el checkpoint completo.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4, sin documentar en este repositorio.
- Vision: el checkpoint incluye una torre de vision de 0.447B de pesos, lo que indica capacidades multimodales de entrada de imagen.
- Prediccion multi-token: la cabeza MTP de 0.859B apunta a decodificacion especulativa o generacion multi-token, sin detalles publicados.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un modelo de ~29B parametros logicos en equipos con memoria unificada de 64 GB o superior, usando la libreria mlx y el runtime de oMLX.
- Evaluacion de esquemas de cuantizacion mixta: util para investigadores que quieran medir el impacto de repartir bits entre embeddings N-gram, torre de vision y capas del transformer frente a una cuantizacion uniforme.
- Pruebas de decodificacion especulativa: la cabeza MTP permite experimentar con generacion multi-token en entornos MLX y comparar latencia frente a decodificacion autoregresiva clasica.
- Prototipado multimodal en local: la torre de vision incluida permite probar tareas de imagen a texto sin depender de APIs externas, siempre que se valide la calidad del checkpoint cuantizado.
- Benchmarking de memoria y throughput en hardware Apple: el desglose de almacenamiento por componente facilita estimar el reparto de memoria unificada y el rendimiento por bloque.
- Reproduccion de pipelines oQ: sirve como ejemplo practico de configuracion de oQ (grupos de 32, 64 y 128, mezcla de 4/6/8 bits) para quien quiera cuantizar otros modelos MoE con la misma herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 35,2 GB en disco y 32,766 GiB de almacenamiento de tensores; la inferencia requiere al menos esa cantidad mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 48-64 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por el formato MLX; no es compatible con CUDA sin conversion previa.
- Cabe en GPU consumer: si, en equipos Apple con 64 GB o mas de memoria unificada; en Mac de 32 GB es probable que no quepa con contexto util.
- Opciones de despliegue: libreria mlx y runtime oMLX; para otros entornos seria necesaria conversion a GGUF o a formatos compatibles con vLLM/TGI, no documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4h-mtp | 29,384B logicos | no disponible | Mixta 4/6/8-bit + BF16/U32 | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B (nominal) | no disponible | Original | no disponible | no disponible en la informacion |
| Otros checkpoints MLX de Qwen | no disponible | no disponible | 4-bit uniforme tipicamente | segun modelo base | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card del modelo base: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluaciones.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; hay que remitirse a la licencia del Qwen4-35B-A3B original.
- Cuantizacion mixta agresiva: la tabla N-gram a 4 bits y las capas a 4 bits pueden degradar calidad respecto al checkpoint original; no se han publicado metricas de degradacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones disponibles no se puede acotar.
- Compatibilidad limitada: el formato MLX restringe el uso a hardware Apple; no hay pesos GGUF ni safetensors genericos listos para CUDA.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria y el soporte.
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene verificar la integridad y procedencia del checkpoint antes de usarlo en produccion.
- La interpretacion "A3B = 3B activos" es una inferencia de la nomenclatura, no un dato confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/AdamLangePL/Swift-Qwen4-35B-A3B-oQ4h-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
