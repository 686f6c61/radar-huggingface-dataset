# kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion post-entrenamiento independiente del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen4-35B-A3B de Alibaba. El autor, kleinpanic93, ha aplicado una cuantizacion NVFP4 (W4A4) exclusivamente sobre las proyecciones de los expertos enrutados, manteniendo el resto de tensores en precision original. El resultado es un checkpoint de aproximadamente 39.860 millones de parametros reales almacenados en 46,9 GB, disenado para servir con SGLang sobre hardware Blackwell.

La relevancia de esta ficha reside en que documenta un caso de cuantizacion de bajo nivel (FP4 por grupo de 16) aplicada a un modelo MoE de gran tamano, con validacion explicita de similitud coseno frente a los pesos fuente. El autor declara haber verificado que 1.258 tensores fuera de los expertos cuantizados y de la tabla PLE son identicos byte a byte al modelo original, y que las 24 proyecciones de expertos muestreadas superan un umbral de coseno de 0,995 tras la dequantizacion.

No se trata de un fine-tune nuevo ni de una edicion de direccion de rechazo: el autor indica explicitamente que no aplico ninguna modificacion de comportamiento sobre el modelo base. La licencia es Apache 2.0, lo que permite uso comercial, aunque el modelo hereda las caracteristicas del Qwen4 original en cuanto a idiomas y capacidades, que no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con expertos enrutados y tabla PLE (n-gram) |
| Parametros totales | 39.858.509.680 (~39,86 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible (la prueba de humo uso un limite de 4.096 tokens, no el maximo del modelo) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos (grupo 16), FP8 E4M3 en tabla PLE; resto de tensores en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (46,9 GB, 14 shards, 46.877.949.644 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos (MoE) con proyecciones de expertos enrutados y una tabla PLE (probablemente positional/lookup embedding de n-gramas) en FP8 E4M3. La cuantizacion se realizo con NVIDIA ModelOpt (commit 56e8d564db99ef02b7a8caf672c13e026a59ee4b) en modo experts-only NVFP4 W4A4, tamano de grupo 16, con calibracion max y sin cuantizacion del KV cache en el checkpoint. Se solicitaron 512 muestras de calibracion con longitud de secuencia 2.048, distribuidas en seis dominios Nemotron: ciencia (128), programacion competitiva (96), agentic (96), matematicas (96), ingenieria de software (48) y multilingue (48). El autor aclara que no se uso la receta de calibracion local-Hessian de RadixArk.

La validacion reportada incluye que los 1.258 tensores fuera de los expertos cuantizados y la tabla PLE son identicos byte a byte al modelo fuente fijado, incluidos los pesos MTP (multi-token prediction). Las 24 proyecciones de expertos muestreadas superan el umbral de coseno de 0,995 al dequantizar frente al original (peor 0,995362, media 0,995484). La tabla PLE conserva los 128 nombres de tensor originales y una unica escala de peso compartida. No se aplico ningun fine-tune nuevo ni edicion de rechazo sobre el modelo base.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, con soporte de chat determinista verificado en dos pruebas (respuestas "56" y "Blue").
- Razonamiento y matematicas: la calibracion incluye dominios de matematicas y ciencia, pero no hay evaluacion publicada de rendimiento en estas tareas.
- Codigo y programacion competitiva: dominios presentes en la calibracion, sin benchmarks publicados.
- Capacidades agenticas: el dominio agentic figura en la calibracion, pero no se documenta soporte explicito de tool calling ni function calling.
- Multilingue: el dominio multilingue aparece en la calibracion, pero no se enumeran idiomas concretos.
- Capacidades multimodales: la model card menciona el uso del tokenizer nativo para el loader multimodal, lo que sugiere que el modelo base podria ser multimodal, pero no se confirma ni se detalla.
- Modo thinking: no disponible.
- Decodificacion especulativa: los pesos MTP se conservan intactos, lo que habilita tecnicamente decodificacion especulativa, aunque la prueba de humo se realizo sin ella.

## Casos de uso

- Servicio de inferencia en hardware Blackwell: el checkpoint esta disenado para SGLang sobre GPUs SM120 (RTX PRO 6000 Blackwell), con tensor parallel size 1, lo que permite desplegar un MoE de ~40 B en una sola GPU profesional con 46,9 GB de pesos.
- Despliegue con requisitos estrictos de latencia: al mantener los expertos en FP4 y el resto en precision original, se reduce el ancho de banda de memoria en las proyecciones de mayor coste, adecuado para entornos con throughput alto y presupuesto de VRAM limitado.
- Investigacion sobre cuantizacion: el modelo sirve como referencia reproducible de cuantizacion NVFP4 experts-only con validacion de coseno, util para estudiar el impacto de FP4 en calidad frente a BF16.
- Experimentacion con modelos sin censura: al derivar de una variante "uncensored", puede emplearse en estudios de comportamiento de rechazo, aunque el autor advierte que no se evaluo independientemente ese comportamiento.
- Pipelines de generacion de texto en produccion: con licencia Apache 2.0 y formato safetensors compatible con SGLang, puede integrarse en servicios de generacion de texto multi-turno dentro de los limites de contexto configurados.
- Pruebas de integracion con SGLang: el autor documenta una imagen concreta de SGLang y advierte sobre la incompatibilidad del path tokenizer-compat con el loader multimodal, lo que lo hace util como caso de prueba de compatibilidad de toolchain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se hace ninguna afirmacion de rendimiento en benchmarks, seguimiento de instrucciones, multimodal, contexto largo ni DGX Spark. La unica validacion cuantitativa es la similitud coseno de las proyecciones de expertos dequantizadas (peor 0,995362, media 0,995484) y la identidad byte a byte de los tensores no cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 46,9 GB solo para pesos; anadir KV cache en BF16 y overhead de runtime. Con limite de contexto de 4.096 tokens la huella es moderada, pero el maximo real del modelo no esta documentado.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) verificada en la prueba de humo con tensor parallel 1. Se requieren GPUs con soporte de FP4 nativo (generacion Blackwell) para aprovechar la cuantizacion NVFP4.
- Cabe en consumer GPU: no disponible; las GPUs consumer actuales no soportan FP4 nativo de forma generalizada, por lo que el checkpoint no es adecuado para RTX 4090 o similares sin conversion adicional.
- Opciones de despliegue: SGLang (verificado, con imagen lmsysorg/sglang@sha256:a574b8c4d271459718a64f9dacd5ba373fcd4e75ee99770abeab4203557eccbd), usando modelopt_mixed, indexador QSA en FP8, FlashInfer GDN y FlashInfer CUTLASS MoE. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | ~39,86 B | no disponible | NVFP4 experts-only + FP8 PLE | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 (fuente) | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35 B (nominal) | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita a la cadena de derivacion documentada; no se dispone de datos de rendimiento de ninguno de los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no realizo ninguna evaluacion independiente del comportamiento de rechazo del modelo fuente; la etiqueta "uncensored" no esta validada.
- No hay benchmarks, evaluacion de seguimiento de instrucciones, multimodal, contexto largo ni rendimiento en DGX Spark.
- La cuantizacion NVFP4 puede introducir degradacion en las proyecciones de expertos; la validacion se limita a similitud coseno en 24 proyecciones muestreadas, no a calidad de salida.
- La calibracion uso 512 muestras de seis dominios Nemotron y no la receta local-Hessian de RadixArk, lo que puede afectar a la fidelidad en dominios no representados.
- El path tokenizer-compat no es compatible con el loader multimodal en la imagen de SGLang probada; debe usarse el tokenizer nativo.
- Solo se verifico el despliegue en una RTX PRO 6000 Blackwell con SGLang; no hay garantia de funcionamiento en otras GPUs, frameworks o configuraciones de tensor parallel.
- La longitud de contexto maxima, los idiomas soportados y el numero de parametros activos no estan documentados.
- Aunque la licencia es Apache 2.0, el uso comercial debe considerar las obligaciones de la licencia del modelo base Qwen4 y de la variante OpenUncensored, no detalladas aqui.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
