# mradermacher/Apertus-8B-MeditronFO-GGUF

## Resumen

Apertus-8B-MeditronFO-GGUF es la version cuantizada en formato GGUF del modelo EPFLiGHT/Apertus-8B-MeditronFO, un modelo de lenguaje de 8.053.338.176 parametros orientado al dominio medico y clinico. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF, y el modelo base lo desarrolla el grupo EPFLiGHT. El modelo esta disenado para tareas de salud y se distribuye con licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en entornos comerciales.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y accesible de un modelo medico de 8B parametros, con opciones de cuantizacion que van desde 3.4 GB (Q2_K) hasta 16.2 GB (f16). El modelo base se entrena sobre el dataset EPFLiGHT/fully-open-meditron, lo que lo enmarca dentro de la familia Meditron de modelos medicos abiertos. Esta version GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles, algo especialmente util para prototipado clinico y evaluacion sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.053.338.176 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, IQ4_XS, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base EPFLiGHT/Apertus-8B-MeditronFO. Los metadatos indican que se trata de un modelo de 8.053.338.176 parametros con pipeline de transformers y que no es un modelo de mezcla de expertos (MoE), dado que no se reportan parametros activos. El modelo se asocia a la familia Meditron y se entrena sobre el dataset EPFLiGHT/fully-open-meditron, cuyo contenido, numero de tokens y composicion no se especifican en la informacion proporcionada. Tampoco se documenta si hubo fases de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

La version GGUF es una cuantizacion estatica del modelo base realizada por mradermacher. El autor indica que las cuantizaciones ponderadas o con imatrix estan disponibles en un repositorio separado (Apertus-8B-MeditronFO-i1-GGUF). La model card no aporta detalles adicionales sobre el proceso de entrenamiento del modelo original.

## Capacidades

- Generacion de texto en ingles orientada al dominio medico y clinico, segun las etiquetas del modelo (medical, clinical, healthcare, meditron).
- Conversacion multi-turno: los metadatos incluyen la etiqueta "conversational", lo que indica soporte para interacciones dialogadas.
- Capacidades medicas generales derivadas de su entrenamiento sobre el dataset fully-open-meditron; no se detallan tareas especificas como diagnostico, resumen clinico o respuesta a preguntas medicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo "language: en".
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el modelo es exclusivamente de texto segun los metadatos.

## Casos de uso

- Prototipado de asistentes clinicos en local: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo para generar respuestas en ingles sobre consultas medicas, lo que permite evaluar su comportamiento antes de integrarlo en un sistema mayor.
- Investigacion academica en NLP medico: al estar bajo licencia Apache 2.0 y con pesos abiertos, es adecuado para experimentos reproducibles sobre generacion de texto clinico, evaluacion de sesgos o comparacion con otros modelos Meditron.
- Generacion de borradores de documentacion clinica en ingles: el modelo puede usarse para redactar resumenes o notas a partir de texto de entrada, siempre con revision humana posterior dado el riesgo de alucinacion en dominio medico.
- Clasificacion y etiquetado de texto medico: integrado en pipelines de preprocesamiento, puede asignar categorias o extraer informacion estructurada de informes en ingles, aunque no se documenta soporte de tool calling.
- Educacion y formacion: como base para tutores conversacionales en ingles sobre conceptos medicos, aprovechando la etiqueta "conversational" y el entrenamiento en el dataset Meditron.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 variantes GGUF desde Q2_K hasta f16, permite medir el impacto de la cuantizacion en calidad y latencia para un modelo medico de 8B, un caso de uso util para equipos de infraestructura.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, evita enviar datos clinicos a servicios en la nube, lo que resulta relevante en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache ni overhead del runtime):
  - Q2_K (3.4 GB): aproximadamente 4 GB de VRAM.
  - Q3_K_S (3.8 GB) y Q3_K_M (4.3 GB): aproximadamente 4.5-5 GB.
  - IQ4_XS (4.6 GB) y Q3_K_L (4.7 GB): aproximadamente 5-5.5 GB.
  - Q4_K_S (4.8 GB) y Q4_K_M (5.2 GB): aproximadamente 5.5-6 GB; el autor los marca como "fast, recommended".
  - Q5_K_S (5.7 GB) y Q5_K_M (5.9 GB): aproximadamente 6.5-7 GB.
  - Q6_K (6.7 GB): aproximadamente 7.5 GB.
  - Q8_0 (8.7 GB): aproximadamente 9.5-10 GB.
  - f16 (16.2 GB): aproximadamente 17-18 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) si se anade margen para el contexto; Q8_0 requiere GPU de 12 GB o mas (RTX 3060 12 GB, RTX 4070); f16 requiere GPU de 24 GB (RTX 3090, RTX 4090) o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPU de 6-8 GB, y hasta Q8_0 con GPU de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). El modelo base en formato transformers puede servirse con vLLM o TGI, aunque esta ficha cubre la version GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Apertus-8B-MeditronFO-GGUF (este) | 8.05B | no disponible | Apache 2.0 | GGUF en HF | Cuantizaciones Q2_K a f16; dominio medico; solo ingles |
| EPFLiGHT/Apertus-8B-MeditronFO (base) | 8.05B | no disponible | Apache 2.0 | Transformers en HF | Modelo original sin cuantizar; referencia para comparar calidad tras cuantizacion |
| Apertus-8B-MeditronFO-i1-GGUF | 8.05B | no disponible | Apache 2.0 | GGUF en HF | Variante con cuantizaciones ponderadas/imatrix del mismo autor |
| Otros modelos Meditron de 7-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (por ejemplo, otros modelos medicos de 7-8B como Meditron-7B o BioMistral) sin inventar datos. La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo entrenado en ingles y en dominio medico, es previsible un sesgo hacia poblaciones y terminologia anglosajona, aunque no se aportan datos concretos.
- Riesgo de alucinacion: elevado en dominio clinico por la naturaleza de los modelos de lenguaje; la model card no incluye advertencias especificas ni evaluaciones de fiabilidad clinica.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles ("language: en"); la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo con seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso en aplicaciones clinicas reales puede estar sujeto a regulacion sanitaria (por ejemplo, MDR en la UE o FDA en EE. UU.) que no cubre la licencia.
- Caveats para produccion: no hay benchmarks publicados en la informacion disponible, por lo que no se puede validar el rendimiento frente a alternativas; la cuantizacion introduce perdida de calidad adicional, especialmente en Q2_K y Q3_K; el tamano del repositorio (72.7 GB) refleja la suma de todas las variantes GGUF, no un unico archivo.
- La model card de la version GGUF es generica y no incluye informacion clinica especifica, evaluaciones de seguridad ni guias de uso responsable.

## Enlaces

- Repositorio Hugging Face (version GGUF): https://huggingface.co/mradermacher/Apertus-8B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Apertus-8B-MeditronFO-i1-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#Apertus-8B-MeditronFO-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
