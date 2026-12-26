# mradermacher/Super-Carangas-4B-i1-GGUF

## Resumen
Super-Carangas-4B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Super-Carangas-4B, desarrollado por Carangueijo-Labs y cuantizado por mradermacher mediante el metodo i1 (imatrix). El modelo base es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2B) orientado a conversacion, con enfoque en portugues de Brasil (pt-br) e ingles, segun las etiquetas de la model card. La model card del cuantizador no proporciona detalles de arquitectura, contexto ni datos de entrenamiento del modelo original.

La relevancia de esta publicacion radica en que ofrece un rango muy amplio de niveles de cuantizacion GGUF (desde i1-IQ1_S de 1,6 GB hasta i1-Q6_K de 3,6 GB), lo que permite ejecutar un modelo de 4B en hardware de consumo modesto, incluidos equipos con 4-8 GB de VRAM o incluso CPU. El repositorio fue creado el 23 de diciembre de 2026 y acumula 1846 descargas.

Se trata, por tanto, de una ficha centrada en la distribucion cuantizada y no en el modelo original; los datos tecnicos completos del modelo base (arquitectura, contexto, dataset) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican weight-space-programming y distillation; no se detalla la arquitectura subyacente) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (rango de 1,6 a 3,6 GB) |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/Hugging Face |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base Carangueijo-Labs/Super-Carangas-4B. Las etiquetas de la model card mencionan "weight-space-programming" y "distillation", lo que sugiere que el modelo se ha obtenido o ajustado mediante tecnicas de programacion en el espacio de pesos y destilacion, pero no se aportan detalles sobre capas, tipo de atencion, numero de cabezas ni composicion del dataset.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion de los datos, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica concreta del proceso de cuantizacion es que se empleo el metodo i1 de mradermacher con fichero imatrix (Super-Carangas-4B.imatrix.gguf, 0,1 GB), generado a partir del modelo base, con convert_type hf y output_tensor_quantised 1, segun los comentarios de la model card. Se indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades
- Generacion de texto conversacional en portugues de Brasil e ingles, segun las etiquetas de la model card (tag conversational).
- Ejecucion local en entornos con llama.cpp, Ollama y otras herramientas compatibles con GGUF, al ser un repositorio GGUF con tag endpoints_compatible.
- Ajuste fino de compromiso tamano/calidad/velocidad mediante la eleccion del nivel de cuantizacion (desde IQ1_S hasta Q6_K).
- Posibilidad de generar cuantizaciones propias a partir del fichero imatrix proporcionado.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible (no se documentan en la informacion proporcionada).
- Capacidades multilingues adicionales: no disponible.
- Modos especiales (thinking, audio): no disponible.

## Casos de uso
- Despliegue en portatiles y equipos de desarrollo sin GPU dedicada: con las cuantizaciones i1-Q4_K_S (2,7 GB) o i1-Q4_K_M (2,8 GB), el modelo puede ejecutarse en CPU con llama.cpp u Ollama, lo que resulta adecuado para pruebas locales y prototipado de asistentes en portugues.
- Aplicaciones de chat en portugues de Brasil con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que sirve para prototipos de atencion al cliente o asistentes internos en entorno controlado.
- Experimentacion academica con tecnicas de cuantizacion: el repositorio incluye el fichero imatrix y 26 variantes cuantizadas, lo que permite comparar degradacion de calidad entre IQ1_S (1,6 GB) y Q6_K (3,6 GB) sobre un mismo modelo base.
- Integracion en pipelines de generacion de texto en entornos con memoria limitada: modelos de 3,2 GB (i1-Q5_K_M) caben en GPUs de gama media y permiten procesar lotes pequenos en servidores de bajo coste.
- Evaluacion comparativa de modelos destilados en portugues: util para investigadores que quieran medir el efecto de la destilacion y la cuantizacion en tareas de conversacion en pt-br frente al modelo base en precision completa.
- Pruebas de concepto de asistentes conversacionales bilingues pt-en: el modelo declara soporte para portugues e ingles, por lo que puede usarse en demos de chatbot bilingue siempre que se valide la calidad con pruebas propias, dado que no hay benchmarks publicados.
- Generacion de datasets sinteticos de texto en portugues en entornos sin acceso a APIs externas: con cuantizaciones Q4 o superiores para un compromiso razonable de calidad, aunque se recomienda validacion humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,6 GB con i1-IQ1_S, 2,0 GB con i1-Q2_K_S, 2,4 GB con i1-Q3_K_M, 2,8 GB con i1-Q4_K_M y 3,6 GB con i1-Q6_K (solo pesos; habria que sumar la memoria del contexto y del runtime, no disponible en la informacion).
- GPU recomendadas: no se especifican en la informacion; por tamano de pesos, cualquier GPU con al menos 4-6 GB de VRAM puede alojar cuantizaciones Q4 o Q5, y GPUs de 8 GB o mas pueden usar Q6_K con margen para contexto.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM usando cuantizaciones de 2,7 a 3,2 GB, y tambien en CPU via llama.cpp y Ollama.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (por ejemplo, Ollama, segun las practicas habituales para este formato); el repositorio lleva el tag endpoints_compatible. No se documenta soporte de vLLM o TGI en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones completas del modelo base, por lo que no es posible establecer una comparativa cuantitativa con alternativas de 4B. A modo de referencia estructural, se compara con la version en precision completa y con la version estatica de cuantizaciones del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Super-Carangas-4B-i1-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF (i1/imatrix) | 1846 descargas, publicado el 23-12-2026 |
| mradermacher/Super-Carangas-4B-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF (cuantizacion estatica) | enlazado desde la model card |
| Carangueijo-Labs/Super-Carangas-4B | 4,2B | no disponible | Apache 2.0 | transformers (Hugging Face) | modelo base |

No se identifican en la informacion otros modelos comparables de terceros.

## Limitaciones y advertencias
- La model card no documenta la arquitectura, la ventana de contexto, el dataset de entrenamiento ni los datos de evaluacion del modelo base; cualquier uso en produccion deberia ir precedido de una evaluacion propia.
- Las cuantizaciones muy agresivas (IQ1_S, IQ1_M, IQ2_XXS) estan marcadas por el propio cuantizador como "for the desperate", "mostly desperate" o "very low quality", por lo que no son recomendables para tareas que requieran precision.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: el modelo declara portugues (pt, pt-br) e ingles; no hay informacion sobre otros idiomas.
- Licencia Apache 2.0 en el modelo base y en la distribucion cuantizada, lo que en principio permite uso comercial, pero conviene verificar la model card del modelo original por si existieran condiciones adicionales no reflejadas en el README del cuantizador.
- El repositorio ocupa 54,5 GB por la suma de todas las variantes de cuantizacion; descargar solo los ficheros necesarios para evitar consumo innecesario de disco y ancho de banda.
- No se proporcionan datos de latencia, throughput ni requisitos de memoria del runtime, por lo que las estimaciones de hardware son aproximadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Super-Carangas-4B-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Super-Carangas-4B-i1-GGUF
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Super-Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Fichero imatrix: https://huggingface.co/mradermacher/Super-Carangas-4B-i1-GGUF/resolve/main/Super-Carangas-4B.imatrix.gguf
- Guia de uso de ficheros GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
