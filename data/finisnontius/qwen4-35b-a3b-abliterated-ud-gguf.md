# FinisNontius/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario FinisNontius (la model card hace referencia a SC117) sobre la version ya cuantizada de Unsloth. Se trata de una variante "abliterated": se han modificado quirurgicamente las proyecciones de escritura del flujo residual en las capas intermedias para eliminar el comportamiento de rechazo (refusal) del modelo original, manteniendo el resto de pesos byte a byte identicos.

El modelo base es un Mixture-of-Experts de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, al que se anaden un modulo de prediccion n-gram por capa (PLE) de unos 20.500 millones de parametros, capacidades de vision y decodificacion especulativa multi-token (MTP). La intervencion afecta a 78 de las 912 tensores del modelo, concretamente las proyecciones residuales de las capas L8 a L33.

Es relevante para investigadores en seguridad y red-teaming que necesitan un modelo sin alineacion de rechazo para estudiar comportamientos, generar datos adversarios o evaluar robustez, con la ventaja de que la abliteracion se hizo desde BF16 sin perdida y se recuantizo con la matriz de importancia oficial de Unsloth, preservando los tipos GGML originales por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y MTP, mas PLE n-gram por capa |
| Parametros totales | 35B MoE (3B activos) + 20,5B PLE; dato safetensors del repo: 34.531.328 |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (tag "long-context") |
| Tipos de cuantizacion | GGUF dinamico Unsloth (UD), 9 tiers; tipos GGML por capa identicos al original |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, complementado con un modulo de prediccion n-gram por capa (PLE) de 20.500 millones de parametros, vision y decodificacion multi-token (MTP). La variante abliterated parte de los pesos BF16 sin perdida del modelo original y aplica una ablacion sobre las proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas por 3 escritores, 78 tensores en total). Posteriormente se recuantiza con la matriz de importancia (imatrix) oficial de Unsloth a los tipos GGML exactos por capa del modelo original.

El proceso de publicacion incluye una auditoria de integridad: los 834 tensores restantes de 912 permanecen byte a byte identicos al original, con verificacion blake2b sin errores y un delta de tamano de 0 bytes. La sincronizacion de pesos MTP oficial de Qwen4 (commit e45bb952) se aplico mediante injerto in-place de los tensores blk.40.*, con 30/30 coincidencias. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de vision.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado del base.
- Decodificacion especulativa multi-token (MTP) para acelerar la inferencia.
- Contexto largo (etiqueta long-context, longitud exacta no disponible).
- Comportamiento sin rechazo (uncensored) por la ablacion aplicada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sin rechazo permite generar respuestas que un modelo alineado bloquearia, util para construir conjuntos de datos adversarios y probar clasificadores de contenido.
- Investigacion sobre alineacion: comparar el comportamiento del modelo abliterated con el original para estudiar que circuitos neuronales codifican el rechazo y como afecta la ablacion a otras capacidades.
- Generacion de datos sinteticos para entrenamiento: producir corpus diversos sin filtrado de seguridad para tareas de destilacion o ajuste fino controlado.
- Analisis de documentos con imagenes: gracias a la capacidad image-text-to-text, extraer y razonar sobre contenido de capturas, diagramas o formularios en ingles y chino.
- Despliegue local en hardware de consumo: los tiers GGUF dinamicos permiten ejecutar el modelo con llama.cpp u Ollama en equipos con VRAM limitada, algo inviable con los pesos BF16.
- Procesamiento de contexto largo: analisis de conversaciones o documentos extensos en ingles o chino aprovechando la ventana de contexto extendida.
- Investigacion linguistica comparada en en/zh: estudiar diferencias de comportamiento entre idiomas en un modelo MoE sin restricciones de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF elegido; la model card menciona una variante GSQ-RCO de 12-16 GB, lo que sugiere que los tiers mas agresivos caben en GPU de consumo. El tamano del repo (272,4 GB) agrupa todos los tiers.
- GPU recomendadas: no disponible de forma explicita; por el tamano del MoE (3B activos) los tiers pequenos deberian ejecutarse en RTX 4090 o inferiores, y los tiers mayores en A100/H100.
- Cabe en GPU de consumo: previsiblemente si en los tiers mas bajos (12-16 GB), segun la referencia de la model card.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE / 3B activos | no disponible | Apache-2.0 | Variante sin rechazo, GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE / 3B activos | no disponible | Apache-2.0 | Base cuantizada oficial, con rechazo |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | no disponible | Apache-2.0 | Modelo original BF16 |

Las variantes GSQ-RCO, Strata y Basalt citadas en la model card son otras distribuciones del mismo modelo abliterated con distintos formatos de cuantizacion.

## Limitaciones y advertencias

- La ablacion elimina el rechazo de forma no selectiva: puede degradar la coherencia, la utilidad en tareas sensibles y aumentar la probabilidad de contenido danino o incorrecto.
- Riesgo elevado de alucinacion y de afirmaciones no veredicas al no existir el filtro de rechazo original.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- La model card esta orientada a red-teaming; el uso en produccion orientada al usuario final requiere filtros externos de seguridad.
- No hay benchmarks publicados que cuantifiquen la degradacion respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.
- El dato de parametros safetensors del repo (34.531.328) parece incompleto frente a los 35B declarados; conviene verificar el conteo real antes de planificar el despliegue.
- La sincronizacion MTP y la auditoria byte a byte son afirmaciones del autor; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FinisNontius/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
