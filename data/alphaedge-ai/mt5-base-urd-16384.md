# alphaedge-ai/mt5-base-urd-16384

## Resumen

`alphaedge-ai/mt5-base-urd-16384` es una version recortada (trimmed) de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masiva y multilingue. El autor, alphaedge-ai, ha aplicado una reduccion del vocabulario del tokenizador original (250.112 tokens) hasta 16.384 tokens, seleccionados especificamente para el idioma urdu. El resultado es un modelo un 61,64 % mas pequeno en numero de parametros y con una huella de memoria mucho menor.

La tecnica de trimming elimina del vocabulario los tokens poco o nada frecuentes en el corpus objetivo, conservando los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` necesarios para las tareas de tipo span corruption propias de mT5. El modelo conserva la arquitectura y los pesos del modelo base, por lo que mantiene el pipeline de `fill-mask` y la generacion texto-a-texto, pero su rendimiento fuera del urdu se degrada de forma notable.

Es relevante para desarrolladores que despliegan modelos mT5 en entornos con restricciones de memoria o latencia y que solo necesitan un idioma concreto: reduce el tamano del embedding y de la capa de salida, que en mT5 dominan el coste de parametros, sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, texto-a-texto) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 250.112 del original) |
| Modelo base | google/mt5-base |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con mecanismos de atencion completos y preentrenamiento mediante span corruption (mT5, arXiv:2010.11934). No se ha reentrenado desde cero: el autor ha aplicado la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en reducir el vocabulario del tokenizador a los tokens mas frecuentes del idioma objetivo y recortar de forma coherente las matrices de embedding y de proyeccion de salida.

La seleccion del vocabulario se realizo minando 119.354 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservaron los 256 tokens de byte fallback y los 100 sentinel tokens `<extra_id_N>`, imprescindibles para las tareas de denoising de mT5. El resultado pasa de 582.401.280 a 223.395.072 parametros, una reduccion del 61,64 %, y de 250.112 a 16.384 tokens de vocabulario, una reduccion del 93,45 %.

No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni fine-tuning adicional tras el trimming.

## Capacidades

- Generacion de texto texto-a-texto en urdu (pipeline `text2text-generation`).
- Relleno de huecos enmascarados (pipeline `fill-mask`), compatible con el formato de span corruption de mT5.
- Tareas derivadas de mT5: resumen, traduccion, respuesta a preguntas y clasificacion, siempre que se formulen como texto-a-texto.
- Manejo de tokens sentinela `<extra_id_N>` para tareas de denoising.
- Byte fallback para caracteres fuera del vocabulario reducido.
- Capacidades multilingues limitadas al urdu; el rendimiento en otros idiomas se degrada por la eliminacion de tokens.
- Soporte de tool calling, agentes, vision y audio: no disponible.

## Casos de uso

- Relleno de huecos y prediccion de tokens en textos en urdu: el modelo mantiene la cabeza de `fill-mask` y puede usarse para autocompletado o correccion de texto en aplicaciones editoriales en urdu con un coste de memoria muy inferior al de mT5-base.
- Clasificacion de texto en urdu mediante formulacion texto-a-texto: se puede convertir una tarea de clasificacion en una tarea de generacion (por ejemplo, "etiqueta: ...") aprovechando la ventana encoder-decoder del modelo.
- Resumen de documentos en urdu: al conservar la arquitectura mT5, el modelo puede generar resumenes condicionados con el prefijo adecuado, con un despliegue mas ligero que el modelo original.
- Traduccion urdu-ingles en pipelines ligeros: aunque el vocabulario se ha recortado, los tokens latinos basicos permanecen via byte fallback, por lo que es viable para traduccion de frases cortas en entornos con poca VRAM.
- Generacion aumentada por recuperacion (RAG) en urdu: el modelo puede usarse como generador de respuestas condicionadas a contexto recuperado, con un coste de inferencia reducido respecto a mT5-base.
- Prototipado e investigacion en PLN para urdu: al ser un modelo pequeno (223 M de parametros) y con licencia Apache 2.0, es adecuado para experimentos academicos y fine-tuning rapido en GPU consumer.
- Despliegue en entornos edge o con CPU: la reduccion del 61,64 % de parametros facilita la inferencia en dispositivos con recursos limitados, siempre que el dominio sea exclusivamente urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (223 M de parametros), mas overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,25 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPU de datacenter como A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria nativa del repo), `text-generation-inference` (TGI) para servir el pipeline texto-a-texto, y `vLLM` si se convierte a un formato compatible; no se documentan variantes GGUF para `llama.cpp` ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-urd-16384 | 223 M | 16.384 | no disponible | urdu | Apache 2.0 |
| google/mt5-base | 582 M | 250.112 | no disponible | multilingue (101 idiomas) | Apache 2.0 |
| google/mt5-small | 300 M | 250.112 | no disponible | multilingue (101 idiomas) | Apache 2.0 |
| google/mt5-base (trimmed a otro idioma) | variable | 16.384 | no disponible | idioma objetivo | Apache 2.0 |

La ventaja principal frente a `google/mt5-base` es el menor tamano (61,64 % menos parametros) y la menor huella de memoria, a cambio de perder cobertura multilingue. Frente a `google/mt5-small`, el modelo trimmed tiene menos parametros (223 M frente a 300 M) pero conserva la profundidad y anchura del base, lo que puede traducirse en mejor calidad en urdu a igualdad de recursos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del urdu se degrada de forma significativa, ya que se han eliminado los tokens no frecuentes en el corpus de urdu.
- No se han publicado benchmarks que validen la calidad del modelo trimmed frente al original en tareas de urdu; el autor afirma que "deberia comportarse de forma similar" pero no lo cuantifica.
- Riesgo de alucinacion inherente a los modelos generativos de texto, agravado por la falta de evaluacion publicada.
- La longitud de contexto no esta documentada en la model card; no se debe asumir la ventana de 512 tokens de mT5 sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/mt5-base` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene solo 10 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy poco validado por la comunidad.
- El pipeline declarado es `fill-mask`, aunque la arquitectura mT5 es texto-a-texto; conviene verificar la compatibilidad del pipeline antes de integrarlo en produccion.
- No se ofrecen variantes cuantizadas (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en herramientas como `llama.cpp` u Ollama sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-urd-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
