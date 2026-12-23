# alphaedge-ai/mbart-large-50-xho-16384

## Resumen

`alphaedge-ai/mbart-large-50-xho-16384` es una version reducida mediante la tecnica de *trimming* de vocabulario del modelo `facebook/mbart-large-50`, especializada para el idioma xhosa (codigo `xh`). El autor, alphaedge-ai, parte del checkpoint multilingue original de Meta y recorta su vocabulario de 250.054 a 16.384 tokens, lo que reduce el numero de parametros de 611.129.542 a 371.617.792 (un 39,19 % menos) y el peso del repositorio a 1,5 GB.

La arquitectura subyacente es un transformer encoder-decoder de tipo seq2seq (mBART), orientado a tareas de generacion texto-a-texto como traduccion, resumen o parafraseo. La motivacion practica es clara: en despliegues centrados en una sola lengua, mantener un vocabulario de 250.000 tokens encarece la matriz de embeddings, la capa de salida y la memoria necesaria, sin aportar cobertura util. Al conservar solo los tokens relevantes para xhosa, el modelo mantiene el comportamiento esperado del original en ese idioma con una huella de memoria sensiblemente menor.

Es relevante ahora porque ejemplifica una tendencia de optimizacion de modelos abiertos (trimming de vocabulario, cuantizacion, destilacion) que permite reutilizar checkpoints multilingues grandes en entornos con recursos limitados y para idiomas de bajos recursos como el xhosa. La licencia MIT y el formato safetensors lo hacen directamente utilizable en pipelines de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, seq2seq) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como `quantized` en los metadatos del Hub) |
| Idiomas soportados | xh (xhosa); se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>` |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 250.054 del original) |
| Tamano del repositorio | 1,5 GB |
| Modelo base | facebook/mbart-large-50 |
| Dataset de minado | lbourdois/fineweb-2-trimming (99.567 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder entrenado originalmente por Meta con preentrenamiento multilingue y ajuste fino supervisado para traduccion entre 50 idiomas (paper arXiv:2008.00401). No se ha entrenado desde cero; el proceso aplicado es de *trimming* de vocabulario, una tecnica que elimina del tokenizador y de las matrices de embeddings y de salida aquellos tokens poco frecuentes en el idioma objetivo, conservando la estructura del resto de capas.

El minado de tokens se realizo sobre 99.567 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando el vocabulario hasta los 16.384 tokens finales. Se mantienen los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, con el formato de tokenizador original `[lang_code] X [eos]`. No se documentan en la informacion disponible detalles sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas mas alla del propio recorte de vocabulario.

## Capacidades

- Generacion de texto texto-a-texto (seq2seq) mediante `transformers` (`AutoModel`, `AutoTokenizer`).
- Traduccion y tareas de generacion condicionada en xhosa, usando los codigos de idioma de mBART-50.
- Soporte de los 52 codigos de idioma del tokenizador original, aunque el rendimiento fuera de xhosa puede degradarse por la eliminacion de tokens.
- Uso del token `<mask>` para tareas de denoising o relleno, segun el formato original de mBART.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: limitadas en la practica al idioma objetivo (xh); el autor advierte que otros idiomas pueden no funcionar bien.

## Casos de uso

- Traduccion automatica xhosa-ingles (y viceversa): el modelo conserva los codigos de idioma de mBART-50 y el formato `[lang_code] X [eos]`, por lo que puede usarse como traductor seq2seq en produccion con una huella de memoria un 39 % menor que el original.
- Generacion de texto en xhosa para contenidos locales: redaccion asistida y resumen de documentos en xhosa en entornos con GPU de gama media, aprovechando el menor tamano del checkpoint.
- Fine-tuning especifico para xhosa: al tener un vocabulario de 16.384 tokens, el ajuste fino sobre corpus xhosa requiere menos memoria y converge con matrices de embeddings y salida mas pequenas.
- Despliegue en entornos con recursos limitados: el modelo cabe en GPUs de consumo y en CPU con cuantizacion, lo que facilita servir traduccion o generacion en infraestructura local.
- Investigacion en idiomas de bajos recursos: sirve como punto de partida para experimentos de trimming, comparando el rendimiento frente al mBART-50 completo en tareas xhosa.
- Pipelines de preprocesado y aumento de datos: generacion de parafrasis o traducciones sinteticas en xhosa para alimentar otros modelos o datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos (371,6 M de parametros), mas overhead de activaciones; en fp16/bf16 alrededor de 0,75 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias pero funcionan sin problema.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1660, RTX 3060 o superiores; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), y potencialmente `llama.cpp`/`Ollama` si se convierte a GGUF, aunque no se documenta soporte nativo; vLLM y TGI no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-xho-16384 | 371,6 M | 16.384 | xh (52 codigos conservados) | MIT | no disponible |
| facebook/mbart-large-50 | 611,1 M | 250.054 | 50 idiomas | MIT | no disponible |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | no disponible |

El modelo trimmed reduce un 39,19 % los parametros y un 93,45 % el vocabulario respecto al mBART-50 original, a costa de perder cobertura en idiomas distintos del xhosa. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en xhosa; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte el propio autor.
- Riesgo de alucinacion inherente a los modelos seq2seq generativos; no se documentan evaluaciones de fidelidad.
- No se dispone de datos sobre longitud de contexto maxima ni sobre sesgos conocidos.
- Aunque la licencia es MIT, el modelo deriva de `facebook/mbart-large-50` (tambien MIT), por lo que conviene verificar condiciones de uso comercial en el modelo base.
- El modelo no ha sido evaluado en benchmarks publicados; su calidad en produccion debe validarse empiricamente antes de desplegarlo.
- El pipeline no esta declarado en el Hub (`pipeline: no disponible`), lo que puede afectar a la integracion automatica en algunas herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-xho-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
