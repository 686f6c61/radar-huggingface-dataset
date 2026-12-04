# EdonFetaji/translategemma-mk-sq

## Resumen

TranslateGemma MK-SQ es un ajuste fino (fine-tune) del modelo google/translategemma-12b-it, desarrollado por EdonFetaji, orientado a la traduccion entre macedonio (mk) y albanes (sq). Se publica como un repositorio de "runs" experimentales, donde cada carpeta contiene los pesos y la documentacion de un entrenamiento concreto. El modelo hereda la arquitectura y el tamano del modelo base de Google, un transformer de aproximadamente 12 mil millones de parametros especializado en traduccion automatica.

El interes del proyecto es acotado pero claro: cubre un par de lenguas de bajos recursos (macedonio y albanes) para el que los modelos generalistas suelen rendir por debajo de lo deseable, partiendo de un modelo de traduccion ya entrenado por Google. El repositorio incluye dos runs documentados: TG-10, un entrenamiento general de 4561 pasos sobre unos 294 millones de tokens, y TG-10-CD10, una rama de comprobacion de tamano iniciada desde TG-10 con 2875 pasos y unos 16,8 millones de tokens.

La relevancia actual es la de un artefacto de investigacion reproducible y de nicho: no hay descargas ni valoraciones publicas, la model card es minima y no aporta metricas de calidad. Debe tratarse como un experimento abierto, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/translategemma-12b-it) |
| Parametros totales | aproximadamente 12 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | macedonio (mk), albanes (sq) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer de traduccion de Google translategemma-12b-it. No se documenta en la model card ningun cambio arquitectonico respecto al base: se asume la misma pila de atencion y decodificacion del modelo original. El entrenamiento se organiza en runs independientes, cada uno con su propia carpeta y README.

El run TG-10 se inicializa desde google/translategemma-12b-it y se entrena durante 4561 pasos sobre aproximadamente 294 millones de tokens, sin valor de perdida de validacion reportado ("dev loss: None"). El run TG-10-CD10 parte de los pesos de TG-10 y ejecuta 2875 pasos adicionales sobre unos 16,8 millones de tokens, descrito como "rama de comprobacion de tamano". No se especifica la composicion del dataset, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa. El repositorio incluye logs de TensorBoard, lo que sugiere que las curvas de entrenamiento estan disponibles para inspeccion.

## Capacidades

- Traduccion automatica bidireccional entre macedonio y albanes.
- Generacion de texto en el par de lenguas objetivo (heredada del modelo base).
- Traduccion condicionada por contexto de frase o parrafo, segun el comportamiento del modelo base de Google.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a mk y sq segun los tags del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Traduccion de documentacion administrativa entre macedonio y albanes: util en regiones con ambas lenguas oficiales, donde el modelo puede procesar parrafos completos y mantener terminologia consistente si se le proporciona glosario.
- Localizacion de interfaces de software: el modelo permite traducir cadenas y textos de ayuda mk-sq dentro de un pipeline de localizacion, con revision humana posterior.
- Subtitulado y transcripcion multilingue: traduccion de subtitulos entre ambos idiomas para medios regionales, aprovechando que el modelo base esta especializado en traduccion.
- Atencion al ciudadano en servicios publicos: traduccion de consultas y respuestas en ventanilla o chat, con el modelo como capa de traduccion previa a la revision de un agente humano.
- Investigacion linguistica comparada: generacion de pares de frases alineadas mk-sq para construir corpus paralelos y evaluar otros sistemas de traduccion.
- Prototipado de sistemas de traduccion de bajo recurso: punto de partida para experimentos con tecnicas de adaptacion (LoRA, ajuste completo) sobre un par de lenguas poco representado.
- Traduccion de contenido editorial y prensa regional: traduccion de articulos y notas de prensa entre ambos idiomas con postedicion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye BLEU, COMET, chrF ni ninguna otra metrica de calidad de traduccion, y tampoco reporta perdida de validacion en ninguno de los dos runs.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 24 GB para los 12 mil millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 12-13 GB; en 4 bits: aproximadamente 6-8 GB, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa y lotes grandes; RTX 4090 (24 GB) para fp16 con lote pequeno; RTX 3090/4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16 con lote pequeno, y en GPUs de 8-12 GB solo mediante cuantizacion (no provista en el repo).
- Opciones de despliegue: vLLM o TGI para servidor; transformers para uso directo; llama.cpp/Ollama requeriria conversion a GGUF, no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma MK-SQ (este) | ~12B | no disponible | mk, sq | Gemma Terms of Use | Hugging Face, 0 descargas |
| google/translategemma-12b-it | ~12B | no disponible | multilingue (modelo base) | Gemma Terms of Use | Hugging Face |
| Modelos NLLB de Meta | 600M-54B (segun variante) | no disponible | 200 idiomas | CC-BY-NC (variantes abiertas) | Hugging Face |
| OPUS-MT (Helsinki-NLP) | 70M-1B aprox. | no disponible | pares especificos | Apache 2.0 / CC-BY | Hugging Face |

La comparativa es orientativa: no se dispone de metricas de calidad para este fine-tune, por lo que la eleccion frente a NLLB u OPUS-MT debe validarse con un conjunto de evaluacion propio del par mk-sq.

## Limitaciones y advertencias

- No se publican metricas de calidad ni perdida de validacion: no hay evidencia cuantitativa del rendimiento del fine-tune frente al modelo base.
- La model card es minima; no se documenta el dataset de entrenamiento, su procedencia ni posibles sesgos.
- Riesgo de alucinacion y de traducciones inventadas en dominios especializados (legal, medico, tecnico), habitual en modelos de traduccion sin evaluacion especifica.
- Cobertura limitada a macedonio y albanes; el comportamiento en otros idiomas no esta garantizado.
- Longitud de contexto no documentada: conviene no asumir ventanas largas sin probar.
- Licencia Gemma Terms of Use: uso comercial permitido bajo los terminos de Google, con obligaciones de atribucion y restricciones de uso (por ejemplo, prohibiciones de uso malicioso); revisar el texto completo antes de desplegar.
- Repositorio de 46,8 GB con dos runs: verificar que la carpeta descargada corresponde al run deseado.
- Sin descargas ni validacion de la comunidad: tratar como artefacto experimental, no como modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EdonFetaji/translategemma-mk-sq
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
