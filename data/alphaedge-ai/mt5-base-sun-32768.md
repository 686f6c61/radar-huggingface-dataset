# alphaedge-ai/mt5-base-sun-32768

## Resumen

mt5-base-sun-32768 es una version podada (trimmed) del modelo google/mt5-base, desarrollada por alphaedge-ai, especializada en el idioma sundanes (codigo ISO 639-1: su). El proceso de trimming reduce el vocabulario original de 250.112 a 32.768 tokens, eliminando los tokens poco frecuentes en sundanes y conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. El resultado es un modelo un 57,32% mas pequeno en numero de parametros (248,5 millones frente a 582,4 millones) y con una huella de memoria notablemente inferior.

La relevancia de este modelo radica en que demuestra una tecnica practica para adaptar modelos multilingues masivos a idiomas de bajos recursos sin necesidad de reentrenamiento completo. Al reducir el vocabulario un 86,90%, se disminuye el coste computacional y de almacenamiento, manteniendo un rendimiento esperado similar al modelo original para el idioma objetivo. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para tareas de generacion texto-a-texto y fill-mask en sundanes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Sundanes (su) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Massively Multilingual Text-to-Text Transformer), un transformer encoder-decoder preentrenado de forma masiva y multilingue por Google Research, descrito en el paper arXiv:2010.11934. Sobre esa base, alphaedge-ai aplica la tecnica de trimming documentada en el blog de Hugging Face: se mina un corpus de 102.316 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en sundanes y se recorta el vocabulario a 32.768 entradas. El vocabulario resultante conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para el funcionamiento del esquema span-corruption de mT5.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de trimming no implica reentrenamiento de los pesos del transformer: se eliminan filas y columnas de la matriz de embeddings y de la capa de salida correspondientes a los tokens descartados, por lo que los pesos restantes conservan el conocimiento adquirido durante el preentrenamiento original de mT5. La reduccion de parametros es del 57,32% y la del vocabulario del 86,90%.

## Capacidades

- Generacion de texto texto-a-texto en sundanes (pipeline text2text-generation).
- Relleno de mascaras (fill-mask) mediante el esquema de span-corruption de mT5 con tokens centinela `<extra_id_N>`.
- Capacidades multilingues limitadas: el modelo esta optimizado exclusivamente para sundanes y puede degradarse en otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion automatica sundanes-castellano o sundanes-ingles: el modelo puede utilizarse como componente texto-a-texto en pipelines de traduccion, aprovechando su vocabulario reducido y su menor huella de memoria para despliegues en entornos con recursos limitados.
- Generacion de resumenes en sundanes: para resumir articulos de noticias o documentos en sundanes, el modelo puede fine-tunearse con pares documento-resumen y beneficiarse de la reduccion de parametros para un ajuste mas rapido.
- Relleno de texto (fill-mask) para correccion ortografica o autocompletado: el pipeline fill-mask permite predecir tokens enmascarados en frases en sundanes, util para herramientas de escritura asistida.
- Clasificacion de texto mediante fine-tuning: aunque el modelo es generativo, puede adaptarse para tareas de clasificacion (sentimiento, topicos) en sundanes con un coste de entrenamiento menor que el modelo original.
- Sistemas de preguntas y respuestas en sundanes: fine-tuning sobre datasets de QA en sundanes para construir asistentes de consulta en dominios especificos (educacion, salud publica).
- Investigacion en PLN para idiomas de bajos recursos: el modelo sirve como punto de partida para experimentos de adaptacion de modelos multilingues a idiomas con pocos datos, comparando el impacto del trimming frente al modelo completo.
- Despliegue en dispositivos con memoria limitada: gracias a sus 248,5 millones de parametros, puede ejecutarse en GPUs consumer o incluso en CPU con cuantizacion, algo inviable con el mT5-base original de 582 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (248,5 millones de parametros x 4 bytes).
- VRAM estimada en FP16/BF16: aproximadamente 500 MB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 250 MB; en 4 bits, aproximadamente 125 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien cabe en GPUs consumer de gama baja (GTX 1650, RTX 3050).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sun-32768 | 248,5 M | No disponible | Sundanes | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-large | 1,2 B | No disponible | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |

El modelo comparado mas directo es google/mt5-base, del que deriva: es un 57,32% mas pequeno y esta especializado en sundanes, pero pierde cobertura multilingue. Frente a mt5-small (300 M), el modelo podado es ligeramente mas pequeno y esta optimizado para un solo idioma. Frente a mt5-large (1,2 B), la diferencia de tamano es de casi 5x a favor del modelo podado.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de mT5, el modelo puede heredar sesgos presentes en los datos de preentrenamiento originales; no se han documentado analisis especificos de sesgo para esta version podada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto plausible pero incorrecto, especialmente en tareas de generacion abierta o con contextos ambiguos.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para sundanes; su rendimiento en otros idiomas puede ser deficiente porque los tokens de esos idiomas fueron eliminados del vocabulario. La longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, siempre que se incluya el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: el modelo tiene solo 9 descargas y 1 like en Hugging Face, lo que indica una validacion limitada por parte de la comunidad. No se han publicado benchmarks que confirmen el rendimiento esperado. El pipeline declarado es fill-mask, aunque la arquitectura mT5 es texto-a-texto; conviene verificar la compatibilidad con la tarea concreta antes de desplegarlo. El proceso de trimming puede degradar tareas que dependan de tokens poco frecuentes en el corpus de minado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sun-32768
- Modelo base google/mt5-base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5 (arXiv:2010.11934): https://arxiv.org/abs/2010.11934
