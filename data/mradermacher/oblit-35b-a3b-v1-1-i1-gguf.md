# mradermacher/Oblit-35B-A3B-v1.1-i1-GGUF

## Resumen

Oblit-35B-A3B-v1.1-i1-GGUF es la recuantizacion en formato GGUF de tipo imatrix (i1) que el usuario mradermacher publica a partir del modelo base oblitai/Oblit-35B-A3B-v1.1, una variante de 35B de parametros totales y 3B activos con arquitectura MoE derivada de la familia Qwen4, segun las etiquetas y la licencia enlazada en la model card. El modelo se presenta como una version "abliterated", "uncensored" y "decensored", es decir, con las capas de rechazo eliminadas o atenuadas respecto al modelo original.

La publicacion es relevante porque pone a disposicion del ecosistema llama.cpp y de los clientes compatibles con GGUF un modelo MoE grande pero eficiente en inferencia (solo 3B activos por token), con cuantizaciones desde IQ1_S (19,9 GB) hasta Q6_K (51,1 GB), lo que permite ejecutarlo en hardware de consumo con capacidades dispares. La model card indica ademas que se trata de un modelo de vision, con archivos mmproj en el repositorio estatico, y menciona soporte MTP (multi-token prediction).

Los metadatos del Hub registran 55.518.065.792 parametros totales, un tamano de repositorio de 678 GB, licencia Apache 2.0 y 6343 descargas. El modelo solo declara ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), con MTP (multi-token prediction) segun etiquetas |
| Parametros totales | 55.518.065.792 (metadatos del Hub); la nomenclatura del modelo indica 35B totales y 3B activos |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (particionados en ficheros unicos por cuantizacion); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre el entrenamiento en la model card proporcionada. Por las etiquetas (`moe`, `mtp`, `qwen4`) se infiere una arquitectura MoE con prediccion multi-token, derivada de la familia Qwen4, y llama la atencion el prefijo "35B-A3B", que indicaria 35.000 millones de parametros totales y 3.000 millones activos por token, aunque los metadatos del Hub reportan 55,5B totales; la ficha no resuelve esa discrepancia.

La variante ha sido sometida a un proceso de "abliteration", "decensorship" y "heretic", segun las etiquetas y la descripcion, lo que implica la modificacion de pesos o capas de atencion para reducir los mecanismos de rechazo del modelo original. La model card tambien la identifica como modelo de vision, indicando que los proyectores mmproj asociados se encuentran en el repositorio estatico. No se documentan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, con marks de chat no detallados en la ficha.
- Razonamiento y respuesta multi-turno, orientado a tareas generales.
- Codigo y matematicas: capacidad esperable por la base Qwen4, pero sin datos especificos en la model card.
- Capacidad multimodal (vision): la model card indica "This is a vision model" y situa los ficheros mmproj en el repositorio estatico.
- Prediccion multi-token (MTP) para aumentar velocidad de decodificacion, segun la etiqueta `mtp`.
- Modo sin censura: al estar "abliterated" y "decensored", responde a peticiones que el modelo original rechazaria.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,1 GB) y Q4_K_S (34,8 GB) permiten ejecutar el modelo en una RTX 4090 o en dos GPU de 24 GB mediante llama.cpp u Ollama, aprovechando que solo se activan 3B parametros por token.
- Investigacion sobre seguridad y alineacion: evaluar el comportamiento de un modelo abliterated frente al original para medir la degradacion de rechazo, la tasa de alucinacion y la utilidad general.
- Generacion creativa sin filtros editoriales: novelas, guiones o dialogos con contenido sensible, donde el usuario asume la responsabilidad del contenido generado.
- Analisis de imagenes en flujos internos: combinando los pesos GGUF con los mmproj del repositorio estatico en llama.cpp, el modelo procesa imagenes para describirlas o extraer informacion.
- Prototipado fino (LoRA) sobre GGUF: el fichero imatrix (0,5 GB) y el rango de cuantizaciones permiten elegir el punto de equilibrio entre tamano y calidad antes de fijar el despliegue definitivo.
- Despliegue en servidores modestos con cuantizaciones IQ2 o Q3: variantes como IQ3_M (27,8 GB) o IQ2_M (24,1 GB) permiten correr el modelo en una RTX 3090 de 24 GB, con perdida de calidad asumible en tareas genericas.
- Evaluacion academica de modelos MoE grandes: la disponibilidad de 23 cuantizaciones distintas facilita estudiar la relacion entre tamano de cuantizacion y calidad en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: desde ~20 GB para IQ1_S hasta ~52 GB para Q6_K; Q4_K_M ocupa 36,1 GB en disco y requiere aproximadamente 40-42 GB de VRAM, o bien descargar parcialmente a RAM mediante offload.
- GPUs recomendadas: H100 80 GB o A100 80 GB para las cuantizaciones altas (Q6_K, Q5_K_M) sin offload; dos RTX 4090 o una RTX 6000 Ada para Q4_K_M con tensor split; una RTX 3090 o RTX 4090 puede alojar cuantizaciones IQ3_M o IQ2_M con offload parcial.
- Cabida en GPU de consumo: si, en cuantizaciones IQ2 e IQ3 (21,9-30,5 GB) con offload parcial en GPU de 12-24 GB; IQ1 (19,9-20,7 GB) entra en RTX 4090 aunque con calidad reducida; Q4_K_M solo en un sistema con dos GPU de 24 GB o una GPU de 48 GB.
- Opciones de despliegue: llama.cpp (recomendado, formato nativo GGUF), Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de OpenAI; vLLM y TGI requieren conversion a safetensors y no estan soportados de forma nativa por el formato GGUF.
- Latencia y throughput: no disponibles; el uso de MoE con 3B activos y MTP deberia ofrecer velocidades superiores a un modelo denso de 35B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-35B-A3B-v1.1-i1-GGUF (esta ficha) | 55,5B (metadatos) | 3B (nomenclatura) | no disponible | Apache 2.0 | GGUF en HF |
| mradermacher/Oblit-35B-A3B-v1.1-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | GGUF estatico en HF |
| oblitai/Oblit-35B-A3B-v1.1 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors en HF |
| Qwen/Qwen4-35B-A3B (referenciado en la licencia) | no disponible | no disponible | no disponible | Apache 2.0 | en HF |

No se han publicado datos comparativos de rendimiento entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "decensored", puede producir contenido sensible sin filtro editorial; no es adecuado para despliegues de cara al publico sin moderacion adicional.
- El proceso de abliteration degrada habitualmente la calidad general y aumenta la tasa de alucinacion respecto al modelo original; no se han publicado evaluaciones cuantitativas.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Conflicto de metadatos: los 55,5B parametros totales del Hub no coinciden con la nomenclatura "35B-A3B"; conviene verificar el tamano real en produccion.
- La model card indica que es un modelo de vision, pero los ficheros mmproj dependen del repositorio estatico; sin ellos, la parte multimodal no funciona.
- El repo ocupa 678 GB y contiene 23 cuantizaciones; conviene descargar solo los ficheros necesarios.
- La licencia Apache 2.0 se mantiene por herencia del modelo base, pero la responsabilidad sobre el contenido generado recae en el usuario.
- Las cuantizaciones IQ1 e IQ2 tienen calidad notablemente reducida (la propia model card las describe como "for the desperate" o "very low quality").
- No se han encontrado benchmarks publicados en la informacion disponible, por lo que no es posible validar el rendimiento frente a las variantes no abliterated.

## Enlaces

- Repositorio GGUF (i1): https://huggingface.co/mradermacher/Oblit-35B-A3B-v1.1-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Oblit-35B-A3B-v1.1-GGUF
- Modelo base: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Licencia del modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Oblit-35B-A3B-v1.1-i1-GGUF
- Guia de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
