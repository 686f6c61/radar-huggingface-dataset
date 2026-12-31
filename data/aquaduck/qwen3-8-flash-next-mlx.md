# aquaduck/Qwen3.8-Flash-Next-MLX

## Resumen
`aquaduck/Qwen3.8-Flash-Next-MLX` es una redistribucion en formato MLX de 3 bits del modelo `Qwen/Qwen3.8-Flash-Next` (180.000 millones de parametros, contexto nativo de 262.144 tokens), publicado por el usuario `aquaduck` el 31 de diciembre de 2026. No es un fine-tune ni una nueva cuantizacion: el repositorio aloja el volcado MLX de 3 bits generado a partir del modelo base de Qwen Team / Alibaba Cloud y, adicionalmente, lo empaqueta en dos shards contiguos por capas (capas 0-12 y 13-47) para carga escalonada o en varios nodos mediante el formato `aqd mlx-package-v1`.

El interes practico del repositorio es de infraestructura, no de modelado: permite ejecutar en Apple Silicon (via `mlx-lm`) una version de 3 bits de un modelo de 180B con 262K de contexto, algo inviable en precision completa en hardware de consumo, y ofrece una via de carga por etapas para equipos con memoria insuficiente para el volcado completo (~80,72 GB en `model-00001-of-00016.safetensors`, sobre un total de repositorio de 370,4 GB). El modelo conserva las capacidades del base (generacion causal, modo thinking/instruct, multilingue), pero con la degradacion de calidad propia de una cuantizacion agresiva a 3 bits.

La relevancia ahora es limitada pero concreta: el repositorio tiene 0 descargas y 1 like, lo que indica que es un paquete de infraestructura recien publicado, orientado a clientes compatibles de Aquaduck (CLI y app de escritorio) y no a un lanzamiento de modelo con evaluaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.8-Flash-Next), GQA con 24 cabezas Q y 2 cabezas KV |
| Parametros totales | ~180B (segun model card del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | 3 bits (MLX), unica variante publicada en este repo |
| Idiomas soportados | Multilingue (mismo conjunto que el modelo base; lista concreta no disponible) |
| Licencia | other (hereda de `Qwen/Qwen3.8-Flash-Next`) |
| Formato de pesos | safetensors (MLX), shards por capas en `layers-{start}-{endExclusive}/model.safetensors` |

Datos adicionales de empaquetado: 48 capas totales, dimension oculta 2560, 16 ficheros `model-00001-of-00016.safetensors` en el volcado completo, frontera valida de split en la capa 13 (`maxStages: 2`), formato de paquete `mlx-package-v1`.

## Arquitectura y entrenamiento
El modelo base es un transformer causal de la familia Qwen3.8-Flash-Next con atencion de consultas agrupadas (GQA): 24 cabezas de consulta y 2 cabezas de clave/valor, 48 capas y una dimension oculta de 2560. La model card no documenta si el base emplea mezcla de expertos, atencion lineal o decodificacion especulativa, por lo que no se puede confirmar el detalle de la arquitectura interna ni el numero de parametros activos.

Este repositorio no incluye entrenamiento alguno. Los pesos provienen de Qwen Team / Alibaba Cloud a traves de `Qwen/Qwen3.8-Flash-Next`, la cuantizacion a 3 bits en MLX se ingiere del mismo origen etiquetado como `3bit` y responde a `mlx-lm`, y el autor solo anade el empaquetado en shards de punto medio por capas (corte en la capa 13). El sharding no altera los pesos: es un corte contiguo del volcado completo. No hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en modo causal, en formato instruct y con modo thinking segun la plantilla de chat del modelo base.
- Contexto nativo de 262.144 tokens, apto para documentos largos y conversaciones multi-turno extensas.
- Capacidad multilingue heredada del modelo base (lista de idiomas no disponible).
- Razonamiento y proceso en varios pasos mediante el modo thinking del base (las etiquetas delimitadoras de razonamiento no se reproducen aqui; consultese la model card del base).
- Carga escalonada por etapas: los shards permiten iniciar la carga de las capas 0-12 mientras se prepara el resto, util en memoria limitada o en despliegues multi-nodo.
- Compatibilidad con `mlx-lm` para el volcado completo; los shards solo son consumibles por clientes Aquaduck (CLI o app de escritorio).
- Tool calling, function calling y vision: no documentados en la informacion disponible para este repositorio.

## Casos de uso
- Inferencia local en Apple Silicon: usar `model-00001-of-00016.safetensors` con `mlx-lm` para ejecutar un modelo de 180B en 3 bits y 262K de contexto en un Mac con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta), donde la version en precision completa no cabe.
- Despliegue con memoria limitada por etapas: cargar `layers-0-13/model.safetensors` y `layers-13-48/model.safetensors` de forma secuencial mediante un cliente Aquaduck para reducir el pico de memoria durante el arranque.
- Procesamiento de documentos largos en local: analisis de contratos, informes o bases de codigo de cientos de miles de tokens aprovechando la ventana de 262.144 tokens, sin enviar datos a la nube.
- Prototipado de asistentes conversacionales en escritorio: usar la app de Aquaduck como cliente compatible para validar flujos de chat instruct/thinking antes de pasar a infraestructura de servidor.
- Investigacion sobre cuantizacion extrema: comparar la calidad de un volcado de 3 bits frente al modelo base de mayor precision en tareas de generacion y razonamiento, midiendo la degradacion introducida por la cuantizacion.
- Evaluacion de empaquetado multi-nodo: probar el formato `aqd mlx-package-v1` y las fronteras de split en la capa 13 como banco de pruebas para pipelines de carga distribuida de modelos grandes.
- Base para prototipos de agentes locales: si el modelo base soporta tool calling (no confirmado en esta informacion), el paquete permitiria orquestar llamadas a herramientas en local con contexto muy largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones separadas para el volcado MLX ni para los shards, y remite a la model card de `Qwen/Qwen3.8-Flash-Next`.

## Requisitos de hardware
- VRAM/memoria estimada: el volcado completo de 3 bits ocupa ~80,72 GB en disco (`model-00001-of-00016.safetensors`); en ejecucion se necesita memoria suficiente para los pesos mas la cache KV, que con 262.144 tokens de contexto y GQA (2 cabezas KV) puede ser sustancial. Capacidad de memoria concreta para inferencia: no disponible.
- Carga por etapas: los shards de ~40,67 GB (capas 0-12) y ~40,33 GB (capas 13-47) permiten, con un cliente Aquaduck compatible, reducir el pico de memoria durante el arranque frente al volcado completo.
- GPU recomendadas: al ser un paquete MLX, el destino natural es Apple Silicon con memoria unificada (Mac Studio / MacBook Pro de gama alta). Para GPU CUDA (A100, H100, RTX 4090) este repositorio no es directamente utilizable: habria que recurrir a una conversion GGUF u otra via del modelo base.
- Cabe en GPU de consumo: en el sentido estricto de una RTX 4090 (24 GB) no, dado el tamano del volcado (~80 GB). En Apple Silicon de 128 GB o mas, si.
- Opciones de despliegue: `mlx-lm` (volcado completo), Aquaduck CLI y Aquaduck Desktop App (carga escalonada de shards, formato `aqd mlx-package-v1`). vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato sin conversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aquaduck/Qwen3.8-Flash-Next-MLX` (este repo) | ~180B | 262.144 tokens | 3 bits MLX | other | Hugging Face, mlx-lm, Aquaduck CLI/Desktop |
| `Qwen/Qwen3.8-Flash-Next` | ~180B | 262.144 tokens | original y 3bit | other | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base: mismo numero de parametros y misma ventana de contexto, pero este repositorio es una cuantizacion a 3 bits con degradacion de calidad esperada y empaquetado adicional en shards. No hay modelos alternativos de la misma categoria documentados en la informacion disponible.

## Limitaciones y advertencias
- Calidad degradada: la cuantizacion a 3 bits puede reducir la precision frente a versiones del base en mayor precision; la propia model card lo advierte.
- Sin evaluaciones: no hay benchmarks propios del volcado MLX ni de los shards, por lo que no se puede cuantificar la perdida de calidad.
- Shards no autosuficientes: `layers-*-*/model.safetensors` no son modelos completos para `mlx-lm` estandar; solo funcionan con clientes Aquaduck compatibles (aqd staged loading).
- Plantilla de chat obligatoria: usar otro formato distinto de la plantilla del base (instruct o thinking) producira resultados incorrectos.
- Licencia `other`: hereda las restricciones de `Qwen/Qwen3.8-Flash-Next`, cuyos terminos concretos no estan detallados en la informacion disponible; revisar antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: los mismos del modelo base, no documentados en detalle en este repositorio.
- Licencia y atribucion: el autor solo aporta hosting y empaquetado; los pesos son de Qwen Team / Alibaba Cloud y la cuantizacion se atribuye a `mlx-lm`.
- Adopcion practicamente nula: 0 descargas y 1 like en el momento de la consulta, lo que sugiere un paquete sin validacion externa publica.
- Requisitos de memoria muy altos (~80 GB solo en pesos): inviable en estaciones de trabajo convencionales y en GPU de consumo CUDA.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen3.8-Flash-Next-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Descarga de clientes Aquaduck: https://aquaduck.ai/download
- Perfil del autor: https://huggingface.co/aquaduck
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
