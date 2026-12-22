# alphaedge-ai/mt5-base-nno-32768

## Resumen

mt5-base-nno-32768 es una version podada (trimmed) de google/mt5-base, publicada por alphaedge-ai, cuyo vocabulario se ha reducido de 250.112 a 32.768 tokens para optimizar el modelo en noruego nynorsk (codigo de idioma `nn`). La reduccion del vocabulario elimina el 86,90 % de los tokens y rebaja el numero de parametros de 582.401.280 a 248.560.896, es decir, un 57,32 % menos de peso, lo que reduce de forma directa la huella de memoria y el tamano del repositorio (2,0 GB en safetensors).

El modelo conserva la arquitectura encoder-decoder de mT5 y la funcionalidad de text2text-generation, pero su uso previsto en la model card es fill-mask. Es relevante para despliegues en entornos con recursos limitados que trabajen exclusivamente con noruego nynorsk, ya que permite servir un modelo mT5 base con menos de la mitad de parametros del original manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar el vocabulario final. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | noruego nynorsk (`nn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder con atencion completa y preentrenamiento text-to-text sobre corpus multilingues masivos (ver paper arXiv:2010.11934). No se ha reentrenado desde cero; la unica modificacion es la reduccion del vocabulario de 250.112 a 32.768 tokens mediante trimming, un proceso que selecciona los tokens mas frecuentes en el idioma objetivo a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming y elimina el resto, incluidas las filas correspondientes de la matriz de embeddings y de la capa de salida.

Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, lo que mantiene la compatibilidad con las tareas de span corruption y fill-mask propias de mT5. No se dispone de informacion sobre fases adicionales de ajuste fino, RLHF o DPO en la model card.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en noruego nynorsk.
- Relleno de mascaras (fill-mask) mediante los tokens centinela `<extra_id_N>`.
- Modelado de lenguaje enmascarado y tareas de span corruption.
- Capacidad multilingue limitada: la model card advierte explicitamente de que el rendimiento puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en nynorsk.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Relleno de texto en noruego nynorsk: el modelo puede utilizarse como fill-mask para autocompletar frases o corregir huecos en textos en `nn`, aprovechando los tokens centinela `<extra_id_N>` que se han conservado.
- Normalizacion y limpieza de corpus en nynorsk: al ser un modelo text2text, puede emplearse en pipelines de preprocesamiento linguistico (correccion de erratas, reescritura de fragmentos) con un coste de memoria sensiblemente menor que el mT5 base completo.
- Servicio de inferencia en entornos con recursos limitados: con 248,5 M de parametros y pesos en safetensors de 2,0 GB, es adecuado para despliegues en una sola GPU consumer o incluso en CPU para cargas por lotes.
- Experimentos de investigacion sobre trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario en un modelo mT5, dado que el dataset de mineria y el metodo estan documentados.
- Generacion de variantes de texto para aumento de datos en nynorsk: el modelo puede producir reformulaciones de frases para ampliar datasets de entrenamiento de otros modelos especializados en `nn`.
- Prototipado de tareas seq2seq de bajo coste: para pruebas rapidas de resumen, parafraseo o traduccion interna dentro del mismo idioma, el modelo ofrece una alternativa ligera al mT5 base sin necesidad de infraestructura de gran escala.
- Integracion en pipelines de Hugging Face: al ser compatible con `AutoModel` y `AutoTokenizer` y estar marcado como `endpoints_compatible`, puede desplegarse directamente en Inference Endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" en el idioma objetivo, sin cifras concretas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (248,5 M de parametros x 4 bytes) y alrededor de 0,5 GB en fp16/bf16, sin contar el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad, por lo que no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (libreria nativa), Hugging Face Inference Endpoints (marcado como `endpoints_compatible`), y en general cualquier runtime que cargue safetensors de transformers; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-nno-32768 | 248.560.896 | 32.768 | nn | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo podado reduce un 57,32 % los parametros respecto a google/mt5-base a cambio de perder cobertura multilingue: solo esta optimizado para noruego nynorsk. Frente a google/mt5-small, la comparativa no puede completarse porque no se dispone de sus parametros ni de su vocabulario en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de mT5, hereda los sesgos de los datos de preentrenamiento originales.
- Riesgo de alucinacion: no se evalua en la informacion disponible; como modelo generativo text2text, existe riesgo de producir texto plausible pero incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. El rendimiento en idiomas distintos del noruego nynorsk puede degradarse gravemente porque se eliminaron tokens no frecuentes en `nn`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos.
- Caveats para produccion: el modelo tiene 14 descargas y 0 likes, sin benchmarks publicados, por lo que su calidad real no esta validada de forma independiente. La model card recomienda precaucion al usarlo fuera del idioma objetivo. La fecha de creacion (2026-03-10) y actualizacion (2026-12-22) indican un modelo reciente y poco contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-nno-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
