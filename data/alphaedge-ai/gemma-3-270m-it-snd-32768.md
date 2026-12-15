# alphaedge-ai/gemma-3-270m-it-snd-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-snd-32768` es una version podada por vocabulario (trimming) del modelo `google/gemma-3-270m-it`, publicada por el usuario alphaedge-ai. Mediante la reduccion del vocabulario de 262.144 a 32.768 tokens, el modelo pasa de 268.098.176 a 121.297.536 parametros, lo que supone una reduccion del 54,76% en numero de parametros y del 87,50% en tamano de vocabulario. El modelo esta optimizado para el idioma sindhi (codigo `sd`).

La tecnica de trimming consiste en identificar los tokens del vocabulario original que son relevantes para un idioma o dominio concreto (en este caso, a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`), eliminar el resto y recortar las matrices de embeddings y de proyeccion de salida en consecuencia. El resultado es un modelo mucho mas ligero en memoria y en disco, con un rendimiento esperado similar al original en sindhi, pero degradado para otros idiomas.

Es relevante porque muestra una via practica de especializacion linguistica de modelos pequenos: mantiene la arquitectura y el entrenamiento del Gemma 3 original (licencia Gemma), reduce drasticamente el coste de despliegue y sirve como caso de estudio de trimming aplicado a lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | sindhi (`sd`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 (informe tecnico arXiv:2503.19786). No se ha reentrenado desde cero: el proceso aplicado es trimming de vocabulario, es decir, se seleccionan 32.768 tokens del vocabulario original de 262.144 y se recortan las matrices de embedding y de proyeccion de salida a ese nuevo tamano. El resto de pesos se conserva del modelo base.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo base es una version instruction-tuned (`-it`), por lo que conserva el ajuste conversacional original, aunque no se documenta en la informacion disponible si se aplico un ajuste adicional tras el trimming. Tampoco se detallan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) mas alla de los del modelo base, que no se especifican en la model card.

## Capacidades

- Generacion de texto conversacional en sindhi, con plantilla de chat (`apply_chat_template`).
- Instrucciones de un solo turno y multi-turno basicas, heredadas del ajuste `-it` del modelo base.
- Generacion de texto en otros idiomas muy limitada: los tokens no frecuentes en sindhi fueron eliminados del vocabulario.
- Soporte de `text-generation-inference` y endpoints compatibles (segun los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Generacion de texto en sindhi en entornos con recursos limitados: el modelo ocupa unos 0,2 GB en el repositorio, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion y resumen en sindhi.
- Prototipado rapido de asistentes conversacionales en sindhi: la plantilla de chat permite integrarlo en un pipeline de transformers con pocas lineas de codigo.
- Clasificacion y etiquetado de textos en sindhi: al ser un modelo pequeno y especializado, es adecuado para tareas de extraccion o clasificacion de bajo coste en lotes.
- Educacion e investigacion sobre trimming: sirve como ejemplo reproducible de reduccion de vocabulario y su impacto en el tamano del modelo.
- Despliegue en dispositivos perifericos o entornos sin GPU: con 121 millones de parametros y pesos safetensors, cabe en memoria de sistemas modestos.
- Filtrado o preprocesado de corpus en sindhi: generacion de resumenes o normalizacion de texto antes de alimentar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,25 GB de pesos mas overhead de activaciones y KV cache; en la practica, menos de 1 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,12 GB de pesos; en 4 bits, alrededor de 0,06 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles; no se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-snd-32768 | 121.297.536 | 32.768 | no disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados por trimming de la familia Gemma 3 | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

El modelo comparado principal es su base `google/gemma-3-270m-it`: mismo origen y licencia, pero con 54,76% menos parametros y un vocabulario 87,50% menor, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Rendimiento degradado fuera del sindhi: los tokens no frecuentes en sindhi se eliminaron del vocabulario, por lo que la generacion en otros idiomas puede fallar o producir texto corrupto.
- Riesgo de alucinacion propio de un modelo de 121 millones de parametros; no se han publicado evaluaciones que lo cuantifiquen.
- La longitud de contexto no se documenta en la informacion disponible.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar sus condiciones para uso comercial y redistribucion.
- El modelo no esta afiliado ni respaldado por Google, segun la propia model card.
- No se documenta si se aplico un ajuste posterior al trimming, por lo que el comportamiento conversacional puede diferir del modelo base.
- El repositorio tiene pocas descargas (66) y ningun like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-snd-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
