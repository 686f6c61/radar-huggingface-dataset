# ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep2

## Resumen

Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep2 es un ajuste fino (fine-tuning supervisado, SFT) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. El nombre del repositorio codifica la receta de entrenamiento empleada: tres epocas (3e), tasa de aprendizaje 5e-5, compilacion del grafo y dos epocas efectivas de entrenamiento (ep2). El prefijo "legal" indica que el ajuste esta orientado a tareas del dominio juridico, aunque la model card no documenta el corpus utilizado.

El modelo conserva la arquitectura multimodal del Qwen3.5-9B original (pipeline image-text-to-text, tag qwen3_5), con 9.653.104.368 parametros totales segun los pesos en safetensors y un tamano de repositorio de 19,3 GB. Esta pensado para generacion de texto y conversacion, y se ha entrenado con las librerias Unsloth y TRL de Hugging Face, lo que sugiere un flujo de trabajo de bajo coste computacional.

Su relevancia practica es limitada pero concreta: es un ejemplo de ajuste fino de dominio sobre un modelo de 9B con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. No obstante, la ausencia de benchmarks, de documentacion del dataset y de una model card detallada obliga a tratar sus capacidades como no verificadas hasta que se evalue de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un transformer de aproximadamente 9,65 mil millones de parametros con capacidad multimodal (image-text-to-text). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre si incorpora innovaciones como atencion lineal o decodificacion especulativa; la model card no las documenta.

El entrenamiento consistio en un ajuste fino supervisado (SFT) realizado con Unsloth y la libreria TRL de Hugging Face, segun declara el autor. Los hiperparametros inferibles del nombre del repositorio son tres epocas con tasa de aprendizaje 5e-5 y compilacion del modelo. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset juridico, ni si se aplicaron tecnicas de RLHF o DPO posteriores. Tampoco se indica el hardware utilizado ni si se congelaron capas o se entreno con LoRA fusionado.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text declarado en los metadatos), aunque no se documenta el ajuste de la torre visual.
- Especializacion declarada en dominio juridico (prefijo "legal" en el nombre), sin detalle del alcance ni del tipo de tareas juridicas cubiertas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; el comportamiento en otros idiomas no esta verificado.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en redaccion de documentos juridicos: el modelo puede generar borradores de clausulas o resumenes de contratos en ingles, aprovechando el ajuste SFT sobre el dominio legal; requiere revision por un profesional.
- Clasificacion y extraccion de entidades en textos legales: dado su tamano de 9B, puede desplegarse en una GPU unica para procesar lotes de documentos y extraer partes, fechas y obligaciones.
- Resumen de jurisprudencia y expedientes: el modelo puede condensar textos largos en ingles, aunque la longitud de contexto efectiva no esta documentada y debe validarse antes de usarla en produccion.
- Generacion de respuestas en un chatbot de consulta legal preliminar: util como primera capa de triaje en ingles, con derivacion obligatoria a un abogado.
- Traduccion y adaptacion de terminologia juridica: si el modelo conserva las capacidades multilingues del base, podria asistir en traduccion de contratos; debe evaluarse empiricamente porque la model card solo declara ingles.
- Base para investigacion en ajuste fino de dominio: sirve como referencia reproducible de un pipeline Unsloth + TRL sobre Qwen3.5-9B para experimentar con SFT juridico.
- Prototipado de sistemas RAG legales: el modelo puede integrarse como generador en un pipeline de recuperacion aumentada sobre una base documental juridica, con cuantizacion para reducir requisitos de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19-20 GB solo para los pesos, mas memoria para el contexto y el procesador de vision; en la practica se recomiendan 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 10-11 GB de VRAM; cuantizacion a 4 bits: en torno a 5-6 GB, aunque no se han publicado versiones GGUF oficiales en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia sin cuantizar; RTX 4090 (24 GB) para BF16 con contexto moderado o para cuantizaciones de 8 bits.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion a 4 bits, en GPUs de 8-12 GB como RTX 3060/4060 Ti o RTX 4070, siempre que se genere la cuantizacion manualmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep2 | 9,65B | no disponible | Apache 2.0 | Si (image-text-to-text) | Ajuste SFT juridico sin benchmarks publicados |
| unsloth/Qwen3.5-9B (modelo base) | 9,65B | no disponible | Apache 2.0 | Si | Modelo original sin ajuste de dominio |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (ampliable) | Apache 2.0 | No | Alternativa de tamano similar con benchmarks publicados |
| Llama 3.1 8B Instruct | 8,0B | 128.000 tokens | Llama 3.1 Community License | No | Requiere cumplir la politica de uso de Meta |

La comparativa con Qwen2.5-7B-Instruct y Llama 3.1 8B se ofrece como referencia de categoria (modelos densos de 7-9B); no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes: el rendimiento real en tareas juridicas es desconocido y no puede asumirse superior al del modelo base.
- La model card no documenta el dataset de entrenamiento, por lo que se desconoce la procedencia, licencia y calidad de los datos juridicos utilizados; existe riesgo de sesgos y de errores facticos.
- Riesgo elevado de alucinacion en materia legal: el modelo puede citar normativa, articulos o jurisprudencia inexistentes; nunca debe usarse como fuente de asesoramiento juridico sin verificacion humana.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y podria degradarse respecto al modelo base.
- Longitud de contexto no documentada: no se puede garantizar el procesamiento de documentos legales extensos sin evaluacion previa.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantias sobre el modelo; la responsabilidad legal del uso recae en el integrador.
- El ajuste SFT puede haber degradado capacidades generales del modelo base (olvido catastrofico); conviene comparar contra el base antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
