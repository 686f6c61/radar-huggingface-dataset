# mradermacher/dust-research-v1-9b-GGUF

## Resumen

dust-research-v1-9b-GGUF es la version cuantizada en formato GGUF del modelo Sandflow/dust-research-v1-9b, un modelo de 8.953.803.264 parametros (aproximadamente 9B) especializado en generacion de codigo para CAD y modelado 3D, con soporte de pipelines text-to-3D e image-to-3D. La cuantizacion la ha realizado mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base esta disenado para tareas de generacion de codigo CAD y representaciones 3D (etiqueta sand3d), lo que lo situa en una categoria especializada dentro de los modelos de codigo: no es un asistente generalista, sino una herramienta orientada a la traduccion de instrucciones en lenguaje natural o imagenes a descripciones 3D y codigo CAD ejecutable. Su relevancia actual radica en que permite ejecutar localmente un modelo de casi 9B parametros con cuantizaciones desde 4 GB (Q2_K) hasta 18 GB (f16), facilitando el despliegue en estaciones de trabajo con GPU de consumo.

La licencia es CC-BY-NC-4.0, lo que restringe el uso a fines no comerciales. El repositorio GGUF ocupa 83,5 GB e incluye 12 cuantizaciones estaticas mas dos ficheros mmproj (proyeccion multimodal) para el soporte image-to-3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se especifica si es un transformer denso, MoE o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Los metadatos del Hub confirman que el modelo base es Sandflow/dust-research-v1-9b, con 8.953.803.264 parametros de pesos completos, y que la libreria asociada es transformers.

La cuantizacion GGUF realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones con imatrix o ponderadas por el autor en el momento de la ficha. Se incluyen dos ficheros mmproj (proyeccion multimodal) en f16 y Q8_0, lo que confirma que el modelo base incorpora un componente multimodal necesario para las tareas image-to-3D.

## Capacidades

- Generacion de codigo CAD y descripciones 3D a partir de texto (text-to-3D).
- Generacion de codigo CAD y geometria 3D a partir de imagenes (image-to-3D), mediante el componente mmproj.
- Generacion de codigo en general (etiqueta code-generation).
- Conversacion multi-turno (etiqueta conversational).
- Capacidades multimodales limitadas a la modalidad imagen como entrada para tareas 3D.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Generacion de modelos 3D a partir de descripciones textuales: el modelo traduce una descripcion en lenguaje natural a codigo CAD o representacion 3D (formato sand3d), util para prototipado rapido de piezas mecanicas o disenos conceptuales.
- Reconstruccion 3D a partir de imagenes: usando los ficheros mmproj, el modelo puede tomar una imagen de entrada y generar una representacion 3D o codigo CAD asociado, adecuado para digitalizacion de objetos o ingenieria inversa asistida.
- Automatizacion de pipelines de diseno parametrico: el modelo genera codigo CAD que puede integrarse en flujos de trabajo de fabricacion digital, permitiendo iterar sobre parametros sin intervencion manual.
- Asistencia en entornos de diseno industrial: como copiloto local para ingenieros que necesitan generar scripts CAD a partir de especificaciones en texto, ejecutandose en una estacion de trabajo con GPU de consumo gracias a las cuantizaciones Q4_K_S (5,5 GB) o Q5_K_M (6,6 GB).
- Educacion y prototipado en investigacion: al ser un modelo de 9B con licencia no comercial, es adecuado para proyectos academicos de generacion 3D y CAD, con despliegue local via llama.cpp u Ollama.
- Evaluacion comparativa de modelos 3D: el modelo puede servir como referencia en estudios sobre generacion de codigo CAD, dado su tamano manejable y su disponibilidad en multiples cuantizaciones para ajustar el compromiso calidad/recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K 4,0 GB; Q3_K_S 4,4 GB; Q3_K_M 4,8 GB; Q3_K_L 5,1 GB; IQ4_XS 5,4 GB; Q4_K_S 5,5 GB; Q4_K_M 5,8 GB; Q5_K_S 6,4 GB; Q5_K_M 6,6 GB; Q6_K 7,5 GB; Q8_0 9,6 GB; f16 18,0 GB. Anadir 0,7-1,0 GB si se usa el componente mmproj multimodal.
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 4090 (24 GB) o RTX 4080 (16 GB) son suficientes; para Q8_0 o f16 se recomienda A100 40/80 GB, H100 o RTX 3090/4090 con margen para contexto.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en GPUs de 8-12 GB (Q4_K_S en 8 GB con margen ajustado); f16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede ejecutarse con transformers y vLLM/TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (generacion de codigo CAD/3D, ~9B parametros, licencia no comercial) con otros modelos especializados en codigo CAD, pero no se dispone de metricas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| dust-research-v1-9b-GGUF | 8,95B | no disponible | CC-BY-NC-4.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa; solo apto para investigacion y proyectos no comerciales.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como modelo generativo de codigo CAD, puede producir geometria o scripts sintacticamente validos pero fisicamente inviables; se recomienda validacion en CAD antes de fabricar.
- Longitud de contexto no documentada: no se puede garantizar el manejo de entradas largas (imagenes de alta resolucion o descripciones extensas).
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad del codigo generado; se recomienda Q4_K_S o superior para produccion.
- Las cuantizaciones son estaticas; no hay versiones imatrix/ponderadas disponibles, lo que puede reducir la calidad frente a cuantizaciones dinamicas equivalentes.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.
- El componente multimodal (mmproj) es necesario para image-to-3D; sin el, solo funciona text-to-3D.
- El modelo base y la cuantizacion se publicaron el 15 de diciembre de 2026; el ecosistema de soporte (llama.cpp, Ollama) puede requerir versiones recientes para cargar correctamente el formato sand3d.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dust-research-v1-9b-GGUF
- Modelo base: https://huggingface.co/Sandflow/dust-research-v1-9b
- Pagina de descarga y vision general: https://hf.tst.eu/model#dust-research-v1-9b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
