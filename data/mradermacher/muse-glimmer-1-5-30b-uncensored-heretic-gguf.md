# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF es la version cuantizada en formato GGUF del modelo OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic, publicada por mradermacher el 25 de diciembre de 2026. Se trata de una variante "abliterated" (eliminacion de las capas de rechazo mediante tecnicas de abliteration/decensoring) del modelo base Muse-Glimmer 1.5 de 30B, orientada a usos conversacionales sin las restricciones de seguridad tipicas de los modelos alineados.

El modelo cuenta con 27.854.794.240 parametros (aproximadamente 27,9B activos en su totalidad, sin evidencia de arquitectura MoE) y soporta los idiomas ingles y japones. La distribucion incluye 13 cuantizaciones estaticas GGUF (desde Q2_K hasta Q8_0, pasando por IQ4_XS y Q4_K_M), ademas de dos archivos multimodal (mmproj en Q8_0 y f16), lo que indica soporte de entrada de imagenes.

La relevancia actual radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en la disponibilidad de cuantizaciones ligeras (Q4_K_M de 17,0 GB) que permiten ejecutarlo en GPUs de consumo y en entornos con limitaciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica si es denso o MoE; los metadatos Hub indican 27.854.794.240 parametros totales sin parametros activos diferenciados) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9B) |
| Parametros activos | no disponible (no se especifica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Modelo base | OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic |
| Tamano del repositorio | 197,5 GB |
| Descargas | 4.888 |
| Tipo de cuantizacion | Estatica (static quants); las weighted/imatrix estan en un repo separado (i1-GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna (tipo de transformer, atencion, atencion lineal, decodificacion especulativa o mecanismos hibrilos) en la documentacion proporcionada. Los metadatos indican que el modelo es un transformer de aproximadamente 27,9B de parametros con soporte multimodal (evidenciado por los archivos mmproj). El modelo ha sido sometido a un proceso de abliteration/decensoring ("heretic", "uncensored", "abliterated") para eliminar las capas de rechazo típicas de los modelos alineados.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO o innovaciones tecnicas especificas. La cuantizacion fue realizada por mradermacher usando cuantizacion estatica de tipo Q-quiant y IQ-quant (version 2 del proceso, output_tensor_quantised: 1).

## Capacidades

- Generacion de texto conversacional (la model card lo etiqueta como "conversational").
- Capacidad multimodal: los archivos mmproj (Q8_0 y f16) indican soporte de entrada de imagenes, aunque no se detalla la naturaleza exacta de la vision.
- Soporte multilingue limitado a ingles y japones.
- Modelo "abliterated"/"uncensored": ausencia o reduccion de mecanismos de rechazo de contenido sensible.
- No se dispone de informacion sobre tool calling, function calling, razonamiento multi-paso, agentes, thinking mode, generacion de codigo, matematicas o capacidades de audio.

## Casos de uso

- Cuantizacion estatica y despliegue en local: el repo ofrece 13 variantes GGUF (desde Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB), permitiendo elegir el equilibrio tamano/calidad segun la VRAM disponible.
- Despliegue en entornos con poca VRAM: la variante Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) son recomendadas por el autor para un rendimiento rapido con calidad aceptable, cabiendo en GPUs de consumo de 24 GB (como RTX 3090/4090).
- Aplicaciones conversacionales sin filtros: al ser una version uncensored/abliterated, puede usarse en investigacion sobre seguridad, red teaming o generacion de contenido sin las restricciones de alineamiento.
- Integracion multimodal: con los archivos mmproj, el modelo puede procesar imagenes junto con texto en pipelines de vision-lenguaje (descripcion de imagenes, VQA), aunque no se detalla el rendimiento.
- Uso comercial sin restricciones: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin obligacion de compartir derivados.
- Prototipado rapido con llama.cpp/Ollama: el formato GGUF permite ejecutar el modelo via llama.cpp, Ollama o LM Studio, facilitando pruebas en estaciones de trabajo.
- Investigacion en japones e ingles: util como modelo base para experimentos de fine-tuning o analisis en estos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, a partir del tamano de los archivos GGUF):
  - Q2_K: 10,8 GB
  - Q3_K_S: 12,6 GB
  - Q3_K_M: 13,8 GB
  - Q3_K_L: 14,8 GB
  - IQ4_XS: 15,4 GB
  - Q4_K_S: 16,2 GB (el autor lo marca como "fast, recommended")
  - Q4_K_M: 17,0 GB (recomendado)
  - Q5_K_S: 19,4 GB
  - Q5_K_M: 19,9 GB
  - Q6_K: 23,0 GB
  - Q8_0: 29,7 GB
  - mmproj (multimodal): 2,2 GB (Q8_0) o 3,9 GB (f16)
- GPU recomendadas: una RTX 4090 (24 GB) puede ejecutar Q4_K_M, Q5_K_M y Q6_K; para Q8_0 (29,7 GB) se necesita A100/H100 de 40 o 80 GB o una grafica de 32 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de Q4_K_M hacia abajo; en graficas de 16 GB, Q3_K_L (14,8 GB) o IQ4_XS (15,4 GB) dejan poco margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, o cualquier runtime compatible con GGUF. La etiqueta "endpoints_compatible" del repositorio sugiere compatibilidad con Inference Endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF (este) | ~27,9B | no disponible | Apache 2.0 | GGUF (mradermacher) |
| OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic | ~27,9B | no disponible | Apache 2.0 | pesos originales (base de este) |
| mradermacher/...-i1-GGUF (quants ponderados) | ~27,9B | no disponible | Apache 2.0 | GGUF i1 |
| Otros modelos uncensored de ~30B | no disponible | no disponible | varian | varias |

No se dispone de suficiente informacion para comparar con alternativas concretas (e.g., otros modelos abliterated de tamano similar) mas alla de las variantes del propio modelo base.

## Limitaciones y advertencias

- Al ser una version "abliterated"/"uncensored", el modelo puede generar contenido inapropiado, sensible o danino; no debe desplegarse en produccion con usuarios finales sin controles adicionales.
- La abliteration puede degradar la calidad general, la coherencia y la adherencia a instrucciones respecto al modelo original.
- Solo se declaran los idiomas ingles y japones; el rendimiento en castellano no esta garantizado ni documentado.
- No hay datos publicados sobre sesgos, alucinaciones, benchmarks o evaluacion de seguridad; no se puede cuantificar el riesgo.
- Los datos de contexto y arquitectura no estan disponibles, lo que impide dimensionar cargas de produccion con precision.
- La licencia Apache 2.0 permite uso comercial, pero el propio contenido generado esta sujeto a responsabilidad del operador.
- El modelo es una cuantizacion estatica; las variantes IQ pueden ofrecer mejor calidad por tamano, pero no estan en este repo (estan en i1-GGUF).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic
- Variante i1 (quants ponderados): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF
- Pagina de overview del modelo (fuentes): https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ / peticiones de modelo: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor (nethype GmbH): https://www.nethype.de/
