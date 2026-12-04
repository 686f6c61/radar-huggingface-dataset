# mradermacher/wekwos-120b-bf16-GGUF

## Resumen

Wekwos-120b-bf16 es un modelo de lenguaje de gran escala especializado en protoindoeuropeo reconstruido y linguistica historica, desarrollado por disinfozone. Se trata de una adaptacion del modelo Nemotron de NVIDIA (arquitectura nemotron_h) afinada mediante GRPO (Group Relative Policy Optimization) para tareas de generacion y razonamiento en protoindoeuropeo (codigo ISO `ine`) y en ingles. Con 123.611.033.088 parametros totales, se posiciona en la categoria de modelos densos de ~120B, un tamano que requiere infraestructura de inferencia profesional.

La ficha que nos ocupa corresponde a la cuantizacion estatica en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en llama.cpp y entornos compatibles sin necesidad de los pesos completos en bf16 (que ocuparian cientos de GB). El repositorio incluye 11 variantes de cuantizacion desde Q2_K (54,9 GB) hasta Q8_0 (131,7 GB), lo que facilita el despliegue en distintos niveles de hardware.

El interes de este modelo es doble: por un lado, cubre un nicho muy especifico de linguistica historica y filologia comparada; por otro, sirve como ejemplo de adaptacion de un modelo base de NVIDIA a un dominio cientifico concreto mediante tecnicas de RL. La licencia es la NVIDIA Nemotron Open Model License, que impone restricciones adicionales respecto a licencias puramente permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer, segun tag del repositorio) |
| Parametros totales | 123.611.033.088 (~123,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, IQ4_XS, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1 (imatrix) en repositorio separado |
| Idiomas soportados | protoindoeuropeo (ine), ingles (en) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | GGUF (repositorio); bf16 en el modelo base |
| Tamano del repositorio | 927,3 GB |
| Modelo base | disinfozone/wekwos-120b-bf16 |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura nemotron_h de NVIDIA, segun el tag declarado en la model card. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimension del modelo, mecanismo de atencion ni configuracion exacta del transformer. Tampoco se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones propias de la familia Nemotron.

El entrenamiento incluye una fase de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza las respuestas del modelo mediante comparacion de grupos de salidas. El modelo base fue desarrollado por disinfozone y posteriormente cuantizado por mradermacher. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de SFT o DPO previas al GRPO. La especializacion en protoindoeuropeo sugiere un corpus filologico especifico, pero no se documenta su contenido.

## Capacidades

- Generacion de texto en protoindoeuropeo reconstruido e ingles.
- Razonamiento linguistico y filologico aplicado a lenguas indoeuropeas.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en linguistica historica: el modelo puede generar hipotesis de formas protoindoeuropeas y ayudar a comparar cognados entre lenguas indoeuropeas, aprovechando su ajuste especifico con GRPO sobre este dominio.
- Filologia comparada asistida: util para proponer etimologias y reconstrucciones preliminares que el investigador debe validar contra corpus academicos.
- Docencia universitaria: generacion de ejemplos y ejercicios de protoindoeuropeo para cursos de linguistica historica, con la ventaja de un modelo afinado en el dominio frente a LLM genericos.
- Creacion de contenido divulgativo: redaccion de articulos y explicaciones sobre evolucion de lenguas indoeuropeas en ingles, idioma de soporte declarado.
- Prototipado de herramientas NLP para lenguas historicas: base para experimentos de traduccion o analisis morfologico sobre textos reconstruidos.
- Evaluacion comparativa de modelos: referencia para estudiar como el ajuste por RL sobre un dominio cientifico estrecho afecta al rendimiento general del modelo base Nemotron.
- Despliegue en entornos con llama.cpp: gracias a las cuantizaciones GGUF, puede integrarse en pipelines de investigacion sin GPU de datacenter, usando variantes Q4_K_M o Q5_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos, sin overhead de contexto):
  - Q2_K: ~55 GB.
  - Q4_K_M: ~89 GB.
  - Q5_K_M: ~98 GB.
  - Q6_K: ~116 GB.
  - Q8_0: ~132 GB.
- GPU recomendadas: para Q4_K_M o superiores se necesita un conjunto multi-GPU; una sola A100 80GB no basta para Q5_K_M en adelante. Para Q2_K o Q3_K_S podria ser suficiente una unica GPU de 80 GB (A100/H100) o dos GPU de 48 GB.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090. Requiere configuraciones multi-GPU o descarga a RAM/CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tamano sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| wekwos-120b-bf16 (este) | ~123,6B | no disponible | NVIDIA Nemotron Open Model License | GGUF, bf16 | Protoindoeuropeo |
| Modelo base Nemotron (familia NVIDIA) | segun variante | no disponible | NVIDIA Nemotron Open Model License | safetensors | Generalista |
| LLM generalistas de ~120B (p. ej. Llama 3.x 70B/120B, Mistral Large) | 70-120B | 32k-128k tipico | varian | safetensors, GGUF | Generalista |

No se identifican en la informacion disponible otros modelos especializados en protoindoeuropeo con los que comparar directamente.

## Limitaciones y advertencias

- Modelo de nicho: su ajuste en protoindoeuropeo puede degradar el rendimiento en tareas generales frente al modelo base Nemotron.
- Riesgo de alucinacion elevado en reconstrucciones linguisticas: las formas protoindoeuropeas generadas deben validarse contra fuentes academicas; el modelo no sustituye la revision filologica.
- Idiomas limitados: solo protoindoeuropeo e ingles declarados; no se garantiza castellano ni otras lenguas.
- Contexto no documentado: se desconoce la ventana maxima, lo que complica el diseno de aplicaciones con documentos largos.
- Licencia NVIDIA Nemotron Open Model License: no es una licencia permisiva tipo Apache 2.0; conviene revisar las condiciones de uso comercial y redistribucion antes de integrarlo en productos.
- Tamano prohibitivo para consumer hardware: requiere infraestructura multi-GPU o inferencia en CPU con cuantizaciones agresivas (Q2_K/Q3_K) que degradan la calidad.
- Repositorio de 927,3 GB: la descarga completa es costosa; conviene bajar solo la cuantizacion necesaria.
- Sin datos de benchmarks publicados: no es posible estimar su calidad objetiva frente a alternativas.
- Fecha de creacion futura en los metadatos (2026-11-25): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/wekwos-120b-bf16-GGUF
- Modelo base: https://huggingface.co/disinfozone/wekwos-120b-bf16
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/wekwos-120b-bf16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#wekwos-120b-bf16-GGUF
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
