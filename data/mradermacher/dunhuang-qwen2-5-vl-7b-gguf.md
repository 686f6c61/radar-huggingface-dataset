# mradermacher/dunhuang-qwen2.5-vl-7b-GGUF

## Resumen

`mradermacher/dunhuang-qwen2.5-vl-7b-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `xumingsheng/dunhuang-qwen2.5-vl-7b`, un ajuste fino de Qwen2.5-VL-7B orientado a la descripcion y comprension de arte chino, en particular el arte de las cuevas de Dunhuang (murales, esculturas y pinturas budistas). Lo publica mradermacher, un cuantizador conocido en el ecosistema de modelos abiertos que convierte pesos de Hugging Face a GGUF para su uso con llama.cpp y derivados.

El modelo resuelve la tarea image-to-text en el dominio especifico del patrimonio artistico chino: dado un mural o una imagen de arte, genera descripciones y respuestas en chino. Su relevancia actual es practica: permite ejecutar un modelo de vision-lenguaje de ~7.600 millones de parametros en hardware de consumo gracias a las cuantizaciones de 3 a 8 GB, y facilita el despliegue local en aplicaciones de catalogacion, documentacion y educacion patrimonial sin depender de APIs cerradas.

La ficha se centra en el artefacto GGUF; los detalles de entrenamiento del modelo base no estan publicados en la informacion disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen2.5-VL-7B; no disponible el detalle exacto del ajuste fino |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B, sin dato en la fuente) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj separados para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo base `xumingsheng/dunhuang-qwen2.5-vl-7b` es un ajuste fino de Qwen2.5-VL-7B, un transformer multimodal de vision-lenguaje que combina un codificador visual con un decoder de lenguaje. El ajuste fino se realizo sobre un dataset propio (`datasets: custom`) orientado a arte de Dunhuang y arte chino, segun las etiquetas del repositorio (`dunhuang`, `chinese-art`, `fine-tuned`). No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La contribucion de este repositorio concreto es la cuantizacion: mradermacher genera cuantizaciones estaticas (sin imatrix, segun indica la model card) de los pesos del modelo base, ademas de dos variantes del proyector multimodal (`mmproj-Q8_0` de 1,0 GB y `mmproj-f16` de 1,5 GB) necesarias para que llama.cpp procese imagenes. El repo ocupa 70,4 GB en total porque incluye todas las variantes de cuantizacion, no porque cada archivo sea de ese tamano.

## Capacidades

- Generacion de texto a partir de imagenes (image-to-text): descripcion de murales, pinturas y esculturas.
- Comprension de arte chino, con enfasis en el patrimonio de Dunhuang (cuevas, murales budistas).
- Conversacion multimodal multi-turno (etiqueta `conversational`).
- Respuestas en chino (unico idioma declarado).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el pipeline `image-to-text` de transformers.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni generacion de codigo especifica.

## Casos de uso

- Catalogacion de patrimonio artistico: dado un mural o una fotografia de una cueva, el modelo genera una descripcion textual en chino que puede alimentar una base de datos de catalogacion; la cuantizacion Q4_K_M (~4,8 GB) permite ejecutarlo en un portatil con GPU de 8 GB.
- Guias interactivas para museos: integrado en una aplicacion de visita, responde preguntas del visitante sobre una imagen de una obra de Dunhuang en conversaciones multi-turno.
- Digitalizacion y accesibilidad: genera descripciones alternativas en chino para imagenes de archivo, utiles para lectores de pantalla o buscadores internos.
- Investigacion en humanidades digitales: procesamiento por lotes de imagenes de un corpus para extraer descripciones y clasificar motivos iconograficos, usando llama.cpp en servidor con la variante Q8_0 (~8,2 GB) para maxima fidelidad.
- Educacion y divulgacion: asistente que explica el contenido de una imagen de arte budista a estudiantes, ejecutandose en local sin coste de API.
- Prototipado de pipelines de vision-lenguaje en chino: servir el GGUF con llama.cpp o Ollama como backend compatible con OpenAI para probar prompts antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una grafica externa comparativa de perplejidad entre tipos de cuantizacion (enlace en la seccion de enlaces), sin valores numericos para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + proyector mmproj + overhead de contexto): ~4-5 GB con Q2_K/Q3, ~5-6 GB con Q4_K_M, ~6-7 GB con Q5/Q6, ~9-10 GB con Q8_0, ~16-17 GB con f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 solo si se sirven muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, desde 6-8 GB de VRAM con cuantizaciones Q3/Q4; en CPU con llama.cpp es viable con Q4_K_M (~4,8 GB de RAM mas el contexto).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, servidores compatibles con la API de OpenAI; no es compatible con vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| dunhuang-qwen2.5-vl-7b-GGUF (este) | ~7,6 B | no disponible | Arte chino / Dunhuang, zh | Apache 2.0 | GGUF |
| xumingsheng/dunhuang-qwen2.5-vl-7b | ~7,6 B | no disponible | Modelo base sin cuantizar | Apache 2.0 | safetensors (transformers) |
| Qwen2.5-VL-7B-Instruct | ~7,6 B | no disponible en la fuente | Vision-lenguaje generalista, multilingue | Apache 2.0 | safetensors, GGUF (terceros) |

La comparativa con otros modelos de la misma categoria (por ejemplo, variantes GGUF de Qwen2.5-VL-7B o de Llama-3.2-11B-Vision) no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo chino (`zh`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Dominio: ajustado a arte chino y Dunhuang; fuera de ese dominio puede degradarse respecto al Qwen2.5-VL-7B original.
- Riesgo de alucinacion: como todo modelo de vision-lenguaje, puede inventar detalles iconograficos o atribuciones historicas; requiere revision humana en contextos de catalogacion.
- Cuantizaciones bajas (Q2_K, Q3_K_S): la propia model card advierte de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Las cuantizaciones son estaticas (sin imatrix), segun indica la model card; no hay versiones ponderadas disponibles en el momento de la publicacion.
- El uso de imagenes requiere cargar el archivo mmproj correspondiente ademas del GGUF principal.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset de ajuste fino pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dunhuang-qwen2.5-vl-7b-GGUF
- Modelo base: https://huggingface.co/xumingsheng/dunhuang-qwen2.5-vl-7b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#dunhuang-qwen2.5-vl-7b-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
