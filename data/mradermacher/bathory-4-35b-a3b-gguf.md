# mradermacher/Bathory-4-35B-A3B-GGUF

## Resumen

Bathory-4-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Bathory-4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con capacidad vision-language, derivado del modelo base Qwen4-35B-A3B. La cuantizacion ha sido realizada por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local, y el modelo original (Nabbers1999/Bathory-4-35B-A3B) es una variante "abliterated" y "uncensored" del Qwen4-35B-A3B.

El modelo cuenta con 56.376.690.560 parametros totales segun los metadatos del Hub, con aproximadamente 3.000 millones de parametros activos por token (indicado por el sufijo A3B del nombre), lo que lo situa en la categoria de MoE disperso de gran tamano pero con coste de inferencia reducido. Su relevancia actual radica en que ofrece una alternativa sin censura y con capacidades multimodales (vision-language) en un formato GGUF listo para ejecutarse en herramientas de inferencia local como llama.cpp, Ollama o LM Studio.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque al tratarse de un modelo derivado de Qwen conviene verificar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, vision-language |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | ~3B (inferido del sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (Mixture of Experts) de tipo transformer con capacidades de vision-language, segun las etiquetas de la model card (`moe`, `vision-language`). El sufijo A3B del nombre indica que activa aproximadamente 3.000 millones de parametros por token sobre un total de 56.376 millones, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano.

Se trata de una variante "abliterated" y "uncensored" del modelo Qwen4-35B-A3B, lo que implica que se ha aplicado una tecnica de abliteracion (modificacion de los pesos para eliminar los mecanismos de rechazo aprendidos durante el ajuste) sobre el modelo base. No se dispone de informacion detallada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador no incluye detalles tecnicos del proceso de entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades de vision-language (procesamiento de imagenes junto con texto), segun las etiquetas de la model card y la presencia de archivos `mmproj` (multi-modal supplement) en el repositorio.
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen4, aunque no detalladas en la model card.
- Comportamiento sin censura (uncensored/abliterated): el modelo no aplica los filtros de rechazo tipicos del modelo base, lo que permite respuestas mas directas en temas sensibles.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card (`language: en`).

## Casos de uso

- Inferencia local en equipos de consumo: gracias a las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB), el modelo puede ejecutarse en estaciones de trabajo con 48-64 GB de RAM/VRAM o en configuraciones multi-GPU, permitiendo uso privado sin depender de APIs externas.
- Analisis de imagenes y documentos visuales: la presencia de archivos `mmproj` (multi-modal supplement) permite procesar imagenes junto con texto, util para tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de diagramas.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, es util para estudiar el comportamiento de modelos sin censura, comparar respuestas con el modelo base y evaluar tecnicas de red-teaming.
- Generacion de texto creativo sin restricciones: la naturaleza uncensored permite generar contenido narrativo o creativo sin los filtros de rechazo del modelo original, util en proyectos de escritura que requieren libertad expresiva.
- Despliegue en pipelines de inferencia con llama.cpp: el formato GGUF es compatible con llama.cpp, Ollama y LM Studio, lo que facilita la integracion en aplicaciones de escritorio y servidores locales con endpoints compatibles con OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB), lo que permite a investigadores medir el impacto de la cuantizacion en calidad y velocidad para este modelo concreto.
- Prototipado de asistentes conversacionales en ingles: el modelo esta orientado a conversacion (`conversational`) y soporta el pipeline de transformers, adecuado para prototipos de chatbots en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~25,7 GB
  - Q3_K_S: ~27,9 GB
  - Q3_K_M: ~29,6 GB
  - Q3_K_L: ~31,0 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_S: ~35,3 GB (recomendada por el autor como "fast, recommended")
  - Q4_K_M: ~36,7 GB (recomendada por el autor como "fast, recommended")
  - Q5_K_S: ~40,8 GB
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
  - Q8_0: ~60,4 GB
  - mmproj (vision): 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de las cuantizaciones, se requiere al menos una GPU con 48 GB de VRAM (A6000, A100 80GB, H100) o configuraciones multi-GPU para cuantizaciones Q4 y superiores. Las cuantizaciones Q2_K y Q3 podrian caber en GPUs de 32 GB (como la RTX 5090) con offloading parcial a RAM.
- Cabe en consumer GPU: no en GPUs de consumo individuales de 24 GB (RTX 4090) para cuantizaciones de calidad; requeriria offloading a RAM del sistema o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base tambien es compatible con transformers (libreria declarada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bathory-4-35B-A3B-GGUF | 56,4B totales (~3B activos) | no disponible | Apache 2.0 | GGUF | Uncensored, vision-language, derivado de Qwen4 |
| Qwen4-35B-A3B (base) | ~35B (segun nombre) | no disponible | Apache 2.0 | safetensors | Modelo original con censura y alineacion |
| Nabbers1999/Bathory-4-35B-A3B | 56,4B totales | no disponible | Apache 2.0 | safetensors | Modelo fuente sin cuantizar del que deriva este GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated, se han eliminado los mecanismos de rechazo, lo que puede producir respuestas inapropiadas, ofensivas o peligrosas en temas sensibles. No se han documentado evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo LLM, puede generar informacion falsa con apariencia de veracidad.
- Limitaciones de contexto o idioma: el modelo esta declarado solo en ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no esta disponible.
- Restricciones de licencia: la licencia es Apache 2.0, pero el modelo deriva de Qwen4-35B-A3B, cuya licencia original se enlaza en la model card (`license_link` apunta al LICENSE de Qwen4-35B-A3B). Conviene verificar las condiciones del modelo base antes de uso comercial.
- Caveats para produccion: el modelo no ha sido validado para uso en produccion; la ausencia de benchmarks y de documentacion sobre tool calling o agentes limita su uso en pipelines automatizados. El tamano del repositorio (413 GB) refleja la multiplicidad de cuantizaciones, no el tamano de una sola descarga.
- La cuantizacion Q3_K_M esta marcada por el autor como "lower quality"; se recomienda Q4_K_S o superior para uso general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Bathory-4-35B-A3B-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Bathory-4-35B-A3B-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Bathory-4-35B-A3B-GGUF
- Licencia del modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
