# L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-02-FP8-Block es una version cuantizada en FP8 de OpenMed-Medical-27B-Preview-02, un ajuste fino de dominio medico construido sobre Qwen3.8-27B del equipo Qwen. La cuantizacion la publica L3Digital y convierte las capas lineales grandes a safetensors FP8 con bloques de 128x128 y sin datos de calibracion, en formato compressed-tensors, pensado para servir el modelo con SGLang. El modelo base es un preview experimental de investigacion orientado a razonamiento previo a la respuesta ("reasons before it answers"), no una herramienta clinica.

Con 27.781.427.952 parametros de pesos completos segun los metadatos del Hub y un repositorio de 30,9 GB repartido en 18 shards, el modelo ocupa 28,5 GB de pesos en tarjeta tras el arranque. Declara una longitud de contexto de 262.144 tokens, probada con 257.898. Es relevante ahora porque demuestra el despliegue de un modelo medico de ~27B con razonamiento largo y contexto muy extenso en una sola GPU de gama profesional (RTX PRO 6000 de 96 GB), con decodificacion especulativa opcional.

Esta ficha describe la build FP8-Block de L3Digital, no el modelo base de OpenMed. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes de estado (flags `mamba-ssm-dtype` y `mamba-radix-cache-strategy` en SGLang) y torre de vision incluida; la model card no detalla la arquitectura exacta |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (probada con 257.898) |
| Tipos de cuantizacion | FP8 en bloques de 128x128 sin datos de calibracion (formato compressed-tensors); pesos de 30,9 GB en 18 shards |
| Idiomas soportados | Ingles (`en`); otros idiomas no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 18 shards; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino medico de Qwen3.8-27B del equipo Qwen, por lo que hereda la arquitectura subyacente de esa familia. La configuracion de despliegue de L3Digital incluye parametros especificos de SGLang para capas de estado (`--mamba-ssm-dtype float32`, `--mamba-radix-cache-strategy extra_buffer`), lo que indica que el modelo contiene componentes de tipo SSM ademas de atencion, aunque la model card no publica el detalle de capas ni la proporcion de cada tipo. Tambien se incluye una torre de vision en los pesos, que en esta conversion permanece sin cambios y no se ha probado.

OpenMed no documenta en esta informacion el numero de tokens de entrenamiento, la composicion del dataset medico ni si hubo RLHF, DPO u otras fase de alineamiento. El modelo base se describe como un preview experimental que razona antes de responder, con el modo de pensamiento activado por defecto en la plantilla de chat. La cuantizacion de L3Digital solo anade el bloque `quantization_config` a `config.json` y convierte a FP8 las capas lineales grandes; el resto de ficheros de tokenizer, plantilla y configuracion son los de OpenMed. No se indica el impacto exacto de la cuantizacion en la precision respecto al original.

## Capacidades

- Generacion de texto en ingles con razonamiento previo a la respuesta (modo thinking activado por defecto; se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`).
- Soporte de tool calling: se probo una llamada a herramienta con el parser `qwen3_coder`; el razonamiento se separa con el parser `qwen3`.
- Respuestas largas: las respuestas de ejemplo de OpenMed ocuparon entre 352 y 1.953 tokens nuevos; las respuestas de L3Digital a una pregunta medica ocuparon entre 1.892 y 3.078 tokens, razonamiento incluido.
- Manejo de contexto muy largo: se localizaron dos hechos ocultos en un prompt de 234.737 tokens.
- Capacidad multimodal (torre de vision) presente en los pesos pero desactivada y no probada; en la ejecucion recomendada se usa `--disable-multimodal`.
- Multilingue: no disponible; solo se ha probado ingles.
- Especializacion medica: ajuste fino de dominio medico de Qwen3.8-27B.

## Casos de uso

- Revision de historia clinica extensa: el modelo puede procesar documentos de decenas o cientos de miles de tokens (contexto de 262.144) para localizar hallazgos dispersos, como demuestra la prueba con un prompt de 234.737 tokens.
- Asistente de documentacion medica: generar resumenes o notas estructuradas a partir de informes y transcripciones, con el razonamiento separado de la respuesta final para auditar la trazabilidad.
- Investigacion academica y prototipado de IA medica: evaluar comportamiento de razonamiento en preguntas medicas complejas, sabiendo que es un preview no destinado a comparativas de leaderboard.
- Integracion en pipelines con tool calling: invocar funciones externas (p. ej. busqueda en bases de datos farmacologicas) mediante el parser `qwen3_coder` para respuestas aumentadas con datos.
- Despliegue de bajo coste por GPU: agrupar multiples instancias en una unica GPU de 96 GB gracias a los 28,5 GB de pesos tras el arranque, reservando el resto a cache KV.
- Comparacion de variantes cuantizadas: usar la conversion FP8-Block como referencia para medir coste y calidad frente a bfloat16 o GGUF en entornos SGLang con decodificacion especulativa (drafter DFlash 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. L3Digital indica explicitamente que no ha ejecutado pruebas de precision ni de velocidad y que sus mediciones son solo comprobaciones de puesta en marcha: arranque en aproximadamente 46 s, alrededor de 126 tokens/s por peticion con el drafter DFlash 2 y localizacion correcta de dos hechos ocultos en un prompt de 234.737 tokens. Nada de esto mide calidad de respuesta.

## Requisitos de hardware

- VRAM: 28,5 GB de pesos medidos en tarjeta tras el arranque; con contexto de 262.144 y cache KV en bf16 el consumo total es muy superior (no medido).
- GPU recomendada: RTX PRO 6000 (96 GB), unica configuracion probada. Otras GPU no han sido probadas.
- Consumer GPU: no hay pruebas en GPU de consumo; los pesos FP8 y el contexto de 262.144 tokens hacen inviable el despliegue completo en tarjetas de 24 GB.
- Motor de despliegue: SGLang 0.5.24.dev1 (unico probado). La build emplea `--dtype bfloat16`, `--mem-fraction-static 0.85`, `--kv-cache-dtype bf16`, `--attention-backend flashinfer`, `--chunked-prefill-size 2048`.
- Decodificacion especulativa opcional con DFlash 2 (`incoai/Qwen3.8-27B-DFlash2`), 8 tokens de borrador, descarga independiente.
- Muestreo recomendado: temperatura 1.0, top_p 0.95, top_k 20.
- Latencia y throughput: aproximadamente 46 s de arranque y 126 tokens/s por peticion con el drafter, segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-02-FP8-Block (este) | ~27,8B | 262.144 | safetensors FP8-Block | Apache 2.0 | Preview experimental medico; probado con SGLang |
| OpenMed-Medical-27B-Preview-02 (base) | no disponible | no disponible | safetensors | no disponible | Modelo base sin cuantizar; recomendado para empezar segun OpenMed |
| OpenMed-Medical-27B-Preview-03-FP8-Block | no disponible | no disponible | safetensors FP8-Block | no disponible | Misma conversion FP8 de L3Digital sobre Preview 03 |

No se dispone de datos comparativos de rendimiento ni de especificaciones de terceros en esta informacion.

## Limitaciones y advertencias

- Preview experimental de investigacion: no es una herramienta clinica y no debe usarse para diagnosticos ni decisiones medicas.
- Solo ingles: otros idiomas y las imagenes no se han probado; la torre de vision se incluye sin probar y desactivada por defecto en la ejecucion recomendada.
- El razonamiento consume muchos tokens: con un limite de salida bajo, la respuesta puede quedar truncada mientras el modelo sigue razonando. Hay que prever varios miles de tokens extra; OpenMed sugiere 4.096 y 8.192 o mas para preguntas dificiles.
- Cuantizacion sin datos de calibracion: no se ha medido la perdida de precision frente al modelo base.
- Compatibilidad limitada: solo se ha validado con SGLang 0.5.24.dev1 y una RTX PRO 6000; otros motores y GPU no se han probado.
- Incluye `---snip---` y el bloque de aviso original, pero la traza es correcta.
- Licencia Apache 2.0 declarada; el modelo base puede tener condiciones adicionales no incluidas en esta informacion.
- No hay datos de sesgos, seguridad o alucinacion medica documentados en la informacion disponible.

## Enlaces

- Hugging Face de la build FP8: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Perfil de OpenMed: https://huggingface.co/OpenMed
- Variante Preview 03 FP8-Block: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Informe de tests y comandos: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block/blob/main/TESTS.md
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
