# BH-Language-AI/bh-vision-1-8b

## Resumen

BH-Vision-1-8B es un adaptador multimodal en bosnio desarrollado por BH-Language-AI, construido sobre el modelo base Qwen2.5-VL-7B-Instruct mediante QLoRA. Su proposito es leer y comprender documentos, tablas, graficos y otro contenido visual en bosnio, con enfasis en respuestas cortas y precisas sobre el contenido de imagenes y documentos, no en conversacion libre. El adaptador se entrena con 3.015 ejemplos que combinan datos sinteticos y documentos reales de la Agencia de Estadisticas de Bosnia y Herzegovina.

El modelo se publica bajo licencia Apache-2.0 y esta disenado para tareas de OCR y comprension visual en bosnio. En la particion de validacion v03-val (217 ejemplos) alcanza un 93,5 % de exactitud con instruccion de sistema, mientras que en un conjunto independiente de 87 documentos reales obtiene un 58,6 %, el mejor resultado de la serie BH-Vision en pruebas independientes. La nomenclatura "8B" hace referencia a la clase de tamano, ya que el modelo base tiene 7B parametros y el adaptador se distribuye como pesos PEFT.

Es relevante ahora porque cubre un nicho poco atendido: el procesamiento de documentos visuales en bosnio, una lengua con escasa cobertura en modelos multimodales de proposito general. Requiere `transformers==5.22.2` y `peft==0.21.2`, y se recomienda su uso con una instruccion de sistema que fuerce respuestas breves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (adaptador QLoRA sobre Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bs (bosnio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de bajo rango entrenado sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de vision-lenguaje. El adaptador se entrena con 3.015 ejemplos que incluyen datos sinteticos y documentos reales de la Agencia de Estadisticas de Bosnia y Herzegovina. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el ajuste especifico para bosnio en tareas de OCR y comprension documental, con un esquema de evaluacion reproducible. Los conjuntos de held-out nunca se usaron en entrenamiento. El modelo se distribuye como adaptador PEFT que debe cargarse sobre el modelo base; la model card incluye un ejemplo de uso con `AutoProcessor`, `AutoModelForImageTextToText` y `PeftModel`.

## Capacidades

- Comprension de imagenes y documentos en bosnio (pipeline image-text-to-text).
- OCR y lectura de tablas, graficos y contenido visual.
- Respuestas cortas y precisas a preguntas sobre el contenido de imagenes, con instruccion de sistema.
- Capacidad conversacional basica (tag "conversational"), aunque el autor indica que no esta pensado para conversacion libre.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue limitada al bosnio segun los tags; no se documentan otros idiomas.
- No se documentan modos especiales como thinking mode, audio o vision avanzada mas alla del pipeline declarado.

## Casos de uso

- Digitalizacion de documentos estadisticos: el modelo puede extraer cifras y nombres de tablas y graficos de documentos de la Agencia de Estadisticas de BiH, aprovechando su entrenamiento con datos reales de ese organismo.
- OCR de formularios y registros administrativos: permite responder preguntas concretas sobre campos de documentos escaneados en bosnio con respuestas breves y controladas mediante instruccion de sistema.
- Extraccion de datos de facturas y recibos: adecuado para obtener importes, fechas y nombres de imagenes de documentos, gracias a su enfoque en respuestas exactas tipo numero, nombre o si/no.
- Analisis de graficos y series: puede responder preguntas sobre valores y tendencias en graficos incluidos en informes, aunque con las limitaciones de exactitud en documentos reales.
- Asistencia a la lectura de documentos para usuarios bosnios: integrado en interfaces que muestran una imagen y responden preguntas puntuales sobre su contenido.
- Verificacion de inventario y precios: la model card incluye un ejemplo de consulta sobre existencias y precios de articulos, aplicable a sistemas internos de gestion.
- Clasificacion documental asistida: puede responder preguntas de si/no sobre el contenido de una imagen para tareas de triaje, con la instruccion de sistema adecuada.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| v03-val (217 ejemplos) | 93,5 % de exactitud | Con instruccion de sistema |
| Held-out independiente (87 documentos reales) | 58,6 % | Mejor resultado de la serie BH-Vision en pruebas independientes |
| Comparativa bh-vision-1-4b | 54,8 % (held-out, con instruccion de sistema) | El modelo 8B supera al 4B en documentos reales |
| Comparativa bh-vision-1-4b | 90,3 % (v03-val) | Referencia de la serie |

Los conjuntos held-out nunca se usaron en entrenamiento. La model card indica que cada numero publicado lleva un comando, un archivo o la etiqueta "card-reported", y que los numeros no reproducibles se listan como retirados en `cua/CLAIMS.md`. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al estar basado en un modelo de 7B, requiere al menos una GPU con memoria suficiente para el modelo base mas el adaptador.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la model card muestra uso con `transformers` y `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-1-8B | 7B (base) | no disponible | 93,5 % val / 58,6 % held-out | apache-2.0 | Hugging Face (adaptador PEFT) |
| BH-Vision-1-4B | no disponible | no disponible | 90,3 % val / 54,8 % held-out | no disponible | Hugging Face |
| BH-Vision-1-2B | no disponible | no disponible | no disponible | no disponible | Hugging Face (adaptador experimental) |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible | no disponible | apache-2.0 (segun la model card) | Hugging Face |

La comparativa se limita a los modelos de la misma serie y al modelo base, ya que no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo no esta pensado para conversacion libre y puede generar respuestas incorrectas en documentos reales; la exactitud en held-out es del 58,6 %, lo que implica un riesgo relevante de error en produccion.
- Limitaciones de contexto o idioma: solo se declara soporte de bosnio; la longitud de contexto no esta disponible.
- Restricciones de licencia para uso comercial: el adaptador es Apache-2.0; la model card afirma que el modelo base tambien es Apache-2.0, pero conviene verificar la licencia del modelo base de forma independiente.
- Caveats para produccion: requiere versiones concretas de `transformers` (5.22.2) y `peft` (0.21.2); se recomienda usar instruccion de sistema para forzar respuestas breves; los mirrors de GitCode, AtomGit y CSDN pueden no estar actualizados (por ejemplo, el tokenizer del 2026-12-05).
- El rendimiento en validacion (93,5 %) no se traslada al conjunto independiente de documentos reales (58,6 %), por lo que las metricas de validacion no deben tomarse como estimacion de rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-1-8b
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo bh-vision-1-2b: https://huggingface.co/BH-Language-AI/bh-vision-1-2b
- Modelo bh-vision-1-4b: https://huggingface.co/BH-Language-AI/bh-vision-1-4b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-vision
- Documentacion de entrenamiento: https://github.com/BH-Language-AI/bh-vision/blob/main/docs/TRAINING.md
- Dataset held-out: https://huggingface.co/datasets/BH-Language-AI/bs-vision-ocr-heldout-v01
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
