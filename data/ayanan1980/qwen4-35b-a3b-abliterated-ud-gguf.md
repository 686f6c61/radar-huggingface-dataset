# Ayanan1980/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`Ayanan1980/Qwen4-35B-A3B-abliterated-UD-GGUF` es una publicación de la comunidad que redistribuye y reagrupa cuantizaciones GGUF de un derivado "abliterated" de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad de entrada de imagen y texto. El autor de la ficha, Ayanan1980, apunta a `unsloth/Qwen4-35B-A3B-GGUF` como modelo base con relación de cuantización, y la model card enlaza al repositorio original de SC117 (`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`). El nombre comercial indica 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque el recuento de parámetros del Hub está marcado como no verificado.

El valor práctico del repositorio es que agrupa varias cuantizaciones dinámicas ("UD", Unsloth Dynamic) y variantes alternativas (UD-GGUF, GSQ, Strata, Basalt y Swift), lo que permite desplegar el mismo modelo con `llama.cpp` o cualquier runtime compatible con GGUF eligiendo el compromiso entre tamaño y calidad. El repo ocupa 272,4 GB en total, coherente con la suma de muchas variantes y tieres de cuantización en un único espacio.

Su relevancia es acotada: se trata de un experimento de red-teaming y de eliminación de rechazos de seguridad ("abliteration"), con soporte multimodal declarado (pipeline `image-text-to-text`), contexto largo y etiquetas de razonamiento. No hay descargas ni interacciones registradas en el momento de la publicación, por lo que la validación comunitaria es nula.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, según las etiquetas `moe` y `mixture-of-experts`; detalles de capas y mecanismo de atención no disponibles |
| Parametros totales | 35B según el nombre del modelo; recuento del Hub sin verificar |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre); no confirmado en la model card |
| Longitud de contexto | No disponible (las etiquetas mencionan `long-context`, sin cifra) |
| Tipos de cuantizacion | GGUF dinámico (Unsloth Dynamic, "UD") en 9 tiers; variantes GSQ-RCO, Strata, Basalt y Swift (etiquetas `quantization`, `unsloth`, `dynamic`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama-cpp`) |

## Arquitectura y entrenamiento

La información disponible describe un modelo MoE con expertos escasamente activados, coherente con la nomenclatura 35B-A3B: 35.000 millones de parámetros totales y aproximadamente 3.000 millones activados por token. La pipeline declarada es `image-text-to-text`, por lo que el modelo incorpora un codificador visual y procesa tanto imágenes como texto, aunque la model card no detalla la arquitectura del proyector multimodal ni la del componente de visión.

El entrenamiento original del Qwen4 base no está descrito en la información disponible (no constan tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO). Las etiquetas indican que el derivado se ha producido mediante "abliteration" y "tensor-transplant", técnicas de eliminación de las direcciones de peso asociadas a los rechazos de seguridad y de reinyección o trasplante de tensores, además de un LoRA etiquetado como "P3 LORA LIVE" en la variante UD-GGUF. No se documentan etapas de ajuste supervisado posteriores ni una evaluación cuantitativa de la ablación. Tampoco se especifican innovaciones de decodificación especulativa, atención lineal u otras optimizaciones de inferencia en el material proporcionado.

## Capacidades

- Generación de texto en inglés y chino, con modo de razonamiento indicado por las etiquetas `reasoning` y por la mención a etiquetas think en la descripción del ajuste.
- Procesamiento de entradas imagen-texto, según el pipeline `image-text-to-text` y las referencias a LoRA multimodal en las etiquetas.
- Razonamiento multi-paso y contexto largo, ambos declarados como etiquetas sin especificación de longitud efectiva.
- Uso diseñado para red-teaming y pruebas de seguridad adversarial, dado que el abliteration elimina de forma intencionada las direcciones de rechazo.
- Ejecución local mediante `llama.cpp` y runtimes GGUF; no consta soporte verificado de function calling, tool calling ni integración con frameworks de agentes.
- Capacidades multimodales a través de la variante "P3 LORA", cuyo contenido exacto y degradación respecto al base no están documentados.

## Casos de uso

- Red-teaming y auditoría de seguridad de modelos: el abliteration permite obtener respuestas que el modelo base rechazaría, útil para construir conjuntos adversariales y medir la eficacia de filtros externos antes de desplegar un sistema. Se usaría en un entorno aislado con trazas registradas.
- Investigación de técnicas de desalineación: permite estudiar cómo afecta la eliminación de direcciones de seguridad a la utilidad general, comparando las distintas variantes (UD, GSQ, Strata, Basalt, Swift) sobre los mismos prompts.
- Inferencia local en equipos con GPU de consumo: al ser GGUF y MoE con 3B activos, se puede ejecutar con `llama.cpp` en una única GPU de gama alta o en configuraciones con offload de capas a CPU, eligiendo el tier de cuantización.
- Evaluación de cuantización: al agrupar nueve tiers dinámicos y varias estrategias de cuantización alternativas, permite medir la degradación de calidad por bit frente a tamaño de archivo sobre un mismo modelo.
- Generación de código sujeta a revisión humana en dominios donde las restricciones de contenido del modelo base bloquean respuestas legítimas (seguridad ofensiva autorizada, exploits de laboratorio, doble uso en biotecnología), siempre con trazabilidad y licencia Apache-2.0.
- Bases de pruebas para filtros de contenido propios: al carecer de rechazos, se pueden calibrar clasificadores de salida o guardarraíles externos sin que el propio modelo filtre la respuesta antes de que llegue al clasificador.
- Investigación multimodal limitada: acepta pares imagen-texto, lo que permite probar pipelines de descripción de imagen o extracción de información visual, aunque no hay datos de calidad que respalden su uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. A título orientativo por rango de cuantización GGUF para un peso total de 35.000 millones de parámetros, la memoria requerida por el peso es aproximadamente 4 bits → 17-18 GB, 6 bits → 25-26 GB, 8 bits → 34-35 GB, más KV cache y memoria del codificador visual; estos cálculos no aparecen en la información proporcionada y deben verificarse.
- GPU recomendadas: no indicadas por el autor. No hay datos de soporte verificado en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no consta confirmación de ejecución en tarjetas concretas.
- Opciones de despliegue: `llama.cpp` y cualquier runtime compatible con GGUF (etiquetas `gguf`, `llama-cpp`). No consta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos sugiere un coste por token acorde a un modelo de 3B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Ayanan1980/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (según nombre) | No disponible | Apache-2.0 | Derivado abliterated, GGUF, 0 descargas, sin benchmarks |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | No disponible | Apache-2.0 | Modelo base del que deriva; cuantizaciones Unsloth sin ablación |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B | No disponible | Apache-2.0 | Repositorio abliterated original enlazado por el autor |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B | No disponible | Apache-2.0 | Variante con cuantización GSQ-RCO del mismo derivado |

No se dispone de datos de rendimiento para ninguna de las alternativas, por lo que la comparativa se limita a licencia, familia y formato de publicación.

## Limitaciones y advertencias

- El ablitation elimina las direcciones de seguridad del modelo base; no debe usarse en aplicaciones de cara al público sin un sistema de moderación externo.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de fidelidad, exactitud ni tasa de rechazo que permitan estimar el deterioro frente al modelo base.
- La unicidad de la ablación no está verificada experimentalmente; solo consta el listado de técnicas en las etiquetas.
- El recuento de parámetros y el tamaño efectivo de contexto no están confirmados en la model card y el Hub marca explícitamente el recuento como no verificado.
- Cobertura lingüística limitada a inglés y chino; no consta soporte evaluado en castellano ni en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero no cubre responsabilidades derivadas del contenido generado; deben verificarse las obligaciones de atribución del modelo base y de las cuantizaciones de terceros (Unsloth, SC117).
- Estado comunitario nulo: 0 descargas y 0 likes en el momento de crear la ficha; los archivos no han pasado revisión independiente.
- El tamaño del repo (272,4 GB) implica que una descarga completa requiere espacio y ancho de banda considerables; conviene descargar solo el tier necesario.
- No hay datos de latencia ni de throughput, por lo que no se puede garantizar viabilidad en producción sin benchmarking propio.
- La etiqueta `image-text-to-text` no va acompañada de una descripción del codificador visual ni de resultados de evaluación multimodal.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Ayanan1980/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio abliterated original citado en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Readme en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
