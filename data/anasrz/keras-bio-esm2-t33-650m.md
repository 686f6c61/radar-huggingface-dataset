# anasrz/keras-bio-esm2-t33-650m

## Resumen

ESM-2 650M es un modelo de lenguaje enmascarado (masked language model) especializado en secuencias de proteinas, originalmente desarrollado por Meta AI (Facebook) y publicado como `facebook/esm2_t33_650M_UR50D`. Esta ficha concreta, `anasrz/keras-bio-esm2-t33-650m`, es una conversion del checkpoint original a Keras 3 nativo con soporte multi-backend (TensorFlow, PyTorch y JAX), distribuida a traves de la libreria `keras-bio`.

El modelo resuelve tareas de representacion y prediccion sobre secuencias de aminoacidos: enmascaramiento de residuos, generacion de embeddings por residuo y por secuencia, y ajuste fino para tareas downstream de biologia computacional como prediccion de estructura secundaria, contacto entre residuos o clasificacion funcional de proteinas. Con 650 millones de parametros y 33 capas, se situa en el tramo medio-alto de la familia ESM-2, ofreciendo un equilibrio entre calidad de representacion y coste computacional.

Su relevancia actual radica en que elimina la dependencia del stack original de PyTorch/Fairseq y permite ejecutar el modelo sobre TensorFlow, JAX o PyTorch con una unica implementacion, lo que facilita su integracion en pipelines de investigacion ya existentes en cualquiera de esos frameworks. La licencia MIT del repositorio de conversion facilita su uso comercial, aunque conviene verificar las condiciones del checkpoint original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style) para proteinas, masked language model |
| Parametros totales | 650 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el checkpoint original ESM-2 admite secuencias de hasta 1024 residuos, pero no confirmado aqui) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | MIT (repositorio de conversion); licencia del checkpoint original no especificada en la informacion |
| Formato de pesos | no disponible (repo de 2.6 GB; presumiblemente formato Keras, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT adaptado al alfabeto de aminoacidos, con 33 capas y aproximadamente 650 millones de parametros. Se entrena con el objetivo de masked language modeling sobre secuencias de proteinas: se enmascaran residuos y el modelo aprende a predecirlos a partir del contexto. Esta ficha es una conversion del checkpoint `facebook/esm2_t33_650M_UR50D` a Keras 3, manteniendo la arquitectura y los pesos del original.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset (UniRef50 en el ESM-2 original), ni sobre el uso de RLHF/DPO, que no aplica a este tipo de modelo. La innovacion tecnica de esta publicacion concreta es la portabilidad multi-backend: la misma implementacion en Keras 3 puede ejecutarse sobre TensorFlow, PyTorch o JAX sin cambios de codigo, algo poco habitual en el ecosistema de modelos de proteinas.

## Capacidades

- Prediccion de residuos enmascarados (masked language modeling) sobre secuencias de aminoacidos.
- Generacion de embeddings contextualizados por residuo y por secuencia, utiles como features para modelos downstream.
- Extraccion de representaciones para tareas de biologia estructural y funcional (estructura secundaria, contactos, solubilidad, etc.).
- Ejecucion en tres backends (TensorFlow, PyTorch, JAX) mediante la misma API de Keras 3.
- Carga via `ESM2ForMaskedLM.from_pretrained(...)` o `keras_bio.hub.pull(...)`.
- No soporta tool calling, function calling, agentes ni modo thinking: no es un modelo generativo conversacional.
- No soporta vision, audio ni lenguaje natural multilingue.

## Casos de uso

- Prediccion de estructura secundaria de proteinas: usar los embeddings por residuo como entrada a un clasificador ligero (por ejemplo, una capa densa o un CRF) para etiquetar cada aminoacido como helice, lamina o coil.
- Prediccion de contactos entre residuos: extraer las representaciones contextuales y entrenar una cabeza que estime mapas de contacto, paso previo al plegamiento tridimensional.
- Clasificacion funcional de proteinas: generar un embedding de secuencia (media de embeddings por residuo) y alimentar un clasificador para predecir familia enzimatica o localizacion subcelular.
- Filtrado y priorizacion en pipelines de proteinas disenadas: puntuar secuencias candidatas generadas por modelos generativos mediante la log-verosimilitud de residuos enmascarados o la perplejidad.
- Anotacion de variantes: evaluar el impacto de mutaciones puntuales comparando la probabilidad asignada al residuo original frente al mutado en el contexto de la secuencia.
- Investigacion multi-framework: integrar el modelo en un pipeline existente en JAX o TensorFlow sin necesidad de migrar a PyTorch/Fairseq, gracias a la implementacion Keras 3.
- Extraccion de features para busqueda y agrupamiento de secuencias: usar embeddings de secuencia para clustering o recuperacion de proteinas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,6 GB solo para pesos, mas activaciones; en la practica se recomienda entre 6 y 8 GB para secuencias de longitud moderada.
- En fp16/bf16: alrededor de 1,3 GB de pesos; cabe en GPUs consumer con 8 GB o mas.
- GPUs recomendadas: NVIDIA RTX 3090/4090, A100, H100 para lotes grandes o secuencias largas; RTX 3060/4060 Ti (8-16 GB) para inferencia con lotes pequenos.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en fp16.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anasrz/keras-bio-esm2-t33-650m | 650 M | no disponible | MIT (conversion) | Hugging Face (Keras 3) |
| facebook/esm2_t33_650M_UR50D | 650 M | hasta 1024 residuos (original) | no especificada en esta ficha | Hugging Face (PyTorch/Fairseq) |
| ESM-2 150M (facebook/esm2_t30_150M_UR50D) | 150 M | hasta 1024 residuos (original) | no especificada en esta ficha | Hugging Face |
| ESM-2 3B (facebook/esm2_t36_3B_UR50D) | 3 B | hasta 1024 residuos (original) | no especificada en esta ficha | Hugging Face |

La comparativa se limita a la familia ESM-2 porque no se dispone de datos de benchmarks que permitan contrastar con alternativas como ProtBert o ProtT5 de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de proteinas: no procesa lenguaje natural, codigo ni imagenes; no es un asistente conversacional.
- Riesgo de alucinacion en sentido estricto no aplica, pero las predicciones de residuos enmascarados pueden ser incorrectas y no deben interpretarse como evidencia biologica sin validacion experimental.
- Sesgos heredados del corpus de entrenamiento original (UniRef50): sobrerrepresentacion de proteinas bien estudiadas y posible infrarepresentacion de familias poco caracterizadas.
- Longitud de contexto: no confirmada en esta ficha; el checkpoint original admite hasta 1024 residuos, pero secuencias mas largas requeriran truncamiento o estrategias alternativas.
- La licencia MIT afecta al repositorio de conversion; es responsabilidad del usuario verificar la licencia del checkpoint original de Meta antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; conviene verificar la fidelidad de la conversion frente al checkpoint original antes de usarlo en produccion.
- No se especifican tipos de cuantizacion ni formato exacto de pesos, lo que puede complicar el despliegue en entornos con requisitos estrictos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-esm2-t33-650m
- Checkpoint original de Meta: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos especificos de esta conversion.
