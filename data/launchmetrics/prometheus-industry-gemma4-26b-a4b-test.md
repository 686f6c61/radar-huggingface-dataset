# Launchmetrics/Prometheus-industry-gemma4-26B-A4B-TEST

## Resumen

Prometheus-industry-gemma4-26B-A4B-TEST es un ajuste fino (fine-tuning) del modelo Gemma 4, publicado por Launchmetrics, empresa especializada en herramientas de medicion de rendimiento de marca para los sectores de moda, lifestyle y belleza. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a tareas multimodales de imagen-texto a texto, segun declara el pipeline de Hugging Face. El repositorio tiene un tamano de 51,6 GB y un total de 25.805.933.872 parametros segun los pesos en safetensors.

La nomenclatura "26B-A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, aunque la model card no confirma explicitamente esta interpretacion. El modelo esta etiquetado como conversacional y compatible con text-generation-inference, y fue entrenado con la libreria Unsloth, que el autor indica que acelera el entrenamiento 2x.

La relevancia de este modelo reside en su caracter de ajuste fino sectorial: parte de una base Gemma 4 multimodal y se especializa en el dominio de industria, moda y lifestyle, presumiblemente para tareas de analisis de imagen de producto, extraccion de atributos y generacion de texto asociado a contenido visual de marca. No obstante, la informacion publicada es muy escasa y no se detallan datos de entrenamiento, composicion del dataset ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), presumiblemente MoE segun nomenclatura A4B; no confirmado en la model card |
| Parametros totales | 25.805.933.872 (aprox. 25,8 B) |
| Parametros activos | Aproximadamente 4 B segun nomenclatura "A4B"; no confirmado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con Unsloth para cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de la etiqueta "gemma4" y el pipeline "image-text-to-text", lo que indica que el modelo acepta entradas de imagen y texto y genera texto. La nomenclatura del identificador "26B-A4B" es consistente con un transformer de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y 4.000 millones activos, un patron habitual en modelos eficientes de gran escala, pero esta interpretacion no esta confirmada por el autor.

El entrenamiento se realizo mediante ajuste fino sobre el propio modelo base (el campo base_model apunta al mismo identificador, lo que sugiere un ajuste iterativo o una publicacion de prueba), utilizando la libreria Unsloth, que el autor indica que acelera el entrenamiento 2x. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. La etiqueta "TEST" en el nombre sugiere que se trata de una version de prueba o experimental.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Procesamiento multimodal imagen-texto a texto: acepta imagenes como entrada y genera descripciones o respuestas textuales.
- Aplicable a tareas de analisis de contenido visual de marca (producto, moda, lifestyle), por el dominio del autor.
- Compatible con text-generation-inference y transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes de producto en moda: el modelo puede recibir fotografias de articulos y generar descripciones textuales estructuradas (categoria, color, material, estilo) utiles para catalogos de e-commerce, aprovechando su naturaleza imagen-texto.
- Extraccion de atributos para medicion de marca: dado que Launchmetrics opera en brand performance, el modelo puede emplearse para etiquetar contenido visual de campañas y alimentar metricas de presencia de marca.
- Generacion de descripciones de catalogo: a partir de imagenes de producto, producir textos de ficha en ingles para plataformas de retail, reduciendo el trabajo manual de copywriting.
- Moderacion y clasificacion de contenido visual: clasificar imagenes de campañas por tematica, estilo o adecuacion a guias de marca, usando la salida textual del modelo.
- Asistencia conversacional especializada en industria de la moda: desplegado con text-generation-inference, puede servir como chatbot interno para consultas sobre productos y tendencias a partir de imagenes adjuntas.
- Prototipado de pipelines multimodales: al ser un ajuste fino experimental (sufijo TEST) sobre Gemma 4, es adecuado para validar flujos de imagen-texto en entornos de investigacion antes de pasar a produccion.
- Analisis de redes sociales visuales: procesar imagenes publicadas por influencers y generar resumenes textuales para informes de rendimiento de marca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 26-30 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 14-16 GB, lo que permitiria ejecucion en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para precision completa; RTX 4090 (24 GB) viable con cuantizacion 4 u 8 bits.
- Cabe en GPU consumer: si, con cuantizacion (RTX 4090, RTX 3090, y potencialmente GPUs de 16 GB en 4 bits).
- Opciones de despliegue: text-generation-inference (etiqueta oficial), transformers; llama.cpp, Ollama y vLLM no estan confirmados pero son plausibles via conversion a GGUF con Unsloth.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Prometheus-industry-gemma4-26B-A4B-TEST | ~25,8 B (aprox. 4 B activos) | No disponible | Apache 2.0 | Si (imagen-texto) | Hugging Face |
| Gemma 4 base (referencia) | No disponible | No disponible | No disponible | Si | Hugging Face |
| Alternativas MoE multimodales de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La model card es minima: no documenta dataset de entrenamiento, proceso de alineacion ni evaluaciones, lo que impide valorar su calidad de forma objetiva.
- El sufijo "TEST" sugiere que es una version experimental; no deberia usarse en produccion sin validacion previa.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicadas.
- Sesgos desconocidos: al no documentarse la composicion del dataset de ajuste fino, no se pueden identificar sesgos de dominio, genero o culturales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene verificar.
- No se confirma soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.
- El campo base_model apunta al mismo identificador, lo que genera ambiguedad sobre la procedencia real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Launchmetrics/Prometheus-industry-gemma4-26B-A4B-TEST
- Launchmetrics (sitio corporativo): https://www.launchmetrics.com/
- Launchmetrics (version en frances): https://www.launchmetrics.com/fr
- Launchmetrics Corea: https://launchmetrics.kr/en
- Launchmetrics Discover: https://discover.launchmetrics.com/
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
