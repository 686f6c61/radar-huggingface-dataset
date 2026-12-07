# mradermacher/ArchyCore-Msirda-2B-VL-i1-GGUF

## Resumen

ArchyCore-Msirda-2B-VL-i1-GGUF es la version cuantizada con imatrix del modelo multimodal ArchyCore-Msirda-2B-VL, publicada por el usuario mradermacher. El modelo original lo desarrolla medismera y se presenta como un VLM (vision-language model) de aproximadamente 2B parametros orientado a tareas de agente autonomo, tool calling, ciberseguridad ofensiva y razonamiento multilingue en ingles y arabe. Los tags de la model card lo etiquetan como "abliterated", "uncensored" y "zero-refusal", lo que indica que se ha modificado para eliminar los mecanismos de rechazo de respuestas.

La relevancia de esta publicacion es doble: por un lado, ofrece cuantizaciones GGUF del modelo base para su uso en llama.cpp y Ollama; por otro, el repositorio es fundamentalmente una tabla de cuantizaciones (Q2_K hasta Q6_K, IQ1_S hasta IQ4_XS) generadas a partir de una matriz de importancia. El repositorio no incluye los pesos completos en safetensors, sino unicamente el fichero imatrix y los enlaces a las cuantizaciones.

Conviene senalar que el dato de parametros totales reportado por Hugging Face (899.013) es incoherente con la denominacion "2B" del modelo y con el tamano del repositorio (0.0 GB), por lo que debe tratarse con cautela. La model card no aporta informacion sobre arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona el tag "lfm3" y "liquid-ai", sin detalle) |
| Parametros totales | la model card indica "2B" en el nombre; Hugging Face reporta 899.013 (dato incoherente, tratar con cautela) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); imatrix; el modelo base en safetensors y bfloat16 |
| Modalidad | image-text-to-text (vision) |
| Repositorio | cuantizaciones con imatrix; el mmproj se encuentra en el repositorio estatico |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los tags de la model card incluyen "lfm3" y "liquid-ai", lo que sugiere una posible relacion con la familia Liquid Foundation Models, aunque no se confirma en el texto. El modelo es multimodal (procesa imagen y texto) y se distribuye en bfloat16 como formato original.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags "abliterated", "uncensored" y "zero-refusal" indican que el modelo ha sido sometido a un proceso de abliteration para eliminar direcciones de rechazo en el espacio de activaciones, pero no se aportan detalles tecnicos del procedimiento.

Este repositorio concreto no contiene el modelo entrenado, sino cuantizaciones GGUF generadas con weighted/imatrix quants a partir del modelo base medismera/ArchyCore-Msirda-2B-VL. El fichero imatrix incluido (0.1 GB) permite generar cuantizaciones propias.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes: OCR y "GUI grounding" (localizacion de elementos en interfaces graficas), segun los tags.
- Tool calling y function calling.
- Uso como agente autonomo y razonamiento multi-paso.
- Generacion de codigo.
- Capacidades orientadas a ciberseguridad y red team (segun tags).
- Multilingue: ingles y arabe.
- Modo sin rechazo ("zero-refusal"), segun la model card.

## Casos de uso

- Automatizacion de agentes GUI: el tag "gui-grounding" sugiere que el modelo puede localizar elementos de interfaz a partir de capturas de pantalla, util para agentes que operan aplicaciones de escritorio o web.
- OCR y extraccion de texto de imagenes: al ser un VLM con OCR, puede integrarse en pipelines de digitalizacion de documentos en ingles y arabe.
- Asistencia en tareas de ciberseguridad ofensiva: los tags "red-team" y "cybersecurity" apuntan a su uso en entornos controlados de pruebas de penetracion y analisis de vulnerabilidades.
- Generacion de codigo asistida: soporta tool calling, lo que permite integrarlo en flujos de CI/CD o asistentes de programacion.
- Agentes autonomos multi-paso: su orientacion a "autonomous-agent" lo hace adecuado para tareas que requieren planificacion y uso de herramientas.
- Atencion multilingue en ingles y arabe: util para aplicaciones de atencion al cliente o procesamiento documental en esos idiomas.
- Despliegue en hardware modesto: al ser una cuantizacion GGUF de un modelo de ~2B, puede ejecutarse en CPU o GPU de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de ~2B en GGUF, las cuantizaciones Q4_K_M suelen ocupar del orden de 1-2 GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- GPU de consumo: probablemente ejecutable en GPUs de consumo con suficiente VRAM para cuantizaciones bajas, aunque no se aportan datos oficiales.
- Opciones de despliegue: llama.cpp, Ollama (segun tags), ademas de vLLM y SGLang para el modelo base en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" y se presenta como "uncensored" y "zero-refusal": puede generar contenido sin filtros, lo que supone un riesgo elevado en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Los parametros reportados por Hugging Face (899.013) son incoherentes con el nombre del modelo (2B); verificar antes de confiar en cualquier estimacion de recursos.
- El repositorio contiene principalmente cuantizaciones y un imatrix; los pesos completos y el mmproj estan en otro repositorio.
- Idiomas limitados a ingles y arabe; no se documenta soporte de castellano.
- El uso en ciberseguridad ofensiva requiere supervision y cumplimiento legal.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-2B-VL
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#ArchyCore-Msirda-2B-VL-i1-GGUF
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
