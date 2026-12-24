# mradermacher/Goetia-31B-v1-GGUF

## Resumen

Goetia-31B-v1-GGUF es el repositorio de cuantizaciones GGUF del modelo Goetia-31B-v1, distribuido por mradermacher a partir de los pesos originales de Naphula-Archives. Se trata de un modelo de lenguaje de aproximadamente 30.700 millones de parametros orientado a escritura creativa, generacion de ficcion, construccion de tramas y roleplay, con soporte para generos como ciencia ficcion, romance y terror.

El modelo base es un merge de modelos Mistral, construido con mergekit, y ha sido calibrado en cuantizacion usando el dataset OccultAI/illuminati_imatrix_v1. La relevancia de este repositorio radica en que ofrece pesos GGUF listos para usar con llama.cpp y Ollama, lo que permite ejecutar un modelo de 31B en hardware local mediante cuantizaciones de entre 12 GB (Q2_K) y 32,7 GB (Q8_0), algo inviable con los pesos en precision completa.

El modelo esta publicado bajo licencia Apache 2.0 que, segun enlaza la model card, apunta al texto de licencia de Gemma 4 de Google. El repositorio tiene 2.596 descargas y una actualizacion reciente a diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral (modelo base fusionado con mergekit) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y quants imatrix en repo i1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (tambien existe el modelo base en float32) |

## Arquitectura y entrenamiento

El modelo base es un merge creado con mergekit a partir de modelos Mistral, segun las etiquetas del repositorio. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, cabezas de atencion o dimensiones del model), ni sobre la composicion exacta de los modelos que se fusionaron.

Tampoco se especifica el volumen de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La model card menciona el dataset OccultAI/illuminati_imatrix_v1, pero aparece como dataset asociado a la calibracion de las cuantizaciones (imatrix), no como corpus de entrenamiento del modelo. Las cuantizaciones se han generado con cuantizacion static en float32 y tensor-level quantization, y el autor indica que tambien ofrece quants ponderados con imatrix en el repositorio Goetia-31B-v1-i1-GGUF.

## Capacidades

- Generacion de texto y escritura creativa en ingles, orientada a ficcion y prosa vivida ("vivid prosing").
- Generacion de tramas y subtramas, y continuacion de escenas.
- Storytelling en multiples generos: ciencia ficcion, romance, terror y otros.
- Roleplay conversacional (etiqueta "conversational" y "rp").
- Incorporacion de lenguaje coloquial y tacos ("swearing"), segun las etiquetas del autor.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multietapa: no disponible.
- Modalidad vision o audio: no disponible.
- Modo de pensamiento explicito ("thinking mode"): no disponible.
- Multilingue: el repositorio declara unicamente ingles.

## Casos de uso

- Generacion de novelas y relatos largos: el modelo puede redactar capitulos completos y mantener coherencia de prosa y genero, aprovechando su caracterizacion como modelo especializado en ficcion y "vivid writing".
- Escritura asistida de guiones y continuacion de escenas: el autor lo etiqueta explicitamente para "scene continue", por lo que encaja en flujos donde se entrega una escena candidata y se pide su continuacion con estilo homogeneo.
- Roleplay y personajes interactivos: las etiquetas "rp", "roleplaying" y "conversational" indican que el modelo es adecuado para bots de personaje en aplicaciones de chat o juegos de rol textual.
- Generacion de tramas y subtramas para herramientas de escritura: util en asistentes de escritura que proponen arcos narrativos, subtramas o giros argumentales a partir de una premisa.
- Ficcion de terror y generos especificos: las etiquetas "horror" y "all genres" sugieren uso en contenido de nicho donde se requiere tono atmosferico y lenguaje explicito.
- Prototipado local de aplicaciones creativas en GPU de consumo: las cuantizaciones Q4_K_M (18,8 GB) y Q3_K_M (15,4 GB) permiten desplegar un modelo de 31B en estaciones de trabajo con una unica GPU de 24 GB, para pruebas de generacion narrativa sin dependencia de la nube.
- Investigacion sobre fusiones de modelos: al ser un merge Mistral publico, sirve como objeto de estudio de tecnicas de mergekit y del efecto de la cuantizacion sobre modelos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto KV. En la practica: Q2_K ~12,0 GB; Q3_K_S ~13,9 GB; Q3_K_M ~15,4 GB; Q3_K_L ~16,7 GB; IQ4_XS ~17,0 GB; Q4_K_S ~17,9 GB; Q4_K_M ~18,8 GB; Q5_K_S ~21,4 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB; Q8_0 ~32,7 GB.
- GPU recomendadas: para Q4_K_M o Q4_K_S, una GPU de 24 GB (RTX 4090, RTX A6000) deja margen para contexto; para Q6_K y Q8_0 se recomienda A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q3_K_M o inferiores o descarga parcial a RAM; en GPUs de 12 GB solo con Q2_K y contexto muy reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. El repositorio tambien incluye la etiqueta "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goetia-31B-v1-GGUF (este) | ~30,7B | No disponible | Escritura creativa, ficcion, roleplay | Apache 2.0 | GGUF + base float32 en HF |
| Goetia-31B-v1-i1-GGUF | ~30,7B | No disponible | Mismas capacidades, quants imatrix | Apache 2.0 | GGUF en HF |
| Modelos Mistral de ~30B | No disponible | No disponible | Proposito general | Variable | HF |
| Otros merges GGUF de 30B+ de mradermacher | Variable | No disponible | Variable | Variable | HF |

No se dispone de datos de benchmarks ni de tablas comparativas oficiales en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Solo idioma ingles: el repositorio declara unicamente "en"; no hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinacion: es un modelo de generacion creativa sin datos de evaluacion; en usos facticos puede producir contenido inventado.
- Sesgos: no se documentan analisis de sesgo; al tratarse de un merge orientado a ficcion y terror, puede generar contenido explicito o lenguaje soez, tal como reflejan las etiquetas "swearing" y "horror".
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que dificulta planificar aplicaciones con documentos largos.
- Licencia ambigua: la model card declara Apache 2.0 pero enlaza a la licencia de Gemma 4 de Google, lo que puede generar dudas sobre las condiciones reales de uso comercial. Conviene revisar el repositorio base antes de produccion.
- Origen de los pesos: es un merge de modelos Mistral via mergekit; no se detallan los modelos de origen ni sus licencias individuales.
- Calidad de cuantizacion: el autor advierte que Q3_K_M es de "lower quality"; para produccion se recomienda Q4_K_M o superior.
- Tamanos de repo: 423,8 GB en total, pensado para descarga selectiva de un unico quant.
- Contenido sensible: las etiquetas incluyen "horror", "swearing" y "rp"; no es apto sin moderacion para aplicaciones orientadas a publico general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Goetia-31B-v1-GGUF
- Modelo base: https://huggingface.co/Naphula-Archives/Goetia-31B-v1
- Quants imatrix (i1): https://huggingface.co/mradermacher/Goetia-31B-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Goetia-31B-v1-GGUF
- Dataset de calibracion: https://huggingface.co/datasets/OccultAI/illuminati_imatrix_v1
- Enlace a licencia citado en la model card: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
