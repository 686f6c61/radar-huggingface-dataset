# mradermacher/Peregrine-30B-i1-GGUF

## Resumen

Peregrine-30B-i1-GGUF es la version cuantizada con imatrix del modelo Negix/Peregrine-30B, distribuida por mradermacher. El modelo base es un LLM de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como "30B"), afinado para tareas de programacion, salida estructurada y ciberseguridad orientada a SOC ("cybersoc"), segun las etiquetas de la model card. Incorpora etiquetas propias de la familia "muse_glimmer", "peregrine" y "verified-rsi", y un adaptador LoRA fusionado en los pesos.

Esta publicacion concreta ofrece pesos en formato GGUF generados con calibracion imatrix, pensados para ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, etc.). La model card indica que se trata de un modelo con capacidad de vision, con ficheros mmproj disponibles en el repositorio estatico. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia practica reside en que permite desplegar el modelo en hardware de consumo o servidores modestos sin GPU de gran formato, manteniendo un rango amplio de cuantizaciones (desde q2 hasta q6). No obstante, la informacion publicada es muy limitada: no hay datos de arquitectura, contexto, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas de la model card: "muse_glimmer"; pesos convertidos a GGUF con transformers) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | imatrix (fichero de calibracion), Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, IQ4_NL (small-IQ4_NL), IQ4_XS (listado de tags de quants) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio estatico alternativo con quants adicionales y mmproj) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura en detalle: la model card solo incluye etiquetas ("muse_glimmer", "peregrine", "lora-merged", "k&n" no aplicable). Se deduce que el modelo es un transformer decoder-only estandar, dado que los pesos se serializan como GGUF a partir de un checkpoint en transformers; la mencion a "lora-merged" indica que se fusiono un adaptador LoRA en el modelo base para producir los pesos finales.

Tampoco se documentan datos de entrenamiento: ni volumen de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o un pipeline de "verified-rsi". Las etiquetas "coding", "structured-output" y "cybersoc" sugieren un ajuste fino orientado a generacion de codigo, formatos estructurados y tareas de seguridad operativa, pero no hay detalle tecnico. La model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico, lo que implica soporte multimodal de imagen, aunque sin especificaciones de resolucion ni tower visual.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta "conversational").
- Generacion y asistencia en codigo (etiqueta "coding").
- Salida estructurada / JSON (etiqueta "structured-output"), util para tool calling y function calling.
- Aplicaciones de ciberseguridad y operaciones en SOC (etiqueta "cybersoc").
- Capacidad multimodal / vision: la model card indica que es un modelo con capacidad de imagen y remite a ficheros mmproj, sin detalle adicional.
- Razonamiento y agentes multi-paso: no confirmado en la informacion disponible.
- Multilingue: no; solo ingles declarado.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en flujos tipo IDE (Continue, Aider) a traves de endpoints compatibles con OpenAI usando el GGUF servido por llama.cpp u Ollama; su etiqueta "coding" y el ajuste fino sugieren utilidad en autocompletado y generacion de funciones.
- Generacion de salidas estructuradas: por su etiqueta "structured-output", encaja en pipelines que extraen datos de texto y producen JSON validable mediante grammar-guided decoding en llama.cpp, por ejemplo para extraer entidades de incidencias.
- Automatizacion de operaciones de seguridad (SOC): etiqueta "cybersoc" indica un ajuste orientado a analisis de alertas; puede desplegarse on-premise para clasificar logs o resumir incidentes sin enviar datos a la nube.
- Procesamiento de imagenes en local: al ser modelo de vision, puede usarse para describir capturas de pantalla, diagramas o imagenes de soporte tecnico si se sirve con el mmproj correspondiente via llama.cpp.
- Prototipado en hardware modesto: al ofrecerse cuantizaciones desde 2 a 6 bits, permite experimentar con un modelo de ~28B en una unica GPU de consumo (por ejemplo RTX 4090 para Q4) o incluso en Apple Silicon.
- Evaluacion comparativa offline: sirve como candidato local para evaluaciones de calidad en entornos air-gapped, dado que los pesos completos y el imatrix se pueden descargar sin dependencia de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (orientativa, segun tamano del repositorio de 39,7 GB y cuantizacion): Q2 alrededor de 10-11 GB; Q4_K_M en torno a 16-18 GB; Q6_K aproximadamente 22-24 GB; pesos de alta precision (f16) ~55 GB.
- GPU recomendadas: para Q4_K_M cabe en una RTX 4090 (24 GB) o RTX 3090; para Q6_K se recomienda A6000 (48 GB) o A100 40 GB; para f16, A100 80 GB o H100. Si el modelo es multimodal, hay que sumar el coste del mmproj.
- En GPU de consumo: si, la serie RTX 30/40 de 24 GB o superior para quants Q4 o inferiores; modelos de 16 GB pueden quedarse cortos.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, y endpoints compatibles con OpenAI; tambien vLLM si se usa el modelo base en transformers (no el GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peregrine-30B-i1-GGUF | ~27,8B | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Negix/Peregrine-30B (base) | ~27,8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~30B tipo Llama/Qwen: no disponible en la informacion proporcionada | - | - | - | - | - |

No se dispone de datos suficientes para establecers una comparativa cuantitativa con modelos similares: no se ha publicado ninguna tabla de benchmarks ni especificaciones tecnicas completas del modelo original.

## Limitaciones y advertencias

- Informacion muy escasa: no se documenta arquitectura, longitud de contexto, datos de entrenamiento ni benchmarks; no es recomendable usarlo en produccion sin evaluacion propia.
- Solo ingles soportado: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Etiqueta "verified-rsi" y "lora-merged" sugieren un proceso de ajuste experimental; no hay evidencia publicada de calidad.
- Riesgo de alucinacion: como cualquier LLM de 28B sin datos de evaluacion, puede generar contenido incorrecto, especialmente en ciberseguridad.
- Capacidad de vision declarada pero sin especificacion de requisitos; el mmproj esta en el repositorio estatico y puede no estar en este repo.
- Algunas cuantizaciones (Q2, IQ1, IQ2) degradan significativamente la calidad; se recomienda Q4_K_M o superior para uso practico.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero conviene verificar los terminos del modelo base Negix/Peregrine-30B.
- Repo con 0 descargas y 0 likes en el momento de redaccion: sin evidencia de comunidad ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Peregrine-30B-i1-GGUF
- Modelo base: https://huggingface.co/Negix/Peregrine-30B
- Repositorio estatico de quants (mencionado en la model card): https://huggingface.co/mradermacher/Peregrine-30B-GGUF
- Pagina de overview de quants: https://hf.tst.eu/model#Peregrine-30B-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web del autor (nethype GmbH): https://www.nethype.de/
