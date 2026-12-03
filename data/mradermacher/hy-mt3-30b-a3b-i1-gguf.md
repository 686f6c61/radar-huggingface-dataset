# mradermacher/Hy-MT3-30B-A3B-i1-GGUF

## Resumen

Hy-MT3-30B-A3B es un modelo de traduccion automatica desarrollado por Tencent, publicado originalmente en el repositorio `tencent/Hy-MT3-30B-A3B`. Se trata de un modelo con arquitectura Mixture-of-Experts (MoE) de 30.064.725.888 parametros totales, disenado especificamente para tareas de traduccion multilingue y etiquetado en Hugging Face con el pipeline `translation`.

La ficha que nos ocupa documenta la version cuantizada en formato GGUF publicada por mradermacher bajo el identificador `mradermacher/Hy-MT3-30B-A3B-i1-GGUF`. Esta variante emplea cuantizaciones de tipo imatrix (i1) generadas con el fichero de importancia incluido en el repositorio, lo que permite ejecutar el modelo en hardware mas modesto que los pesos originales en safetensors. El repositorio ocupa 318,3 GB e incluye un amplio abanico de cuantizaciones desde IQ1_S (6,3 GB) hasta Q6_K (24,8 GB).

El modelo cubre un conjunto muy amplio de idiomas (mas de 90 codigos ISO declarados en la model card, incluyendo espanol, catalan, gallego y euskera) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia actual radica en la combinacion de un tamano MoE grande con cuantizaciones agresivas que lo hacen viable en GPUs de consumo, algo poco habitual en modelos de traduccion de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun nomenclatura A3B del modelo base |
| Parametros totales | 30.064.725.888 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | mas de 90 idiomas, entre ellos zh, en, es, ca, gl, eu, fr, de, it, pt, ru, ja, ko, ar, hi y muchos otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); el modelo base esta en safetensors |
| Tamano del repositorio | 318,3 GB |
| Fichero imatrix | Hy-MT3-30B-A3B.imatrix.gguf (0,3 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la designacion del modelo base (`Hy-MT3-30B-A3B`), que por convencion de nomenclatura corresponde a un transformer con Mixture-of-Experts de aproximadamente 30.000 millones de parametros totales y del orden de 3.000 millones activos por token. No se especifican en la documentacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada en esta ficha es la cuantizacion: mradermacher genera cuantizaciones ponderadas por imatrix (i1) a partir del fichero de importancia `Hy-MT3-30B-A3B.imatrix.gguf`, lo que permite obtener variantes de menor tamano con perdida de calidad controlada. El autor distingue entre cuantizaciones estaticas (publicadas en `mradermacher/Hy-MT3-30B-A3B-GGUF`) y estas dinamicas i1, y advierte que las IQ suelen ser preferibles a las no-IQ de tamano similar. Tambien se menciona que el repositorio es compatible con endpoints (`endpoints_compatible`) y con la libreria `transformers`.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, incluyendo pares con espanol, catalan, gallego y euskera.
- Generacion de texto conversacional (etiqueta `conversational` en el repositorio).
- Soporte de traduccion bidireccional con idiomas de bajos recursos (cebuano, waray, hmong, tibetano, yiddish, etc.).
- Inferencia en formato GGUF mediante llama.cpp y herramientas compatibles.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo cubre decenas de idiomas y puede integrarse en pipelines de localizacion para traducir manuales y guias manteniendo terminologia consistente entre pares de idiomas.
- Localizacion de productos software: con licencia Apache 2.0 y cuantizaciones desde 6,3 GB, es viable desplegar una instancia dedicada para traducir cadenas de interfaz y textos de ayuda en entornos con recursos limitados.
- Traduccion de atencion al cliente: puede procesar conversaciones multilingues en un servicio de soporte, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.
- Subtitulado y transcripcion: combinado con un modelo de ASR, permite generar subtitulos en multiples idiomas a partir de audio transcrito, aprovechando la cobertura de idiomas de bajos recursos.
- Traduccion de contenidos editoriales y periodisticos: con la cuantizacion Q6_K (24,8 GB) se obtiene la mayor fidelidad disponible en este repositorio, adecuada para textos donde la calidad prima sobre la latencia.
- Investigacion en traduccion automatica: el fichero imatrix y las multiples cuantizaciones facilitan experimentos de evaluacion de degradacion por cuantizacion en tareas de traduccion.
- Procesamiento por lotes en servidores sin GPU de gama alta: las variantes IQ3/IQ4 permiten ejecutar el modelo en CPUs con suficiente RAM o en GPUs de consumo, habilitando traduccion masiva offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: desde ~6,3 GB (i1-IQ1_S) hasta ~24,8 GB (i1-Q6_K); las variantes recomendadas por el autor son i1-Q4_K_M (18,3 GB) e i1-Q4_K_S (17,3 GB).
- La cuantizacion i1-Q4_K_M (18,3 GB) cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) dejando margen para el contexto.
- Las variantes IQ2/IQ3 (8-14 GB) permiten ejecucion en GPUs de 12-16 GB o en modo CPU+GPU offloading.
- Las variantes IQ1 (6-7 GB) son viables en GPUs de 8 GB, aunque el autor las describe como "for the desperate" o "mostly desperate", indicando calidad muy degradada.
- Opciones de despliegue: llama.cpp y cualquier frontend compatible con GGUF (Ollama, LM Studio, koboldcpp); el repositorio se marca como `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo TGI o similares, aunque no se detalla.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B (esta ficha, GGUF i1) | 30,06 B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones imatrix de 6,3 a 24,8 GB; +90 idiomas |
| Hy-MT3-30B-A3B (original, tencent) | 30,06 B (MoE) | no disponible | Apache 2.0 | safetensors | Pesos completos, requiere hardware de gama alta |
| Hy-MT3-30B-A3B-GGUF (estatico, mradermacher) | 30,06 B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas sin imatrix |

No se dispone de informacion sobre otros modelos de traduccion comparables (por ejemplo, NLLB, M2M-100 o SeamlessM4T) en los datos proporcionados, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor las desaconseja salvo por limitaciones extremas de hardware.
- No se documentan sesgos conocidos del modelo base en la informacion disponible; al ser un modelo de traduccion multilingue, es probable que herede sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion y de traducciones infieles en idiomas de bajos recursos o en pares poco representados en el entrenamiento.
- La longitud de contexto no esta documentada, lo que impide garantizar el rendimiento en documentos largos sin validacion previa.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base pertenece a Tencent y conviene revisar los terminos del repositorio original antes de un despliegue en produccion.
- El repositorio ocupa 318,3 GB; descargar todas las cuantizaciones no es necesario, pero conviene planificar el almacenamiento.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Hy-MT3-30B-A3B-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Pagina de descargas del autor: https://hf.tst.eu/model#Hy-MT3-30B-A3B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
