# Carangueijo-Labs/Carangas-4B-MLX-4bit

## Resumen

Carangas-4B-MLX-4bit es una cuantizacion en 4 bits del modelo Carangas-4B de Carangueijo-Labs, empaquetada en formato MLX para su ejecucion en Apple Silicon (familias M1, M2, M3 y M4). Se trata de una variante derivada del modelo base Carangas-4B, orientada a reducir el consumo de memoria durante la inferencia manteniendo la compatibilidad con el ecosistema `mlx-lm`.

El modelo esta etiquetado con la arquitectura `qwen3_5` (segun los tags del repositorio) y declara soporte para portugues (pt-BR) e ingles. Su publicacion responde a la necesidad de disponer de una version ligera y ejecutable localmente en equipos Mac sin GPU dedicada, sacrificando algo de fidelidad factual frente a la version BF16 a cambio de un menor uso de memoria.

La relevancia de esta ficha radica en que documenta una cuantizacion de bajo bit ancho de un modelo de 4.000 millones de parametros con licencia Apache-2.0, lo que permite su uso comercial y su despliegue en portatiles Apple Silicon. El repositorio ocupa 2,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor menciona tambien variantes 8-bit y GGUF q8_0 del modelo base |
| Idiomas soportados | portugues (pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia `qwen3_5`, lo que sugiere una arquitectura transformer derivada de la linea Qwen 3.5, aunque la model card no detalla el numero de capas, cabezas de atencion, dimension de embeddings ni el mecanismo de atencion concreto. No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

Respecto al entrenamiento, no se proporcionan datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. La unica informacion relevante es que esta version concreta es una cuantizacion 4-bit del modelo base Carangas-4B, realizada para el framework MLX de Apple, y que el autor advierte de una posible perdida de precision factual frente a la version BF16. Tampoco se documenta el proceso de calibracion de la cuantizacion.

## Capacidades

- Generacion de texto en portugues (pt-BR) e ingles.
- Modo "thinking" opcional: la model card muestra como desactivarlo mediante `enable_thinking: false` en la configuracion de la plantilla de chat, lo que implica que el modelo base soporta etiquetas think para razonamiento extendido.
- Conversacion multi-turno mediante plantilla de chat compatible con `mlx-lm`.
- Ejecucion local en Apple Silicon (M1/M2/M3/M4) mediante la libreria MLX.
- Capacidades de codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en un portatil Apple Silicon, gestionando conversaciones multi-turno sin conexion a internet ni GPU dedicada, gracias a su cuantizacion 4-bit que reduce el uso de memoria.
- Prototipado rapido de aplicaciones en portugues de Brasil: al estar especializado en pt-BR, es adecuado para generar borradores de texto, resumenes o respuestas en ese idioma durante fases de desarrollo.
- Generacion de texto en ingles para tareas generales: el soporte bilingue permite emplearlo en pipelines de generacion de contenido en ingles con requisitos moderados de calidad.
- Inferencia en entornos con memoria limitada: el formato MLX 4-bit permite desplegar un modelo de 4B en equipos con 8-16 GB de memoria unificada, donde una version BF16 no cabria con comodidad.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de fidelidad factual entre BF16, 8-bit y 4-bit en el mismo modelo base, tal como sugiere la nota de calidad del autor.
- Educacion e investigacion sobre MLX: sirve como ejemplo practico de como cuantizar y cargar modelos en el ecosistema MLX de Apple para experimentos academicos o docentes.
- Uso comercial en productos derivados: la licencia Apache-2.0 permite integrar el modelo en aplicaciones comerciales sin restricciones de atribucion mas alla de las habituales de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el autor realizo pruebas manuales y que el modelo "responde bien", pero no aporta metricas numericas (MMLU, HumanEval, GSM8K u otras) ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,4 GB, lo que sugiere un peso en disco de aproximadamente esa cifra; el consumo en memoria unificada durante la inferencia sera algo superior por el contexto y los buffers de ejecucion, aunque no se proporciona una cifra oficial.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX; no se indica compatibilidad con GPU NVIDIA ni AMD.
- Cabe en consumer hardware: si, en equipos Mac con memoria unificada de 8 GB o superior (estimacion basada en el tamano del repo, no confirmada por el autor).
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.chat` y `mlx_lm.generate` documentados en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de arquitectura, por lo que no es posible realizar una comparativa cuantitativa rigurosa. A modo orientativo, se comparan caracteristicas disponibles con modelos de tamano similar de la familia Qwen:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carangas-4B-MLX-4bit | 4B (no verificado) | no disponible | Apache-2.0 | MLX safetensors 4-bit | Cuantizacion para Apple Silicon, pt-BR/en |
| Qwen3-4B (referencia) | 4B | no disponible en esta fuente | Apache-2.0 | safetensors, GGUF | Modelo base de la familia Qwen 3; contexto y benchmarks no disponibles aqui |
| Qwen2.5-3B (referencia) | 3B | no disponible en esta fuente | Apache-2.0 | safetensors, GGUF | Alternativa de tamano cercano en la familia Qwen; datos no disponibles |

La comparativa se limita a parametros y licencia porque no hay informacion de contexto ni de benchmarks para el modelo descrito. Cualquier afirmacion sobre rendimiento relativo seria especulativa.

## Limitaciones y advertencias

- Perdida de precision: el propio autor advierte de que la cuantizacion 4-bit puede reducir la fidelidad factual frente a la version BF16; recomienda usar 8-bit o GGUF q8_0 cuando se requiera maxima fidelidad.
- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado principalmente en portugues de Brasil y en ingles, es previsible un sesgo hacia esas culturas y una menor calidad en otros idiomas.
- Riesgo de alucinacion: no se cuantifica; la advertencia sobre perdida de precision factual sugiere un riesgo mayor que en la version BF16.
- Limitaciones de idioma: solo se declaran portugues (pt-BR) e ingles; no se garantiza un rendimiento aceptable en castellano ni en otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de la licencia (incluir aviso de copyright y texto de licencia).
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa practicamente nula; no se han publicado benchmarks ni evaluaciones independientes.
- Compatibilidad limitada: el formato MLX solo es utilizable en el ecosistema Apple; no es directamente desplegable en servidores Linux con GPU NVIDIA sin conversion previa.
- Recuento de parametros no verificado: el tamano de 4B proviene del nombre del modelo, no de un recuento oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Variante 8-bit mencionada en la model card: Carangueijo-Labs/Carangas-4B-MLX-8bit (sin URL directa proporcionada)
- Libreria MLX-LM: no se proporciona URL en la informacion disponible
- Paper, blog o demo: no disponibles
