# mradermacher/finerich_4B-i1-GGUF

## Resumen

`mradermacher/finerich_4B-i1-GGUF` es la coleccion de cuantizaciones GGUF (generadas con imatrix, version i1) del modelo multimodal `inclusionAI/finerich_4B`, publicado por el cuantizador mradermacher el 22 de diciembre de 2026. El modelo base es un modelo de vision-lenguaje de 4.022.468.096 parametros orientado a comprension de documentos, reconocimiento optico de caracteres (OCR), visual grounding y respuesta a preguntas sobre imagenes (visual question answering).

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B especializado en documentos en hardware de consumo mediante llama.cpp y derivados, con 23 variantes de cuantizacion desde 1,2 GB (IQ1_S) hasta 3,4 GB (Q6_K), mas el fichero imatrix de 0,1 GB para generar cuantizaciones propias. El modelo base fue entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo.

La ficha se centra en el repositorio GGUF, ya que la informacion disponible sobre el modelo base (contexto, licencia, benchmarks, idiomas) no esta publicada en los metadatos consultados. El repo ocupa 48,0 GB en total y acumula 2.732 descargas con 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision-lenguaje multimodal; arquitectura interna no publicada en la informacion disponible) |
| Parametros totales | 4.022.468.096 (4,02B, segun metadatos del Hub) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (etiqueta `en` en la model card); no se detallan otros |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye como pesos transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `inclusionAI/finerich_4B`: se desconoce si emplea un transformer estandar con proyector multimodal, atencion lineal o una combinacion hibrida, asi como el numero de capas, dimensiones o cabezas de atencion. Los tags de la model card indican que es un modelo conversacional multimodal con soporte de visual-question-answering, OCR, visual grounding y comprension de documentos.

En cuanto al entrenamiento, la model card menciona el uso de GRPO (Group Relative Policy Optimization), lo que implica una fase de ajuste por refuerzo tras el preentrenamiento supervisado. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO adicional, ni innovaciones tecnicas como decodificacion especulativa. El repositorio GGUF de mradermacher ha sido generado con cuantizacion i1 basada en imatrix (fichero `finerich_4B.imatrix.gguf`), una tecnica que mejora la calidad de las cuantizaciones de baja precision ponderando las matrices segun su importancia.

## Capacidades

- Comprension de documentos: lectura y extraccion de informacion de documentos escaneados o fotografiados.
- OCR (reconocimiento optico de caracteres): transcripcion de texto presente en imagenes.
- Visual grounding: localizacion de elementos concretos dentro de una imagen a partir de una descripcion textual.
- Visual question answering: respuesta a preguntas en lenguaje natural sobre el contenido de imagenes.
- Generacion de texto conversacional en ingles.
- Capacidad multimodal: acepta imagenes junto con instrucciones de texto (pipeline `visual-question-answering`).
- Ajuste por refuerzo con GRPO, orientado a mejorar la calidad de las respuestas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede recibir una imagen de factura y extraer campos como importes, fechas o conceptos mediante preguntas dirigidas, aprovechando su especializacion en OCR y comprension documental.
- Extraccion de datos de formularios escaneados: dado un formulario en imagen, el modelo responde a preguntas sobre los valores de cada campo, lo que permite automatizar flujos de entrada de datos.
- Accesibilidad para personas con discapacidad visual: integrado en una aplicacion que describe imagenes o responde preguntas sobre ellas en ingles.
- Visual grounding para anotacion de datasets: localizar objetos descritos en texto dentro de imagenes para generar anotaciones de bounding boxes de forma asistida.
- Verificacion de documentos en procesos KYC: comprobar si un documento de identidad contiene los campos esperados y si la imagen es legible.
- Asistente de atencion al cliente con imagenes: recibir capturas o fotos de productos y responder preguntas sobre ellas en ingles.
- Ejecucion local en portatiles o equipos sin GPU dedicada: gracias a las cuantizaciones de 1,2-3,4 GB en formato GGUF, puede desplegarse con llama.cpp o Ollama en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB (IQ1_S) hasta 3,4 GB (Q6_K) solo para los pesos; hay que sumar la memoria de la cache KV, el proyector multimodal (mmproj, disponible en el repositorio estatico) y el margen del runtime. En la practica, entre 2 GB y 5 GB segun cuantizacion y longitud de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para las cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB). GPU de datacenter como A100 o H100 no son necesarias; el modelo cabe holgadamente en una RTX 3060, RTX 4060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 4-6 GB de VRAM para cuantizaciones medias; las cuantizaciones IQ1-S/IQ2 caben incluso en 2 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` aparece en los metadatos). Los ficheros mmproj para el componente de vision estan en el repositorio estatico `mradermacher/finerich_4B-GGUF`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, la model card etiqueta Q4_0 como "fast, low quality" y Q4_K_M como "fast, recommended".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| finerich_4B-i1-GGUF (este) | 4,02B | no disponible | no disponible | GGUF i1 (23 cuants) | Especializado en documentos, OCR, grounding y VQA; ingles |
| finerich_4B (base) | 4,02B | no disponible | no disponible | transformers | Modelo original de inclusionAI |
| finerich_4B-GGUF (estatico) | 4,02B | no disponible | no disponible | GGUF estatico | Mismo modelo, cuantizaciones estaticas de mradermacher; incluye mmproj |
| Otras alternativas VLM de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion consultada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir texto inexistente en la imagen; no se documentan evaluaciones especificas de fidelidad.
- Limitaciones de idioma: la model card solo declara ingles (`en`); el rendimiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: la licencia no esta disponible en los metadatos; es imprescindible consultar la licencia del modelo base `inclusionAI/finerich_4B` antes de cualquier uso comercial.
- Cuantizaciones de muy baja precision: las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S estan etiquetadas por el autor como de calidad muy baja ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior.
- Componente de vision: los ficheros mmproj no estan en este repositorio, sino en el repositorio estatico `mradermacher/finerich_4B-GGUF`; sin ellos no funciona la parte multimodal.
- Longitud de contexto desconocida: no se puede planificar el uso con documentos largos sin confirmar el contexto del modelo base.
- El repo ocupa 48,0 GB en total por incluir todas las variantes; descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/finerich_4B-i1-GGUF
- Repositorio GGUF estatico (incluye mmproj): https://huggingface.co/mradermacher/finerich_4B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_4B
- Pagina de overview del autor: https://hf.tst.eu/model#finerich_4B-i1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
