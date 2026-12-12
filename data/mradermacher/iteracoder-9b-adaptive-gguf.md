# mradermacher/IteraCoder-9B-Adaptive-GGUF

## Resumen

IteraCoder-9B-Adaptive-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-9B-Adaptive, desarrollado por IteraCompute y empaquetada por mradermacher. Se trata de un modelo de lenguaje especializado en programacion y en tareas de agente (swe-agent, tool-use, function-calling) construido sobre la arquitectura Qwen3.5 (etiquetas qwen3.5 y qwen3_5), con 9.197.093.888 parametros totales y capacidad multimodal segun los tags del repositorio. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

El modelo incorpora un modo de razonamiento adaptativo (adaptive-reasoning) y fue afinado mediante ORPO (odds ratio preference optimization) sobre LoRA, partiendo del dataset IteraCoder-Adaptive-Agent-SFT-ORPO. Los idiomas declarados son ingles y chino. Esta version GGUF incluye un fichero mmproj para el componente multimodal y ofrece un abanico amplio de cuantizaciones estaticas, desde Q2_K hasta f16, lo que permite desplegarlo en hardware muy diverso.

Su relevancia actual radica en que combina un tamano manejable (9B) con capacidades de agente y tool calling, lo que lo hace candidato para pipelines de generacion de codigo y automatizacion de tareas en entornos con recursos limitados. Al estar disponible en GGUF, puede ejecutarse con llama.cpp y Ollama en GPUs de consumo, algo poco habitual en modelos orientados a agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tags qwen3.5 / qwen3_5); multimodal con MTP segun tags |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16; quants imatrix en repo i1 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card solo aporta informacion parcial sobre la arquitectura: los tags indican que se basa en Qwen3.5, que es multimodal (con fichero mmproj en la version GGUF) e incluye MTP (multi-token prediction). No se detalla el numero de capas, dimensiones ocultas ni la longitud de contexto. El modelo parte de IteraCoder-9B-Adaptive y fue afinado con ORPO sobre LoRA, segun los tags y el dataset referenciado (IteraCoder-Adaptive-Agent-SFT-ORPO). No se especifica el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion destacable es el "adaptive-reasoning": el modelo puede modular el esfuerzo de razonamiento segun la tarea, lo que resulta util en flujos de agente donde no todas las llamadas requieren cadenas de pensamiento largas. La combinacion de SFT y ORPO sugiere un ajuste orientado a preferencias sobre trayectorias de agente y uso de herramientas, aunque no se aportan detalles sobre el proceso de RLHF ni sobre datos de vision.

## Capacidades

- Generacion de codigo y tareas de programacion (tag coding).
- Razonamiento adaptativo: ajusta la profundidad de razonamiento segun la complejidad de la tarea.
- Tool calling y function calling para integracion con APIs externas.
- Capacidades de agente multi-paso (swe-agent), orientadas a resolucion de issues y edicion de repositorios.
- Multimodalidad: la version GGUF incluye ficheros mmproj, lo que indica soporte de entrada de imagenes.
- Multilingue limitado a ingles y chino.
- Multi-token prediction (MTP) segun tags.
- Conversacional (tag conversational) y compatible con endpoints.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches, con cuantizaciones Q4_K_M que caben en GPUs de consumo.
- Agente de resolucion de issues (swe-agent): puede recibir un repositorio y una descripcion de bug, inspeccionar ficheros mediante herramientas y proponer parches en varios pasos, gracias a su entrenamiento especifico en tareas de agente.
- Asistente de programacion en IDE: con cuantizacion Q5_K_M o Q6_K se obtiene buena calidad para autocompletado y explicacion de codigo en local, sin depender de la nube.
- Automatizacion de atencion al cliente tecnica: puede gestionar conversaciones multi-turno con function calling para consultar estado de tickets o ejecutar acciones, en ingles o chino.
- Analisis de capturas y diagramas: gracias al componente multimodal (mmproj), puede interpretar imagenes de interfaces o diagramas de arquitectura y generar codigo asociado.
- Extraccion estructurada de datos: mediante function calling puede convertir texto libre en JSON validado para pipelines de datos.
- Prototipado de agentes en investigacion: su tamano de 9B y su licencia Apache 2.0 permiten experimentar con tecnicas de razonamiento adaptativo sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB con Q2_K a Q4_K_S, 6-7 GB con Q5_K_M, 8-10 GB con Q8_0 y 18-20 GB con f16 (sin contar el contexto ni el mmproj de 0,7-1,0 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, desde Q2_K en adelante; Q4_K_M es la opcion recomendada por el autor para velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive (este) | 9,2B | no disponible | Apache 2.0 | GGUF, safetensors | Codigo, agente, multimodal, razonamiento adaptativo |
| Qwen3-30B-A3B | 30B (MoE, 3B activos) | no disponible | Apache 2.0 | GGUF | Mayor tamano, mayor capacidad bruta, requiere mas VRAM |
| Qwen3.8-9B-Distill-uncensored-heretic | 9B | no disponible | no disponible | GGUF | Distilacion sin censura, sin enfoque especifico en agente |

La comparativa con alternativas exactas de la misma categoria no esta disponible en la informacion proporcionada; los modelos citados son referencias cercanas por tamano o por el ecosistema de cuantizacion de mradermacher.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino: el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de codigo con APIs poco comunes.
- No se detalla la longitud de contexto, lo que impide planificar tareas de repositorio completo con garantias.
- El proceso de cuantizacion introduce perdida de calidad; Q2_K y Q3_K_M estan marcados como de menor calidad por el autor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que la validacion comunitaria es practicamente nula.
- El tag multimodal y el fichero mmproj indican vision, pero no se documenta el alcance ni la calidad de esta capacidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Quants imatrix: https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de descargas del autor: https://hf.tst.eu/model#IteraCoder-9B-Adaptive-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
