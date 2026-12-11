# mradermacher/L3.1-Promissum_Mane-8B-Della-calc-GGUF

## Resumen

L3.1-Promissum_Mane-8B-Della-calc es un modelo de lenguaje de 8.030.261.312 parametros (aproximadamente 8B) obtenido mediante la fusion de modelos con mergekit, segun las etiquetas de su model card. El modelo original fue publicado por el usuario djuna bajo el identificador djuna/L3.1-Promissum_Mane-8B-Della-calc, y la version que nos ocupa es la cuantizacion estatica en formato GGUF realizada por mradermacher, un conocido publicador de cuantizaciones para la comunidad.

El nombre sugiere que se trata de una fusion basada en la familia Llama 3.1, aunque la model card no aporta detalles explicitos sobre la receta de fusion, los modelos constituyentes ni el proceso de entrenamiento. El modelo esta declarado unicamente para el idioma ingles y no se especifica licencia en la informacion disponible, lo que constituye un punto critico para su uso en produccion.

La relevancia de esta ficha radica en que ofrece un paquete completo de cuantizaciones GGUF (desde Q2_K hasta f16) listas para su uso con llama.cpp y derivados, lo que permite desplegar un modelo de 8B en hardware de consumo. No obstante, la ausencia de benchmarks, de documentacion sobre el entrenamiento y de licencia clara limita seriamente su adopcion en entornos profesionales sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.1, inferida del nombre; no confirmada en la model card) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (presumiblemente 128K por herencia de Llama 3.1, sin confirmar) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas mergekit y merge, que indican que el modelo base es una fusion de modelos. Por el identificador L3.1 se infiere que los modelos constituyentes pertenecen a la familia Llama 3.1 de Meta, pero la model card no documenta la receta de fusion (que modelos se combinaron, con que pesos ni con que metodo de mergekit: SLERP, TIES, DARE, etc.).

Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica informacion tecnica concreta es la relativa al proceso de cuantizacion: el autor indica quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que describe la conversion de safetensors a GGUF. Se ofrece ademas una variante con cuantizacion ponderada por imatrix en un repositorio separado (sufijo i1), que suele preservar mejor la calidad en bitrates bajos.

## Capacidades

- Generacion de texto en ingles: el modelo esta declarado unicamente para este idioma.
- Razonamiento y conversacion multi-turno: capacidades heredadas de los modelos base de la familia Llama 3.1, sin verificacion documentada.
- Generacion de codigo y matematicas: probable por herencia de Llama 3.1, pero no confirmado ni evaluado en la informacion disponible.
- Soporte de tool calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con las cuantizaciones Q4_K_M (5,0 GB) o Q5_K_M (5,8 GB) el modelo cabe en GPUs de consumo de 8-12 GB de VRAM, lo que permite iterar en local sin coste de API durante el desarrollo de aplicaciones de chat en ingles.
- Experimentacion con tecnicas de fusion de modelos: al ser una fusion publicada con mergekit, resulta util como caso de estudio para investigadores que quieran reproducir o comparar recetas de merge sobre la base Llama 3.1.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 15 variantes de cuantizacion, lo que permite medir el impacto de cada nivel (Q2_K frente a Q8_0) en perplejidad y calidad de generacion sobre una misma base.
- Despliegue en entornos con recursos limitados: la variante Q2_K (3,3 GB) permite ejecutar el modelo en CPU o en GPUs con 4 GB de VRAM, util para demos y pruebas de concepto en portatiles.
- Generacion de texto offline en ingles: mediante llama.cpp u Ollama, el modelo puede integrarse en herramientas de escritura asistida o resumen que funcionen sin conexion.
- Base para fine-tuning ligero: al disponer de pesos en safetensors en el repositorio original, puede servir como punto de partida para ajustes con LoRA en tareas especificas en ingles, siempre que se aclare la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): Q2_K unos 3,5-4 GB; Q4_K_M unos 5,5-6 GB; Q8_0 unos 9-10 GB; f16 unos 17-18 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o superiores para las cuantizaciones altas; A100 o H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q2_K o IQ3_XS hasta una RTX 4090 con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L3.1-Promissum_Mane-8B-Della-calc (este) | 8,03B | no disponible | no disponible | GGUF, safetensors | Fusion mergekit, solo ingles |
| Meta-Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial, multilingue, benchmarks publicos |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |
| Qwen2.5-7B-Instruct | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, benchmarks publicos |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no se dispone de datos de rendimiento del modelo objeto de esta ficha para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de su calidad en MMLU, HumanEval, GSM8K ni otras pruebas, por lo que su rendimiento frente a Llama 3.1 8B oficial es desconocido.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; en la practica esto bloquea su adopcion en produccion hasta aclararlo con el autor del modelo base.
- Solo ingles: la model card declara unicamente el idioma en, por lo que no es adecuado para aplicaciones en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de 8B y potencialmente agravado por ser una fusion sin evaluacion publicada.
- Documentacion insuficiente: se desconoce la receta de fusion, los modelos constituyentes y el proceso de entrenamiento, lo que impide auditar sesgos o procedencia de los datos.
- Sesgos conocidos: no documentados; al heredar de Llama 3.1 es probable que arrastre sesgos presentes en los datos de los modelos base.
- Modelo derivado de un unico autor: la trazabilidad y el mantenimiento no estan garantizados.
- Longitud de contexto sin confirmar: no debe asumirse la ventana de 128K de Llama 3.1 sin verificacion empirica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L3.1-Promissum_Mane-8B-Della-calc-GGUF
- Modelo base: https://huggingface.co/djuna/L3.1-Promissum_Mane-8B-Della-calc
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/L3.1-Promissum_Mane-8B-Della-calc-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#L3.1-Promissum_Mane-8B-Della-calc-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
