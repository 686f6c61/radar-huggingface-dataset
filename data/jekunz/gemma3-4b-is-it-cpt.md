# jekunz/Gemma3-4B-is-IT-CPT

## Resumen

Gemma3-4B-is-IT-CPT es una variante de Gemma 3 4B Instruct adaptada al islandes mediante preentrenamiento continuado (continued pre-training, CPT) sobre texto en islandes. Lo desarrolla el usuario de Hugging Face jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un CPT: mediante residuales de instruccion, ajuste fino con datos de instrucciones traducidos automaticamente o, como en este caso, CPT directamente sobre el modelo ya instruido.

El modelo parte de google/gemma-3-4b-it (4.300.079.472 parametros) y se entrena sobre 3 millones de contextos de texto islandes extraidos de FineWeb2. Su relevancia es metodologica: sirve para evaluar si el CPT sobre un modelo instruido degrada o preserva el seguimiento de instrucciones en un idioma de bajos recursos como el islandes, y ofrece una referencia practica para la comunidad de PLN islandesa.

La ficha se basa exclusivamente en los metadatos del Hub y la model card; no se han publicado resultados de benchmarks ni detalles de configuracion de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma3), pipeline image-text-to-text / text-generation |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | islandes (is) |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B Instruct de Google: un transformer multimodal con capacidad de entrada imagen-texto y salida de texto, con aproximadamente 4.300 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimension de atencion, mecanismos de atencion lineal o ventana de contexto efectiva.

El entrenamiento consiste en preentrenamiento continuado del modelo instruido google/gemma-3-4b-it sobre 3 millones de contextos de texto islandes procedentes de FineWeb2 (HuggingFaceFW/fineweb-2). El autor lo enmarca en un estudio comparativo de tres estrategias para recuperar el seguimiento de instrucciones tras CPT: residuales de instruccion, ajuste fino sobre datos de instrucciones traducidos automaticamente y CPT del modelo instruido (esta ultima es la configuracion IT+CPT). No se especifican hiperparametros, numero de tokens totales, regimen de congelacion de capas ni si hubo etapas posteriores de alineacion.

## Capacidades

- Generacion de texto en islandes, con capacidad de conversacion multi-turno heredada de Gemma 3 4B Instruct.
- Seguimiento de instrucciones: objetivo del estudio es medir cuanto se preserva tras el CPT; no hay resultados publicados que lo cuantifiquen.
- Entrada multimodal imagen-texto heredada de la arquitectura Gemma 3 (pipeline declarado image-text-to-text), aunque el entrenamiento adicional es solo textual.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente islandes; el comportamiento en otros idiomas no esta documentado.

## Casos de uso

- Evaluacion de metodologias de CPT: utilizar este checkpoint como referencia IT+CPT en experimentos controlados frente a las variantes de residuales de instruccion y ajuste fino con instrucciones traducidas, para medir la perdida de seguimiento de instrucciones.
- Generacion de texto en islandes: redaccion y resumen de documentos en islandes en entornos de investigacion, aprovechando los 3 millones de contextos de FineWeb2 usados en el CPT.
- Investigacion de PLN para idiomas de bajos recursos: punto de partida para estudiar el equilibrio entre adaptacion linguistica y alineacion en modelos de 4B.
- Ajuste fino posterior especifico de dominio: base para fine-tuning en tareas islandesas (clasificacion, extraccion, generacion) al estar en formato transformers/safetensors.
- Experimentos de destilacion o evaluacion comparativa: servir como modelo de referencia en estudios sobre olvido catastrofico tras CPT.
- Prototipado de asistentes conversacionales en islandes: uso en demos y pruebas internas con TGI o transformers, siempre que se valide previamente la calidad del seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: alrededor de 4,3 GB de pesos; a 4 bits: alrededor de 2,2 GB de pesos (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16; GPUs consumer de 16 GB o mas para cuantizacion 8/4 bits.
- Cabe en GPUs consumer: si, en RTX 4090 (24 GB) en bf16 y en GPUs de 8-16 GB con cuantizacion, siempre que se genere o consiga una conversion GGUF (no publicada por el autor).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles; llama.cpp/Ollama/vLLM requeririan conversion o soporte de Gemma 3 en dichos motores, no verificado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma3-4B-is-IT-CPT (este) | 4.300.079.472 | no disponible | islandes | gemma | CPT sobre FineWeb2 (3M contextos) del modelo instruido |
| google/gemma-3-4b-it | 4.300.079.472 (aprox.) | no disponible | multilingue | gemma | Modelo base oficial de Google |
| Otras variantes del estudio Instruction Residuals | no disponible | no disponible | islandes | gemma | Residuales de instruccion y ajuste fino con instrucciones traducidas |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El CPT sobre un modelo instruido puede degradar el seguimiento de instrucciones; el propio estudio compara estrategias para recuperarlo, lo que sugiere que este checkpoint puede presentar ese problema. No hay metricas publicadas que lo confirmen.
- Riesgo de alucinacion: inherente a modelos de 4B; no se han publicado evaluaciones de fidelidad.
- Cobertura idiomatica limitada: la model card declara solo islandes; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Licencia gemma: impone restricciones de uso comercial y obligaciones de atribucion segun los terminos de Google; revisar antes de uso en produccion.
- Sin datos de contexto maximo, cuantizaciones ni benchmarks publicados: no apto para produccion sin evaluacion previa.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: sin validacion comunitaria.
- El entrenamiento adicional es solo textual; las capacidades de vision heredadas no han sido reentrenadas ni evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-is-IT-CPT
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion Instruction Residuals del autor: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
