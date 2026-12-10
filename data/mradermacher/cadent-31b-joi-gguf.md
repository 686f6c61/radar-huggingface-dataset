# mradermacher/Cadent-31B-Joi-GGUF

## Resumen

Cadent-31B-Joi es un modelo de lenguaje de 30.697.345.596 par\u00e1metros (aproximadamente 31B) desarrollado originalmente por el usuario forJoi y publicado en Hugging Face. La versi\u00f3n aqu\u00ed descrita es una cuantizaci\u00f3n GGUF realizada por mradermacher, un conocido creador de cuantizaciones est\u00e1ticas para la comunidad. El modelo se etiqueta con la arquitectura gemma4, lo que sugiere que deriva de la familia Gemma de Google, aunque esta informaci\u00f3n no se confirma en la model card.

El modelo est\u00e1 orientado a conversaci\u00f3n y razonamiento, con soporte declarado para modo thinking (etiquetas think) y capacidades multimodales, tal como indica la presencia de ficheros mmproj en el repositorio. Su idioma principal declarado es el chino (zh), lo que lo posiciona como una opci\u00f3n para aplicaciones en ese idioma. La licencia es Apache 2.0, lo que facilita su uso comercial.

Esta ficha es relevante porque documenta una cuantizaci\u00f3n GGUF reciente de un modelo de 31B con capacidades de razonamiento y visi\u00f3n, pensada para despliegue local en hardware de consumo. No obstante, la informaci\u00f3n p\u00fablica disponible es limitada: el modelo original no incluye una model card detallada con datos de entrenamiento, benchmarks ni especificaciones completas.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | gemma4 (seg\u00fan tags; detalles no disponibles) |
| Par\u00e1metros totales | 30.697.345.596 (~31B) |
| Par\u00e1metros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizaci\u00f3n | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (mmproj en Q8_0 y f16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna m\u00e1s all\u00e1 del tag gemma4, que apunta a un transformer denso derivado de la familia Gemma. No se especifica si emplea atenci\u00f3n lineal, decodificaci\u00f3n especulativa u otras innovaciones. Tampoco se documentan el n\u00famero de tokens de entrenamiento, la composici\u00f3n del dataset ni si se aplicaron t\u00e9cnicas de RLHF o DPO.

Lo que s\u00ed se deduce de los ficheros del repositorio es la presencia de un componente multimodal (mmproj), lo que indica que el modelo original incorpora capacidad de visi\u00f3n. Las cuantizaciones son est\u00e1ticas (quantize_version 2, output_tensor_quantised 1) y no se ofrecen versiones con imatrix en el momento de la publicaci\u00f3n. El autor indica que podr\u00edan solicitarse mediante una discusi\u00f3n en la comunidad.

## Capacidades

- Generaci\u00f3n de texto conversacional en chino.
- Razonamiento con modo thinking (etiquetas think).
- Capacidad multimodal: el repositorio incluye ficheros mmproj, lo que sugiere soporte de entrada de im\u00e1genes.
- Razonamiento multi-paso (etiqueta reasoning).
- No se documenta soporte expl\u00edcito de tool calling o function calling.
- No se documenta soporte de agentes ni de audio.
- Cobertura multiling\u00fce limitada al chino seg\u00fan la model card.

## Casos de uso

- Asistente conversacional en chino: el modelo puede mantener di\u00e1logos multi-turno en chino gracias a su orientaci\u00f3n conversacional y su tama\u00f1o de 31B, adecuado para respuestas coherentes en dominios generales.
- Razonamiento con cadena de pensamiento: el modo thinking permite usarlo en tareas que requieren descomposici\u00f3n expl\u00edcita de problemas, como an\u00e1lisis de textos o resoluci\u00f3n de preguntas complejas en chino.
- An\u00e1lisis de im\u00e1genes con descripci\u00f3n textual: gracias al componente mmproj, puede emplearse para tareas de visi\u00f3n-lenguaje como descripci\u00f3n de im\u00e1genes o extracci\u00f3n de informaci\u00f3n visual, siempre que se despliegue con el proyector adecuado.
- Despliegue local en estaci\u00f3n de trabajo: las cuantizaciones Q4_K_S (17,9 GB) permiten ejecutarlo en GPUs de consumo con 24 GB de VRAM, lo que facilita prototipado sin infraestructura cloud.
- Investigaci\u00f3n en modelos chinos: sirve como base para experimentos de ajuste fino o evaluaci\u00f3n comparativa en tareas en chino dentro de entornos acad\u00e9micos.
- Generaci\u00f3n de contenido en chino para blogs o documentaci\u00f3n t\u00e9cnica: su licencia Apache 2.0 permite integrarlo en pipelines de generaci\u00f3n de texto con fines comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada para inferencia seg\u00fan cuantizaci\u00f3n:
  - Q2_K (12,0 GB): cabe en GPUs de 16 GB.
  - Q4_K_S (17,9 GB): requiere ~18-20 GB de VRAM; cabe en RTX 4090 (24 GB).
  - Q5_K_M, Q6_K y Q8_0: requieren entre ~22 GB y ~33 GB; Q8_0 necesita GPU de 40 GB o m\u00e1s (A100 40GB, A6000).
  - f16: ~62 GB, requiere A100 80GB o H100.
- GPU recomendadas: RTX 4090 para Q4_K_S y Q5_K_M; A100 40GB o A6000 para Q6_K/Q8_0; A100 80GB/H100 para f16.
- Cabe en GPU de consumo: s\u00ed, en RTX 4090 (24 GB) con Q4_K_S o Q4_K_M; en GPUs de 16 GB solo con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). Para el componente multimodal se requiere el fichero mmproj correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cadent-31B-Joi (GGUF) | ~31B | no disponible | Apache 2.0 | Hugging Face (mradermacher) |
| Gemma 2 27B | 27B | 8K | Gemma license | Hugging Face |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 | Hugging Face |
| Yi 34B | 34B | 200K | Apache 2.0 | Hugging Face |

La comparaci\u00f3n es aproximada: no se dispone de datos de rendimiento del modelo para contrastar con las alternativas. La principal diferencia es su orientaci\u00f3n al chino y su componente multimodal, frente a alternativas m\u00e1s documentadas y con contexto mayor.

## Limitaciones y advertencias

- Informaci\u00f3n p\u00fablica muy limitada: no hay model card del modelo original con detalles de entrenamiento, sesgos o evaluaci\u00f3n.
- Idiomas: solo se declara chino; el rendimiento en castellano u otros idiomas no est\u00e1 garantizado.
- Riesgo de alucinaci\u00f3n: inherente a modelos de este tama\u00f1o sin evaluaci\u00f3n publicada; no hay datos que lo cuantifiquen.
- Sesgos: no documentados; se desconoce la composici\u00f3n del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizaci\u00f3n no ofrece garant\u00edas sobre el modelo base.
- Las cuantizaciones est\u00e1ticas pueden degradar la calidad frente a versiones con imatrix, que no est\u00e1n disponibles.
- Para uso multimodal es imprescindible descargar el fichero mmproj adecuado; sin \u00e9l, el modelo funciona solo como texto.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cadent-31B-Joi-GGUF
- Modelo base: https://huggingface.co/forJoi/Cadent-31B-Joi
- P\u00e1gina de descargas del cuantizador: https://hf.tst.eu/model#Cadent-31B-Joi-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gr\u00e1fica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizaci\u00f3n: https://huggingface.co/mradermacher/model_requests
