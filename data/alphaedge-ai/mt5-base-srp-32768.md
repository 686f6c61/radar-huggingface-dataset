# alphaedge-ai/mt5-base-srp-32768

## Resumen

mt5-base-srp-32768 es una version recortada (trimmed) de google/mt5-base, publicada por alphaedge-ai y optimizada para el idioma serbio mediante reduccion del vocabulario. El modelo pasa de un vocabulario original de 250.112 tokens a 32.768 tokens, lo que reduce el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y disminuye de forma proporcional la huella de memoria del modelo.

La arquitectura subyacente es la de mT5, un transformer encoder-decoder preentrenado de forma masivamente multilingue con un objetivo de denoising tipo span-corruption (paper arXiv:2010.11934). Al conservar los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, el modelo mantiene la capacidad de representar texto fuera del vocabulario y de ejecutar tareas de relleno de huecos (fill-mask) y generacion texto-a-texto.

Su relevancia practica radica en que permite desplegar un mT5-base especializado en serbio con menos de la mitad de parametros del original, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados. El modelo se publica bajo licencia Apache 2.0 y con formatos compatibles con la libreria transformers (safetensors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas externas) |
| Idiomas soportados | serbio (sr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder con atencion completa y preentrenamiento mediante denoising de spans (span-corruption), en el que se enmascaran fragmentos contiguos de texto y el modelo debe reconstruirlos. El modelo base fue entrenado por Google sobre un corpus masivamente multilingue (mC4), segun el paper arXiv:2010.11934.

Sobre ese modelo base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en serbio y se recorta el vocabulario a 32.768 entradas. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se indica en la informacion disponible si hubo un reentrenamiento posterior al recorte, ni datos sobre RLHF/DPO, numero de tokens de entrenamiento o composicion del dataset de preentrenamiento.

## Capacidades

- Generacion de texto y tareas texto-a-texto (text2text-generation) propias de mT5.
- Relleno de huecos (fill-mask) mediante tokens centinela `<extra_id_N>`.
- Procesamiento de texto en serbio, idioma para el que fue optimizado el vocabulario.
- Representacion de caracteres fuera del vocabulario mediante byte fallback.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue residual limitada: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento fuera del serbio puede degradarse.

## Casos de uso

- Relleno de huecos y autocompletado en serbio: el modelo puede utilizarse en tareas de fill-mask sobre textos serbios, por ejemplo para completar palabras o fragmentos en editores o correctores ortograficos, aprovechando los tokens centinela conservados.
- Generacion de resumenes y parafraseo en serbio: al ser un encoder-decoder texto-a-texto, puede adaptarse con fine-tuning a tareas de resumen o reescritura de documentos en serbio con un coste de memoria menor que el mT5-base original.
- Traduccion serbio-a-serbio o normalizacion de texto: util para limpiar, normalizar o reformatear texto serbio en pipelines de procesamiento documental.
- Clasificacion y etiquetado de texto serbio: usando el encoder como extractor de caracteristicas para tareas de clasificacion, sentimiento o deteccion de topicos en corpus serbios.
- Fine-tuning en entornos con recursos limitados: al tener un 57,32% menos de parametros que el modelo base, es adecuado para ajuste fino en una unica GPU de consumo en tareas especificas de serbio.
- Prototipado de sistemas de preguntas y respuestas extractivas: el modelo puede adaptarse a QA sobre pasajes en serbio, con un coste de inferencia reducido respecto al mT5-base completo.
- Despliegue en entornos con restricciones de memoria: el menor tamano del vocabulario reduce el tamano de la matriz de embeddings, lo que facilita el servicio en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (reduccion de vocabulario del 86,90% y de parametros del 57,32%) y afirma que el modelo recortado "deberia rendir de forma similar al original" en el idioma seleccionado, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,56 millones de parametros en precision fp32 los pesos ocupan aproximadamente 1 GB, y en fp16/bf16 aproximadamente 0,5 GB, a lo que hay que sumar memoria para activaciones y KV cache.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en fp16.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en fp16, aunque no se aportan cifras oficiales.
- Opciones de despliegue: compatible con la libreria transformers (AutoModel y AutoTokenizer); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-srp-32768 | 248.560.896 | no disponible | serbio | apache-2.0 | Hugging Face (14 descargas) |
| google/mt5-base | 582.401.280 | no disponible | multilingue (mC4) | apache-2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo recortado reduce parametros un 57,32% frente a google/mt5-base a cambio de restringir el vocabulario al serbio. No se dispone de datos de rendimiento comparado ni de otros modelos recortados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera del serbio: los tokens no frecuentes en serbio fueron eliminados del vocabulario, por lo que el modelo puede fallar o rendir peor en otros idiomas.
- Riesgo de alucinacion: como modelo generativo texto-a-texto, puede producir contenido incorrecto o inventado; no se documentan evaluaciones de fidelidad.
- Sin datos de benchmarks: no hay evidencia publicada de que el rendimiento en serbio iguale al del mT5-base original, solo la afirmacion cualitativa de la model card.
- Longitud de contexto no documentada: no se indica la ventana maxima de contexto soportada.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- Uso en produccion: el modelo tiene 14 descargas y 0 likes, sin evidencia de validacion externa; se recomienda evaluar antes de desplegarlo.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-srp-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
