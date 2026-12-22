# alphaedge-ai/mt5-base-tha-16384

## Resumen

mt5-base-tha-16384 es una version recortada (trimmed) de google/mt5-base, publicada por alphaedge-ai, especializada en tailandes mediante reduccion del vocabulario del tokenizador de 250.112 a 16.384 tokens. El proceso elimina los tokens poco frecuentes en tailandes y conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` originales, lo que reduce el numero de parametros del modelo de 582.401.280 a 223.395.072 (un 61,64% menos) y el tamano del repositorio a 1,8 GB.

El modelo mantiene la arquitectura encoder-decoder de mT5 (transformer text-to-text preentrenado de forma masiva y multilingue) y esta pensado para tareas de generacion de texto y fill-mask en tailandes con una huella de memoria mucho menor que el modelo original. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita tailandes, ya que permite servir un modelo de la familia mT5 con menos de la mitad de los parametros del original.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder preentrenado con el objetivo de denoising span-corruption sobre datos multilingues masivos (paper arXiv:2010.11934). No se ha realizado un reentrenamiento completo: la adaptacion consiste en un recorte del vocabulario (trimming) que reduce el embedding y la capa de salida del modelo, manteniendo el resto de pesos del modelo base.

El vocabulario se selecciono minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes en tailandes, conservando ademas los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. El resultado es un vocabulario de 16.384 tokens (93,45% de reduccion respecto a los 250.112 originales). No se documenta si hubo ajuste fino posterior al recorte, ni datos sobre RLHF, DPO o composicion detallada del dataset de minado.

## Capacidades

- Generacion de texto en tailandes en formato text-to-text (encoder-decoder).
- Relleno de mascaras (fill-mask) en tailandes, tarea declarada en el pipeline del Hub.
- Tareas derivadas de mT5: traduccion, resumen, respuesta a preguntas y clasificacion mediante prompts text-to-text, siempre que se formulen en tailandes.
- Soporte de tokens centinela `<extra_id_N>` para tareas de denoising y span-corruption.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada: el autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron los tokens poco usados en tailandes.

## Casos de uso

- Relleno de texto en tailandes (fill-mask): completar palabras o fragmentos en documentos tailandeses, aprovechando que el pipeline declarado es fill-mask y el vocabulario esta optimizado para ese idioma.
- Clasificacion de textos tailandeses: formular la tarea como text-to-text con etiquetas en tailandes y ejecutar el encoder-decoder en un servicio ligero.
- Resumen de documentos en tailandes: usar el formato text-to-text de mT5 con prompts en tailandes para resumir articulos o informes, con un modelo de 223M de parametros apto para entornos con poca VRAM.
- Traduccion tailandes a otros idiomas (y viceversa): aunque el vocabulario se recorto para tailandes, el modelo conserva los tokens de byte fallback, por lo que puede generar texto en otros idiomas; conviene validar la calidad antes de produccion.
- Procesamiento por lotes en CPU: al reducirse el modelo un 61,64%, es viable ejecutar inferencia en servidores sin GPU para tareas de generacion y relleno en tailandes.
- Prototipado de pipelines NLP en tailandes: sustitucion directa de google/mt5-base en codigo existente de transformers (misma API AutoModel/AutoTokenizer) con menor consumo de memoria.
- Fine-tuning ligero para tareas especificas en tailandes: el menor tamano de embedding y de capa de salida reduce el coste de ajuste respecto al mT5-base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de reduccion (vocabulario de 250.112 a 16.384 tokens; parametros de 582.401.280 a 223.395.072) y afirma que el modelo recortado "deberia rendir de forma similar al original" en tailandes, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (223M de parametros); en fp16/bf16, unos 0,45 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPU de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y es viable en CPU.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (el formato safetensors y la arquitectura encoder-decoder de mT5 limitan algunas de estas herramientas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tha-16384 | 223.395.072 | 16.384 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | Hugging Face |

Frente a google/mt5-base, este modelo reduce parametros un 61,64% y vocabulario un 93,45%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo ni de otras alternativas especificas para tailandes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede no rendir bien en idiomas distintos del tailandes, ya que se eliminaron tokens poco usados en ese idioma.
- Riesgo de alucinacion: no se documenta; al ser un modelo base sin ajuste instructivo documentado, no esta optimizado para seguir instrucciones complejas.
- No hay benchmarks publicados que confirmen el rendimiento tras el recorte; la afirmacion de rendimiento similar al original no esta respaldada con cifras.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de google/mt5-base (tambien Apache 2.0); conviene conservar las atribuciones de la licencia.
- El pipeline declarado es fill-mask, aunque la arquitectura mT5 es encoder-decoder text-to-text; verificar la tarea real antes de integrarlo en produccion.
- Solo 13 descargas y 0 likes en el Hub: modelo poco validado por la comunidad.
- No se documenta longitud de contexto, cuantizaciones soportadas ni detalles de entrenamiento posterior al recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tha-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
