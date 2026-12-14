# mradermacher/Llama_3.x_70b_L3DoppelGutemberg_abliterated_fusion-GGUF

## Resumen

Llama_3.x_70b_L3DoppelGutemberg_abliterated_fusion-GGUF es la version cuantizada en formato GGUF del modelo fusionado Nexesenex/Llama_3.x_70b_L3.3-DoppelGutenberg_abliterated_fusion, un merge de modelos de la familia Llama 3.x de 70 mil millones de parametros. Lo publica mradermacher, un conocido creador de cuantizaciones GGUF, y esta pensado para su uso con llama.cpp y herramientas derivadas como Ollama o LM Studio. El modelo original combina tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) con una fusion de pesos orientada a mejorar el rendimiento conversacional.

El modelo resuelve el problema de desplegar un LLM de 70B en hardware modesto mediante cuantizaciones que van desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), permitiendo su ejecucion en GPUs de consumo con suficiente VRAM o incluso en CPU con memoria RAM abundante. La arquitectura subyacente es un transformer denso de tipo Llama 3.x con 70.554.230.848 parametros, aunque la model card no especifica detalles sobre la longitud de contexto ni la composicion exacta del entrenamiento.

Es relevante para desarrolladores que necesitan un modelo de gran tamano sin restricciones de rechazo (abliterated) y que quieren ejecutarlo localmente con cuantizaciones estaticas bien documentadas. La licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.x) |
| Parametros totales | 70.554.230.848 (~70,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo base es un merge de modelos Llama 3.x de 70B realizado con mergekit, segun las etiquetas de la model card. La tecnica de abliteration aplicada en el modelo original consiste en identificar y eliminar las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo resultante responde a practicamente cualquier peticion sin negativas. El nombre "DoppelGutenberg" sugiere una fusion orientada a mejorar capacidades de generacion de texto y conocimiento enciclopedico, aunque la model card no detalla la composicion exacta de los modelos fusionados ni los pesos de la fusion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF es puramente una ficha de cuantizacion: no incluye detalles de arquitectura interna, innovaciones tecnicas ni datos de entrenamiento mas alla de la referencia al modelo base. El repositorio original de Nexesenex es la fuente que habria que consultar para obtener esa informacion.

## Capacidades

- Generacion de texto conversacional en ingles, con capacidad de mantener dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado de la familia Llama 3.x.
- Generacion de codigo y matematicas, aunque sin datos de benchmarks que lo confirmen.
- Comportamiento abliterated: ausencia de rechazos ante peticiones que otros modelos declinarian.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- Capacidad especial de thinking mode o vision: no disponible.

## Casos de uso

- Despliegue local de un LLM de 70B en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (42,6 GB) permiten ejecutar el modelo en configuraciones con 48 GB de VRAM o mediante offloading parcial a RAM.
- Generacion creativa sin restricciones: la naturaleza abliterated del modelo lo hace adecuado para escritura de ficcion, guiones o contenido donde otros modelos aplican filtros de rechazo.
- Investigacion sobre alineacion y seguridad: util como caso de estudio de modelos sin capas de rechazo para analizar sesgos, toxicidad y comportamiento en dominios sensibles.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada.
- Fine-tuning posterior sobre el modelo base en transformers: el repositorio original permite partir de los pesos completos para adaptaciones especificas.
- Experimentacion con cuantizaciones: la amplia gama de quants (de Q2_K a Q8_0) permite comparar el impacto de la cuantizacion en calidad y velocidad en un mismo modelo de 70B.
- Evaluacion comparativa de merges: util para investigadores que estudian el efecto de tecnicas de fusion de pesos en modelos de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB; Q3_K_M ~34,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,1 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 sin offloading; RTX 6000 Ada (48 GB) para Q4_K_M; RTX 4090 (24 GB) solo con offloading parcial a RAM o cuantizaciones muy bajas con contexto reducido.
- Cabe en GPU de consumo: parcialmente. Una RTX 3090/4090 de 24 GB puede ejecutar Q2_K con offloading de capas a RAM, a costa de latencia elevada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. Para el modelo base en transformers, vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama_3.x_70b_L3DoppelGutemberg_abliterated_fusion-GGUF | ~70,5B | no disponible | no disponible | GGUF | Merge abliterated, solo ingles |
| Llama 3.3 70B Instruct (Meta) | 70B | 128K | Llama 3.3 Community License | safetensors, GGUF | Modelo oficial con alineacion estandar |
| Llama 3.1 70B Instruct (Meta) | 70B | 128K | Llama 3.1 Community License | safetensors, GGUF | Version anterior, ampliamente cuantizada |
| Qwen2.5 72B Instruct | 72B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, licencia permisiva |

La comparativa se basa en caracteristicas generales de la familia Llama 3.x; no se dispone de datos de rendimiento especificos del modelo fusionado para comparar con las alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; verificar la licencia del modelo base (Nexesenex) antes de cualquier uso comercial.
- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, toxico o ilegal sin filtros; no apto para despliegues publicos sin moderacion adicional.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no asumir 128K como en los Llama 3.x oficiales.
- Riesgo de alucinacion elevado por la naturaleza de merge y abliteration, que puede degradar la coherencia factual.
- No hay benchmarks publicados que validen la calidad del merge frente al modelo base.
- El modelo base es un merge experimental; la calidad puede ser inferior a la de un Llama 3.3 70B Instruct oficial.
- El repositorio GGUF pesa 481,3 GB en total; la descarga de todas las cuantizaciones no es practica, conviene seleccionar una sola.
- Los archivos Q6_K y Q8_0 estan divididos en dos partes que deben concatenarse antes de su uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_L3DoppelGutemberg_abliterated_fusion-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_L3.3-DoppelGutenberg_abliterated_fusion
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_L3DoppelGutemberg_abliterated_fusion-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_L3DoppelGutemberg_abliterated_fusion-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
