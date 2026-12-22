# 3MPER0RR/Muse-Glimmer-1.5-30B-BF16-Q8_0-Q4_K_M-3MPER0RR-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-BF16-Q8_0-Q4_K_M-3MPER0RR-Abliterated-GGUF es una distribucion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario 3MPER0RR. Se trata de una cuantizacion y conversion del checkpoint abliterado OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez deriva del modelo base meta-models/Muse-Glimmer-1.5-30B. El modelo acepta texto, imagenes y video como entrada y produce texto como salida, con una ventana de contexto declarada de hasta 1 millon de tokens.

La arquitectura es un transformer denso de 52 capas de decoder denominado MuseGlimmer, con aproximadamente 27.850 millones de parametros en los pesos completos segun los metadatos del Hub. El autor distribuye cuatro ficheros: el modelo principal en BF16 (55 GB), Q8_0 (29 GB) y Q4_K_M (16 GB), mas un proyector de vision independiente en Q8_0 (2 GB) que puede compartirse entre las distintas cuantizaciones del modelo principal.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de ~28B parametros con contexto muy largo en entornos locales mediante llama.cpp y derivados, gracias a la cuantizacion Q4_K_M de 16 GB, y en que la variante abliterada elimina los mecanismos de rechazo del checkpoint original, algo relevante para investigacion sobre seguridad y alineacion, pero tambien arriesgado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MuseGlimmer), 52 capas de decoder |
| Parametros totales | 27.854.794.240 (~27,85B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (segun model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (modelo principal); Q8_0 (proyector de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |
| Modalidades de entrada | Texto, imagenes y video |
| Modalidad de salida | Texto |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 104,3 GB |
| Descargas / likes | 2130 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer denso con 52 capas de decoder, denominada MuseGlimmer por el autor original. No se trata de un modelo MoE: todos los parametros (~27,85B) participan en cada pasada de inferencia. La model card no detalla el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa, por lo que estos aspectos quedan como no disponibles.

El checkpoint distribuido aqui es una derivacion en dos pasos: primero, OpenUncensored aplico un proceso de abliteracion sobre meta-models/Muse-Glimmer-1.5-30B para eliminar las direcciones de rechazo del modelo; despues, 3MPER0RR convirtio y cuantizo ese checkpoint a GGUF en tres precisiones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de entrenamiento del modelo base original.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Comprension de imagenes y video como entrada (pipeline image-text-to-text), mediante el proyector de vision `mmproj` distribuido por separado.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card, pero esperable en un modelo de ~28B; sin datos de benchmarks que lo respalden.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos largos, transcripciones extensas y conversaciones con historial amplio.
- Variante abliterada: el comportamiento de rechazo ante peticiones sensibles esta reducido o eliminado respecto al modelo original.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Analisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede ingerir manuales tecnicos, expedientes o contratos completos y responder preguntas sobre ellos sin fragmentacion previa.
- Procesamiento de video para resumenes: al aceptar video como entrada, permite generar descripciones, transcripciones anotadas o resumenes de grabaciones en local mediante llama.cpp.
- Asistencia visual en escritorio: integrado en herramientas tipo interfaz conversacional local, puede describir capturas de pantalla, diagramas o imagenes medicas no sensibles sin enviar datos a la nube.
- Investigacion sobre seguridad y alineacion: la variante abliterada sirve para estudiar como se comporta un modelo sin mecanismos de rechazo, comparando respuestas frente al checkpoint original en tareas de red teaming controlado.
- Prototipado de asistentes multimodales en entornos sin GPU de datacenter: la cuantizacion Q4_K_M de 16 GB cabe en GPUs de consumo de 24 GB, lo que permite desarrollar y evaluar flujos de image-text-to-text en estaciones de trabajo.
- Generacion de codigo y documentacion tecnica asistida: aunque no hay benchmarks publicados, un modelo denso de ~28B con contexto largo es adecuado para tareas de completado y explicacion de codigo en repositorios grandes, siempre que se valide su calidad en el caso concreto.
- Clasificacion y extraccion de informacion sobre imagenes: el pipeline image-text-to-text permite etiquetar lotes de imagenes o extraer campos estructurados de capturas y formularios escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y el repositorio no aporta mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo principal, sin contar contexto ni proyector):
  - BF16 (55 GB): requiere al menos 64 GB de VRAM o descarga parcial a RAM/CPU.
  - Q8_0 (29 GB): requiere alrededor de 32 GB de VRAM.
  - Q4_K_M (16 GB): requiere alrededor de 20 GB de VRAM, dejando margen para el contexto.
  - Proyector de vision Q8_0: ~2 GB adicionales cuando se procesan imagenes o video.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; A100 40 GB o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas de 24 GB con la cuantizacion Q4_K_M; en tarjetas de 16 GB solo con contexto reducido o descarga parcial.
- Opciones de despliegue: llama.cpp y sus derivados (llama-server, Ollama, LM Studio) son los entornos naturales para GGUF; el tag text-generation-inference indica compatibilidad declarada con TGI, aunque el soporte de GGUF multimodal en TGI y vLLM debe verificarse en la version concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este repo, Q4_K_M) | ~27,85B densos | Hasta 1M tokens | Texto, imagen, video | Apache 2.0 | GGUF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,85B densos | No disponible | Texto, imagen, video (heredado) | Apache 2.0 | Safetensors (checkpoint base) |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85B densos | Hasta 1M tokens | Texto, imagen, video | Apache 2.0 | Safetensors (BF16) |

Las tres variantes comparten arquitectura y tamano; las diferencias estan en el nivel de alineacion (el checkpoint de OpenUncensored y este GGUF estan abliterados) y en el formato (GGUF cuantizado frente a safetensors en BF16). No se dispone de datos de rendimiento comparativo entre ellas ni frente a modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo de ~28B sin benchmarks publicados, puede producir contenido plausible pero incorrecto; no hay evaluaciones que acoten su tasa de error.
- Abliteracion: la eliminacion de mecanismos de rechazo reduce las salvaguardas del modelo. Puede generar contenido sensible o inapropiado sin advertencia, lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros adicionales.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo abliterado recae en el despliegador.
- Idiomas: no se documentan los idiomas soportados; no hay garantia de calidad en castellano ni en otros idiomas distintos del que domine el entrenamiento original.
- Contexto: aunque se declara hasta 1M tokens, no hay mediciones publicadas de calidad de recuperacion en ventanas tan largas; en la practica, el coste de memoria del KV cache crece con el contexto y puede limitar el uso de la ventana completa en GPU de consumo.
- Multimodalidad: el proyector de vision se distribuye por separado; es necesario cargarlo junto al modelo principal para procesar imagenes o video, y no todos los clientes GGUF soportan esta combinacion.
- Procedencia: el modelo es una cuantizacion de terceros (3MPER0RR) de un checkpoint abliterado de terceros (OpenUncensored); no hay garantia de que la cuantizacion preserve exactamente el comportamiento del original.
- Sin datos de entrenamiento ni evaluaciones: no es posible verificar sesgos conocidos, calidad de razonamiento ni fiabilidad en codigo o matematicas a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Muse-Glimmer-1.5-30B-BF16-Q8_0-Q4_K_M-3MPER0RR-Abliterated-GGUF
- Checkpoint base abliterado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
