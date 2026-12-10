# cczzzyyy/DrugSpace-openfda-lora

## Resumen

DrugSpace-openfda-lora es un adaptador PEFT LoRA de alineamiento contrastivo (fase II del pipeline LLM2Vec) para generar embeddings de descripciones de farmacos en ingles. Lo desarrolla el usuario cczzzyyy y se publica como complemento del modelo base z-cao/DrugSpace-mntp-8B, un Llama de 8.000 millones de parametros adaptado mediante masked next-token prediction (MNTP) al dominio biomedico. El adaptador no es un modelo autonomo: debe cargarse sobre ese base exacto para funcionar.

El problema que resuelve es la representacion vectorial densa de texto de etiquetas de medicamentos procedente de OpenFDA, orientada a similitud semantica y recuperacion de informacion (retrieval) en el ambito del descubrimiento de farmacos. Frente a un embedding generico, el adaptador desplaza el espacio latente hacia terminologia clinica y farmacologica (indicaciones, mecanismo de accion, farmacocinetica, contraindicaciones, reacciones adversas).

Es relevante ahora porque los pipelines de RAG biomedico necesitan encoders especializados que no confundan proximidad lexica con equivalencia terapeutica. El adaptador entrena solo 41,9 millones de parametros sobre el base de 8B, con rango LoRA 16, y su repo ocupa 0,2 GB, lo que lo hace ligero de distribuir aunque la inferencia exija cargar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1) adaptado a encoder bidireccional via LLM2Vec, con adaptador LoRA |
| Parametros totales | 8B en el modelo base (aproximado, no confirmado en la model card) + 41.943.040 parametros entrenables del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length configurado); longitud maxima de documento 400 |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para entrenamiento e inferencia) |
| Idiomas soportados | ingles |
| Licencia | llama3.1 (Llama 3.1 Community License y terminos de uso aceptable) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Llama 3.1 de 8B transformado en encoder bidireccional mediante LLM2Vec, con pooling por media y `skip_instruction=true`. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango 16, alpha 32 y dropout 0,05. La fase II es un alineamiento contrastivo que construye tripletas a partir de distintas vistas textuales de un mismo registro de etiqueta.

Los datos proceden de registros OpenFDA de ingrediente unico: 1.867 registros procesados, de los cuales 1.857 tenian al menos dos vistas textuales no vacias elegibles. Las vistas se extraen de secciones como indicaciones y uso, farmacologia clinica, mecanismo de accion, farmacodinamica, farmacocinetica, contraindicaciones, advertencias, interacciones y reacciones adversas. Se generaron 3.714 tripletas (3.712 por epoca tras descartar el ultimo lote incompleto), con muestreo fijo, semilla 42, batch global 64, learning rate 1e-4, 300 pasos de warm-up, 20 epocas y bfloat16. El checkpoint liberado es el del ultimo paso de entrenamiento, sin split de validacion ni early stopping.

## Capacidades

- Generacion de embeddings de texto de descripciones de farmacos en ingles.
- Similitud semantica entre descripciones de medicamentos.
- Recuperacion de informacion (retrieval) sobre corpus de etiquetas OpenFDA.
- Representacion bidireccional con pooling por media, adecuada para tareas de sentence embedding.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de indexacion vectorial.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en bases de datos de farmacos: indexar las descripciones de etiquetas OpenFDA con el adaptador y recuperar medicamentos clinicamente proximos a una consulta en lenguaje natural, aprovechando que el espacio esta alineado con terminologia farmacologica.
- Construccion de pipelines RAG biomedicos: usar los embeddings como capa de recuperacion antes de un LLM generador, de modo que el contexto inyectado proceda de etiquetas reales y no de conocimiento parametrico.
- Deduplicacion y agrupacion de registros: calcular similitud coseno entre descripciones para detectar entradas redundantes o solapadas en un catalogo de medicamentos.
- Clasificacion y clustering no supervisado: agrupar farmacos por perfil de indicaciones, mecanismo de accion o reacciones adversas a partir de sus vectores.
- Enriquecimiento de ontologias y grafos de conocimiento: generar representaciones de nodos de farmacos para enlazarlos con otras entidades biomedicas mediante similitud vectorial.
- Evaluacion de cobertura documental: medir la dispersion de embeddings para detectar secciones de etiqueta infrarepresentadas en el corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en bfloat16 requiere del orden de 16 GB solo para pesos, mas overhead de activaciones y contexto; con cuantizacion de 8 bits puede bajar a unos 8-9 GB, y a 4 bits a unos 5-6 GB (estimaciones, no confirmadas en la model card).
- GPU recomendadas: A100 40 GB o H100 para bfloat16 sin cuantizar con margen; L40S o RTX 6000 Ada como alternativas profesionales.
- GPU de consumo: una RTX 4090 de 24 GB puede alojar el modelo en bfloat16 con secuencias de 512 tokens; tarjetas de 16 GB requeririan cuantizacion.
- Opciones de despliegue: la carga se realiza mediante la libreria `llm2vec` con PEFT; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrugSpace-openfda-lora | 8B base + 41,9M adaptador | 512 | Embeddings de farmacos | llama3.1 | Hugging Face, 6 descargas |
| z-cao/DrugSpace-mntp-8B | 8B | no disponible | Base MNTP para embeddings | no disponible | Hugging Face (modelo base requerido) |
| Encoders biomedicos genericos (p. ej. familia PubMedBERT) | 110M-340M | 512 | Embeddings biomedicos | variable | Hugging Face |

La comparativa con encoders biomedicos pequenos es cualitativa: no hay datos de rendimiento publicados para este adaptador que permitan una comparacion numerica. La ventaja estructural del adaptador es el mayor tamano del backbone (8B frente a cientos de millones), a costa de un coste de inferencia mucho mayor.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere exactamente el base z-cao/DrugSpace-mntp-8B; no funciona con otros checkpoints.
- Orientado a representacion, no a generacion de texto.
- Solo ingles; no se declara soporte multilingue.
- Ventana de contexto limitada a 512 tokens, con documentos truncados a 400 tokens.
- Sesgos de cobertura: solo 1.867 registros OpenFDA y disponibilidad desigual de secciones de etiqueta pueden sesgar el espacio de embeddings.
- La similitud en el espacio vectorial no implica equivalencia terapeutica, seguridad, eficacia ni causalidad.
- Sin split de validacion ni early stopping: no hay garantia de que el checkpoint final sea el optimo.
- Uso previsto de investigacion; no sustituye el juicio medico profesional.
- La licencia llama3.1 impone restricciones de uso comercial y terminos de uso aceptable que afectan tanto al adaptador como al base.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero si se usa en un RAG el LLM generador downstream puede alucinar sobre los fragmentos recuperados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/cczzzyyy/DrugSpace-openfda-lora
- Modelo base: https://huggingface.co/z-cao/DrugSpace-mntp-8B
- Referencia de LLM2Vec: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
