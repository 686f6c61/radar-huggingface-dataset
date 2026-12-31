# mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-GGUF

## Resumen

Esta ficha describe `mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-GGUF`, una coleccion de cuantizaciones en formato GGUF del modelo `fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored`. El autor de las cuantizaciones es mradermacher, conocido en el ecosistema por publicar versiones GGUF listas para usar con llama.cpp y herramientas compatibles. El modelo base es un Qwen3.5 de 9B de parametros (9.197.093.888 segun los metadatos del Hub) que ha sido fusionado mediante DARE-TIES y modificado para eliminar el sesgo de rechazo ("uncensored"), segun indica el propio nombre del repositorio.

El interes practico de este repositorio es disponer de variantes cuantizadas de un modelo conversacional de ~9B en un rango de tamanos que va de 4,1 GB (Q2_K) a 18,5 GB (f16), lo que permite desplegarlo en GPU de consumo con cuantizaciones de 4 a 6 bits. Incluye ademas dos ficheros `mmproj` (proyeccion multimodal) en Q8_0 y f16, lo que sugiere soporte de entrada de imagenes en el modelo base, aunque la model card no documenta capacidades concretas.

La informacion disponible es escasa: no hay licencia declarada, no hay datos de arquitectura detallados, no hay benchmarks y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Las fechas de creacion y actualizacion son 2026-12-31.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como Qwen3.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (segun metadatos y model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base referenciado) |
| Tamano del repositorio | 85,6 GB |
| Libreria | transformers |
| Modelo base | fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Por el nombre y los metadatos se infiere que parte de la familia Qwen3.5 en un tamano de 9B de parametros, pero no se especifican numero de capas, dimension de atencion, tipo de atencion (completa, lineal o hibrida), ni si emplea Mixture of Experts. Tampoco se detalla la longitud de contexto nativa.

El nombre del modelo indica que el checkpoint base es el resultado de una fusion de modelos mediante DARE-TIES (una tecnica de fusion de pesos que elimina parametros redundantes con DARE y resuelve conflictos de signo con TIES) y de una modificacion posterior orientada a eliminar el comportamiento de rechazo ("uncensored"). No hay informacion sobre el dataset de fusion, los modelos participantes, el numero de tokens de entrenamiento, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o modos de razonamiento.

## Capacidades

- Generacion de texto conversacional: el repo esta etiquetado como `conversational` y el modelo base se ha fusionado y modificado para uso de chat.
- Soporte multimodal probable: la presencia de ficheros `mmproj` (Q8_0 y f16) indica que el modelo base admite entrada de imagenes en llama.cpp, aunque no se documenta que tipo de vision (clasificacion, OCR, VQA) ni su calidad.
- Comportamiento "uncensored": segun el nombre del modelo, se ha reducido el sesgo de rechazo del modelo original, lo que implica menor tendencia a declinar peticiones.
- Idiomas: el modelo se declara unicamente en ingles (`en`).
- Tool calling / function calling: no disponible (no se documenta).
- Razonamiento multi-paso y agentes: no disponible (no se documenta).
- Etiquetas think: no disponible (la model card no menciona modo de razonamiento).

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: con las cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB) el modelo cabe en GPU de consumo de 8-12 GB y permite iterar sobre prompts y plantillas de chat sin depender de APIs externas.
- Evaluacion de fusiones de modelos (model merging): este checkpoint es un ejemplo de fusion DARE-TIES con modificacion "uncensored"; resulta util para investigadores que quieran comparar el efecto de la fusion sobre el comportamiento del modelo Qwen3.5 base en tareas de generacion abierta.
- Generacion de texto creativo sin filtros restrictivos: el ajuste "uncensored" lo hace adecuado para experimentos de escritura creativa, guiones o narrativa donde el modelo base rechazaria ciertos temas; debe usarse con supervision humana por los riesgos asociados.
- Despliegue con llama.cpp en estaciones de trabajo: al estar en formato GGUF con cuantizaciones de 4 a 6 bits, se integra directamente en llama.cpp, Ollama o LM Studio para inferencia local en CPU o GPU.
- Procesamiento de imagenes en pipelines locales: los ficheros `mmproj` permiten alimentar imagenes al modelo en llama.cpp; util para prototipos de descripcion de imagenes o extraccion de informacion visual, siempre que se valide la calidad, no documentada.
- Base para cuantizaciones adicionales o fine-tuning ligero: al estar el modelo base en safetensors y las cuantizaciones en GGUF, sirve como punto de partida para experimentos de cuantizacion con imatrix (existe una variante i1-GGUF del mismo autor) o para LoRA sobre el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~4,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~4,5-5,3 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~5,5-5,9 GB
  - Q5_K_S / Q5_K_M: ~6,6-6,8 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
- GPU recomendadas: para Q4_K_M y Q5_K_M, tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); para Q8_0, 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090); para f16, 24 GB (RTX 3090, RTX 4090, A5000); en A100/H100 cabe cualquier cuantizacion con holgura.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 a 6 bits en tarjetas de 8 GB o mas; Q8_0 requiere 12 GB o mas; f16 no cabe en tarjetas de 16 GB o menos junto con el KV cache.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. Para el modelo base en safetensors, vLLM o TGI, aunque no se confirma compatibilidad de la fusion con esas herramientas.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored GGUF) | ~9,2B | no disponible | no disponible | GGUF | Fusion DARE-TIES "uncensored", solo ingles, con mmproj |
| Qwen3.5-9B (modelo base de la familia) | ~9B | no disponible | no disponible | safetensors | Referencia de partida; sin modificacion "uncensored" |
| mradermacher/Qwen3.5-9B-...-i1-GGUF (variante imatrix del mismo autor) | ~9,2B | no disponible | no disponible | GGUF (imatrix) | Cuantizaciones ponderadas con imatrix, mayor calidad a igual tamano |
| Otros GGUF de ~9B (p. ej. Llama 3.1 8B Instruct GGUF) | ~8B | 128K (en el original) | Llama 3.1 Community License | GGUF | Alternativa popular de tamano similar; contexto y licencia conocidos |

La comparativa con modelos de terceros no puede ser cuantitativa porque no hay benchmarks publicados para este checkpoint. La alternativa mas directa es la variante i1-GGUF del mismo autor, que ofrece cuantizaciones con imatrix para mayor calidad a igual tamano.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial libre; es necesario consultar la licencia del modelo base (`fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored`) y la de Qwen3.5 antes de cualquier despliegue en produccion.
- Modelo "uncensored": la modificacion para eliminar rechazos incrementa el riesgo de generar contenido inapropiado, danino o ilegal; requiere filtros y supervision humana en cualquier aplicacion expuesta a usuarios.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas; el rendimiento multilingue sera probablemente pobre.
- Sin benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas de vision; no se puede garantizar el rendimiento frente al modelo base.
- Fusion DARE-TIES: las fusiones de pesos pueden degradar capacidades especificas del modelo original (razonamiento, codigo, instrucciones) de forma no documentada; conviene evaluar antes de usar en produccion.
- Riesgo de alucinacion: no hay datos especificos; como cualquier LLM de ~9B, es esperable alucinacion en tareas factuales, agravada por la ausencia de evaluaciones.
- Contexto desconocido: no se documenta la longitud de contexto, por lo que no se puede planificar el uso en conversaciones largas o documentos extensos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el checkpoint.
- Ficheros mmproj sin documentacion: el soporte multimodal se infiere de los ficheros, pero no se describe su uso ni su calidad; probar antes de confiar en el.
- Fechas futuras en metadatos (2026-12-31): pueden indicar un repositorio reciente o metadatos inconsistentes; verificar la integridad del checkpoint antes de descargarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-GGUF
- Modelo base: https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored
- Variante imatrix (i1-GGUF): https://huggingface.co/mradermacher/Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-9B-Defiant-Fable-V4Pro-DARE-TIES-Uncensored-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
- Empresa del autor: https://www.nethype.de/
