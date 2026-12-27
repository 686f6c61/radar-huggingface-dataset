# mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF

## Resumen

Ornith-1.5-35B-A3B-ablit-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base peelsa/Ornith-1.5-35B-A3B-ablit, una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) de un modelo de arquitectura Mixture of Experts con 35.505.251.456 parametros totales. El sufijo A3B indica que, en cada paso de generacion, solo se activan aproximadamente 3.000 millones de parametros, lo que reduce el coste computacional de inferencia frente a la cifra nominal del modelo.

La relevancia de esta publicacion es practica: mradermacher ofrece cuantizaciones con matriz de importancia (imatrix) y ponderadas, desde IQ1_S de 7,9 GB hasta Q6_K de 29,3 GB, permitiendo ejecutar un modelo de 35B con activacion dispersa en hardware de consumo o en GPU con memoria limitada mediante llama.cpp y derivados. El autor etiqueta el modelo como "vision model", por lo que los ficheros mmproj necesarios para la torre de vision se distribuyen en el repositorio estatico hermano.

El repositorio fue creado el 24 de diciembre de 2026 y actualizado el 25 de diciembre de 2026, acumula 6.106 descargas, no tiene likes y ocupa 381,0 GB. La licencia declarada es MIT y el unico idioma listado en los metadatos es ingles. No se ha publicado model card tecnica detallada del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts, tipo transformer, con ~3B parametros activos (inferido del sufijo A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3.000 millones (inferido del sufijo A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; versiones estaticas en repositorio hermano |
| Idiomas soportados | ingles (segun metadatos) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); peso fichero de matriz de importancia de 0,5 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos MoE, como indica la nomenclatura A3B y el recuento total de 35.505.251.456 parametros con una fraccion activa mucho menor por token. La entrada corresponde al modelo peelsa/Ornith-1.5-35B-A3B-ablit, que a su vez es una variante "abliterated" del Ornith-1.5-35B-A3B: en este tipo de proceso se proyecta y elimina la direccion de rechazo en las activaciones para reducir los bloqueos del modelo base, una tecnica de edicion de pesos sin reentrenamiento completo. La ficha de mradermacher no documenta dimensiones de capas, numero de cabezas, numero de expertos, top-k ni funcion de enrutamiento; estos datos no estan disponibles.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, la existencia de RLHF, DPO o cualquier etapa de post-entrenamiento, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cuantizaciones se generaron con imatrix ponderada, indicada por el flag `weighted/imatrix` de la model card, y con la etiqueta `output_tensor_quantised: 1`. El autor indica que este es un modelo de vision, y que los ficheros `mmproj` correspondientes se alojan en el repositorio estatico `mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles, etiquetado como `conversational` en los metadatos del Hub.
- Razonamiento de tipo mixto con activacion dispersa, propia de la arquitectura MoE del modelo base.
- Capacidad multimodal de vision: el repositorio y la model card indican que se trata de un modelo de vision, con ficheros mmproj en el repositorio estatico.
- El prefijo "abliterated" indica que se ha aplicado la tecnica de eliminacion de direcciones de rechazo; no hay documentacion tecnica del alcance ni de la metodologia en la informacion disponible.
- No se documentan capacidades de tool calling, function calling, agentes, generacion de codigo, matematicas ni modos de razonamiento explicitos en la informacion proporcionada.
- No se documenta soporte multilingue mas alla del ingles listado en los metadatos.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 24 GB VRAM: usar cuantizaciones i1-Q4_K_S (20,5 GB) o i1-IQ4_XS (19,3 GB) en llama.cpp para ejecutar el modelo en una RTX 4090 o en una RTX 3090 con decodificacion rapida, aprovechando que solo ~3B parametros se activan por token.
- Inferencia en portatiles o equipos con CPU y poca GPU: las cuantizaciones i1-Q3_K_M (17,3 GB) e inferiores permiten la ejecucion en equipos de 16-24 GB de RAM combinando descarga de capas a CPU.
- Experimentos de seguridad y alineacion: estudiar el comportamiento de un modelo abliterated respecto a su version base, midiendo la tasa de rechazo en prompts sensibles y la degradacion cualitativa respecto al modelo original.
- Asistentes conversacionales en ingles con vision: usar el fichero mmproj del repositorio estatico junto con la cuantizacion GGUF para procesar imagenes y contexto textual en entornos de cliente o servidor.
- Evaluacion de calidad de cuantizacion: comparar la perplejidad y calidad de salida entre cuantizaciones IQ y K para elegir el punto optimo tamano/calidad en produccion, siguiendo las notas del autor sobre IQ3_S frente a Q3_K*, o IQ4_XS frente a Q4_K_S.
- Integracion en pipelines CI/CD o herramientas de desarrollo mediante servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` indica compatibilidad con endpoints estandar), para pruebas de prompts y generacion de codigo conversacional.
- Investigacion sobre modelos MoE en formato GGUF: usar el modelo como referencia para medir el comportamiento de kernels MoE en llama.cpp y para generar cuantizaciones propias a partir del imatrix incluido de 0,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segун el fichero y cuantizacion):
  - i1-IQ1_S: 7,9 GB
  - i1-IQ2_XXS: 9,9 GB
  - i1-IQ2_M: 12,1 GB
  - i1-Q3_K_S: 15,7 GB
  - i1-Q3_K_M: 17,3 GB
  - i1-IQ4_XS: 19,3 GB
  - i1-Q4_K_S: 20,5 GB
  - i1-Q4_K_M: 21,8 GB
  - i1-Q5_K_M: 25,5 GB
  - i1-Q6_K: 29,3 GB
- Cabe en GPU de consumo en cuantizaciones Q3 a Q4_K_S (RTX 4090, RTX 3090 con 24 GB) y en cuantizaciones IQ2 a IQ3 en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 3060 de 12 GB). Las cuantizaciones Q5_K_M y Q6_K requieren GPUs de 32 GB o mas (RTX 5090, A100 40 GB, H100).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros servidores basados en llama.cpp que lean GGUF. El repositorio se etiqueta como `endpoints_compatible`, lo que sugiere compatibilidad con clientes de API tipo OpenAI.
- vLLM y TGI no son los caminos naturales para este artefacto al tratarse de GGUF cuantizado; no hay informacion sobre su soporte en la model card.
- Latencia y throughput estimados: no disponibles. Con 3B parametros activos, el throughput esperado en una RTX 4090 con Q4_K_M es sensiblemente superior al de un denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF (este) | 35,5B | ~3B | no disponible | MIT | GGUF con imatrix | Variante abliterated, vision, solo ingles |
| mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF | 35,5B | ~3B | no disponible | MIT | GGUF estatico | Mismo modelo base, cuantizaciones estaticas; incluye mmproj |
| peelsa/Ornith-1.5-35B-A3B-ablit | 35,5B | ~3B | no disponible | MIT (segun metadatos) | pesos originales en formato transformer | Modelo base de este repositorio; datos tecnicos no disponibles en la informacion |

No hay informacion sobre modelos comparables de la misma categoria o tamano en la busqueda web proporcionada; la comparativa se limita a los artefactos derivados del mismo modelo base.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo suele degradar la calidad en tareas de razonamiento, seguridad y coherencia. Ademas reduce los filtros de contenido, lo que puede producir respuestas inadecuadas o inseguras; debe evaluarse antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad, TruthfulQA ni benchmarks de alucinacion en la informacion disponible.
- Idiomas: los metadatos solo declaran ingles. No hay garantias de calidad en castellano u otros idiomas.
- Vision: el modelo se etiqueta como modelo de vision, pero los ficheros mmproj se encuentran en el repositorio estatico, no en este; es necesario descargarlos por separado para usar la parte multimodal.
- Cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) pueden degradar drasticamente la calidad; el autor las marca como "for the desperate", "mostly desperate" o "very low quality".
- Licencia MIT: permite uso comercial y modificaciones, pero los metadatos de idioma, tamano y origen siguen siendo escasos; conviene verificar los terminos de los modelos base de la cadena.
- No se dispone de informacion sobre longitudes de contexto soportadas por el modelo base ni sobre la fidelidad de prompts largos.
- Al ser un modelo con activacion MoE en GGUF, el rendimiento real depende mucho del backend y de los kernels implantados para capas MoE; versiones antiguas de llama.cpp pueden ser lentas o inestables con esta arquitectura.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF
- Modelo base: https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Ornith-1.5-35B-A3B-ablit-i1-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
