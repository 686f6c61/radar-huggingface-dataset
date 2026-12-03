# mradermacher/awkweave-7b-i1-GGUF

## Resumen

awkweave-7b-i1-GGUF es una publicacion de cuantizaciones en formato GGUF del modelo base asterbraid/awkweave-7b, generada por el usuario mradermacher mediante su pipeline habitual de cuantizacion (version 2 del script, con cuantizacion de tensores de salida e imatrix ponderada). No se trata de un modelo entrenado desde cero, sino de una conversion a formatos de baja precision pensada para inferencia local en llama.cpp y derivados.

El repositorio no incluye model card propia mas alla de los metadatos de la conversion: no hay informacion sobre arquitectura, datos de entrenamiento, licencia ni idiomas del modelo original. El unico dato cuantitativo disponible es el recuento de parametros reportado por los safetensors del repo, 2.267.636, una cifra incompatible con la denominacion "7b" del nombre y que probablemente corresponde a un recuento parcial o erroneo.

La relevancia de esta ficha es limitada por la ausencia de informacion tecnica verificable. Cualquier evaluacion seria del modelo requiere consultar el repositorio original asterbraid/awkweave-7b, que no forma parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.267.636 (segun safetensors del repo; inconsistente con el sufijo "7b") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); repo de origen en safetensors segun metadatos de conversion |

## Arquitectura y entrenamiento

No disponible. La model card del repositorio GGUF no describe la arquitectura del modelo base, los datos de entrenamiento, el numero de tokens procesados ni si hubo fases de alineacion como RLHF o DPO. El unico dato tecnico es que las cuantizaciones se generaron con cuantizacion de tensores de salida activada (output_tensor_quantised: 1) y con matrices de importancia ponderadas (weighted/imatrix quants), lo que suele mejorar la calidad de los formatos de baja precision respecto a cuantizaciones uniformes.

El pipeline de conversion indica convert_type: hf, es decir, partiendo de pesos en formato Hugging Face. No hay informacion sobre innovaciones arquitectonicas (atencion lineal, decodificacion especulativa, mezcla de expertos) ni sobre la composicion del dataset.

## Capacidades

- No se dispone de informacion verificable sobre las capacidades del modelo base.
- No consta soporte documentado de tool calling ni function calling.
- No consta soporte documentado de agentes ni razonamiento multi-paso.
- No consta informacion sobre capacidades multilingues.
- No consta informacion sobre modos especiales (thinking mode, vision, audio).
- La unica capacidad implicita es la generacion de texto mediante llama.cpp y compatibles, derivada del formato GGUF.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPU con 8-12 GB de VRAM mediante llama.cpp u Ollama, siempre que se valide primero la calidad del modelo base.
- Despliegue en CPU: los formatos Q2_K e IQ2 permiten pruebas en equipos sin GPU, a costa de una degradacion de calidad no cuantificada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece hasta 24 variantes, lo que permite medir el impacto de la cuantizacion en la perplejidad y en tareas concretas.
- Prototipado de pipelines RAG: si el modelo base demuestra buen rendimiento en contexto largo, las variantes Q5_K_M y Q6_K son las mas adecuadas para preservar calidad.
- Integracion en aplicaciones de escritorio: el formato GGUF es compatible con bindings de llama.cpp en Python, Rust y C++, lo que facilita su inclusion en herramientas locales.
- Fine-tuning ligero sobre cuantizaciones: no recomendado en general, pero los formatos Q4_0 y Q4_1 son compatibles con algunas herramientas de adaptacion de bajo rango.

En todos los casos, la idoneidad depende de datos del modelo base que no estan disponibles en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el recuento de parametros del repo (2,27 M) es inconsistente con la denominacion "7b". Si el modelo base tiene realmente 7.000 millones de parametros, las estimaciones tipicas serian: Q2_K en torno a 2,5-3 GB, Q4_K_M en torno a 4-4,5 GB, Q6_K en torno a 5,5-6 GB y Q8 en torno a 7-7,5 GB.
- GPU recomendadas: no disponibles. Para un modelo de 7B en Q4_K_M bastaria una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; para Q6_K seria recomendable una RTX 4070 Ti o superior.
- Cabe en GPU de consumo: probablemente si, en el escenario de 7B, con las cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles de forma nativa con GGUF en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no hay informacion sobre el modelo base, su tamano real, su licencia ni su rendimiento. La unica comparacion posible es interna al propio repositorio: las 24 cuantizaciones ofrecidas cubren desde IQ1_S (extrema compresion) hasta Q6_K (alta fidelidad).

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre licencia, lo que impide determinar si el uso comercial esta permitido.
- Inconsistencia en el recuento de parametros: el dato de safetensors (2.267.636) no cuadra con el sufijo "7b"; podria tratarse de un error de publicacion o de un modelo de otro tamano.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni ejemplos, no puede descartarse.
- Sesgos: desconocidos, al no documentarse el dataset de entrenamiento.
- Idiomas: no confirmados.
- Cuantizaciones muy agresivas: IQ1_S, IQ1_M e IQ2_XXS degradan notablemente la calidad y no deberian usarse en produccion sin validacion previa.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-03) es posterior a la fecha actual en el momento de redactar esta ficha, lo que anade incertidumbre sobre la fiabilidad de los metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/awkweave-7b-i1-GGUF
- Modelo base: https://huggingface.co/asterbraid/awkweave-7b
