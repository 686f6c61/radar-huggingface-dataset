# alphaedge-ai/mmBERT-small-asm-32768

## Resumen

mmBERT-small-asm-32768 es una version recortada (trimmed) del modelo encoder multilingue jhu-clsp/mmBERT-small, especializada en idioma assames (codigo ISO `as`). El autor del recorte es alphaedge-ai y el modelo base fue desarrollado por el grupo JHU-CLSP. El modelo mantiene la arquitectura ModernBERT del original pero reduce el vocabulario de 256.000 a 32.768 tokens, lo que se traduce en una reduccion del 87,20% en el tamano del vocabulario y del 61,01% en el numero total de parametros (de 140.493.696 a 54.772.608).

La relevancia de esta version radica en su menor huella de memoria (repo de 0,2 GB) y en su adecuacion para tareas de extraccion de caracteristicas y fill-mask en assames, con un pipeline de `feature-extraction` y `fill-mask`. El recorte se realizo mediante la tecnica de trimming documentada por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del idioma objetivo. Al eliminar tokens de otros idiomas, el modelo pierde cobertura multilingue y queda optimizado unicamente para assames.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizado por relacion `quantized`) |
| Idiomas soportados | assames (`as`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer disenado para tareas de comprension y extraccion de representaciones, con atencion de tipo moderno y soporte para secuencias largas (segun el paper arXiv:2509.06888 de mmBERT). No se dispone de detalles adicionales sobre el entrenamiento original en la informacion proporcionada.

El proceso de trimming consiste en reducir el vocabulario del tokenizer y, en consecuencia, las filas correspondientes de la matriz de embeddings y de la capa de salida. Para ello se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming y se conservaron los 32.768 tokens mas relevantes para assames. El resultado es un modelo con la misma arquitectura pero con una matriz de embeddings mucho menor, lo que reduce el consumo de memoria y el tamano en disco. No se indica si hubo reentrenamiento posterior al recorte ni datos sobre RLHF/DPO (no aplica a un encoder de este tipo).

## Capacidades

- Extraccion de caracteristicas (embeddings) para textos en assames.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Representaciones contextuales de secuencias, util para clasificacion, similitud semantica y recuperacion.
- Soporte de `transformers` mediante `AutoModel` y `AutoTokenizer`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- Capacidad multilingue muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del assames puede degradarse notablemente.

## Casos de uso

- Clasificacion de textos en assames: usar los embeddings del modelo como entrada para un clasificador ligero (por ejemplo, regresion logistica o una cabeza fine-tuned) en tareas de analisis de sentimiento o deteccion de temas, aprovechando su menor huella de memoria frente al modelo original.
- Busqueda semantica y recuperacion de informacion en assames: generar embeddings de documentos y consultas para un indice vectorial, con un coste de almacenamiento reducido gracias a los 54,7 M de parametros.
- Relleno de mascaras para asistencia de escritura: utilizar el pipeline `fill-mask` para sugerir palabras enmascaradas en textos en assames, util en correctores o herramientas de edicion.
- Sistemas de moderacion de contenido en assames: emplear el encoder como backbone para un modelo de clasificacion de toxicidad o spam, con despliegue en CPU o GPU de gama baja.
- Extraccion de rasgos para clustering de documentos: agrupar noticias o comentarios en assames mediante embeddings, con un modelo de 0,2 GB que cabe en entornos con recursos limitados.
- Integracion en pipelines de NLP de bajo coste: sustituir el modelo base multilingue por esta version recortada en servicios que solo procesan assames, reduciendo el uso de RAM y el tiempo de carga del modelo.
- Base para fine-tuning en tareas downstream: partir de este checkpoint para ajustar un clasificador o un modelo de NER en assames, con un coste de entrenamiento menor al del modelo original de 140 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 54,7 M de parametros en safetensors (aproximadamente 0,2 GB en disco), la inferencia en precision completa requiere del orden de 0,2-0,5 GB de memoria, dependiendo del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), y potencialmente `optimum` o `onnxruntime` para exportacion; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplica a un encoder de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-asm-32768 | 54.772.608 | no disponible | assames (`as`) | MIT | Version recortada del base, vocabulario de 32.768 tokens |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingue | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| jhu-clsp/mmBERT-base | no disponible | no disponible | multilingue | no disponible en la informacion | Variante de mayor tamano de la familia mmBERT (no confirmada en la informacion proporcionada) |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del assames puede degradarse significativamente.
- Al ser un encoder de tipo fill-mask/feature-extraction, no genera texto ni razona; no debe usarse como modelo conversacional.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir predicciones de mascara incorrectas en contextos ambiguos.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar en el modelo base antes de usarlo con secuencias largas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-small y del dataset de minado.
- El modelo tiene muy pocas descargas (24) y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; conviene evaluar su calidad en la tarea concreta antes de llevarlo a produccion.
- No se han publicado benchmarks que respalden el rendimiento del recorte frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-asm-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
