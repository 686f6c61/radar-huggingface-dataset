# mradermacher/aurelia-9b-i1-GGUF

## Resumen

aurelia-9b-i1-GGUF es la distribucion en formato GGUF del modelo aurelia-9b, un modelo de lenguaje de 9.197.093.888 parametros (~9,2 B) afinado para italiano y latin con enfasis en estoicismo, filosofia, humanidades y literatura. El modelo base es MethosPi/aurelia-9b y esta cuantizacion la publica mradermacher, un autor conocido por generar cuantizaciones GGUF de terceros con ficheros imatrix para llama.cpp y derivados.

El modelo parte de una arquitectura transformer densa (no MoE, ya que no hay parametros activos diferenciados) y se ha entrenado con datasets como anakin87/fine-instructions-ita-70k, wikipedia, project gutenberg y italian-culture-midtrain-v2, lo que explica su especializacion en prosa y conocimiento cultural italiano. La cuantizacion i1 (imatrix) permite desplegarlo en hardware de consumo desde 4,1 GB (Q2_K) hasta 5,9 GB (Q4_K_M), con calidad razonable para uso conversacional.

La relevancia de esta ficha es practica: ofrece una via de despliegue local para un modelo de nicho linguistico (italiano y latin) con licencia Apache 2.0, algo poco comun en modelos especializados en humanidades. La informacion disponible es limitada en cuanto a arquitectura interna, datos de entrenamiento y benchmarks, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): Q2_K, IQ3_XXS, IQ3_M, Q3_K_M, Q4_K_S, IQ4_NL, Q4_K_M; versiones estaticas adicionales en repositorio paralelo |
| Idiomas soportados | Italiano (it), latin (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); el modelo base en safetensors/transformers |
| Tamano del repositorio | 94,3 GB (incluye todos los quants y el fichero imatrix) |
| Modelo base | MethosPi/aurelia-9b |
| Cuantizador | mradermacher |
| Metodo de cuantizacion | weighted/imatrix (i1) |
| Fichero imatrix | aurelia-9b.imatrix.gguf (0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de aproximadamente 9,2 B de parametros, segun los metadatos del Hub. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, type de atencion (MHA/GQA/MQA) ni si emplea alguna innovacion como decodificacion especulativa o atencion lineal. El modelo base MethosPi/aurelia-9b se publica en formato transformers y ha sido cuantizado por mradermacher mediante el metodo i1 con fichero imatrix, lo que indica que la cuantizacion se ha calibrado con un conjunto de datos representativo para minimizar la perdida de calidad.

Los datasets declarados en la model card son anakin87/fine-instructions-ita-70k (instrucciones en italiano), wikimedia/wikipedia, manu/project_gutenberg (literatura de dominio publico) y FinancialSupport/italian-culture-midtrain-v2 (cultura italiana). Esta combinacion sugiere un entrenamiento orientado a instrucciones conversacionales en italiano, con refuerzo de conocimiento enciclopedico y literario. No se indica el numero total de tokens de entrenamiento, la composicion exacta ni si se aplicaron tecnicas de RLHF, DPO o SFT, por lo que estos datos se consideran no disponibles. La model card menciona etiquetas relacionadas con stoicism y philosophy, lo que apunta a un ajuste tematico hacia filosofia estoica y humanidades, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de texto conversacional en italiano y latin, con especializacion en prosa literaria, filosofia estoica y humanidades.
- Comprension y generacion de texto en registro culto y literario, gracias al entrenamiento con Project Gutenberg y Wikipedia.
- Capacidad de seguir instrucciones en italiano (dataset fine-instructions-ita-70k), orientada a tareas de asistencia conversacional.
- El modelo base se describe como "conversational" en los tags, por lo que soporta dialogos multi-turno, aunque no se especifica la longitud de contexto efectiva.
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de vision, audio o multimodalidad. La model card indica que "this is a vision model" como aviso generico de la plantilla de mradermacher, pero no hay ficheros mmproj en este repositorio ni evidencia de capacidades visuales en el modelo base; debe tratarse como no confirmado.
- Capacidades multilingues limitadas a italiano y latin segun los tags del Hub.

## Casos de uso

- Asistencia conversacional en italiano para dominios culturales: el modelo puede gestionar dialogos multi-turno sobre literatura, historia o filosofia italiana, aprovechando su entrenamiento con Wikipedia y Project Gutenberg. Es adecuado para chatbots educativos o de museos virtuales en italiano.
- Generacion de contenido editorial en italiano: redaccion de articulos, resenas o textos divulgativos sobre humanidades y filosofia estoica, con un registro culto derivado de los datos literarios de entrenamiento.
- Traduccion y apoyo al estudio de latin: dado que el modelo declara soporte de latin, puede emplearse como apoyo en traduccion de textos clasicos o en explicaciones gramaticales, aunque la calidad no esta verificada con benchmarks.
- Tutoria de filosofia y estoicismo: respuestas guiadas sobre textos estoicos, maximas y conceptos filosoficos, con un tono coherente con el ajuste tematico declarado en los tags.
- Despliegue local en entornos con recursos limitados: al disponer de cuants GGUF desde 4,1 GB (Q2_K) hasta 5,9 GB (Q4_K_M), puede ejecutarse en portatiles con GPU de consumo o incluso en CPU via llama.cpp, para prototipos de aplicaciones en italiano sin depender de la nube.
- Generacion de texto literario y creativo en italiano: continuacion de relatos, poemas o ensayos con estilo clasico, aprovechando el corpus de Project Gutenberg.
- Investigacion en PLN para lenguas minoritarias: el modelo puede servir como base para experimentos de evaluacion o fine-tuning en italiano y latin, con licencia Apache 2.0 que facilita su uso academico y comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes, ni comparaciones con modelos similares. Tampoco se proporcionan datos de perplejidad (PPL) para los distintos niveles de cuantizacion, aunque la model card enlaza a una grafica generica de ikawrakow sobre calidad de cuantizaciones, no especifica para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, basada en el tamano de los ficheros GGUF):
  - Q2_K: ~4,1 GB de pesos, ~5-6 GB de VRAM total con contexto moderado.
  - IQ3_XXS: ~4,2 GB de pesos, ~5-6 GB de VRAM.
  - IQ3_M: ~4,7 GB de pesos, ~6-7 GB de VRAM.
  - Q3_K_M: ~4,9 GB de pesos, ~6-7 GB de VRAM.
  - Q4_K_S: ~5,6 GB de pesos, ~7-8 GB de VRAM.
  - IQ4_NL: ~5,7 GB de pesos, ~7-8 GB de VRAM.
  - Q4_K_M: ~5,9 GB de pesos, ~8-9 GB de VRAM (recomendado por el autor como "fast, recommended").
- GPU recomendadas: para Q4_K_M, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 en adelante son suficientes; para cuantizaciones menores, una RTX 3060 de 8 GB o incluso una GTX 1660 de 6 GB con Q2_K/IQ3 podria funcionar. En entornos de servidor, A100, H100 o L40S sobran para este tamano, aunque no son necesarias.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 8 GB o mas para Q4_K_M, y en GPU de 6 GB para cuantizaciones Q2_K o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI para este formato, aunque el modelo base en transformers podria desplegarse con esos motores si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles. No se proporcionan datos de tokens por segundo ni de latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| aurelia-9b-i1-GGUF (este) | ~9,2 B | No disponible | it, la | Apache 2.0 | GGUF i1 | Especializado en humanidades, filosofia estoica y literatura italiana |
| MethosPi/aurelia-9b (base) | ~9,2 B | No disponible | it, la | Apache 2.0 | safetensors/transformers | Modelo original sin cuantizar; misma especializacion |
| mradermacher/aurelia-9b-GGUF (estatico) | ~9,2 B | No disponible | it, la | Apache 2.0 | GGUF estatico | Mismos pesos, cuantizacion estatica sin imatrix; incluye posibles mmproj |
| Modelos italianos genericos de ~7-9 B (p. ej. variantes de Mistral/Llama afinadas en italiano) | 7-9 B | Variable, no disponible en esta informacion | it (y otros) | Variable | safetensors/GGUF | No se dispone de datos concretos en la informacion proporcionada para una comparacion numerica |

No se dispone de benchmarks ni de datos de contexto para establecer una comparativa cuantitativa con alternativas. La comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento con Wikipedia, Project Gutenberg y datasets de cultura italiana puede introducir sesgos culturales y de registro culto, con posible infrarepresentacion de variantes dialectales o registro coloquial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como todo modelo de 9 B, es probable que alucine en preguntas historicas o filosoficas detalladas, especialmente en latin.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible, lo que impide garantizar dialogos multi-turno largos. El soporte de latin no esta verificado con benchmarks y puede ser limitado. No se declara soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero el modelo base y los datasets subyacentes pueden tener sus propias condiciones (por ejemplo, Project Gutenberg es dominio publico, pero los datasets de instrucciones pueden tener licencias especificas no detalladas aqui).
- Caveats para produccion: la cuantizacion i1 con imatrix puede degradar la calidad en cuantizaciones bajas (Q2_K, IQ3_XXS); el autor recomienda Q4_K_M para un equilibrio rapido y de calidad. El aviso de "vision model" en la model card es generico de la plantilla y no debe interpretarse como capacidad visual confirmada. No hay datos de throughput ni de latencia para planificar despliegues en produccion. El repositorio ocupa 94,3 GB, lo que puede ser un inconveniente para descargas completas; conviene descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/aurelia-9b-i1-GGUF
- Modelo base: https://huggingface.co/MethosPi/aurelia-9b
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/aurelia-9b-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#aurelia-9b-i1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
- Dataset de instrucciones en italiano: https://huggingface.co/datasets/anakin87/fine-instructions-ita-70k
- Dataset de cultura italiana: https://huggingface.co/datasets/FinancialSupport/italian-culture-midtrain-v2
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
