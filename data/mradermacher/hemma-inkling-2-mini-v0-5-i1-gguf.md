# mradermacher/hemma-inkling-2-mini-v0.5-i1-GGUF

## Resumen

hemma-inkling-2-mini-v0.5-i1-GGUF es la version cuantizada en formato GGUF del modelo naiss-se/hemma-inkling-2-mini-v0.5, publicada por el usuario mradermacher. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a sueco e ingles, con aproximadamente 26.070 millones de parametros totales segun los metadatos del Hub, entrenado con tecnicas de RLVR y GRPO (refuerzo con recompensa verificable) y pesos en formato NVFP4 en su version original.

El modelo base esta etiquetado como vision model, lo que implica que la version original admite entrada de imagenes; los archivos mmproj necesarios para la parte visual se distribuyen en el repositorio estatico hermano. Esta publicacion concreta ofrece cuantizaciones dynamicas con imatrix (prefijo i1) desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que permite ejecutarlo en hardware muy variado, desde GPU de consumo hasta servidores.

La relevancia actual radica en que cubre un nicho poco poblado: modelos MoE con buen soporte del sueco, con licencia Apache 2.0 y una bateria amplia de cuantizaciones listas para usar en llama.cpp y ecosistemas derivados. El repositorio acumula mas de 7200 descargas, lo que indica uso activo pese a su caracter reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; pesos originales en NVFP4 |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; incluye fichero imatrix |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones dynamicas con imatrix); el modelo base en safetensors/NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio (`moe`). Los pesos originales estan almacenados en formato NVFP4, un formato de coma flotante de 4 bits orientado a aceleracion en hardware NVIDIA. El entrenamiento incluye fases de RLVR (reinforcement learning with verifiable rewards) y GRPO (group relative policy optimization), tecnicas de refuerzo disenadas para mejorar el razonamiento en tareas con respuesta verificable, como matematicas o codigo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la mezcla de expertos (numero de expertos, granularidad, parametros activos por token). El modelo esta etiquetado como vision model, por lo que el modelo base incorpora un codificador visual, aunque la parte multimodal se distribuye aparte en el repositorio de cuantizaciones estaticas (ficheros mmproj). Las cuantizaciones aqui publicadas son dynamicas con imatrix, generadas con la herramienta de ikawrakow, lo que suele mejorar la calidad de los formatos IQ frente a cuantizaciones estaticas equivalentes en tamano.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con etiqueta `conversational` en el repositorio.
- Razonamiento reforzado mediante RLVR y GRPO, orientado a tareas con recompensa verificable (matematicas, logica, codigo).
- Capacidad multimodal de vision en el modelo base (requiere ficheros mmproj del repositorio estatico).
- Soporte multilingue limitado a sueco e ingles segun las etiquetas del modelo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita el despliegue en infraestructura de inferencia gestionada.
- No se documenta explicitamente soporte de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con calidad nativa, algo poco comun en modelos abiertos, y desplegarse en local para cumplir requisitos de residencia de datos.
- Asistentes internos para administracion publica sueca: con licencia Apache 2.0 y pesos abiertos, es adecuado para entornos con requisitos de soberania del dato, ejecutandose en infraestructura propia.
- Generacion de codigo asistida en entornos de desarrollo: las fases de RLVR/GRPO suelen mejorar tareas verificables como programacion; puede integrarse en pipelines de revision o autocompletado en IDE.
- Procesamiento de documentacion tecnica bilingue sueco-ingles: traduccion, resumenes y extraccion de informacion de manuales y contratos en ambos idiomas.
- Analisis de imagenes en el modelo base (con mmproj): extraccion de texto de documentos escaneados o clasificacion de imagenes en flujos internos, siempre que se despliegue la parte multimodal completa.
- Investigacion en tecnicas de cuantizacion: el repositorio ofrece 24 variantes de cuantizacion con imatrix, lo que lo convierte en un banco de pruebas para medir el impacto de IQ1 a Q6_K en calidad y velocidad.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) caben en GPU de 24 GB y permiten inferencia local sin servidor dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 GB (i1-IQ1_M) y 24 GB (i1-Q6_K) segun la cuantizacion; la opcion recomendada i1-Q4_K_M ocupa 17,6 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4_K_M a Q6_K; A100/H100 para despliegues concurrentes o contexto largo; GPUs de 12-16 GB con cuantizaciones IQ3 o Q4_K_S.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o superior; en GPUs de 12 GB con IQ3_S (12,7 GB) o IQ2_M (10,8 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en su formato original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.5-i1-GGUF | 26,07 B (MoE) | no disponible | sv, en | Apache 2.0 | GGUF |
| Modelos MoE abiertos de ~20-30 B (p. ej. familia Qwen MoE) | rango similar | no disponible | multilingue amplio | variable | safetensors, GGUF |
| Modelos nordicos abiertos (p. ej. familia Viking de AI Sweden) | 7-21 B | no disponible | sueco, nordicos, ingles | Apache 2.0 en algunas variantes | safetensors, GGUF |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse principalmente en sueco e ingles, puede presentar sesgos culturales y linguisticos propios de esos corpus.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, requiere verificacion en tareas factuales.
- Limitaciones de contexto e idioma: solo se declaran sueco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar las condiciones del modelo base naiss-se/hemma-inkling-2-mini-v0.5 por si anaden requisitos adicionales.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (el propio autor las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. Los ficheros mmproj para vision no estan en este repositorio, sino en el estatico. El repo ocupa 311,6 GB en total, por lo que conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF (esta publicacion): https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-i1-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-GGUF
- Pagina de conveniencia para descargas: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.5-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos al cuantizador: https://huggingface.co/mradermacher/model_request
