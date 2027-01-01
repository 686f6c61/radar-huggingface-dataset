# AIArchiveInfo/MiniCPM-o-5_5-VL-only-DSpark

## Resumen

MiniCPM-o-5.5 VL-only DSpark es un checkpoint borrador (draft model) de decodificacion especulativa disenado para emparejarse de forma exacta con el modelo objetivo MiniCPM-o-5.5 y su tokenizador. Lo publica la organizacion AIArchiveInfo (el repositorio original del modelo objetivo es de openbmb) y no es un modelo autonomo de proposito general: su funcion es proponer tokens que el modelo objetivo verifica, acelerando la inferencia sin alterar la calidad de las respuestas.

El checkpoint tiene 389.235.457 parametros en precision BF16, 5 capas de borrador y propone hasta 15 tokens por pasada, tomando representaciones ocultas de las capas [3, 11, 19, 27, 35] del modelo objetivo. Esta restringido a los dominios de texto y vision: no es valido para el modo duplex (audio conversacional en tiempo real).

Su relevancia practica reside en el despliegue en dispositivos (edge-ai) y en entornos con presupuesto de memoria limitado: al ser un modelo pequeno de 0,8 GB en el Hub, permite activar decodificacion especulativa en configuraciones donde servir un borrador de mayor tamano no es viable, con tasas de aceptacion de entre 3,7 y 9,8 tokens por paso segun dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo borrador de decodificacion especulativa (DSpark) sobre transformer Qwen3 del modelo objetivo |
| Parametros totales | 389.235.457 (389,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor propio; entrenado con secuencias de 16.384 tokens y usado con 40.960 en los comandos de servicio |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (checkpoint publicado en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de la model card:

| Propiedad | Valor |
|---|---|
| Modelo objetivo | MiniCPM-o-5_5 |
| Capas del borrador | 5 |
| Tokens especulativos por pasada | 15 |
| Capas de estado oculto del objetivo | [3, 11, 19, 27, 35] |
| Precision del checkpoint | BF16 |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El checkpoint implementa un modelo borrador DSpark (referencia arXiv:2607.05147) acoplado al modelo objetivo MiniCPM-o-5.5. El borrador tiene 5 capas y consume las representaciones ocultas de las capas 3, 11, 19, 27 y 35 del modelo objetivo para predecir bloques de hasta 15 tokens por cada paso de verificacion. El modelo objetivo es un transformer de la familia Qwen3 con procesamiento de vision; el borrador no incorpora capacidades propias, solo descarga la prediccion hacia adelante.

El entrenamiento se hizo generando respuestas con el propio modelo objetivo MiniCPM-o-5.5 sobre una mezcla de prompts multimodales:

| Ajuste | Valor |
|---|---|
| Secuencias de entrenamiento | 2M prompts fuente |
| Epocas | 6 |
| Longitud maxima de secuencia | 16.384 tokens |
| Optimizador | AdamW |
| Objetivo | perdida CE + L1 + confianza |

La evaluacion que reporta el autor mide longitud de aceptacion (tokens de completado totales divididos por pasos de verificacion especulativa), con terminacion natural por EOS y `max_new_tokens=8192`. Es decir, las cifras son metricas de eficiencia de decodificacion, no de calidad de respuesta.

## Capacidades

- Decodificacion especulativa de hasta 15 tokens por paso de verificacion, con tasa de aceptacion dependiente del dominio (ver tabla de evaluacion).
- Soporte de texto y vision alineado con el modelo objetivo MiniCPM-o-5.5 (texto y comprension de imagenes).
- Compatible con el modo think del modelo objetivo: la evaluacion cubre escenarios con y sin etiquetas think activas.
- Integracion con los servidores SGLang-Omni (`speculative_algorithm DSPARK`) y vLLM (`"method":"dspark"`).
- Reutiliza el tokenizador del modelo objetivo; no dispone de tokenizador propio.
- No soporta el modo duplex (audio bidireccional en tiempo real).

## Casos de uso

- Servicio de chat de bajo coste en GPU de gama media: sirviendo MiniCPM-o-5.5 con `vllm serve` y el borrador como `--speculative-config`, se reduce el numero de pasos de decodificacion por respuesta; con 4,18-4,90 tokens aceptados por paso en texto (Arena) el ahorro es sustancial en cargas conversacionales.
- Generacion de codigo en pipelines de CI/CD: en HumanEval el borrador alcanza 8,18 tokens aceptados por paso sin modo think, el mejor valor de texto del informe, lo que lo hace adecuado para tareas de autocompletado y generacion de parches donde las salidas son largas y predecibles.
- Analisis de documentos e imagenes en produccion: rescate de OCR y lectura de documentos con 4,86-6,07 tokens aceptados por paso en OCRBench, util en pipelines de extraccion donde la latencia por pagina es critica.
- Razonamiento matematico sobre imagenes: con 5,77 (sin think) y 5,64 (con think) en MathVista, adecuado para tutoring o correccion automatica de ejercicios con imagen.
- Despliegue en edge y dispositivos: el checkpoint ocupa 0,8 GB en BF16 y 389 M de parametros, por lo que cabe en memoria junto al modelo objetivo en entornos con presupuesto limitado de VRAM.
- Benchmarking interno de infraestructura: sirve para medir y ajustar el tamano de bloque especulativo (`--speculative_dspark_block_size 15`) y la verificacion adaptativa (`enable_adaptive_verification`) en despliegues vLLM/SGLang.
- Interaccion multi-turno con contexto largo: entrenado a 16.384 tokens y desplegado con `max_model_len 40960`, con 5,05 tokens aceptados por paso en LongBench (sin think).

## Benchmarks y rendimiento

Las cifras publicadas son longitud de aceptacion (tokens de completado totales / pasos de verificacion especulativa) con `max_new_tokens=8192` y terminacion natural por EOS. Un valor mas alto implica mayor aceleracion.

| Dominio / tarea | Accept length (sin think) | Accept length (con think) |
|---|---|---|
| Vision - MMMU | 4,82 | 4,81 |
| Vision - MathVista | 5,77 | 5,64 |
| Vision - CharXiv reasoning | 5,41 | 5,29 |
| Vision - OCRBench | 4,86 | 6,07 |
| Vision - MM-Arena | 9,78 | 5,70 |
| Texto - Arena | 4,18 | 4,90 |
| Texto - HumanEval | 8,18 | 5,12 |
| Contexto largo - LongBench | 5,05 | 3,70 |
| Contexto largo - GraphWalks | 5,16 | 5,01 |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K y similares) en la informacion disponible: este checkpoint no es evaluable de forma aislada en tareas de calidad, porque su salida siempre es verificada por MiniCPM-o-5.5.

## Requisitos de hardware

- El borrador pesa 0,8 GB en BF16 (389 M de parametros), por lo que su huella de VRAM es despreciable frente a la del modelo objetivo; el requisito dominante es el del objetivo MiniCPM-o-5.5.
- Los comandos de ejemplo apuntan a `--tensor-parallel-size 2` en vLLM y a `max_seq_len 40960` en SGLang-Omni, con `max_running_requests 16` y `max_prefill_tokens 40960`.
- Cabe en GPU consumer: cualquier GPU con 1-2 GB libres adicionales sobre el modelo objetivo puede alojar el borrador.
- Opciones de despliegue soportadas: vLLM (backend FLASH_ATTN, requiere `--trust-remote-code` y `compilation-config` con `fuse_allreduce_rms: false`) y SGLang-Omni (`speculative_algorithm DSPARK`, bloque de 15 tokens). No se documenta soporte con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas. El autor indica que las ganancias de velocidad dependen de hardware, carga de trabajo y configuracion de servicio; la unica medida reportada es la longitud de aceptacion de la tabla anterior.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros borradores especulativos equivalentes (por ejemplo, borradores DSpark o clasicos de decodificacion especulativa de otros modelos), ni de parametros y rendimiento de MiniCPM-o-5.5 completo mas alla de su identidad. Se comparan por tanto solo caracteristicas verificables del propio checkpoint frente al modelo objetivo:

| Aspecto | MiniCPM-o-5.5-VL-only-DSpark | MiniCPM-o-5.5 (objetivo) |
|---|---|---|
| Funcion | borrador especulativo | modelo generador completo |
| Parametros | 389,2 M | no disponible |
| Capas | 5 | no disponible |
| Licencia | Apache 2.0 | no disponible en la informacion |
| Idiomas | en, zh | no disponible en esta ficha |
| Uso autonomo | no, requiere el objetivo | si |
| Modo duplex | no soportado | soportado segun nombre del checkpoint |
| Rendimiento | longitud de aceptacion por dominio | calidad de respuesta (no reportada aqui) |

## Limitaciones y advertencias

- Solo funciona emparejado con el modelo objetivo MiniCPM-o-5.5 y su tokenizador exactos; con cualquier otro modelo objetivo o version de tokenizador el comportamiento no esta garantizado.
- No soporta el modo duplex: los dominios cubiertos son exclusivamente texto y vision.
- Las cifras publicadas miden velocidad de decodificacion, no calidad de las respuestas; no sirven para evaluar al modelo como generador independiente.
- La aceleracion real depende de hardware, carga de trabajo y configuracion de servicio, y no se garantiza en todos los entornos.
- El rendimiento en contexto largo con modo think cae a 3,70 tokens aceptados por paso en LongBench, inferior al resto de dominios.
- Las tasas de aceptacion en vision con modo think varian de forma notable entre tareas (de 5,70 en MM-Arena a 6,07 en OCRBench, frente a 9,78 en MM-Arena sin think), por lo que la aceleracion es irregular.
- El autor advierte de que el modelo objetivo puede producir contenido inexacto, sesgado u ofensivo, y de que respuestas en ambitos como salud, finanzas o derecho no deben tratarse como asesoramiento profesional.
- Licencia Apache 2.0, permisiva para uso comercial, pero el aviso legal se descarga "AS IS" sin garantias de ningun tipo; el usuario asume la responsabilidad del uso licito y del etiquetado de contenido generado por IA cuando proceda.

## Enlaces

- Hugging Face: https://huggingface.co/AIArchiveInfo/MiniCPM-o-5_5-VL-only-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Paper DSpark: https://arxiv.org/abs/2607.05147
- Repositorio arXiv (referencia de la model card): arXiv:2607.05147
