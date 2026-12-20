# klanonai/KIA-1

## Resumen

KIA-1 es un modelo de generacion de texto de 3.085.938.688 parametros desarrollado por klanonai, obtenido mediante ajuste fino (fine-tuning) del modelo base unsloth/Qwen2.5-3B-Instruct-bnb-4bit. Se trata, por tanto, de una variante derivada de la familia Qwen2.5-3B-Instruct de Alibaba, adaptada por el autor con la libreria Unsloth y TRL de Hugging Face para acelerar el entrenamiento.

El modelo se publica en el Hub de Hugging Face bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. Su relevancia es limitada: se trata de un fine-tuning comunitario con cero descargas y un solo like en el momento de la consulta, sin datos publicados sobre el dataset de entrenamiento ni sobre mejoras de rendimiento respecto al modelo base.

La informacion disponible es escasa: la model card no detalla el proceso de entrenamiento, los datos utilizados, ni resultados de evaluacion. La ficha se completa con los metadatos del Hub y las caracteristicas conocidas del modelo base Qwen2.5-3B-Instruct, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el modelo base se distribuye en bnb-4bit; el repo ocupa 6,2 GB) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

KIA-1 hereda la arquitectura Qwen2 del modelo base Qwen2.5-3B-Instruct: un transformer decoder-only denso con mecanismos de atencion estandar, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base emplea Grouped Query Attention (GQA) y fue preentrenado por Alibaba con un corpus de gran escala, seguido de ajuste supervisado y optimizacion por preferencias.

El fine-tuning de KIA-1 se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card, lo que permite entrenamientos aproximadamente 2 veces mas rapidos y con menor consumo de memoria que el fine-tuning convencional. El modelo base utilizado para el ajuste es la version cuantizada en 4 bits de bitsandbytes (unsloth/Qwen2.5-3B-Instruct-bnb-4bit). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la tecnica de ajuste (LoRA, QLoRA o ajuste completo) ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, limitado por el tamano de 3B parametros.
- Generacion de codigo y matematicas basicas, con capacidades propias de la familia Qwen2.5.
- Soporte de tool calling y function calling: el modelo base Qwen2.5-3B-Instruct lo soporta de forma nativa; no se ha verificado que el fine-tuning lo preserve.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multilingues limitadas: los metadatos del Hub indican unicamente ingles, aunque el modelo base Qwen2.5 soporta mas de 29 idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno con un contexto amplio (hasta 32.768 tokens en el modelo base), adecuado para experimentos de bajo coste en una unica GPU consumer.
- Generacion de codigo en entornos de desarrollo: al derivar de Qwen2.5-3B-Instruct, puede completar funciones y explicar codigo; su tamano permite ejecutarlo en local para autocompletado y revision en editores.
- Clasificacion y extraccion de informacion: tareas de etiquetado de texto, resumen y extraccion estructurada en pipelines de procesamiento de documentos en ingles.
- Educacion y tutoria automatizada: generacion de explicaciones paso a paso para preguntas de matematicas y ciencias de nivel medio, con despliegue en hardware modesto.
- Evaluacion de tecnicas de fine-tuning: al estar entrenado con Unsloth y TRL sobre un modelo cuantizado en 4 bits, sirve como referencia practica para reproducir el flujo de ajuste en un caso real.
- Generacion de datos sinteticos: produccion de pares pregunta-respuesta o ejemplos de entrenamiento en ingles para modelos mayores, aprovechando su bajo coste de inferencia.
- Integracion en aplicaciones edge: con 3.085 millones de parametros, puede desplegarse en portatiles o dispositivos con GPU integrada mediante llama.cpp u Ollama si se generan pesos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para los pesos, mas overhead de activaciones y cache KV (en torno a 7-8 GB en total).
- VRAM estimada en cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 2-2,5 GB de pesos, con un total de 3-4 GB.
- GPU recomendadas: NVIDIA A100 40 GB, H100 o L40S para despliegue en produccion con vLLM o TGI; una RTX 3090, RTX 4090 o RTX 4070 Ti (12-24 GB) es suficiente para inferencia en FP16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion 4 bits, y en tarjetas de 12-16 GB en FP16.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, text-generation-inference (TGI) y transformers con bitsandbytes para cuantizacion en carga.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KIA-1 (klanonai) | 3,09 B | No disponible en la card (32.768 en el base) | Apache 2.0 | Hugging Face (repo comunitario, 0 descargas) |
| Qwen2.5-3B-Instruct (Alibaba) | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct (Meta) | 3,21 B | 128.000 tokens | Licencia comunitaria Llama 3.2 | Hugging Face, ampliamente usado |
| Phi-3.5-mini (Microsoft) | 3,8 B | 128.000 tokens | MIT | Hugging Face, ampliamente usado |

KIA-1 no aporta mejoras documentadas frente a su modelo base Qwen2.5-3B-Instruct, por lo que este ultimo es la alternativa natural y mas contrastada. Llama 3.2 3B y Phi-3.5-mini ofrecen contextos mas largos y mayor adopcion en la comunidad.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de 3B parametros, puede generar afirmaciones incorrectas con aparente seguridad, especialmente en tareas de conocimiento factual.
- Idiomas: los metadatos del Hub indican solo ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior al del modelo base.
- Sesgos: no se ha publicado ninguna evaluacion de sesgos; el modelo hereda los del corpus de entrenamiento de Qwen2.5.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indiquen los cambios.
- Caveat de produccion: el modelo tiene 0 descargas y 1 like, sin benchmarks publicados ni documentacion del dataset de entrenamiento; no se recomienda su uso en produccion sin evaluacion propia frente al modelo base.
- La model card es una plantilla generada automaticamente por Unsloth; no contiene informacion sobre hiperparametros, datos ni evaluacion.
- El contexto maximo efectivo del fine-tuning no esta documentado; el limite de 32.768 tokens corresponde al modelo base, no necesariamente a esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klanonai/KIA-1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentacion de Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
