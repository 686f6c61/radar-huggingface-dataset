# alphaedge-ai/mt5-base-tgk-16384

## Resumen

mt5-base-tgk-16384 es una version recortada (trimmed) de google/mt5-base, el transformer encoder-decoder multilingue de Google presentado en el paper mT5 (arXiv:2010.11934). El modelo lo publica alphaedge-ai y esta optimizado especificamente para tayiko (codigo de idioma `tg`) mediante reduccion del vocabulario: pasa de 250.112 tokens a 16.384 tokens, lo que reduce el numero de parametros un 61,64% (de 582,4 M a 223,4 M) y el tamano del repositorio a 1,8 GB.

La tecnica de trimming elimina del vocabulario los tokens poco frecuentes en el idioma objetivo, conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. El resultado es un modelo mucho mas ligero en memoria que mantiene un comportamiento esperado similar al original en tayiko, pero que degrada su rendimiento en otros idiomas.

Es relevante para desarrolladores que necesitan desplegar tareas de generacion texto-a-texto o fill-mask en tayiko con recursos limitados, ya que reduce drasticamente el coste de inferencia y almacenamiento respecto al mT5-base completo, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder preentrenado con el objetivo span-corruption (mT5), disenado para tareas texto-a-texto. No se ha reentrenado desde cero; se trata de una version cuantizada/recortada del modelo base (`base_model_relation: quantized` en los metadatos), por lo que conserva los pesos del mT5-base original para los tokens que permanecen en el vocabulario.

El proceso de trimming se aplico usando el dataset lbourdois/fineweb-2-trimming, con 200.000 textos empleados para la mineria de frecuencias de tokens en tayiko. Se eliminaron los tokens del vocabulario original (250.112) que no son frecuentes en `tg`, reduciendo el vocabulario a 16.384 tokens (93,45% de reduccion). Se mantuvieron los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas mas alla del propio metodo de trimming.

## Capacidades

- Generacion de texto texto-a-texto (pipeline `text2text-generation` en los tags).
- Fill-mask (pipeline declarado en el Hub).
- Razonamiento y comprension en tayiko, heredados del preentrenamiento multilingue de mT5.
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera de `tg` se degrada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte de etiquetas think.

## Casos de uso

- Completado y relleno de texto en tayiko: el modelo puede usarse en tareas de fill-mask para autocompletar huecos en documentos y frases en tayiko, aprovechando el vocabulario reducido especializado en ese idioma.
- Generacion de texto en tayiko: para tareas texto-a-texto como resumen, parafraseo o generacion de respuestas en tayiko, con un coste de memoria muy inferior al mT5-base completo.
- Procesamiento de documentos en tayiko en entornos con recursos limitados: al pesar 1,8 GB y tener 223 M de parametros, puede desplegarse en servidores modestos o incluso en GPU consumer para tareas por lotes.
- Traduccion o transformacion de texto dentro de pipelines de NLP en tayiko: el formato encoder-decoder permite usar el modelo como base para fine-tuning en tareas especificas de `tg` (clasificacion, extraccion, generacion).
- Prototipado rapido de aplicaciones NLP para tayiko: el menor tamano acelera la iteracion y el ajuste fino en comparacion con el mT5-base original.
- Inferencia en produccion con presupuesto de memoria ajustado: la reduccion del 61,64% en parametros reduce la huella de memoria y el coste de almacenamiento del modelo en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 223 M de parametros en safetensors (1,8 GB de repo) se espera una huella de memoria del orden de 1-2 GB en FP32 y menos en cuantizacion, pero no hay datos oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido, aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers (biblioteca declarada), y potencialmente vLLM, llama.cpp, Ollama o TGI, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tgk-16384 | 223,4 M | no disponible | tg | apache-2.0 | Hugging Face |
| google/mt5-base | 582,4 M | no disponible | multilingue | apache-2.0 | Hugging Face |
| google/mt5-small | 300 M (aprox.) | no disponible | multilingue | apache-2.0 | Hugging Face |

El modelo recortado reduce parametros un 61,64% respecto a google/mt5-base y un 93,45% el vocabulario, a cambio de perder cobertura multilingue fuera de `tg`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de generacion de texto, existe riesgo inherente de generacion incorrecta.
- Limitaciones de contexto o idioma: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera de tayiko se degrada significativamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base google/mt5-base.
- Caveats para produccion: no se han publicado benchmarks ni datos de latencia; conviene validar el rendimiento en tareas reales antes de desplegar. El modelo tiene pocas descargas (17) y 0 likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tgk-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
