# mradermacher/S5-nano-heretic-i1-GGUF

## Resumen

S5-nano-heretic-i1-GGUF es la version cuantizada en formato GGUF del modelo rodrigomt/S5-nano-heretic, un modelo de lenguaje de 4.326 millones de parametros (aproximadamente 4,3B) desarrollado por el equipo Maritaca AI y publicado originalmente por el usuario rodrigomt. La cuantizacion corre a cargo de mradermacher, un conocido publicador de versiones GGUF optimizadas con imatrix (importance matrix) para despliegue en CPU y GPU de consumo. El modelo se presenta como una variante "heretic" (ablacionada para eliminar comportamientos de rechazo o censura) del modelo base S5-nano, orientada a entornos edge y con soporte multimodal (vision).

La arquitectura se etiqueta como "hybrid-attention" y esta vinculada a la familia Qwen3.5, segun los tags del repositorio, aunque no se detalla la composicion exacta de capas. El modelo soporta tres idiomas (portugues, ingles y castellano), lo que lo hace especialmente interesante para aplicaciones en el ambito iberico y latinoamericano. Incluye tags que apuntan a capacidades de vision, MTP (multi-token prediction) y uso conversacional, ademas de estar pensado para despliegue en dispositivos con recursos limitados.

La relevancia actual de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 4,3B con vision y contexto multilingue en hardware modesto, gracias a las cuantizaciones que van desde 2,1 GB (Q2_K) hasta 3,7 GB (Q6_K). Es una opcion realista para prototipado rapido, inferencia local y despliegue en edge sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-attention (familia Qwen3.5, segun tags) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ3_XXS, Q3_K_M, Q4_K_S, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | Portugues (pt), ingles (en), castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "hybrid-attention" y su vinculacion con la familia Qwen3.5. Esto sugiere una combinacion de mecanismos de atencion estandar con algun tipo de atencion lineal o eficiente, aunque no se especifica la proporcion ni el diseno exacto de las capas. El modelo base (rodrigomt/S5-nano-heretic) es una ablacion "heretic" del S5-nano original de Maritaca AI, lo que implica un proceso de modificacion de pesos orientado a eliminar los comportamientos de rechazo aprendidos durante el alineamiento, sin reentrenar desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Los tags indican soporte de vision y MTP (multi-token prediction), lo que apunta a capacidades multimodales y a una posible decodificacion especulativa interna, pero no hay documentacion tecnica que lo confirme. La cuantizacion i1 de mradermacher utiliza una importance matrix generada a partir del modelo base, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional en portugues, ingles y castellano.
- Razonamiento de proposito general y respuesta a instrucciones.
- Capacidades de vision (el repositorio incluye soporte para mmproj, aunque los archivos multimodales se alojan en el repositorio estatico).
- Soporte de MTP (multi-token prediction) segun los tags del modelo.
- Comportamiento "uncensored" o "heretic": menor tendencia a rechazar peticiones que el modelo base.
- Uso en entornos edge por su tamano reducido y sus cuantizaciones ligeras.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia conversacional local en castellano y portugues: el modelo puede gestionar dialogos multi-turno en un portatil con GPU de consumo, gracias a cuantizaciones de 2,7-3,3 GB que caben en VRAM modesta.
- Procesamiento de documentos con imagenes en edge: la capacidad de vision permite extraer informacion de capturas, formularios o diagramas en dispositivos sin conexion a cloud.
- Prototipado rapido de chatbots para mercado iberico y latinoamericano: el soporte nativo de pt, en y es evita la necesidad de modelos multilingues mas grandes.
- Generacion de contenido sin restricciones editoriales agresivas: la variante heretic reduce los rechazos en tareas creativas o de analisis sensible, util para investigacion y redaccion.
- Despliegue en dispositivos con recursos limitados (Raspberry Pi 5, mini-PC, moviles de gama alta): las cuantizaciones IQ2/IQ3 permiten ejecucion en CPU con 4-8 GB de RAM.
- Filtrado y clasificacion de texto multilingue en pipelines de datos: su tamano compacto permite ejecutar muchas instancias en paralelo en una sola GPU.
- Educacion y demos interactivas: al ser Apache 2.0 y caber en hardware asequible, es adecuado para talleres y prototipos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 y 4,5 GB segun cuantizacion (Q2_K ~2,1 GB, Q4_K_M ~2,9 GB, Q6_K ~3,7 GB), mas overhead de contexto y del proyector de vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 para mayor throughput; A100/H100 no son necesarias pero permiten batched inference.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requieren el modelo en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| S5-nano-heretic-i1-GGUF | 4,3B | no disponible | pt, en, es | Apache 2.0 | GGUF |
| Qwen2.5-3B-Instruct | 3,1B | 32K (tipico) | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3,2B | 128K | multilingue | Llama 3.2 | safetensors, GGUF |
| Gemma-2-2B-it | 2,6B | 8K | multilingue | Gemma | safetensors, GGUF |

La comparativa se basa en categorias generales de tamano; no se dispone de datos de rendimiento del S5-nano-heretic para establecer comparaciones cuantitativas. El principal diferenciador es su enfoque en portugues y castellano, su naturaleza "uncensored" y su soporte de vision, frente a alternativas mas establecidas pero con licencias mas restrictivas (Llama, Gemma).

## Limitaciones y advertencias

- Al ser una ablacion "heretic", el modelo puede producir contenido que el modelo base rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 4,3B, especialmente en tareas de razonamiento complejo o datos factuales.
- No se documenta la longitud de contexto; asumir ventanas cortas (probablemente 8K-32K) hasta confirmacion.
- El soporte de vision depende de archivos mmproj alojados en el repositorio estatico, no en este repositorio i1; verificar disponibilidad antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener restricciones adicionales no documentadas aqui.
- El rendimiento en castellano no esta validado con benchmarks; el enfasis del modelo es el portugues.
- No hay garantias de soporte de tool calling ni de agentes; probar antes de integrar en pipelines criticos.
- La cuantizacion Q2_K puede degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/S5-nano-heretic-i1-GGUF
- Modelo base: https://huggingface.co/rodrigomt/S5-nano-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/S5-nano-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#S5-nano-heretic-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
