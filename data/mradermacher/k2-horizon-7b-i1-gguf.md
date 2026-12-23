# mradermacher/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo K2-Horizon-7B, un modelo denso de aproximadamente 9.000 millones de parametros publicado por IFM (Instituto de Fundamentos de Modelos) y cuantizado por mradermacher. El modelo base esta entrenado sobre los conjuntos de datos IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, lo que indica un enfasis explicito en razonamiento de codigo, matematicas y comportamientos conversacionales.

La relevancia de este repositorio es practica: ofrece el modelo en formato GGUF en un rango amplio de niveles de cuantizacion (desde IQ1_S de 2,6 GB hasta Q6_K de 7,5 GB), lo que permite ejecutarlo en hardware de consumo y en servidores sin GPU dedicada mediante llama.cpp u Ollama. La licencia Apache 2.0 y su condicion de modelo de pesos abiertos lo hacen apto para uso comercial sin restricciones adicionales conocidas.

El modelo esta orientado exclusivamente al idioma ingles segun los metadatos del Hub, y no se dispone de informacion publicada sobre su arquitectura interna, longitud de contexto o resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalle interno no disponible) |
| Parametros totales | 8.999.178.240 (aproximadamente 9.000 millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors no forma parte de este repo |

## Arquitectura y entrenamiento

K2-Horizon-7B es un modelo denso de aproximadamente 9.000 millones de parametros, segun los metadatos del Hub. La model card del repositorio de cuantizacion no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de normalizacion ni si emplea atencion lineal o decodificacion especulativa), por lo que esos datos deben considerarse no disponibles en la informacion proporcionada.

Los conjuntos de datos declarados para el modelo base son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors. Esta combinacion sugiere un entrenamiento en dos fases: una base de preentrenamiento general (TxT360-v2) y fases especificas de razonamiento en codigo y matematicas, ademas de datos orientados a comportamientos de preentrenamiento. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La cuantizacion de este repositorio emplea el metodo i1 de mradermacher con fichero imatrix (importance matrix), que calibra la perdida de precision por capa en funcion de la activacion observada en un corpus de calibracion. El autor indica que las cuantizaciones IQ suelen ofrecer mejor relacion calidad/tamano que las cuantizaciones no-IQ de tamano equivalente, y que Q4_K_M es la opcion recomendada por equilibrio entre velocidad y calidad.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantillas de chat (el tag conversational aparece en los metadatos).
- Razonamiento en codigo, respaldado por el conjunto IFM/Code-Reasoning del entrenamiento.
- Razonamiento matematico, respaldado por el conjunto IFM/Math-Reasoning.
- Capacidades de razonamiento multi-paso derivadas de los datos de entrenamiento orientados a reasoning.
- Ejecucion local en CPU y GPU mediante llama.cpp, Ollama y otros runtimes compatibles con GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en un IDE o en un flujo de revision de codigo ejecutandose en una estacion de trabajo con GPU de consumo, usando la cuantizacion Q4_K_M (5,7 GB) para mantener latencia baja y calidad cercana al modelo original.
- Generacion de codigo en pipelines de CI/CD: con la cuantizacion Q5_K_M o Q6_K en un servidor con GPU, puede emplearse para generar tests, documentacion o parches automaticos en tareas de integracion continua, aprovechando el entrenamiento en Code-Reasoning.
- Tutoria o resolucion de problemas matematicos en ingles: el modelo esta entrenado con Math-Reasoning, por lo que es adecuado para explicar pasos intermedios en problemas de algebra, calculo o estadistica en entornos educativos.
- Despliegue en portatiles o equipos sin GPU dedicada: las cuantizaciones IQ2_M (3,6 GB) o IQ3_M (4,5 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama, util para prototipado y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 25 niveles de cuantizacion mas el fichero imatrix, lo que permite medir empiricamente el impacto de la cuantizacion en perplejidad y calidad de respuesta para un caso de uso concreto.
- Generacion de texto en ingles para tareas de analisis o resumen: con la cuantizacion Q6_K (7,5 GB) en una GPU de 12-16 GB se obtiene una calidad practicamente equivalente a la del modelo sin cuantizar.
- Base para fine-tuning ligero o destilacion: al estar bajo licencia Apache 2.0 y en formato GGUF, puede servir como referencia para experimentos de evaluacion, aunque para fine-tuning conviene partir del modelo base IFM/K2-Horizon-7B en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-IQ1_S (2,6 GB): cabe en GPU de 4 GB o en CPU con 6-8 GB de RAM.
  - i1-IQ2_M (3,6 GB): cabe en GPU de 6 GB.
  - i1-IQ3_M (4,5 GB): cabe en GPU de 8 GB.
  - i1-Q4_K_M (5,7 GB): recomendado; cabe en GPU de 8 GB con margen para contexto moderado.
  - i1-Q5_K_M (6,6 GB): requiere GPU de 10-12 GB.
  - i1-Q6_K (7,5 GB): requiere GPU de 12-16 GB.
- Overhead adicional: debe sumarse el espacio para la cache KV, que depende de la longitud de contexto configurada (no disponible en la informacion proporcionada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para las cuantizaciones Q4_K_M a Q6_K; A100 o H100 no son necesarias para un modelo de 9.000 millones de parametros, pero permiten mayor throughput y contextos mas largos.
- Cabe en consumer GPU: si, desde una GTX 1660 6 GB con cuantizaciones IQ2/IQ3 hasta una RTX 4090 con Q6_K y contexto extendido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base IFM/K2-Horizon-7B en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-i1-GGUF (este) | ~9.000 M | no disponible | Apache 2.0 | GGUF (25 cuantizaciones) | Entrenado en Code-Reasoning y Math-Reasoning; solo ingles |
| IFM/K2-Horizon-7B (modelo base) | ~9.000 M | no disponible | Apache 2.0 | safetensors | Version sin cuantizar; necesaria para vLLM/TGI y fine-tuning |
| mradermacher/K2-Horizon-7B-GGUF | ~9.000 M | no disponible | Apache 2.0 | GGUF (cuantizaciones estaticas) | Mismo modelo con cuantizaciones sin imatrix; alternativa a este repo |
| Otros modelos densos de ~7-9B en GGUF | 7.000-9.000 M | no disponible | variable | GGUF | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de K2-Horizon-7B con alternativas de la misma categoria, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Idioma: el modelo esta declarado solo para ingles (en); su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Longitud de contexto: no disponible en la informacion proporcionada; debe verificarse en la model card del modelo base IFM/K2-Horizon-7B antes de disenar aplicaciones con contexto largo.
- Benchmarks: no hay resultados publicados en la informacion disponible, por lo que no es posible validar cuantitativamente su calidad frente a modelos de tamano similar.
- Cuantizacion: las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate". Para produccion se recomienda Q4_K_M o superior.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 9.000 millones de parametros, puede generar contenido plausible pero incorrecto, especialmente en tareas de codigo o matematicas sin verificacion posterior.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; el entrenamiento en un corpus mayoritariamente en ingles puede introducir sesgos culturales y linguisticos.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Formato: al ser GGUF, no es directamente compatible con vLLM o TGI; para esos motores debe usarse el modelo base en safetensors.
- Repositorio de 108,7 GB: descargar el repositorio completo es innecesario; conviene descargar solo el fichero de cuantizacion deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/K2-Horizon-7B-GGUF
- Pagina de overview del autor para este modelo: https://hf.tst.eu/model#K2-Horizon-7B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web del autor (nethype GmbH): https://www.nethype.de/
