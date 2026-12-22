# alphaedge-ai/mt5-base-swe-16384

## Resumen

`mt5-base-swe-16384` es una version podada (trimmed) de `google/mt5-base` desarrollada por alphaedge-ai, optimizada especificamente para el idioma sueco (codigo `sv`). El modelo reduce el vocabulario original de mT5 de 250.112 tokens a 16.384, lo que se traduce en una disminucion del 93,45% en el tamano del vocabulario y del 61,64% en el numero total de parametros: pasa de 582.401.280 a 223.395.072 parametros.

La motivacion principal es reducir la huella de memoria y los costes de inferencia manteniendo un rendimiento similar al modelo original en su idioma objetivo. El podado se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando como corpus de mineria 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

Es relevante para desarrolladores que necesiten un modelo T5 multilingue de tamano base pero con requisitos de memoria mucho menores para despliegue en sueco, aunque no es adecuado para otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (transformer encoder-decoder con pre-entrenamiento text-to-text) de `google/mt5-base`. No se ha realizado un re-entrenamiento desde cero: se trata de un proceso de podado de vocabulario (vocabulary trimming) en el que se eliminan los tokens menos frecuentes en sueco, reduciendo el vocabulario de 250.112 a 16.384 entradas. Esto reduce proporcionalmente el tamano de la matriz de embeddings y de la capa de salida, que en modelos T5 representan una fraccion significativa de los parametros totales.

La mineria de tokens se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` para mantener la funcionalidad de denoising y fill-mask del modelo original. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas adicionales mas alla del propio proceso de trimming.

## Capacidades

- Generacion de texto en sueco mediante la interfaz text-to-text propia de T5.
- Relleno de mascaras (fill-mask) y tareas de denoising con tokens centinela `<extra_id_N>`.
- Tareas de comprension y generacion condicionada (resumen, traduccion dentro del par sueco, respuesta a preguntas) en la medida en que el modelo base las soporte.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al sueco: el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en sueco.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Procesamiento de texto en sueco con restricciones de memoria: el modelo ocupa aproximadamente 0,9 GB en el repositorio, frente a los varios GB del mT5-base original, lo que permite desplegarlo en entornos con RAM o VRAM limitadas.
- Relleno de mascaras y correccion de texto en sueco: la pipeline declarada es fill-mask, por lo que puede usarse para completar palabras o frases en aplicaciones de autocompletado o edicion.
- Generacion de resumenes o reescritura de documentos en sueco: al ser un modelo text-to-text, puede recibir un texto y devolver una version condensada o reformulada.
- Clasificacion y etiquetado de texto en sueco: mediante fine-tuning sobre la cabeza encoder, puede adaptarse a tareas de clasificacion con un coste computacional reducido.
- Traduccion dentro del ecosistema sueco (por ejemplo, normalizacion de variantes o reformulacion): util como componente en pipelines de preprocesamiento linguistico.
- Prototipado e investigacion en PLN sueco: su menor huella permite iterar rapidamente en experimentos de fine-tuning en GPU de consumo.
- Servicio de inferencia de bajo coste en produccion: al reducirse los parametros en un 61,64%, el throughput por GPU aumenta y el coste por peticion disminuye para cargas en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,9 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,45 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: transformers (libreria declarada), y en principio compatible con ONNX Runtime y llama.cpp si se convierte a GGUF, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-swe-16384 | 223.395.072 | 16.384 | no disponible | sv | Apache 2.0 |
| google/mt5-base | 582.401.280 | 250.112 | no disponible | multilingue (101 idiomas) | Apache 2.0 |
| google/mt5-small | 300.000.000 (aprox.) | 250.112 | no disponible | multilingue | Apache 2.0 |

El modelo podado ofrece un 61,64% menos de parametros que mT5-base a costa de perder cobertura multilingue. Frente a mT5-small, tiene menos parametros pero un vocabulario mucho mas reducido y especializado en sueco.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del sueco puede degradarse significativamente porque se eliminaron tokens no frecuentes en sueco del vocabulario.
- Riesgo de alucinacion inherente a los modelos generativos T5; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base google/mt5-base.
- El modelo tiene muy pocas descargas (17) y ningun like, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No se han publicado benchmarks que confirmen que el rendimiento en sueco sea equivalente al del modelo original, pese a la afirmacion del autor.
- Al ser un modelo podado sin re-entrenamiento, puede presentar degradacion en tareas que dependan de tokens eliminados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-swe-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
