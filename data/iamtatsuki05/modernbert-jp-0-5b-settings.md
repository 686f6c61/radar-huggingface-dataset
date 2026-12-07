# iamtatsuki05/ModernBERT-JP-0.5B-settings

## Resumen

ModernBERT-JP-0.5B-settings es un repositorio de configuracion, sin pesos entrenados, publicado por iamtatsuki05. Define una arquitectura ModernBERT a escala de 0,5 mil millones de parametros, alineada con el modelo sarashina2.2-0.5b de SB Intuitions, y reutiliza su tokenizer SentencePiece con un vocabulario de 102.400 entradas. Su proposito es servir como plantilla para instanciar el modelo iamtatsuki05/ModernBERT-JP-0.5B-init, que se inicializa aleatoriamente a partir de esta configuracion.

El modelo emplea la arquitectura ModernBERT, un transformer encoder con codificacion posicional rotatoria (RoPE), atencion con soporte para FlashAttention y una longitud maxima de secuencia de 8.192 tokens. La dimension de embedding es de 1.280. Esta pensado exclusivamente para japones y para la tarea de masked language modeling (fill-mask), dentro del proyecto MIREI, orientado al analisis comparativo de arquitecturas encoder y decoder para embeddings de frases.

Es relevante ahora porque el repositorio acompana a una publicacion academica (arXiv 2611.41554) sobre que hace fuertes a los embeddings de frases basados en decoder, y proporciona una configuracion reproducible para experimentar con encoders ModernBERT de escala 0,5B en japones. Al no contener pesos, no es utilizable para inferencia directa: su valor es como especificacion tecnica y punto de partida para entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | aproximadamente 0,5B (escala de sarashina2.2-0.5b; el numero exacto depende de la inicializacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (repositorio de configuracion sin pesos) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio no contiene pesos (solo configuracion) |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder transformer con mejoras sobre BERT clasico: codificacion posicional RoPE, atencion compatible con FlashAttention 2 y soporte para secuencias largas de hasta 8.192 tokens. La dimension de embedding es 1.280 y el tokenizer es SentencePiece con vocabulario de 102.400 tokens, heredado de sarashina2.2-0.5b. El pipeline declarado es fill-mask, es decir, masked language modeling.

Este repositorio concreto no contiene pesos ni ha sido entrenado: la model card indica explicitamente que es una configuracion y que los pesos se inicializan de forma aleatoria. Se usa para crear iamtatsuki05/ModernBERT-JP-0.5B-init. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de representaciones contextuales de texto japones mediante masked language modeling (prediccion de tokens enmascarados).
- Produccion de embeddings de frases y tokens, en el marco del proyecto MIREI sobre embeddings encoder frente a decoder.
- Procesamiento de secuencias largas de hasta 8.192 tokens gracias a RoPE y FlashAttention.
- Manejo de un vocabulario amplio de 102.400 entradas para japones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al japones.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en embeddings de frases: servir como configuracion base para entrenar un encoder ModernBERT en japones y comparar su rendimiento frente a arquitecturas decoder en tareas de similitud semantica, en linea con el paper asociado.
- Reproducibilidad experimental: permite instanciar exactamente la misma arquitectura que ModernBERT-JP-0.5B-init para replicar resultados o auditar hiperparametros.
- Clasificacion de texto japones: tras el entrenamiento, el encoder puede ajustarse para tareas de clasificacion (sentimiento, topicos) con secuencias largas de hasta 8.192 tokens.
- Busqueda semantica y recuperacion: los embeddings derivados pueden alimentar indices vectoriales para busqueda en corpus japoneses extensos.
- Extraccion de caracteristicas para pipelines NLP: usar las representaciones del encoder como entrada a modelos posteriores en tareas de etiquetado o reranking.
- Desarrollo de tokenizers y vocabularios: el repositorio documenta la integracion del tokenizer de sarashina2.2 con ModernBERT, util para quien disene modelos japoneses con arquitecturas encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que el repositorio no contiene pesos. Para un modelo de aproximadamente 0,5B parametros en fp16 se requeririan del orden de 1-2 GB de VRAM, pero este dato no procede de la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende de la inicializacion y del entrenamiento posterior).
- Opciones de despliegue: la model card indica transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0 y flash-attn>=2.7.3. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-JP-0.5B-settings | ~0,5B | 8.192 | fill-mask (configuracion) | MIT | Hugging Face (sin pesos) |
| sbintuitions/sarashina2.2-0.5b | ~0,5B | no disponible | generacion de texto | no disponible en la informacion | Hugging Face |
| iamtatsuki05/ModernBERT-JP-0.5B-init | ~0,5B | 8.192 | fill-mask (inicializado) | MIT | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es utilizable para inferencia ni para produccion tal cual.
- Los pesos que se generan a partir de esta configuracion son aleatorios; cualquier uso requiere entrenamiento previo.
- Idiomas: solo japones.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica a un repositorio de configuracion sin pesos; en un modelo entrenado a partir de el, el riesgo dependeria de los datos de entrenamiento, no documentados.
- Restricciones de licencia: MIT permite uso comercial, pero debe verificarse la licencia del tokenizer de sarashina2.2 reutilizado.
- Caveat para produccion: al ser una configuracion de investigacion, no hay garantias de estabilidad ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-0.5B-settings
- Modelo inicializado: https://huggingface.co/iamtatsuki05/ModernBERT-JP-0.5B-init
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Modelo de referencia sarashina2.2-0.5b: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
