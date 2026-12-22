# leinops/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`leinops/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantizacion GGUF de una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, publicada por el usuario leinops y derivada del repositorio `unsloth/Qwen4-35B-A3B-GGUF`. La nomenclatura indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, aunque el recuento de parametros del repositorio no esta verificado.

El modelo esta orientado a inferencia local mediante llama.cpp, con cuantizaciones de tipo "UD" (Unsloth Dynamic) y etiquetas que mencionan contexto largo, razonamiento, red-teaming y soporte de entrada imagen-texto. La model card referencia una publicacion paralela de SC117 y varias variantes alternativas (GSQ-RCO, Strata, Basalt, Swift).

La relevancia de esta ficha es limitada por la escasez de informacion tecnica verificable: el repositorio no documenta longitud de contexto, composicion del dataset de entrenamiento, proceso de abliteration ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio; detalles de capas no disponibles |
| Parametros totales | 35B (segun nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura "A3B"; no verificado) |
| Longitud de contexto | no disponible (la etiqueta "long-context" aparece, sin cifra) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica UD; la model card menciona "ALL 9 TIERS" sin detallar los niveles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, orientado a llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE), segun las etiquetas `moe` y `mixture-of-experts` del repositorio. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension de los estados ocultos.

El modelo deriva de `unsloth/Qwen4-35B-A3B-GGUF`, que a su vez es una cuantizacion del modelo base Qwen4-35B-A3B. La variante "abliterated" implica una modificacion de las direcciones de rechazo en los pesos para reducir la censura del modelo original; no se documenta el metodo exacto, el dataset utilizado ni el impacto sobre capacidades. Las etiquetas mencionan `tensor-transplant` y `lora`, lo que sugiere que la modificacion se aplico mediante transplante de tensores y adaptadores LoRA, pero no hay detalles publicados. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, segun la etiqueta `reasoning`.
- Procesamiento de entrada imagen-texto (`pipeline_tag: image-text-to-text`).
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y chino (`en`, `zh`).
- Modo de pensamiento (etiquetas think): la etiqueta `reasoning` sugiere soporte, pero no se documenta el formato.
- Red-teaming y generacion sin censura: objetivo declarado de la variante abliterated.

## Casos de uso

- Investigacion en seguridad y red-teaming: el modelo permite evaluar respuestas del sistema base sin los filtros de rechazo, lo que facilita estudios de robustez y alineacion en entornos controlados.
- Generacion de texto en ingles y chino: adecuado para tareas de redaccion y resumen en esos dos idiomas, con la ventaja de ejecutarse en local via llama.cpp.
- Analisis de imagenes con descripcion textual: el pipeline `image-text-to-text` permite tareas de captioning y respuesta visual en aplicaciones de escritorio.
- Prototipado de asistentes conversacionales en local: al ser GGUF y con parametros activos reducidos (3B segun nomenclatura), puede desplegarse en equipos sin GPU dedicada mediante cuantizaciones bajas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece multiples niveles ("ALL 9 TIERS"), util para medir la degradacion de calidad entre cuantizaciones en un mismo modelo.
- Experimentos de ajuste fino con LoRA: las etiquetas `lora` y `unsloth` sugieren compatibilidad con flujos de entrenamiento ligero, aunque no se documenta el procedimiento.
- Generacion de contenido creativo sin restricciones: uso en entornos de investigacion donde se requiere explorar respuestas no filtradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (272,4 GB) corresponde al conjunto de todas las cuantizaciones, no a un unico archivo; no debe usarse para inferir el tamano de un peso concreto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del nivel de cuantizacion elegido, que no se detalla.
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp`); compatibilidad con Ollama, vLLM o TGI no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| leinops/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | GGUF | Variante abliterated, en/zh |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (no verificado) | no disponible | no disponible | GGUF | Modelo base del que deriva |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (no verificado) | no disponible | no disponible | GGUF | Publicacion paralela referenciada en la model card |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos (no verificado) | no disponible | no disponible | GGUF | Variante GSQ-RCO mencionada |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado; no es adecuado para despliegue en produccion sin filtros externos.
- Riesgo de alucinacion: no evaluado; el modelo base y la modificacion no documentan tasas de error.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta especificada, pese a la etiqueta `long-context`.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir del tamano del repositorio.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo original Qwen4 antes de uso comercial.
- No hay informacion sobre el proceso de cuantizacion, el impacto de la abliteration en benchmarks ni la calidad de las distintas cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/leinops/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Publicacion paralela SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
