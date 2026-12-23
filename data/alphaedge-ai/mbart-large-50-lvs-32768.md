# alphaedge-ai/mbart-large-50-lvs-32768

## Resumen

`alphaedge-ai/mbart-large-50-lvs-32768` es una version podada (trimmed) de `facebook/mbart-large-50` especializada en leton (codigo de idioma `lvs`). El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face: reducir el vocabulario del tokenizador original de 250.054 a 32.768 tokens seleccionando los mas frecuentes en un corpus de leton, y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida. El resultado es un modelo un 36,44 % mas pequeno (388.411.392 parametros frente a 611.129.542) con el mismo comportamiento esperado para leton y una huella de memoria notablemente inferior.

La arquitectura subyacente es la de mBART-50, un transformer encoder-decoder seq2seq preentrenado de forma multilingue con denoising y afinado para traduccion entre 50 idiomas. Al conservarse los 52 codigos de idioma originales y el token `<mask>`, el modelo mantiene el formato de tokenizador `[lang_code] X [eos]` y sigue siendo compatible con los flujos de trabajo de `transformers` para generacion texto-a-texto.

Su relevancia practica es acotada pero clara: para despliegues en leton, reduce el coste de memoria y de computo de inferencia sin reentrenar, y sirve como ejemplo reproducible de la metodologia de trimming aplicada a un modelo seq2seq grande. La licencia MIT y el formato safetensors facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via llama.cpp/GGUF no documentada) |
| Idiomas soportados | leton (`lvs`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 250.054 del original) |
| Tamano del repositorio | 3,5 GB |
| Modelo base | facebook/mbart-large-50 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50: un transformer encoder-decoder con atencion completa, preentrenado con objetivos de denoising multilingue y afinado para traduccion entre 50 idiomas (paper arXiv:2008.00401). No se ha realizado ningun reentrenamiento de los pesos; la unica modificacion es estructural sobre el vocabulario.

El proceso de trimming consistio en muestrear 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en leton, calcular las frecuencias de tokens con el tokenizador original y retener los 32.768 tokens mas frecuentes junto con los 52 codigos de idioma y el token `<mask>`. A continuacion se recortaron las filas de la matriz de embeddings de entrada y de la capa de proyeccion de salida, lo que explica la reduccion del 86,90 % del vocabulario y del 36,44 % de parametros. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni ajuste con RLHF/DPO.

## Capacidades

- Generacion de texto condicionada por codigo de idioma (formato `[lang_code] X [eos]`).
- Traduccion y transformacion texto-a-texto, tarea para la que mBART-50 fue afinado.
- Denoising y reconstruccion de texto con el token `<mask>`.
- Soporte de los 52 codigos de idioma de mBART-50 a nivel de tokenizador, aunque el rendimiento fuera del leton puede degradarse por la poda del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue nominal (52 idiomas), con calidad esperada concentrada en leton.

## Casos de uso

- Traduccion leton-espanol o leton-ingles en pipelines de contenido: el modelo conserva el formato seq2seq de mBART-50 y puede invocarse con el codigo `lvs` como idioma fuente o destino, con una huella de memoria un 36 % menor que el modelo original.
- Normalizacion y reescritura de texto en leton: tareas de texto-a-texto como correccion, parafraseo o resumen pueden abordarse con el mismo pipeline de generacion condicionada.
- Denoising de corpus letones: el token `<mask>` permite reconstruir fragmentos ocultos en tareas de limpieza o aumento de datos.
- Despliegue en entornos con VRAM limitada: al reducir el vocabulario a 32.768 tokens, la capa de embeddings y la proyeccion de salida ocupan mucho menos, lo que facilita servir el modelo en GPUs consumer o en CPU.
- Investigacion sobre trimming: sirve como referencia reproducible de la metodologia aplicada a un modelo seq2seq, con dataset y estadisticas publicadas.
- Prototipado de sistemas de traduccion para leton en entornos academicos o de bajo presupuesto, gracias a la licencia MIT y al formato safetensors compatible con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y la reduccion porcentual, sin metricas de calidad como BLEU, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo de pesos (388,4 M parametros), mas activaciones y cache de atencion; en fp16/bf16 alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16; RTX 3060, RTX 4090, A100 o H100 son sobradas para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), y potencialmente ONNX o cuantizacion posterior a GGUF mediante herramientas externas, aunque no se documenta soporte nativo para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-lvs-32768 | 388,4 M | 32.768 | no disponible (original 1024) | MIT | Version podada para leton |
| facebook/mbart-large-50 | 611,1 M | 250.054 | 1024 | MIT | Modelo base original, 50 idiomas |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | 250.054 | 1024 | MIT | Version afinada para traduccion multilingue |
| Helsinki-NLP/opus-mt-lv-es (referencia) | no disponible | no disponible | no disponible | no disponible | Modelo de traduccion especifico leton-espanol, no verificado en esta busqueda |

La comparativa se limita al modelo base y a variantes conocidas de mBART-50; no se dispone de datos verificados de alternativas especificas para leton en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en leton; el rendimiento en otros idiomas puede degradarse notablemente aunque los codigos de idioma se conserven.
- No se han publicado benchmarks que confirmen que la calidad en leton se mantiene respecto al modelo original; la afirmacion de la model card es cualitativa.
- Riesgo de alucinacion inherente a los modelos seq2seq de generacion de texto; no se documenta mitigacion especifica.
- La longitud de contexto no se explicita en la model card; se asume la del modelo base (1024 tokens), pero no esta confirmada.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y del dataset de mineria.
- El modelo tiene muy pocas descargas (19) y ningun like, lo que sugiere poca validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes; no es adecuado para flujos conversacionales complejos sin desarrollo adicional.
- El pipeline no esta declarado en los metadatos del Hub, por lo que la integracion debe hacerse manualmente con `AutoModel` y `AutoTokenizer`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-lvs-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
