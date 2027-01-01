# mradermacher/llama-3b-document-writer-GGUF

## Resumen

`mradermacher/llama-3b-document-writer-GGUF` es la version cuantizada en formato GGUF del modelo `ZySec-AI/llama-3b-document-writer`, un modelo conversacional de 3.212.749.888 parametros (unos 3,2 mil millones) orientado a la generacion y redaccion de documentos en ingles. El autor de la cuantizacion es mradermacher, que publica conversiones estaticas del modelo base para su uso con llama.cpp y entornos compatibles con GGUF, sin necesidad de GPU de gran memoria.

El modelo base se entrena mediante SFT (supervised fine-tuning) con la libreria TRL sobre una arquitectura Llama, segun las etiquetas del repositorio (`unsloth`, `sft`, `trl`, `llama`). El modelo esta pensado para tareas de redaccion documental asistida por conversacion, con licencia Apache 2.0. La relevancia practica reside en que ofrece un modelo de 3,2 B parametros con cuantizaciones desde 1,5 GB (Q2_K) hasta 6,5 GB (f16), lo que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiquetas `llama` del repositorio) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 29,3 GB con todos los quants); modelo base en Hugging Face |

## Arquitectura y entrenamiento

La model card del repositorio indica que el modelo procede de `ZySec-AI/llama-3b-document-writer` y esta etiquetado como `llama`, lo que apunta a una arquitectura transformer decodificador clasica de la familia Llama. No se proporciona informacion sobre el numero de capas, dimensiones del modelo, atencion utilizada ni longitud de contexto de entrenamiento.

Respecto al entrenamiento, las etiquetas del repositorio (`unsloth`, `trl`, `sft`) indican que el ajuste se realizo mediante fine-tuning supervisado, probablemente con optimizaciones de Unsloth. No hay informacion publicada en la model card sobre el volumen de datos de entrenamiento, la composicion del corpus, si hubo fases de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto conversacional orientada a redaccion de documentos, segun se desprende del nombre del modelo.
- Generacion de documentos en ingles: articulos, correos, informes y borradores de texto.
- Modo conversacional, indicado por la etiqueta `conversational` del repositorio.
- Compatibilidad con text-generation-inference, segun las etiquetas del repositorio.
- Uso con llama.cpp y formatos GGUF, con multiples niveles de cuantizacion.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue: solo ingles segun las etiquetas.

## Casos de uso

- Generacion de borradores documentales: el modelo puede producir primeros borradores de articulos, informes o correos a partir de instrucciones en ingles, reduciendo el trabajo inicial de redaccion.
- Reescritura y estilizado de textos: dado un texto fuente, el modelo puede reescribirlo con un tono o formato determinado en un flujo conversacional.
- Prototipado rapido en local: con cuantizaciones de 1,5 a 2,1 GB (Q2_K, Q4_K_S), se puede ejecutar en una CPU o GPU de consumo para pruebas de concepto sin depender de API externas.
- Asistente de documentacion tecnica en ingles: el modelo puede generar descripciones iniciales de funcionalidades o secciones de documentacion a partir de notas breves.
- Automatizacion de correos y comunicaciones: generacion de respuestas y plantillas en ingles para flujos internos mediante una inferencia basica con llama.cpp.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes GGUF que permiten medir el equilibrio entre calidad, tamano y velocidad en un entorno de desarrollo antes de fijar una configuracion de produccion.
- Experimentacion academica con fine-tuning SFT sobre Llama de 3B: el modelo base y su licencia Apache 2.0 lo hacen adecuado para investigacion sobre tecnicas de ajuste en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una referencia a un grafico externo de perplejidad de tipos de cuantizacion (ikawrakow) y a un gist de Artefact2 sobre cuantizaciones; no hay metricas numericas del modelo evaluado en tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos): 1,5 GB (Q2_K), 1,9 GB (IQ4_XS, Q3_K_L), 2,1 GB (Q4_K_M), 2,4 GB (Q5_K_M), 2,7 GB (Q6_K), 3,5 GB (Q8_0), 6,5 GB (f16).
- A tener en cuenta unos 0,5 a 1 GB adicionales de VRAM para el contexto KV y el runtime de llama.cpp.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 y RTX 4090 con cuantizaciones Q6_K o superiores sin problemas; en 8 GB las cuantizaciones Q4_K_M o Q5_K_M dejan margen suficiente.
- Tambien es viable en CPU, dado el rango de 1,5 a 3,5 GB de pesos, aunque el rendimiento dependera del numero de hilos y de la RAM disponible.
- Opciones de despliegue: llama.cpp y derivados (LM Studio, Ollama, kobold.cpp) para GGUF; text-generation-inference (TGI) y transformers para el modelo base `ZySec-AI/llama-3b-document-writer`; vLLM para el modelo base en formato Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| llama-3b-document-writer-GGUF (este) | 3,21 B | no disponible | Apache 2.0 | Si (12 variantes) | Especializado en redaccion de documentos; solo ingles |
| Llama 3.2 3B Instruct (referencia) | 3,21 B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Si | Modelo generalista, multilingue, amplia eco­sistema; la licencia no es Apache |
| Qwen2.5 3B Instruct (referencia) | 3,09 B | 32K (segun documentacion publica) | Apache 2.0 | Si | Generalista, multilingue; contexto y benchmarks publicados |
| Gemma 3 4B (referencia) | 4 B | 128K (segun documentacion publica) | Gemma Terms | Si | Generalista, multilingue; mas pesado |

La comparativa cuantitativa con benchmarks no es posible porque este modelo no publica resultados. En terminos estructurales, este modelo destaca por la licencia Apache 2.0 combinada con una especializacion declarada en redaccion documental, mientras que alternativas generalistas de tamano similar ofrecen cobertura multilingue y documentacion publicada de contexto, pero con licencias menos permisivas o sin especializacion en redaccion.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); el uso en castellano no esta garantizado.
- Contexto: no se especifica la longitud maxima de contexto, por lo que hay que validar empíricamente los limites con documentos largos.
- Riesgo de alucinacion: sin benchmarks publicados ni documentacion sobre filtrado de datos, no hay garantias sobre la fidelidad de la informacion generada en documentos.
- Sesgos: no disponible informacion sobre sesgos conocidos del modelo base ni del proceso de ajuste.
- Licencia: Apache 2.0 es permisiva para uso comercial, pero al ser un modelo cuantizado conviene revisar la atribucion exigida y el estado de la licencia del modelo base `ZySec-AI/llama-3b-document-writer`.
- Cuantizaciones de baja precision: Q2_K y Q3_K_M pueden degradar la calidad de redaccion; la propia model card advierte que Q3_K_M es de "lower quality".
- Cuantizaciones ponderadas o imatrix: no estan disponibles en este repositorio, segun indica la model card.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; falta de validacion por la comunidad.
- En produccion: conviene evaluar el modelo base sin cuantizar antes de fijar una cuantizacion para inferencia.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/llama-3b-document-writer-GGUF
- Modelo base: https://huggingface.co/ZySec-AI/llama-3b-document-writer
- Pagina de conveniencia con lista de descargas: https://hf.tst.eu/model#llama-3b-document-writer-GGUF
- README de referencia sobre GGUF (enlazado desde la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelo de mradermacher: https://huggingface.co/mradermacher/model_requests
