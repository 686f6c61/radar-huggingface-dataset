# mradermacher/ArchyCore-Msirda-4B-ZwZ-i1-GGUF

## Resumen

ArchyCore-Msirda-4B-ZwZ es un modelo multimodal de tipo image-text-to-text de 4.205.751.296 parametros (aproximadamente 4,2 mil millones), desarrollado originalmente por el usuario medismera y distribuido en formato GGUF por mradermacher. Se presenta como un modelo de la serie "Msirda", orientado a casos de uso de agente autonomo, tool calling, ciberseguridad ofensiva (red-team) y razonamiento, con un enfoque declarado de "zero-refusal" o "abliterated", es decir, sin los filtros de rechazo habituales en modelos alineados. La model card lo etiqueta como derivado de la familia Qwen3.5 y con capacidades de vision.

El modelo resuelve el problema de disponer de un asistente local pequeno, bilingue ingles-arabe, capaz de procesar imagenes y texto, y de integrarse en flujos de agente con llamadas a funciones. Su relevancia actual radica en que ofrece capacidades multimodales y de razonamiento en un tamano que cabe en GPUs de consumo, con cuantizaciones que van desde 1,6 GB hasta 3,6 GB.

La informacion publica disponible es escasa: no se detallan datos de entrenamiento, composicion del dataset ni resultados de benchmarks. La licencia no esta declarada en la informacion proporcionada, lo que constituye un riesgo importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiquetada como derivada de Qwen3.5; detalles no disponibles |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles y arabe (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors y bfloat16 |
| Tamano del repo | 54,5 GB (incluye todas las cuantizaciones) |
| Rango de tamano de cuantizaciones | 1,6 GB (IQ1_S) a 3,6 GB (Q6_K) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que la asocian a la familia Qwen3.5 y la clasifican como modelo multimodal de tipo image-text-to-text con pesos en bfloat16 en su version base. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje, aunque no se especifica el mecanismo de fusion ni el numero de capas, cabezas de atencion o dimension del estado oculto.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Las etiquetas "abliterated" y "zero-refusal" sugieren un proceso de modificacion de pesos para eliminar comportamientos de rechazo, pero no se documenta el metodo. Esta version concreta es una cuantizacion GGUF generada con imatrix (quantize_version 2, output_tensor_quantised 1, convert_type hf), no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Procesamiento de imagenes y texto combinados (vision multimodal, pipeline image-text-to-text).
- Tool calling y function calling, segun las etiquetas del modelo.
- Orientacion a agentes autonomos y razonamiento multi-paso.
- Generacion de codigo.
- Casos de ciberseguridad y red-team (etiquetas declaradas por el autor).
- Modo sin rechazo ("zero-refusal", "uncensored", "abliterated"), con las advertencias que ello implica.
- Capacidades de razonamiento declaradas, sin documentacion tecnica sobre un modo de pensamiento explicito.

## Casos de uso

- Agente autonomo local: el modelo puede encadenar llamadas a herramientas y razonar sobre resultados intermedios gracias a su soporte de tool calling, desplegado en una estacion de trabajo con GPU de consumo.
- Asistencia en ciberseguridad ofensiva: analisis de configuraciones, generacion de payloads de prueba y apoyo en ejercicios de red-team, aprovechando su orientacion declarada a este dominio.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando entrada visual y texto, util para pipelines de digitalizacion.
- Desarrollo de software asistido: generacion y revision de codigo integrada en editores o pipelines de CI/CD mediante function calling.
- Atencion al cliente bilingue ingles-arabe: conversaciones multi-turno en ambos idiomas, con la salvedad de que la longitud de contexto no esta documentada.
- Prototipado de asistentes sin filtros en entornos controlados: investigacion sobre comportamiento de modelos "abliterated" y evaluacion de riesgos, siempre en sandbox.
- Inferencia en hardware modesto: con cuantizaciones de 2,7 a 3,2 GB (Q4_K_S, Q4_K_M, Q5_K_M) puede ejecutarse en GPUs de consumo de 6-8 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para IQ2_M (1,9 GB de pesos) mas overhead de contexto y del codificador visual; aproximadamente 3 GB para Q4_K_M (2,8 GB); aproximadamente 4 GB para Q6_K (3,6 GB).
- El codificador visual (mmproj) anade memoria adicional no cuantificada en esta informacion; los ficheros mmproj se encuentran en el repositorio estatico del autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 no son necesarias para un modelo de 4,2 mil millones de parametros.
- Cabe en GPUs de consumo desde 6-8 GB de VRAM con cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base soporta vLLM y SGLang segun las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-4B-ZwZ (este) | 4,2 B | no disponible | Si | no disponible | GGUF en HF |
| Qwen2.5-VL-3B | 3 B aprox. | 32k (segun familia) | Si | Apache 2.0 (familia Qwen) | HF, amplia comunidad |
| Gemma 3 4B | 4 B aprox. | 128k (segun familia) | Si | Gemma Terms | HF, amplia comunidad |

No se dispone de datos de rendimiento comparativo del modelo evaluado, por lo que la comparacion se limita a parametros, licencia y disponibilidad. Las cifras de contexto de los modelos alternativos corresponden a sus familias y deben verificarse en sus model cards respectivas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso para uso comercial; verificar con el autor antes de cualquier despliegue productivo.
- Modelo "uncensored" y "abliterated": la ausencia de filtros de rechazo implica riesgo elevado de generar contenido danino, ilegal o inseguro; no apto para exposicion directa a usuarios finales sin moderacion externa.
- Riesgo de alucinacion inherente a modelos de 4 B; sin benchmarks publicados no hay evidencia de fiabilidad en tareas de razonamiento o codigo.
- Cobertura linguistica limitada a ingles y arabe segun los metadatos; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Procedencia y trazabilidad del modelo base poco documentadas: no se detalla el dataset de entrenamiento ni el proceso de alineacion.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio incluye 54,5 GB de cuantizaciones; descargar solo los ficheros necesarios.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-ZwZ-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-4B-ZwZ
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-ZwZ-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-4B-ZwZ-i1-GGUF
- Guia de uso de GGUF referenciada: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
