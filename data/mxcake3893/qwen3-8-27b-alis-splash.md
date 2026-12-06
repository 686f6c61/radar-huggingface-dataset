# mxcake3893/Qwen3.8-27B-Alis-Splash

## Resumen

Qwen3.8-27B-Alis-Splash es un paquete de pesos en formato Splash empaquetado (splash-packed-q4) derivado del fine-tune Qwen3.8-27B-Alis, publicado por el usuario mxcake3893. Se construye a partir de dos repositorios: los pesos objetivo provienen de avlp12/Qwen3.8-27B-Alis-MLX-4bit (revision f9a9e88) y el andamiaje del paquete (draft, tokenizer y vision) se copia de incoai/Qwen3.8-27B-Splash. El modelo subyacente es un transformer de la familia Qwen3.5 con 27.000 millones de parametros, cuantizado a 4 bits en formato MLX y reempaquetado en el layout binario nativo de Splash para ejecucion sobre Metal en Apple Silicon.

La relevancia de este repositorio es limitada y muy especifica: solo funciona con versiones antiguas de Splash. El cargador legacy splash-packed-* fue eliminado del runtime el 6 de octubre de 2026 (commit 539eae9), por lo que la build actual de Splash ya no puede cargar este paquete. El autor recomienda usar el repositorio MLX original de Alis con Splash actual, o fijar la revision f9a9e88 si se necesitan exactamente estos pesos. No se trata, por tanto, de un modelo nuevo ni de una mejora de calidad, sino de un artefacto de compatibilidad con una version concreta del runtime.

El paquete incluye torre de vision, modelo draft para decodificacion especulativa y tokenizer, lo que sugiere capacidades multimodales y aceleracion por speculative decoding. La licencia declarada es Apache 2.0. No se dispone de informacion sobre idiomas soportados, pipeline ni resultados de benchmarks medidos por el uploader de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pesos empaquetados en formato Splash schema 3 |
| Parametros totales | 27.000 millones (27B, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el comando de servicio acepta max_context como parametro) |
| Tipos de cuantizacion | 4 bits, grupo 64, StorageN=256 affine transform (splash-packed-q4); el origen MLX es 4-bit AWQ pre-graded |
| Idiomas soportados | no disponible (la model card cita evaluacion en ingles, coreano y codigo Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | Splash packed binario (manifest.json + 66 secciones en target/), con draft/, tokenizer/ y vision/; origen en safetensors MLX 4-bit |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27B de la familia Qwen3.5, distribuido originalmente por mlx-community como Qwen3.8-27B-4bit y afinado por avlp12 en la variante Alis. La cuantizacion de origen es AWQ de 4 bits ("pre-graded"), es decir, una cuantizacion calibrada que el autor del fine-tune presenta como de mayor fidelidad que las alternativas uniformes, NVFP4 o MXFP4. Este repositorio no entrena ni afina nada: convierte esos pesos MLX 4-bit al layout binario empaquetado de Splash, preservando exactamente los valores cuantizados. El pipeline de conversion fue verificado reproduciendo byte a byte el paquete oficial incoai/Qwen3.8-27B-Splash (66 de 66 secciones con SHA256 coincidente) a partir del modelo base mlx-community/Qwen3.8-27B-4bit.

El paquete incluye un modelo draft, lo que habilita decodificacion especulativa sobre el runtime Splash, y una torre de vision, lo que implica capacidad multimodal de entrada de imagen. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el fine-tune Alis. Tampoco se detalla la innovacion arquitectonica concreta de Qwen3.5 mas alla de la etiqueta qwen3_5 en los tags; la model card menciona "GDN decay" entre las secciones binarias del paquete, sin mas explicacion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imagenes mediante la torre de vision incluida en vision/ (entrada multimodal).
- Decodificacion especulativa: el paquete incorpora un modelo draft que acelera la generacion en el runtime Splash.
- Ejecucion nativa sobre Apple Metal mediante el runtime Splash (serve-native) o a traves de la integracion con llama.cpp server (splash worker).
- Capacidad multilingue: la evaluacion del modelo fuente cubre ingles y coreano, lo que sugiere soporte al menos de esos idiomas; el listado completo no esta disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Apple Silicon: desarrolladores con Mac equipados con chip M-series pueden servir el modelo con `splash serve-native` sobre Metal para experimentar con un 27B cuantizado a 4 bits sin depender de GPUs dedicadas.
- Evaluacion de decodificacion especulativa: el paquete incluye el modelo draft, por lo que sirve para medir la ganancia de throughput del speculative decoding en Splash frente a la generacion autoregresiva estandar.
- Reproducibilidad de artefactos: investigadores que necesiten verificar la equivalencia byte a byte entre un paquete Splash y su origen MLX pueden usar este repositorio como referencia, dado que el pipeline de conversion fue validado con 66/66 coincidencias SHA256.
- Tareas de vision-lenguaje en local: gracias a la torre de vision incluida, se puede usar para descripcion de imagenes, extraccion de informacion de documentos escaneados o respuesta a preguntas sobre capturas, siempre que se acepte la perdida de calidad del 4-bit.
- Analisis de codigo y texto en ingles y coreano: los datos de perplexity del modelo fuente muestran degradacion moderada en ingles (+1.2%) y coreano (+2.7%), lo que lo hace usable para resumen o generacion asistida en esos idiomas, con cautela en codigo (+7.7% de exceso).
- Archivo y compatibilidad con builds antiguas: equipos que mantengan despliegues sobre Splash commit f43509a pueden usar este paquete como sustituto directo del formato empaquetado legacy, sin necesidad de migrar a la carga de checkpoints MLX.
- Docencia y formacion: sirve para ilustrar el flujo completo de cuantizacion AWQ 4-bit, empaquetado binario y verificacion por hash en un caso real de 27B.

## Benchmarks y rendimiento

Los unicos datos disponibles son los citados en la model card, procedentes del README del modelo fuente (avlp12/Qwen3.8-27B-Alis-MLX-4bit, revision f9a9e88). No fueron medidos por el uploader de este repositorio y describen la build MLX pre-graded, no el paquete Splash empaquetado ni la version actual de Splash.

Divergencia respecto a bf16 (KL de vocabulario completo, softmax de 248.320 vias, ~100K tokens evaluados):

| Build de origen | KL a bf16 (nats/token) | Acuerdo top-1 |
|---|---:|---:|
| 4-bit AWQ pre-graded | 0.0654 | 91.3% |
| 4-bit uniforme (mlx-community) | 0.0763 | 90.5% |
| NVFP4 (mlx-community) | 0.0962 | 89.0% |
| MXFP4 (mlx-community) | 0.1437 | 86.4% |

Perplexity con contexto 2048 (~103K tokens evaluados):

| Dataset | Build pre-graded | Referencia BF16 | Exceso |
|---|---:|---:|---:|
| Ingles (wikitext-2) | 5.8450 | 5.7734 | +1.2% |
| Coreano (Wikipedia coreana) | 6.2609 | 6.0954 | +2.7% |
| Codigo (CPython) | 1.8105 | 1.6813 | +7.7% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible. Tampoco hay mediciones de latencia o throughput para este paquete.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 17,4 GB, por lo que se necesita al menos esa cantidad de memoria mas el overhead del runtime y del modelo draft. En la practica, un Mac con 24 GB de memoria unificada es el minimo razonable; 32 GB o mas es recomendable para contexto largo.
- GPU recomendadas: el runtime Splash es nativo de Metal, por lo que el hardware objetivo son chips Apple Silicon (M1 Pro/Max/Ultra en adelante). No hay soporte documentado para A100, H100 ni RTX 4090 en este paquete concreto.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 24 GB o superior. No aplica a GPUs discretas de consumo con 8-16 GB de VRAM, ya que el formato Splash empaquetado no esta pensado para CUDA.
- Opciones de despliegue: `splash serve-native ./target ./draft <max_context|auto> <max_memory|auto>` con Splash commit f43509a; integracion con llama.cpp server mediante splash worker. La build actual de Splash (posterior al commit 539eae9) no carga este formato; en ese caso debe usarse `splash serve --model avlp12/Qwen3.8-27B-Alis-MLX-4bit`.
- Latencia y throughput: no disponibles. El autor declara explicitamente que no ha medido la diferencia de velocidad ni de memoria entre este paquete y la carga del modelo MLX original en Splash actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Alis-Splash (este) | 27B | no disponible | Splash packed q4 | Apache 2.0 | Solo compatible con Splash antiguo (f43509a); incluye draft y vision |
| avlp12/Qwen3.8-27B-Alis-MLX-4bit | 27B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Version recomendada para Splash actual; mismos pesos objetivo |
| incoai/Qwen3.8-27B-Splash | 27B | no disponible | Splash packed q4 | no disponible | Paquete oficial de referencia; misma estructura, sin el fine-tune Alis |
| mlx-community/Qwen3.8-27B-4bit | 27B | no disponible | MLX safetensors 4-bit uniforme | no disponible | Base sin fine-tune; peor KL (0.0763) que la build AWQ pre-graded |

No se dispone de datos para comparar con modelos de otras familias o tamanos en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con Splash actual: el cargador legacy splash-packed-* fue eliminado el 6 de octubre de 2026. Este paquete solo funciona con builds anteriores (confirmado en f43509a) y no esta certificado para commits posteriores ni para el CLI upstream sin modificar.
- Perdida de calidad real frente a bf16: el propio README del modelo fuente advierte de un coste significativo en todas las porciones evaluadas, con un exceso de perplexity del 7,7% en codigo. Es la build con mayor coste de calidad entre las comparadas en la tabla de perplexity.
- Resultados no verificados por el uploader: las cifras de precision estan citadas del README de origen y no fueron medidas sobre este paquete empaquetado ni sobre Splash actual.
- Rendimiento incierto tras la migracion: el autor no ha medido latencia ni memoria del paquete frente a la carga del MLX original en Splash actual, y no garantiza que sean iguales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en un modelo de 27B cuantizado a 4 bits, especialmente en contextos de codigo.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Cobertura idiomatica limitada en la evaluacion: solo hay datos de perplexity para ingles y coreano, ademas de codigo Python; no hay evidencia de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B y del fine-tune Alis, ya que la model card no detalla las obligaciones de atribucion de la cadena completa.
- Dependencia de un ecosistema muy concreto: el formato Splash y el runtime Metal limitan la portabilidad a Apple Silicon y a una unica herramienta, con riesgo de abandono del formato.
- Sin datos de tool calling ni de agentes: no se puede asumir soporte de function calling en produccion sin verificacion empirica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mxcake3893/Qwen3.8-27B-Alis-Splash
- Modelo fuente del fine-tune: https://huggingface.co/avlp12/Qwen3.8-27B-Alis-MLX-4bit
- Revision concreta de los pesos origen: https://huggingface.co/avlp12/Qwen3.8-27B-Alis-MLX-4bit/blob/f9a9e88e2326d4089a866463fd6a499d14c75862/README.md
- Paquete Splash oficial de referencia: https://huggingface.co/incoai/Qwen3.8-27B-Splash
- Modelo base MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Commit de Splash compatible: https://github.com/incoai/splash/commit/f43509a2f03d83b4442a0fab748e8b0fb49aa817
- Commit de Splash que elimina el cargador legacy: https://github.com/incoai/splash/commit/539eae954c0a83532ee8aa737224fcd16c804c57
