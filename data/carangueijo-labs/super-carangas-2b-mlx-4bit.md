# Carangueijo-Labs/Super-Carangas-2B-MLX-4bit

## Resumen

Super-Carangas-2B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo base Carangueijo-Labs/Super-Carangas-2B, publicada por Carangueijo-Labs. Esta pensada para ejecutarse en hardware Apple Silicon (familias M1, M2, M3 y M4) mediante la libreria `mlx-lm`, lo que permite desplegar un modelo de 2.000 millones de parametros en ordenadores Mac sin necesidad de GPU dedicada.

El modelo trabaja principalmente en portugues (con variante pt-br) e ingles, y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en proyectos derivados. La arquitectura declarada en las etiquetas es `qwen3_5`, lo que sugiere que el modelo base parte de una familia tipo Qwen, aunque la model card no aporta detalles adicionales sobre el entrenamiento. El repositorio ocupa 1,1 GB y contiene pesos en safetensors cuantizados a 4 bits.

Su relevancia actual radica en que ofrece una via sencilla de ejecucion local en Mac para tareas de generacion de texto en portugues e ingles, con un comando unico de `mlx_lm.chat` y sin dependencias de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas del repositorio) |
| Parametros totales | 2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Carangueijo-Labs/Super-Carangas-2B y que la arquitectura etiquetada es `qwen3_5`, es decir, un transformer de la familia Qwen 3.5. Esta version concreta no es un entrenamiento nuevo, sino una cuantizacion a 4 bits del modelo base realizada con la libreria MLX de Apple para su ejecucion en Apple Silicon.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. Tampoco se detalla el metodo exacto de cuantizacion (por ejemplo, si es group-wise o con escalas por canal).

## Capacidades

- Generacion de texto en portugues (pt-br) e ingles.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Cuantizacion a 4 bits para reducir el uso de memoria en Mac.
- No se documentan capacidades de tool calling, function calling ni agentes.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue mas alla de portugues e ingles.

## Casos de uso

- Asistente de texto local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en un equipo Apple Silicon para tareas de generacion y resumen de texto en portugues, sin conexion a servicios en la nube.
- Prototipado de aplicaciones en portugues: util para desarrolladores que necesitan un modelo ligero de 2B para probar prompts y flujos de generacion en pt-br antes de pasar a modelos mayores.
- Generacion de contenido en portugues de Brasil: adecuado para borradores, parafraseo y respuestas conversacionales en pt-br en entornos de desarrollo personal.
- Traduccion y asistencia bilingue pt-en: al soportar ambos idiomas, puede emplearse en tareas basicas de traduccion o reformulacion entre portugues e ingles.
- Educacion y experimentacion: su tamano de 2B y su licencia Apache-2.0 lo hacen apto para proyectos academicos y de aprendizaje sobre inferencia local con MLX.
- Integracion en herramientas de escritorio para Mac: al estar en formato MLX, puede embeberse en aplicaciones macOS que requieran un modelo de lenguaje local sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB en disco; al ser una cuantizacion 4-bit de un modelo de 2B, el uso de memoria en inferencia sera del orden de 1 a 2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) con memoria unificada; no se documenta soporte para GPU NVIDIA.
- Cabe en equipos consumer: si, en Mac con chip de la serie M; no se documenta su ejecucion en GPU consumer NVIDIA.
- Opciones de despliegue: `mlx-lm` (comando `uvx --from mlx-lm mlx_lm.chat --model Carangueijo-Labs/Super-Carangas-2B-MLX-4bit`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Super-Carangas-2B-MLX-4bit | 2B (no verificado) | no disponible | pt, en | Apache-2.0 | MLX 4-bit (safetensors) |
| Super-Carangas-2B (base) | 2B (no verificado) | no disponible | pt, en | Apache-2.0 | no disponible |
| Alternativas de 2B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 2B proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- Riesgo de alucinacion no evaluado; al ser un modelo de 2B, es esperable una fiabilidad limitada en tareas complejas, aunque no hay datos que lo confirmen.
- La longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- El soporte de idiomas se limita a portugues e ingles; no se documenta un rendimiento fiable en castellano.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente compatible con stacks CUDA.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
