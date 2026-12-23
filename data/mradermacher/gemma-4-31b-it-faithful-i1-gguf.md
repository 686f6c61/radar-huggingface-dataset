# mradermacher/gemma-4-31B-it-faithful-i1-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-faithful-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con el metodo imatrix (i1) por el usuario mradermacher a partir del modelo `abacusai/gemma-4-31B-it-faithful`, un ajuste de la familia Gemma 4 orientado a resumenes fieles y a la reduccion de alucinaciones. El modelo base tiene 30.697.345.596 parametros (aproximadamente 30,7 mil millones) y se distribuye bajo licencia Apache 2.0.

El proposito de este repositorio no es entrenar un modelo nuevo, sino ofrecer versiones cuantizadas de precision reducida (desde 7,3 GB en IQ1_S hasta 25,3 GB en Q6_K) que permiten ejecutar un modelo de 31B en hardware de consumo y en servidores con VRAM limitada, manteniendo la mayor calidad posible gracias al uso de una matriz de importancia (imatrix) calculada sobre el modelo original.

La relevancia actual radica en que las cuantizaciones i1 de mradermacher son un estandar de facto en el ecosistema llama.cpp y Ollama para desplegar modelos grandes en local, y en que el ajuste "faithful" del modelo base apunta a un caso de uso critico en produccion: la generacion de resumenes que no inventen informacion. El modelo base se describe como multimodal (vision), segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, transformer denso segun los metadatos del repositorio; no se detalla en la model card) |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; incluye fichero imatrix |
| Idiomas soportados | ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base esta en formato transformers/safetensors) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo base: se limita a indicar que es una cuantizacion ponderada con imatrix de `abacusai/gemma-4-31B-it-faithful`, que el pipeline es `summarization` y que el modelo esta etiquetado como `gemma4`, `faithfulness`, `hallucination` y `dial`. Los metadatos del Hub indican 30.697.345.596 parametros y un tamano de repositorio de 334,8 GB, coherente con la suma de todas las variantes GGUF ofrecidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas del modelo base. La unica innovacion atribuible a este repositorio es el proceso de cuantizacion: el autor emplea cuantizacion ponderada con matriz de importancia (imatrix, marcada como `quantize_version: 2` y `output_tensor_quantised: 1`), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas equivalentes. La model card indica que los ficheros `mmproj` (necesarios para la parte de vision) se encuentran en el repositorio estatico hermano, no en este.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste especifico para resumenes fieles y mitigacion de alucinaciones.
- Capacidad multimodal (vision) segun la model card; los ficheros `mmproj` estan en el repositorio estatico `mradermacher/gemma-4-31B-it-faithful-GGUF`.
- Resumen de documentos y textos con enfasis en fidelidad al contenido original (etiquetas `faithfulness` y `hallucination`).
- Uso conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.

## Casos de uso

- Resumen fiel de documentacion tecnica: el ajuste "faithful" del modelo base esta orientado a producir resumenes que no introduzcan datos ausentes del texto fuente, lo que lo hace adecuado para resumir informes, contratos o documentacion interna donde una alucinacion tiene coste alto.
- Ejecucion local en estaciones de trabajo con GPU de consumo: las variantes Q4_K_M (18,8 GB) e IQ4_XS (16,8 GB) permiten cargar un modelo de 31B en GPUs de 24 GB de VRAM, algo imposible con los pesos originales en precision completa.
- Despliegue en servidores con VRAM limitada: las variantes Q3_K_M (15,4 GB) o IQ3_M (14,5 GB) reducen el requisito de memoria a un rango de 16-24 GB, util en entornos con varias instancias concurrentes.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF es directamente consumible por estas herramientas, de modo que un equipo puede evaluar el modelo sin infraestructura de transformers ni GPUs de datacenter.
- Procesamiento de documentos con componente visual: al ser un modelo con vision (con los ficheros `mmproj` del repositorio estatico), puede emplearse para resumir paginas escaneadas o capturas acompanadas de texto.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion y el fichero imatrix, lo que permite medir el compromiso calidad/tamano en un caso concreto antes de fijar una variante para produccion.
- Generacion de resumenes en pipelines de analisis de texto en ingles: el pipeline declarado (`summarization`) y el idioma ingles lo hacen adecuado para flujos de resumen automatico de contenido en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la variante GGUF elegida (tamano del fichero mas overhead de contexto y KV cache):
  - IQ1_S: 7,3 GB; IQ1_M: 7,8 GB; IQ2_XXS: 8,8 GB; IQ2_XS: 9,6 GB; IQ2_S: 10,3 GB; IQ2_M: 11,0 GB.
  - Q2_K_S: 11,1 GB; Q2_K: 12,0 GB; IQ3_XXS: 12,2 GB; IQ3_XS: 13,2 GB; IQ3_S y Q3_K_S: 13,9 GB; IQ3_M: 14,5 GB; Q3_K_M: 15,4 GB; Q3_K_L: 16,7 GB.
  - IQ4_XS: 16,8 GB; Q4_0: 17,8 GB; Q4_K_S: 17,9 GB; Q4_K_M: 18,8 GB; Q4_1: 19,6 GB.
  - Q5_K_S: 21,4 GB; Q5_K_M: 21,9 GB; Q6_K: 25,3 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de las variantes, las cuantizaciones Q4_K_M e IQ4_XS encajan en GPUs de 24 GB (por ejemplo RTX 4090 o A5000); las variantes Q5 y Q6 requieren 24 GB o mas y son mas comodas en A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con las variantes Q4 y en GPUs de 16 GB con las variantes Q3 (con margen reducido para contexto y KV cache). Las variantes IQ1 e IQ2 (7-11 GB) pueden ejecutarse en GPUs de 12 GB, con la perdida de calidad que el propio autor advierte ("for the desperate", "mostly desperate", "very low quality").
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, KoboldCpp, entre otros). El repositorio tambien declara compatibilidad con endpoints y la libreria `transformers` en los metadatos, aunque el formato de pesos es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-faithful-i1-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF (i1, 24 variantes) | Cuantizacion imatrix de un ajuste "faithful" de Gemma 4; vision segun model card |
| abacusai/gemma-4-31B-it-faithful | 30,7B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar; requiere mucha mas VRAM |
| mradermacher/gemma-4-31B-it-faithful-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF (cuantizaciones estaticas) | Mismo modelo base, cuantizaciones estaticas; incluye ficheros mmproj para vision |
| mradermacher/gemma-4-26B-A4B-it-heretic-GGUF | no disponible (26B, MoE A4B segun el nombre) | no disponible | no disponible | GGUF | Variante distinta de la familia Gemma 4, mencionada en resultados de busqueda; no comparable en ajuste ni en tamano activo |

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K) degradan la calidad de forma notable; el propio autor las etiqueta como "for the desperate", "mostly desperate" o "very low quality". No son recomendables para produccion.
- El modelo esta declarado solo en ingles; no hay evidencia de soporte multilingue en la informacion disponible.
- No se han publicado benchmarks del modelo base ni de las cuantizaciones, por lo que no hay garantia cuantitativa de que el ajuste "faithful" reduzca las alucinaciones en un dominio concreto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original de Gemma 4 y del ajuste de abacusai antes de desplegar.
- La parte de vision requiere los ficheros `mmproj` del repositorio estatico hermano; este repositorio i1 no los incluye.
- El tamano del repositorio (334,8 GB) implica que descargar todas las variantes no es practico; debe seleccionarse una unica cuantizacion.
- No hay informacion sobre sesgos conocidos, longitud de contexto efectiva ni requisitos de prompt especificos.
- Al tratarse de un modelo cuantizado por un tercero, no existe garantia de equivalencia numerica con el modelo base en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/gemma-4-31B-it-faithful
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-31B-it-faithful-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#gemma-4-31B-it-faithful-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Resultado de busqueda con mencion a modelos Gemma 4 cuantizados: https://www.typingmind.com/lb/skills/atlasomnia-local-model-selection
