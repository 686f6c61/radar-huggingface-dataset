# hermitdave/Agnes-3.0-Flash-MLX-4bit

## Resumen

Agnes-3.0-Flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Agnes-AI/Agnes-3.0-Flash, publicada por el usuario hermitdave. El modelo original pertenece a la familia arquitectonica qwen3_5 y emplea una combinacion de atencion hibrida (hybrid-attention) con capas de tipo gated-delta-net, lo que permite manejar contextos muy largos con un coste computacional contenido. Esta version concreta ha sido convertida al formato estandar de Qwen3.5 para que pueda cargarse con `mlx-lm` sin codigo personalizado, lo que simplifica enormemente su despliegue en hardware Apple Silicon.

El modelo cuenta con 32.205.067.008 parametros totales (aproximadamente 32,2 mil millones) y una longitud de contexto de 262.144 tokens. La cuantizacion es afina de 4 bits con tamano de grupo 64, lo que resulta en 4,50 bits por peso y un peso total de aproximadamente 17 GB, con un repositorio de 18,1 GB. Esta pensado para generacion de texto y conversacion, con soporte para los idiomas ingles y chino, y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 32B con contexto de 256K en equipos con memoria unificada de Apple, algo impensable con cuantizaciones de mayor precision. Ademas, el autor proporciona un drafter MTP complementario para decodificacion especulativa, lo que puede duplicar la velocidad de generacion en configuraciones compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion hibrida (hybrid-attention) y gated-delta-net, familia qwen3_5 |
| Parametros totales | 32.205.067.008 (aproximadamente 32,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits afina, group size 64 (4,50 bits/peso) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 17 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido de la familia qwen3_5 que combina mecanismos de atencion. Segun la model card, el modelo original incluye capas `delta_attn` (renombradas a `linear_attn` en esta conversion) y `global_attn` (renombradas a `self_attn`), lo que sugiere una mezcla de atencion lineal tipo gated-delta-net con atencion global estandar. Esta combinacion es la que permite sostener una ventana de 262.144 tokens con un coste de atencion reducido en las capas lineales. El proceso de conversion realizado por hermitdave incluyo la fusion del FFN paralelo en el MLP principal mediante concatenacion (intermediate_size resultante de 19.456), la conversion de RMSNorm centrado en uno al formato estandar, el casteo de bf16 a fp16 para compatibilidad de serializacion y la eliminacion de los pesos MTP para evitar dobles conversiones en `mlx_lm`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta cuantizacion no detalla el proceso de entrenamiento del modelo base. La innovacion tecnica destacable de esta publicacion es la inclusion de un drafter MTP (multi-token prediction) extraido del modelo original, compatible con la atencion con compuertas de Qwen3.5, que permite decodificacion especulativa con aceleraciones de hasta 2x segun el autor. Tambien se documenta una advertencia importante: el drafter MTP incluido no funciona como drafter DFlash en oMLX debido a que su `config.json` anida los campos bajo `text_config`, lo que provoca un fallo silencioso y una caida a decodificacion por lotes normal. Para oMLX se recomienda usar z-lab/Qwen3.8-27B-DFlash2 como drafter alternativo, con el que se midio una mejora de 16,5-17,2 tok/s a 24,3-24,6 tok/s (+45%) en un M3 Max de 64 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y respuesta a instrucciones, con modo thinking activable o desactivable mediante la plantilla de chat original.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de decodificacion especulativa mediante drafter MTP complementario (hasta 2x mas rapido en configuraciones compatibles).
- Carga directa como modelo `qwen3_5` estandar en `mlx-lm` y LM Studio, sin codigo personalizado.
- No incluye torre de vision ni cabeza MTP en los pesos principales (solo texto).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262K tokens) en equipos Apple Silicon con memoria unificada suficiente, gracias a la cuantizacion de 4 bits que reduce el peso a 17 GB.
- Analisis de documentos extensos: con 262.144 tokens de contexto, es adecuado para resumir o extraer informacion de libros, informes o bases de codigo completas en una sola pasada, sin necesidad de fragmentacion.
- Generacion de codigo en local: aunque no se documenta tool calling, el modelo puede integrarse en flujos de desarrollo en macOS mediante `mlx-lm` para autocompletado y generacion de funciones, con la ventaja de no enviar codigo a servicios externos.
- Prototipado rapido en LM Studio: al cargarse como modelo `qwen3_5` estandar, se puede arrastrar la carpeta a LM Studio y empezar a probar sin configuracion adicional, lo que acelera la evaluacion de casos de uso.
- Investigacion en PLN para idiomas en y zh: util para experimentos con modelos de 32B en entornos con recursos limitados, especialmente en tareas que requieren contexto largo.
- Despliegue con decodificacion especulativa: en servidores MLX compatibles, el uso del drafter MTP permite acelerar la generacion hasta 2x, adecuado para aplicaciones interactivas donde la latencia importa.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la cuantizacion 4-bit en la calidad de un modelo de 32B con arquitectura hibrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 17 GB para los pesos en 4 bits, mas overhead de contexto y activaciones; se recomienda al menos 24-32 GB de memoria unificada para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max). No es compatible con CUDA de forma nativa al ser formato MLX.
- Cabe en GPU consumer: si, en equipos Apple con 24 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es directamente desplegable sin conversion a otro formato.
- Opciones de despliegue: `mlx-lm` (CLI y API Python), LM Studio, `mlx_vlm.server` para decodificacion especulativa con drafter MTP, oMLX (con limitaciones documentadas para MTP).
- Latencia y throughput estimados: en un M3 Max de 64 GB con oMLX y decodificacion por lotes normal se midieron 16,5-17,2 tok/s; con DFlash y el drafter z-lab/Qwen3.8-27B-DFlash2 se alcanzaron 24,3-24,6 tok/s (+45%). No se dispone de datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.0-Flash-MLX-4bit (este) | 32,2B | 262.144 | Apache-2.0 | MLX safetensors 4-bit | Solo texto, en/zh, drafter MTP disponible |
| Agnes-AI/Agnes-3.0-Flash (base) | 32,2B (aprox.) | 262.144 | Apache-2.0 | Original Agnes | Incluye MTP head y torre de vision segun la model card |
| z-lab/Qwen3.8-27B-DFlash2 | 27B (aprox.) | no disponible | no disponible | no disponible | Usado como drafter DFlash alternativo en oMLX; mismo tokenizer y hidden size |

No se dispone de informacion suficiente para comparar rendimiento en benchmarks con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta texto; no incluye torre de vision ni cabeza MTP en los pesos principales, por lo que no puede realizar tareas multimodales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- El drafter MTP incluido no funciona como drafter DFlash en oMLX; se produce un fallo silencioso con caida a decodificacion normal, sin mensaje de error visible en la interfaz.
- La cuantizacion de 4 bits puede degradar la calidad respecto al modelo original en tareas sensibles, aunque el autor afirma haber validado la calidad de salida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los componentes derivados.
- El modelo esta pensado para MLX y hardware Apple; no es directamente desplegable en CUDA sin conversion adicional.
- El repositorio tiene pocas descargas (46) y ningun like, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Agnes-3.0-Flash-MLX-4bit
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Drafter MTP: https://huggingface.co/hermitdave/Agnes-3.0-Flash-MTP-drafter
- Drafter DFlash alternativo para oMLX: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Hermes Agent (Nous Research): https://hermes-agent.nousresearch.com
