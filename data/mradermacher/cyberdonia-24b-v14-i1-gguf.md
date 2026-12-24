# mradermacher/Cyberdonia-24B-v14-i1-GGUF

## Resumen

Cyberdonia-24B-v14-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Cyberdonia-24B-v14, publicado por mradermacher (nethype GmbH). Se trata de una redistribucion cuantizada del modelo base 24B-Suite/Cyberdonia-24B-v14, orientada a inferencia local y en entornos donde no se dispone de VRAM suficiente para cargar los pesos en precision completa. El modelo base declara 23.572.403.200 parametros (~23,6 B) en los metadatos del Hub y esta etiquetado como modelo conversacional de tipo base.

La relevancia de esta entrada radica en que permite ejecutar un modelo de 24 B en hardware de consumo mediante cuantizaciones i1 (imatrix) en distintos niveles de compresion, desde 9,0 GB (Q2_K) hasta formatos de mayor calidad. Incluye tambien el fichero imatrix generado durante la cuantizacion, util para crear cuantizaciones propias. La informacion publicada sobre arquitectura, contexto, datos de entrenamiento y benchmarks es muy escasa: la model card solo documenta el proceso de cuantizacion y la lista de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base no documentado en la informacion disponible) |
| Parametros totales | 23.572.403.200 (~23,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, IQ3_XXS, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K; incluye fichero imatrix |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); los pesos originales del modelo base estan en formato Hugging Face de transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Cyberdonia-24B-v14: la model card de esta entrada solo describe el proceso de cuantizacion, no la red neuronal, el numero de capas, el mecanismo de atencion ni el tipo de tokenizador. El unico dato estructural disponible es el recuento de parametros (23.572.403.200) y que se trata de un modelo conversacional etiquetado con `library_name: transformers`.

Respecto al proceso de entrenamiento tampoco hay datos: no se documentan tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO ni tecnicas de postentrenamiento. Lo que si se documenta en la model card es el proceso de cuantizacion: las cuantizaciones son de tipo i1 (imatrix), es decir, ponderadas con una matriz de importancia generada sobre el modelo base, lo que habitualmente reduce la perdida de calidad frente a cuantizaciones estaticas del mismo tamano. El autor indica que las cuantizaciones estaticas equivalentes estan disponibles en el repositorio Cyberdonia-24B-v14-GGUF.

## Capacidades

- Conversacion, segun la etiqueta `conversational` del repositorio; no se detalla en la model card.
- Generacion de texto en ingles (`language: en`); no se declara soporte multilingue.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- Compatibilidad con endpoints segun el tag `endpoints_compatible` del Hub.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones i1-Q2_K (9,0 GB) o Q3_K_M permiten cargar un modelo de 23,6 B en GPU de gama alta con 12-24 GB de VRAM o en CPU con RAM abundante, algo inviable con los pesos en precision completa. Es el caso de uso principal de este repositorio.
- Prototipado de aplicaciones conversacionales en ingles: al ser un modelo etiquetado como conversacional, puede usarse para probar flujos de chat multi-turno antes de decidir un despliegue con un modelo mayor o en la nube.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix incluido permite generar cuantizaciones propias y comparar la degradacion de calidad entre niveles (por ejemplo, IQ3_XXS frente a Q4_K_M) sobre el mismo modelo base.
- Despliegue en entornos sin GPU: con llama.cpp u Ollama sobre CPU, las versiones Q2/Q3 ofrecen un equilibrio entre tamanos de 9-15 GB y utilizacion de RAM, adecuado para servidores de laboratorio o workstations sin aceleradora.
- Pipelines de generacion de texto por lotes: para tareas de generacion en ingles donde la calidad de un modelo de 24 B es suficiente y el coste por token importa, las cuantizaciones Q4 permiten mayor throughput que los pesos originales.
- Investigacion sobre cuantizacion: el repositorio sirve como caso de estudio reproducible de cuantizacion i1 con distintas variantes IQ, al incluir tanto el fichero imatrix como la matriz de variantes generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Para i1-Q2_K, 9,0 GB de pesos, entorno de 10-12 GB de VRAM con contexto moderado. Para Q4_K_M (no incluido en la tabla de la model card, pero habitual en la familia de quants listados), el rango tipico seria 14-16 GB. No hay datos de latencia ni throughput publicados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, encajaran en A100 80 GB, H100, y en consumer GPU de 24 GB (RTX 3090, RTX 4090) en cuantizaciones Q3/Q4; las versiones Q2_K (9,0 GB) caben en GPU de 12 GB.
- Cabe en consumer GPU: si, al menos en las cuantizaciones mas pequenas (Q2_K, IQ2, IQ3) en tarjetas de 12 GB, y en Q3/Q4 en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con la API de inferencia del Hub. No se documenta soporte de vLLM ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Cyberdonia-24B-v14-i1-GGUF (este) | 23,6 B | no disponible | GGUF (i1/imatrix) | no disponible | Cuantizaciones i1 del modelo base |
| Cyberdonia-24B-v14-GGUF (mradermacher) | 23,6 B | no disponible | GGUF (estaticas) | no disponible | Mismo modelo base, cuantizaciones sin imatrix |
| 24B-Suite/Cyberdonia-24B-v14 | 23,6 B | no disponible | Hugging Face / transformers | no disponible | Modelo base original |
| Otros modelos de ~24 B | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes para una comparativa tecnica |

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de arquitectura, contexto, entrenamiento, benchmarks ni licencia. No es posible evaluar el rendimiento del modelo sin consultar el repositorio del modelo base.
- Solo se declara el ingles como idioma soportado; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Licencia no disponible: no se puede asumir uso comercial permitido sin verificar la ficha del modelo base Cyberdonia-24B-v14, ya que esta entrada no la especifica.
- Las cuantizaciones de baja precision (Q2_K, IQ1, IQ2) degradan sustancialmente la calidad; el propio autor anota que IQ3_XXS es probablemente mejor que i1-Q2_K.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- Alcohol de calidad: no se documenta el proceso de cuantizacion detallado ni curvas de perplejidad para estas variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v14-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v14
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cyberdonia-24B-v14-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Cyberdonia-24B-v14-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web de nethype GmbH: https://www.nethype.de/
