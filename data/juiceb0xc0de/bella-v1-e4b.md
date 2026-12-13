# juiceb0xc0de/bella-v1-e4b

## Resumen

bella-v1-e4b es un ajuste fino (fine-tuning) supervisado del modelo unsloth/gemma-4-E4B-it, publicado por el usuario juiceb0xc0de. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imagenes como entrada y genera texto. El ajuste se ha realizado con la libreria Unsloth y la pila TRL (SFT), segun indica la propia model card.

El modelo base pertenece a la familia Gemma 4 en su variante "E4B", que en el ecosistema Gemma suele corresponder a una configuracion de tipo Mixture of Experts (MoE) con un numero reducido de parametros activos. El checkpoint publicado contiene 7.996.156.490 parametros totales segun los pesos en safetensors, con un repositorio de 16 GB.

La relevancia de esta ficha es limitada: se trata de un ajuste fino comunitario sin descargas ni likes en el momento de la consulta, con documentacion minima y sin resultados de evaluacion publicados. Resulta util como ejemplo de pipeline de fine-tuning multimodal con Unsloth, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4; la model card no detalla la variante exacta |
| Parametros totales | 7.996.156.490 (~8,0 mil millones) |
| Parametros activos | no disponible (el modelo base se denomina E4B, lo que sugiere una configuracion MoE, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/gemma-4-E4B-it, que a su vez deriva de la familia Gemma 4 de Google. La model card no aporta detalles sobre la arquitectura interna (numero de capas, dimension del modelo, mecanismo de atencion, uso de MoE o de attention lineal), por lo que estos datos deben consultarse en la documentacion del modelo base. La naturaleza multimodal se deduce del pipeline declarado (image-text-to-text) y de la etiqueta gemma4.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria Unsloth y la pila TRL, segun las etiquetas y el texto de la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias del ajuste; el unico dato destacable es la afirmacion del autor de que el entrenamiento fue "2x faster" gracias a Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruct.
- Procesamiento de entradas multimodales image-text-to-text: acepta imagenes junto con texto y genera respuestas textuales.
- Razonamiento y respuesta a instrucciones, segun la naturaleza "it" (instruction-tuned) del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede recibir una imagen y una pregunta en ingles y devolver una descripcion o respuesta textual, util para validar pipelines image-text-to-text antes de invertir en modelos mayores.
- Experimentacion con fine-tuning multimodal: sirve como referencia de un pipeline SFT con Unsloth y TRL sobre Gemma 4, replicable para otros dominios.
- Descripcion de imagenes en ingles para catalogos o accesibilidad: adecuado para generar alt-text o descripciones breves en un entorno controlado y con revision humana.
- Extraccion de informacion de capturas o documentos escaneados en ingles: el modelo puede transcribir o resumir contenido visual, siempre con verificacion posterior.
- Base para ajustes especificos de dominio: al estar bajo licencia Apache 2.0 y publicarse en safetensors, puede reentrenarse con datasets propios (por ejemplo, soporte tecnico en ingles) sin restricciones de licencia.
- Evaluacion comparativa de fine-tunes comunitarios: util en laboratorios que comparan la calidad de ajustes SFT frente al modelo base en tareas de vision-lenguaje.
- Generacion de texto conversacional en ingles para demos internas: con 8 mil millones de parametros totales, puede desplegarse en una unica GPU para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16 GB solo para los pesos (8 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contexto moderado.
- Cuantizacion a 8 bits: en torno a 8-10 GB de VRAM para los pesos; cuantizacion a 4 bits: en torno a 4-6 GB, aunque no se publican variantes GGUF/AWQ/GPTQ en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en produccion; RTX 4090 (24 GB) para inferencia en BF16 con contexto limitado o en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4080, 4090, A6000) usando cuantizacion o precision reducida; en 8 GB solo con cuantizacion agresiva y posiblemente limitaciones por el componente visual.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, vLLM y llama.cpp si se generan pesos compatibles, aunque no se confirma en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| bella-v1-e4b | ~8,0 mil millones | no disponible | apache-2.0 | en | Fine-tune SFT multimodal de Gemma 4 E4B |
| unsloth/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | Modelo base del que deriva bella-v1-e4b |
| Gemma 3 4B IT (referencia de familia anterior) | ~4 mil millones | no disponible | Gemma license | multilingue | Alternativa de menor tamano de la generacion previa; datos no confirmados para Gemma 4 |

La comparacion con alternativas de la misma categoria (modelos multimodales de ~8 mil millones de parametros) no puede completarse con rigor porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base. Se recomienda consultar la model card de unsloth/gemma-4-E4B-it para obtener contexto, licencia y benchmarks del checkpoint original.

## Limitaciones y advertencias

- Documentacion minima: la model card no detalla dataset, hiperparametros, contexto ni evaluaciones, lo que impide validar la calidad del ajuste.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones de imagenes o respuestas factualmente incorrectas; requiere verificacion humana en usos sensibles.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de un modelo entrenado principalmente con datos en ingles, puede reflejar sesgos culturales y linguisticos de ese corpus.
- Limitacion de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia declarada es Apache 2.0, lo que permite uso comercial, pero debe verificarse que el modelo base unsloth/gemma-4-E4B-it y la familia Gemma 4 permitan esa relicencia; la model card no aclara esta cadena.
- Ausencia de cuantizaciones publicadas: no hay pesos GGUF ni formatos optimizados, lo que complica el despliegue en hardware modesto.
- Modelo sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni reportes de la comunidad.
- Fecha de publicacion futura (2026-12-13): conviene confirmar la integridad y procedencia del repositorio antes de utilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juiceb0xc0de/bella-v1-e4b
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (repositorio): https://github.com/huggingface/trl
