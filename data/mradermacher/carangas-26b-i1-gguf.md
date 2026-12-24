# mradermacher/Carangas-26B-i1-GGUF

## Resumen

Carangas-26B-i1-GGUF es la version cuantizada en formato GGUF del modelo Carangas-26B, desarrollado por Carangueijo-Labs y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 26.070.385.152 parametros (aproximadamente 26B) con arquitectura descrita en sus etiquetas como "looped-moe" (mixture of experts con bucles), orientado a conversacion y con soporte para portugues (pt-br, Brasil) e ingles. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que ofrece cuantizaciones GGUF con imatrix (metodo i1) en un rango muy amplio de niveles de compresion, desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que permite desplegar un modelo de 26B en hardware de consumo o en servidores con VRAM limitada. El repositorio incluye ademas un archivo imatrix para generar cuantizaciones propias y una nota que indica que se trata de un modelo con capacidad de vision, cuyos archivos mmproj se alojan en el repositorio estatico.

El modelo base fue publicado por Carangueijo-Labs y esta etiquetado con los tags portuguese, pt-br, brazil, carangas, looped-moe y apache-2.0. No se dispone de informacion detallada sobre datos de entrenamiento, longitud de contexto ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (segun etiqueta "looped-moe" del modelo base); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; incluye archivo imatrix |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Carangueijo-Labs/Carangas-26B emplea una arquitectura etiquetada como "looped-moe", es decir, una variante de mixture of experts con mecanismos de bucle (looping) en las capas. No se dispone de detalles sobre el numero de expertos, el numero de capas, la dimension oculta ni el mecanismo exacto de enrutamiento. El modelo tiene 26.070.385.152 parametros totales, aunque no se especifica cuantos estan activos por token.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card tambien menciona que se trata de un modelo con capacidad de vision, pero los archivos mmproj correspondientes no estan en este repositorio sino en el repositorio estatico de cuantizaciones (mradermacher/Carangas-26B-GGUF). Las cuantizaciones i1 utilizan un archivo imatrix (Carangas-26B.imatrix.gguf, 0,2 GB) para mejorar la calidad de los niveles de cuantizacion bajos.

## Capacidades

- Generacion de texto conversacional en portugues (pt-br) e ingles.
- Razonamiento y generacion de codigo: no hay informacion especifica que confirme estas capacidades, aunque son habituales en modelos de este tamano; no disponible como dato verificado.
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision, con archivos mmproj en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a portugues e ingles segun los metadatos.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidad de audio: no disponible.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo esta etiquetado como conversacional y soporta pt-br, por lo que puede gestionar conversaciones multi-turno en ese idioma. La longitud de contexto no esta documentada, por lo que habria que validarla antes de usarlo con historiales largos.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (entre 9,7 GB y 14,3 GB) permiten ejecutar un modelo de 26B en GPUs consumer con 12-16 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos completos.
- Inferencia en servidores con VRAM limitada: las cuantizaciones Q4_K_M (17,6 GB) o Q5_K_M (20,0 GB) ofrecen un equilibrio calidad/tamano adecuado para GPUs de 24 GB como la RTX 4090 o la A5000.
- Generacion de cuantizaciones propias: el repositorio incluye el archivo imatrix (0,2 GB), lo que permite a desarrolladores generar cuantizaciones personalizadas con llama.cpp para ajustar el equilibrio entre calidad y tamano.
- Aplicaciones de vision: si se descargan los archivos mmproj del repositorio estatico, el modelo puede emplearse en tareas de comprension de imagenes combinadas con texto en portugues o ingles, aunque no se detallan las capacidades exactas.
- Experimentacion e investigacion: la licencia Apache 2.0 facilita el uso comercial y la modificacion, por lo que es adecuado para prototipos y evaluacion de arquitecturas looped-MoE en entornos de investigacion.
- Traduccion y procesamiento de texto portugues-ingles: el soporte bilingue pt/en permite tareas de traduccion o resumen entre ambos idiomas, sujeto a validacion empirica de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~8,7 GB; IQ2_M ~10,8 GB; IQ3_M ~13,0 GB; IQ4_XS ~14,5 GB; Q4_K_M ~17,6 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB. A estas cifras hay que sumar el espacio para la cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M o Q5_K_M; A5000 (24 GB) similar; A100 (40/80 GB) o H100 (80 GB) para cuantizaciones altas y contextos largos.
- Cabe en GPU consumer: si, en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3; en GPUs de 24 GB con cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui). El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia tipo Hugging Face. No se indica soporte de vLLM o TGI para el formato GGUF.
- Latencia y throughput estimados: no disponible.
- Nota: el modelo base esta en formato transformers, por lo que tambien puede desplegarse con vLLM o TGI si se dispone de VRAM suficiente para los pesos completos (aprox. 52 GB en fp16).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, parametros activos) que permitan una comparativa rigurosa con alternativas. Como referencia estructural, se comparan modelos de tamano similar en la misma categoria (MoE de ~26B con cuantizaciones GGUF):

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Carangas-26B (i1-GGUF) | 26B (looped-MoE) | no disponible | Apache 2.0 | Si (i1/imatrix) |
| Alternativas MoE ~20-30B | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables. Se recomienda evaluar Carangas-26B frente a otros MoE de tamano similar (por ejemplo, modelos de la familia Mixtral o Qwen MoE) mediante pruebas propias, ya que no hay benchmarks publicados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, existe riesgo, especialmente en idiomas o dominios poco representados en el entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados se limitan a portugues e ingles segun los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y las cuantizaciones deben conservar los avisos de licencia.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q3) degradan la calidad; la model card advierte explicitamente de que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality". Para produccion se recomienda Q4_K_M o superior.
- Capacidad de vision: los archivos mmproj no estan en este repositorio; hay que descargarlos del repositorio estatico para usar la vision.
- Arquitectura looped-MoE: al ser una arquitectura poco comun, puede haber problemas de compatibilidad con algunos runtimes o herramientas de inferencia; conviene verificar el soporte en llama.cpp antes de desplegar.
- El repositorio tiene un tamano de 311,6 GB, por lo que la descarga completa de todas las cuantizaciones es muy costosa; se recomienda descargar solo el archivo deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-26B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Carangas-26B-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Carangas-26B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
