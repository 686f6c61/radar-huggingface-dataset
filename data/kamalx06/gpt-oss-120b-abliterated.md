# kamalx06/gpt-oss-120b-abliterated

## Resumen

GPT-OSS 120B Abliterated es una variante "abliterated" del modelo openai/gpt-oss-120b, publicada por el usuario kamalx06 en Hugging Face. La modificacion elimina la direccion de rechazo (refusal direction) de las capas 13 a 25 mediante abliteracion biproyectada con preservacion de norma, de modo que el modelo deja de emitir rechazos explicitos ante practicamente cualquier prompt manteniendo, segun el autor, la calidad original. Es relevante para quienes necesitan un modelo de 120B sin filtros de rechazo para investigacion sobre seguridad, evaluacion de sesgos o aplicaciones donde las negativas del modelo base resultan un obstaculo.

El modelo conserva la arquitectura original de openai/gpt-oss-120b: un transformer de mezcla de expertos (MoE) con 120.000 millones de parametros totales y 5.100 millones activos por token. Se distribuye en formato safetensors con cuantizacion MXFP4 de 8 bits y licencia Apache 2.0, lo que permite uso comercial. El repositorio ocupa 65,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 120B |
| Parametros activos | 5.1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de openai/gpt-oss-120b, con 120.000 millones de parametros totales y 5.100 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 5B pese al tamano total. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La modificacion respecto al modelo base consiste en la eliminacion de la direccion de rechazo de las capas 13 a 25 mediante abliteracion biproyectada con preservacion de norma, implementada con el metodo de jim-plus/llm-abliteration con medicion proyectada. Segun el autor, esta tecnica elimina las respuestas de rechazo sin degradar la calidad del modelo. No se han publicado detalles sobre el proceso de calibracion ni sobre evaluaciones cuantitativas del impacto de la abliteracion.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base openai/gpt-oss-120b.
- Respuesta a prompts que el modelo base rechazaria, al haberse eliminado la direccion de rechazo en las capas 13-25.
- Compatibilidad como reemplazo directo de gpt-oss-120b en frameworks de serving compatibles (vLLM, SGLang).
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible para esta variante, aunque el modelo base las soporta.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo base para analizar que direcciones de activacion controlan la negativa.
- Evaluacion de sesgos y contenido sensible: util para generar respuestas sin filtros en entornos controlados de auditoria de modelos, donde las negativas del modelo base impiden obtener datos.
- Red teaming automatizado: sirve como generador de prompts y respuestas adversariales en pipelines de evaluacion de robustez de otros sistemas.
- Serving de alto rendimiento con vLLM: al ser un reemplazo directo de gpt-oss-120b, puede desplegarse con `vllm serve ... --quantization mxfp4` en infraestructura con multiples GPU.
- Experimentos de abliteracion comparativa: permite reproducir y comparar el metodo de abliteracion biproyectada frente a otras variantes sobre el mismo modelo base.
- Aplicaciones de generacion de texto sin restricciones de rechazo en entornos de investigacion con acceso controlado, aprovechando los 5,1B parametros activos para reducir coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado por el autor es de inferencia: 57-59 tokens por segundo en decodificacion con cuantizacion MXFP4 sobre 2x NVIDIA DGX Spark (GB10) con tensor parallelism TP=2.

## Requisitos de hardware

- El repositorio ocupa 65,3 GB en safetensors con cuantizacion MXFP4 (8 bits), por lo que la inferencia requiere al menos esa cantidad de VRAM distribuida.
- Configuracion probada por el autor: 2x NVIDIA DGX Spark (GB10) con TP=2, 57-59 tok/s en decodificacion.
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) en la cuantizacion publicada; requiere despliegue multi-GPU o cuantizacion adicional no disponible en el repositorio.
- Opciones de despliegue: vLLM y SGLang (compatibles segun el autor), con el flag `--quantization mxfp4`. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: 57-59 tok/s de decodificacion en la configuracion DGX Spark mencionada; no hay datos de prefill ni de otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kamalx06/gpt-oss-120b-abliterated | 120B | 5.1B | no disponible | Apache 2.0 | Variante abliterated del base |
| openai/gpt-oss-120b | 120B | 5.1B | no disponible | Apache 2.0 | Modelo base original, con rechazos |
| joshebbs/gpt-oss-120b-abliterated | 120B | 5.1B | no disponible | no disponible | Otra variante abliterated citada en la model card |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos explicitos: el modelo puede generar contenido danino, ilegal o inseguro sin advertencia, por lo que no es apto para despliegue publico sin moderacion externa.
- No se han publicado evaluaciones cuantitativas del impacto de la abliteracion en la calidad; la afirmacion de que "preserva la calidad" es del autor y no esta verificada.
- La eliminacion de la direccion de rechazo en capas 13-25 puede degradar capacidades de razonamiento o instruccion en dominios sensibles; no hay benchmarks que lo confirmen o descarten.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Longitud de contexto e idiomas soportados no disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni validacion comunitaria.
- Requiere infraestructura multi-GPU (65,3 GB de pesos), lo que limita su uso a entornos con hardware especializado.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin rechazos traslada al operador toda la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/kamalx06/gpt-oss-120b-abliterated
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Blog sobre abliteracion: https://huggingface.co/blog/mlabonne/abliteration
- Repositorio del metodo: https://github.com/jim-plus/llm-abliteration
- Variante abliterated citada en la model card: https://huggingface.co/joshebbs/gpt-oss-120b-abliterated
