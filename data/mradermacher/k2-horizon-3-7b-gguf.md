# mradermacher/K2-Horizon-3.7B-GGUF

## Resumen

K2-Horizon-3.7B es un modelo de lenguaje denso de 3.700 millones de parametros (etiqueta 3.7b) desarrollado por IFM y publicado como pesos abiertos bajo licencia Apache 2.0. Esta ficha corresponde a la version cuantizada en GGUF realizada por mradermacher, que facilita la ejecucion del modelo en hardware de consumo mediante llama.cpp y derivados. El modelo esta orientado a generacion de texto conversacional en ingles y se entrena sobre datasets propios de IFM centrados en texto, razonamiento de codigo, razonamiento matematico y comportamientos de preentrenamiento.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 3.7B parametros en GPUs de consumo (desde aproximadamente 2,2 GB en Q2_K hasta 5,5 GB en Q8_0), con una amplia matriz de cuantizaciones estaticas (Q2_K a Q8_0, IQ4_XS y f16) y compatibilidad con endpoints. El modelo base IFM/K2-Horizon-3.7B tiene un recuento de pesos completos de 5.058.255.360 parametros segun los metadatos del Hub, lo que sugiere que la etiqueta "3.7B" no coincide exactamente con el total de parametros almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense" en el repo) |
| Parametros totales | 5.058.255.360 (metadatos del Hub); etiqueta comercial 3.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia K2-Horizon de IFM, etiquetado como "dense" y "open-weights". No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal) ni sobre innovaciones tecnicas especificas en la informacion proporcionada.

Los datasets declarados en la model card son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, lo que indica un entrenamiento mixto con enfasis en texto general, razonamiento de codigo, razonamiento matematico y comportamientos conversacionales. No se especifica el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF, DPO o similar.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta "conversational" en el repo.
- Razonamiento de codigo, segun el dataset IFM/Code-Reasoning.
- Razonamiento matematico, segun el dataset IFM/Math-Reasoning.
- Comportamientos de preentrenamiento orientados a instrucciones, segun IFM/Pretrain-Behaviors.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ingles en local: el modelo puede gestionar dialogos multi-turno en ingles con un footprint de 2,2 a 5,5 GB segun cuantizacion, adecuado para despliegue en portatiles con GPU de consumo.
- Generacion de codigo asistida en entornos sin conexion: gracias al entrenamiento en IFM/Code-Reasoning, puede emplearse en editores o CLI locales que requieran inferencia privada sin salida a la nube.
- Resolucion de problemas matematicos en aplicaciones educativas: el dataset IFM/Math-Reasoning respalda su uso en tutores o correctores de ejercicios en ingles.
- Prototipado rapido de pipelines de NLP: la disponibilidad de GGUF y la compatibilidad con llama.cpp permiten integrarlo en pruebas de concepto con requisitos de hardware modestos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (Q2_K a f16) que permiten medir el trade-off calidad/latencia en un mismo modelo base.
- Despliegue en entornos con restricciones de licencia permisivas: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de copyleft, siempre que se respeten los terminos de la licencia.
- Fine-tuning ligero o LoRA sobre el modelo base: al estar disponible IFM/K2-Horizon-3.7B en transformers, se puede adaptar a dominios concretos y luego cuantizar a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,2 GB en Q2_K, 2,5-2,9 GB en Q3_K, 3,0 GB en IQ4_XS, 3,1-3,3 GB en Q4_K, 3,7 GB en Q5_K, 4,3 GB en Q6_K, 5,5 GB en Q8_0 y 10,2 GB en f16.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para cuantizaciones Q4_K_S/Q4_K_M; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores permiten Q6_K y Q8_0 con margen para contexto. Para f16 se recomienda una GPU de 12 GB o superior (RTX 3060 12 GB, RTX 4070, RTX 4080) o una A100/H100 si se busca mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 4 GB o mas para cuantizaciones Q4 y superiores; en GPUs de 8 GB cabe Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros frontends compatibles con GGUF; el modelo base IFM/K2-Horizon-3.7B puede servirse con transformers y, previsiblemente, con vLLM o TGI si la arquitectura es compatible (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-3.7B (esta ficha, GGUF) | 5.058.255.360 (etiqueta 3.7B) | no disponible | Apache 2.0 | GGUF | 12 cuantizaciones, solo ingles |
| IFM/K2-Horizon-3.7B (base) | 5.058.255.360 (etiqueta 3.7B) | no disponible | Apache 2.0 | transformers | Modelo original sin cuantizar |
| Alternativas de ~3-4B densos en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de contexto de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al entrenarse solo en ingles, el modelo puede presentar sesgos culturales y linguisticos propios de corpus en ingles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el campo language declara unicamente ingles; no se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin obligacion de copyleft; conviene revisar los terminos del modelo base IFM/K2-Horizon-3.7B por si hubiera condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: la discrepancia entre la etiqueta "3.7B" y los 5.058.255.360 parametros de los metadatos del Hub debe verificarse antes de dimensionar infraestructura; no hay datos publicados de benchmarks, latencia ni throughput; las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad en la propia model card.
- El repositorio ocupa 46,0 GB en total por incluir todas las cuantizaciones; para descargar una sola variante debe seleccionarse el archivo GGUF concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-3.7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/K2-Horizon-3.7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#K2-Horizon-3.7B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
