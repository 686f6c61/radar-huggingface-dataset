# chris3029/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
`chris3029/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantizacion GGUF de tipo "abliterated" (eliminacion de rechazos) del modelo base `unsloth/Qwen4-35B-A3B-GGUF`, una variante MoE (mixture-of-experts) de Qwen4 con 35B parametros totales y 3B activos por token. El modelo deriva de una release de la familia Qwen4 y ha sido modificado mediante tecnicas de abliteration y tensor transplant para reducir los mecanismos de rechazo, orientandolo a tareas de red-teaming y generacion sin censura.

El repositorio se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, con cuantizaciones dinamicas "UD" (Unsloth Dynamic) en varios niveles. La licencia es Apache-2.0, lo que permite uso comercial, aunque el proceso de abliteration introduce caveats importantes de calidad y seguridad. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base.

Es relevante ahora porque combina dos tendencias actuales: modelos MoE eficientes en inferencia (3B activos) y versiones "uncensored" para investigacion de seguridad y red-teaming, empaquetadas en GGUF para despliegue local en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinamico (UD), multiples niveles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El modelo base es `unsloth/Qwen4-35B-A3B-GGUF`, una cuantizacion GGUF de Qwen4-35B-A3B producida por Unsloth con cuantizacion dinamica (UD).

Sobre ese base se aplico un proceso de abliteration (modificacion de pesos para suprimir direcciones de rechazo) y tecnicas de tensor transplant, segun los tags del repositorio (`abliterated`, `tensor-transplant`, `uncensored`, `red-teaming`, `lora`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Tampoco se detalla la innovacion tecnica concreta del proceso de abliteration aplicado.

## Capacidades
- Generacion de texto y razonamiento (tag `reasoning`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Soporte de contexto largo (tag `long-context`, sin cifra concreta).
- Generacion sin censura orientada a red-teaming (tag `uncensored`, `red-teaming`).
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Compatible con llama.cpp para inferencia local.
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo, al haber sido abliterated, permite generar respuestas que los modelos alineados rechazan, lo que lo hace util para probar la robustez de sistemas de moderacion y filtros de contenido en pipelines de auditoria.
- Investigacion sobre alineacion y refusal: permite estudiar como la supresion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con la version base no abliterated.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros de seguridad de modelos alineados resultan demasiado restrictivos, con la advertencia de revision humana posterior.
- Inferencia local en hardware consumer: gracias a la cuantizacion GGUF dinamica y a los 3B parametros activos, puede ejecutarse en GPU de gama consumer mediante llama.cpp, ideal para entornos sin acceso a la nube.
- Procesamiento de imagenes y texto: el pipeline `image-text-to-text` permite tareas de descripcion de imagenes, extraccion de informacion visual y respuesta a preguntas sobre imagenes en ingles y chino.
- Experimentacion con cuantizacion dinamica: el repositorio sirve como referencia para evaluar el impacto de distintas cuantizaciones UD en calidad y rendimiento de un modelo MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma precisa; el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El repositorio ocupa 272.4 GB, lo que indica que contiene multiples cuantizaciones y archivos; cada nivel de cuantizacion individual tendra un tamano menor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: plausible para cuantizaciones bajas dado el caracter MoE (3B activos), pero no confirmado en la informacion.
- Opciones de despliegue: llama.cpp (tag `llama-cpp`); otras opciones como vLLM, Ollama o TGI no estan documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| chris3029/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF | Abliterated, uncensored |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B (3B activos) | no disponible | Apache-2.0 | GGUF | Version base alineada |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF | Repositorio referenciado en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas incoherentes o daninas.
- Riesgo elevado de alucinacion y de generacion de contenido no seguro; no apto para produccion sin moderacion adicional.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo uncensored conlleva responsabilidad legal y etica del despliegador.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del nombre.
- El pipeline `image-text-to-text` sugiere multimodalidad, pero no se detallan las capacidades visuales concretas.
- No hay informacion sobre tool calling, agentes ni contexto exacto.

## Enlaces
- Hugging Face: https://huggingface.co/chris3029/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio referenciado en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
