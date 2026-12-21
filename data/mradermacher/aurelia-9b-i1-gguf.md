# mradermacher/aurelia-9b-i1-GGUF

## Resumen

aurelia-9b-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con metodo imatrix (i1), del modelo aurelia-9b de MethosPi, publicada por el usuario mradermacher. El modelo base es un transformer de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) afinado para italiano y latin, con enfasis declarado en estoicismo, filosofia, humanidades y literatura. La model card tambien lo describe como modelo de vision, si bien los ficheros mmproj se alojan en el repositorio estatico hermano y no en este.

El interes practico de este repositorio es que ofrece el modelo en formato GGUF listo para llama.cpp, Ollama y otros motores de inferencia local, con un abanico de cuantizaciones que va desde 3,1 GB (i1-IQ1_S) hasta 7,7 GB (i1-Q6_K), lo que permite ejecutarlo en GPU de consumo. El repositorio acumula 3.487 descargas y esta publicado bajo licencia Apache 2.0. La fecha de creacion registrada en el Hub es 2026-12-17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles concretos no disponibles) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; incluye fichero imatrix |
| Idiomas soportados | Italiano (it) y latin (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion o mecanismo de posicionamiento). Los metadatos indican que es un modelo de tipo transformer con 9,2 mil millones de parametros, derivado de MethosPi/aurelia-9b, y que el proceso de cuantizacion empleo el formato i1 de mradermacher con fichero imatrix (importancia calibrada), lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

Los datasets listados en la model card son anakin87/fine-instructions-ita-70k, wikimedia/wikipedia, manu/project_gutenberg y FinancialSupport/italian-culture-midtrain-v2. Esto sugiere un entrenamiento combinando instrucciones en italiano, texto enciclopedico, literatura de dominio publico y un midtrain de cultura italiana. No se indica el numero total de tokens, la composicion exacta ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento de fusion (merged) ni el afinado con Unsloth que aparecen en las etiquetas.

## Capacidades

- Generacion de texto conversacional en italiano y latin, con orientacion a temas de filosofia, estoicismo, humanidades y literatura.
- Capacidad multimodal de vision segun la model card ("This is a vision model"), con ficheros mmproj alojados en el repositorio estatico mradermacher/aurelia-9b-GGUF.
- Instrucciones conversacionales (etiqueta "conversational") y ajuste fino sobre instrucciones en italiano.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en italiano para consultas culturales y filosoficas: el modelo esta afinado sobre instrucciones en italiano y datasets de cultura italiana, por lo que resulta adecuado para bots de atencion en italiano con tematica humanistica.
- Generacion y analisis de textos literarios: el uso de Project Gutenberg y Wikipedia en el entrenamiento lo hace util para tareas de resumen, analisis y continuacion de textos clasicos.
- Traduccion y explicacion de textos en latin: es uno de los pocos modelos con latin declarado entre sus idiomas, adecuado para glosas, traduccion asistida y comentario de pasajes.
- Educacion y tutorizacion en humanidades: explicacion de corrientes filosoficas, autores estoicos y contexto historico, con respuestas en italiano.
- Despliegue local en estaciones de trabajo sin GPU dedicada: las cuantizaciones i1-Q4_K_M (5,9 GB) o i1-Q4_K_S (5,6 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama.
- Prototipado rapido de aplicaciones RAG sobre corpus italianos: el formato GGUF y la compatibilidad con endpoints facilitan integrarlo en pipelines de recuperacion aumentada sobre documentacion en italiano.
- Analisis de imagenes con el fichero mmproj del repositorio estatico: si se necesita la capacidad de vision declarada, habria que descargar el mmproj desde mradermacher/aurelia-9b-GGUF y cargarlo junto al GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con i1-Q2_K o i1-IQ2_XXS; entre 5,5 y 6 GB con i1-Q4_K_S / i1-Q4_K_M; alrededor de 7,7 GB con i1-Q6_K (mas overhead de contexto KV).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 o superiores para las cuantizaciones Q4 y Q5; A100 o H100 no son necesarias para un modelo de 9 B, pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; con 6 GB conviene bajar a IQ3 o Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; el modelo base puede servirse con transformers y, previsiblemente, vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, los modelos de 9 B en GGUF suelen compararse con la familia Mistral 7B o Gemma 2 9B, pero no hay datos verificables en esta ficha para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| aurelia-9b-i1-GGUF | 9,2 B | no disponible | it, la | Apache 2.0 | GGUF |
| Alternativas de 7-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con Wikipedia y Project Gutenberg puede introducir sesgos de dominio humanistico y de estilo enciclopedico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de datos historicos o filosoficos conviene verificar las afirmaciones.
- Limitaciones de contexto o idioma: la ventana de contexto no esta documentada y los idiomas declarados son solo italiano y latin; el rendimiento en castellano u otras lenguas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; debe revisarse la licencia del modelo base MethosPi/aurelia-9b, que en los metadatos figura como apache-2.0.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- El repositorio pesa 114,7 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- La capacidad de vision requiere ficheros mmproj adicionales que no estan en este repositorio, sino en el estatico.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/aurelia-9b-i1-GGUF
- Repositorio estatico con mmproj: https://huggingface.co/mradermacher/aurelia-9b-GGUF
- Modelo base: https://huggingface.co/MethosPi/aurelia-9b
- Vista general de cuantizaciones: https://hf.tst.eu/model#aurelia-9b-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset de instrucciones en italiano: https://huggingface.co/datasets/anakin87/fine-instructions-ita-70k
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset de cultura italiana: https://huggingface.co/datasets/FinancialSupport/italian-culture-midtrain-v2
