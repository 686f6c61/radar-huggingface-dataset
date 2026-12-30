# mradermacher/XORTRON-RICO-UNIFIED-GGUF

## Resumen

XORTRON-RICO-UNIFIED-GGUF es la version cuantizada en formato GGUF de XORTRON-RICO-UNIFIED, un modelo de lenguaje de tipo merge generado con mergekit y publicado por el usuario darkc0de. La cuantizacion la realiza mradermacher, un conocido generador de quants de la comunidad, y se distribuye bajo el identificador mradermacher/XORTRON-RICO-UNIFIED-GGUF en Hugging Face.

El modelo cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~27B. Su pipeline de transformers no esta declarado y la licencia tampoco se especifica en la informacion disponible. Los tags incluyen "uncensored", "heretic", "not-for-all-audiences" y "research", lo que indica que se trata de un modelo afinado para reducir rechazos y restricciones de contenido, orientado a investigacion y no a uso comercial general.

Es relevante ahora porque ofrece una alternativa de 27B con cuantizaciones GGUF ligeras (desde Q2_K de 11,4 GB hasta Q8_0 de 29,2 GB) que permiten su despliegue en hardware consumer, y porque la reciente fecha de publicacion (diciembre de 2026) lo convierte en un lanzamiento reciente dentro del ecosistema de merges comunitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo merge generado con mergekit; se infiere transformer, no confirmado) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16 para multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base darkc0de/XORTRON-RICO-UNIFIED ha sido construido mediante mergekit, una herramienta de fusion de pesos que combina varios modelos preentrenados o afinados en uno solo. No se dispone de informacion sobre los modelos fuente del merge, el metodo de fusion empleado (por ejemplo SLERP, TIES, DARE o passthrough) ni los datos de entrenamiento originales.

No hay informacion publicada sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion. La presencia de los tags "uncensored" y "heretic" sugiere que el merge se ha orientado a eliminar comportamientos de rechazo, pero no se documenta el proceso. Los ficheros mmproj (multimodal supplement) indican que el modelo base cuenta con capacidad multimodal, aunque no se detalla el modulo visual ni la ventana de contexto.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags "conversational" y "endpoints_compatible".
- Capacidad multimodal con suplementos mmproj (Q8_0 y f16), presumiblemente para entrada de imagenes, aunque no se detalla el tipo de vision.
- Comportamiento "uncensored" y "heretic", orientado a reducir rechazos y restricciones de contenido.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitado a ingles segun la metadata.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo, etiquetado como "research" y "uncensored", se puede usar como objeto de estudio para analizar el comportamiento de modelos sin filtros de rechazo y medir sesgos o riesgos en entornos controlados.
- Despliegue local en equipos consumer: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPU con 24 GB de VRAM, por ejemplo una RTX 4090, usando llama.cpp u Ollama.
- Experimentos de fusion de modelos: al ser un merge con mergekit, sirve como referencia para reproducir o comparar tecnicas de fusion de pesos en pipelines de investigacion.
- Prototipado de asistentes conversacionales en ingles: los tags "conversational" y "endpoints_compatible" indican compatibilidad con endpoints tipo API, adecuado para pruebas de concepto de chat multi-turno.
- Evaluacion de cuantizacion: la disponibilidad de 11 tipos de cuantizacion permite estudiar el impacto de la precision en la calidad de salida y el consumo de memoria.
- Aplicaciones multimodales experimentales: los ficheros mmproj habilitan pruebas con entrada de imagenes en entornos de investigacion, siempre que se valide la calidad del modulo visual.
- Analisis de sesgo y generacion de contenido sin filtros: en contextos de auditoria, se puede utilizar para identificar que tipo de contenido genera un modelo sin restricciones y disenar contramedidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11,4 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,1 GB; IQ4_XS ~15,8 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,8 GB; Q6_K ~22,6 GB; Q8_0 ~29,2 GB (tamanos de fichero, que aproximadamente corresponden a la VRAM necesaria mas overhead de contexto).
- GPU recomendadas: una RTX 4090 (24 GB) puede ejecutar hasta Q6_K con contexto moderado; para Q8_0 se recomienda una A100 40 GB, H100 o similar.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB usando Q4_K_S, Q4_K_M o cuantizaciones menores; en tarjetas de 12 GB solo con Q2_K o Q3_K_S sacrificando calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Los tags "endpoints_compatible" sugieren compatibilidad con servidores de inferencia tipo API.
- Latencia y throughput estimados: no disponible.
- Repositorio: 192,6 GB en total, lo que incluye todas las cuantizaciones y los ficheros mmproj.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion sobre modelos comparables en la busqueda proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XORTRON-RICO-UNIFIED-GGUF | ~27,3B | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible, aunque los tags "heratic" y "uncensored" implican un ajuste deliberado para reducir rechazos, lo que puede aumentar la generacion de contenido sensible o inapropiado.
- Riesgo de alucinacion: no evaluado; al ser un merge sin benchmarks publicados, la fiabilidad factual no esta verificada.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede garantizar el uso comercial. El tag "not-for-all-audiences" y "research" sugiere que el modelo no esta pensado para produccion ni para audiencias generales.
- Caveat importante para produccion: la falta de benchmarks, de licencia explicita y de documentacion sobre el entrenamiento hace desaconsejable su uso en sistemas productivos o con requisitos de cumplimiento normativo.
- La etiqueta "not-for-all-audiences" indica que el contenido generado puede no ser apto para todos los publicos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/XORTRON-RICO-UNIFIED-GGUF
- Modelo base: https://huggingface.co/darkc0de/XORTRON-RICO-UNIFIED
- Quants con imatrix: https://huggingface.co/mradermacher/XORTRON-RICO-UNIFIED-i1-GGUF
- Pagina de vista general de quants: https://hf.tst.eu/model#XORTRON-RICO-UNIFIED-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de los quants: https://www.nethype.de/
