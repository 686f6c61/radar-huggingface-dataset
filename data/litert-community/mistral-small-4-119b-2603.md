# litert-community/Mistral-Small-4-119B-2603

## Resumen

Mistral Small 4 (119B) en formato LiteRT-LM es una conversión cuantizada del modelo Mistral-Small-4-119B-2603 de Mistral AI, publicada por la comunidad litert-community para ejecutarse localmente sobre la GPU de un Mac con chip Apple Silicon y 128 GB de memoria unificada. El modelo original está orientado a chat, programación y flujos de trabajo con agentes, y esta conversión mantiene las capacidades multimodales de texto e imagen del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo de mezcla de expertos (MoE) de 119.000 millones de parámetros en hardware de consumo de gama alta (un Apple M4 Max), sin compilar nada, mediante un único comando de LiteRT-LM 0.21.0. El archivo cuantizado a int4 ocupa 65,5 GB y el modelo consume aproximadamente 82 GB de memoria durante la inferencia.

La conversión está pensada específicamente para macOS con Apple Silicon y presenta limitaciones conocidas en conversaciones largas (4.096 tokens compartidos por defecto entre prompt, razonamiento y respuesta), en el manejo de varias imágenes en un mismo mensaje y en llamadas a herramientas con argumentos complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformers, segun las etiquetas del repositorio; detalles de la arquitectura original no disponibles |
| Parametros totales | 119B (segun el identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto (compartidos entre prompt, pensamiento y respuesta); ampliable a 16.384 con `--max-num-tokens 16384`, a costa de mas disco y tiempos de arranque mayores |
| Tipos de cuantizacion | int4 (archivo `Mistral-Small-4-119B-2603_int4_gpu_v0210.litertlm`, 65,5 GB); el backend CPU de LiteRT-LM aplica ademas cuantizacion de activaciones |
| Idiomas soportados | no disponible (la model card advierte que el idioma de respuesta puede no coincidir con el de la peticion) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), optimizado para GPU de Apple Silicon |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 119.000 millones de parametros totales, segun las etiquetas del repositorio y el identificador del modelo. No se dispone de informacion sobre el numero de parametros activos por token, la composicion del dataset de entrenamiento, el volumen de tokens utilizados ni si se aplicaron tecnicas de ajuste como RLHF o DPO, ya que la model card de esta conversion no detalla el proceso de entrenamiento del modelo original.

La innovacion principal de esta publicacion es la conversion del modelo al formato LiteRT-LM de Google AI Edge para ejecutarse en la GPU de un Mac con Apple Silicon mediante el runtime LiteRT-LM 0.21.0. La cuantizacion a int4 reduce el peso del archivo a 65,5 GB, y el runtime admite un modo de razonamiento opcional activado con `--thinking=true`, que imprime el razonamiento antes de la respuesta final. El procesamiento de imagenes escala cada imagen a aproximadamente 0,6 megapixeles con lados en multiplos de 28 pixeles (una foto 4:3 pasa a 896 x 672), frente a los hasta 1.540 pixeles por lado del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de chat interactivo en terminal si se omite `--prompt`.
- Razonamiento: modo de pensamiento opcional con `--thinking=true`, que muestra el razonamiento (etiquetas think) antes de la respuesta.
- Programacion y tareas de agente, segun la descripcion del modelo base de Mistral AI.
- Comprension de imagenes (pipeline `image-text-to-text`): acepta PNG o JPEG mediante `--vision-backend=gpu --attachment=...`.
- Aritmetica basica y respuestas breves verificadas en las pruebas del autor (por ejemplo, "What is 17 + 25?").
- Llamadas a herramientas (tool calling) con argumentos de tipo texto, numero, booleano o listas de estos; los argumentos con objetos anidados o caracteres como llaves, barras invertidas, comillas dobles o saltos de linea fallan con el error "Failed to parse tool calls".
- Multilingue parcial: puede responder en idiomas distintos al solicitado (1 de 10 saludos en ingles salio en frances), por lo que conviene fijar el idioma en el system prompt.

## Casos de uso

- Asistente de programacion local en Mac: con 61-62 tokens/s de generacion en un M4 Max, el modelo puede sostener sesiones de chat de codigo sin conexion, manteniendo el codigo en el equipo y sin coste de API.
- Analisis de imagenes en escritorio: preguntas sobre capturas, diagramas o fotos mediante el backend de vision en GPU; adecuado para una imagen por mensaje, ya que con dos imagenes el modelo fallo al identificar cual mostraba un camion.
- Automatizacion de agentes con tool calling simple: integracion en scripts que invocan funciones con argumentos de texto, numeros o listas; no es adecuado para herramientas que requieran argumentos JSON con objetos anidados.
- Resumen y razonamiento con modo de pensamiento: activando `--thinking=true` con temperatura recomendada de 0,7, para tareas que se benefician de un razonamiento previo antes de la respuesta.
- Prototipado e investigacion en local: evaluar un MoE de 119B sin infraestructura de servidor, con tiempos de arranque de 6 s en ejecuciones en caliente y 142 s en el primer arranque.
- Generacion de texto corto y respuestas factuales en terminal: mediante el modo chat integrado de `litert-lm`, con peticiones de hasta unas decenas o centenares de tokens dentro de la ventana de 4.096.
- Demostraciones y pruebas de concepto sin compilacion: el comando `uvx` descarga y ejecuta el modelo en un solo paso, util para talleres o evaluaciones reproducibles en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicamente hay datos de velocidad medidos por el autor en un Apple M4 Max (40 nucleos GPU, 128 GB, macOS 27.0), con prompt de 1.024 tokens, respuesta de 256 tokens y contexto de 2.048 tokens, el 2026-12-30:

| Archivo | Respuesta (tokens/s) | Prompt (tokens/s) | Primer arranque | Segundo arranque inmediato |
|---|---:|---:|---:|---:|
| `Mistral-Small-4-119B-2603_int4_gpu_v0210.litertlm` | 62,25 | 463,4 | 142 s | 6 s |

En las dos ejecuciones del 2026-12-31, con contexto de 4.096 tokens y el archivo en un SSD externo, el primer arranque tardo entre 84 y 88 s en cuatro pruebas adicionales.

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada. El modelo ocupa aproximadamente 82 GB; el autor recomienda cerrar otros programas grandes (en sus pruebas, el resto de programas sumaba como maximo 54 GB al inicio).
- Disco: 136 GB. El primer arranque escribe 69,6 GB de archivos de cache junto al archivo del modelo; con `--max-num-tokens 16384` la cache crece a 67,9 GB (203 GB de disco en total).
- GPU recomendada: Apple M4 Max con 40 nucleos GPU (unico hardware verificado). No se ha comprobado en otros Mac, Windows ni Linux; solo se probaron algunas preguntas en una GPU NVIDIA.
- GPU de consumo: si, en Apple Silicon de gama alta con 128 GB (M4 Max verificado). Un archivo de este tamano no cabe en la memoria de un telefono.
- Despliegue: LiteRT-LM 0.21.0 con backend GPU (`--backend=gpu`), instalable con `uv` o `pip` (Python 3.11 o superior). El backend CPU (`--backend=cpu`) no estaba verificado y ademas cuantiza activaciones. No se verifico `litert-lm serve` ni programas de agentes por encima.
- Latencia y throughput: 62,25 tokens/s de generacion y 463,4 tokens/s de procesamiento de prompt en M4 Max; arranque de 6 s en caliente y de 84 a 142 s en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Small 4 119B (LiteRT-LM int4) | 119B (MoE) | 4.096 por defecto, hasta 16.384 | 62,25 tokens/s en M4 Max (medicion del autor) | Apache 2.0 | Mac con 128 GB; Hugging Face (litert-community) |
| Mistral-Small-4-119B-2603 (original) | 119B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face (mistralai) |
| Qwen3.5-122B-A10B (LiteRT-LM) | 122B | no disponible | "inusablemente lento" en 1 de 3 arranques con 44-46 GB de memoria ocupada, segun el autor | no disponible | Hugging Face (litert-community) |

La model card menciona Qwen3.5-122B-A10B como modelo comparable del mismo ecosistema LiteRT-LM; no se ofrecen mas datos de comparacion. No se dispone de resultados de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Conversaciones largas: prompt, pensamiento y respuesta comparten 4.096 tokens; sin system prompt propio se parte del prompt por defecto del original (542 tokens) y cada imagen consume unos 800. Al agotarlos, la respuesta se corta sin error (no probado con este archivo). Ampliable con `--max-num-tokens 16384`, lo que alarga el primer arranque y aumenta el uso de disco.
- Texto pequeno en imagenes: al reescalar a ~0,6 MP se puede perder; el original admite hasta 1.540 pixeles por lado. Conviene recortar antes de adjuntar.
- Dos imagenes en un mensaje: en una prueba, pregunto cual mostraba un camion y senalo la incorrecta. Usar una imagen por consulta.
- Preguntas de presencia: ante 42 preguntas publicas sobre un objeto ausente pero habitual junto al mostrado, respondio "si" en 22.
- Tool calls con objetos: LiteRT-LM 0.21.0 solo admite argumentos de texto, numero, booleano o listas; con objetos o caracteres especiales falla con "Failed to parse tool calls".
- Idioma de respuesta: 1 de 10 saludos en ingles salio en frances; fijar el idioma en el system prompt.
- Muestreo: con `--temperature`, `--top-p` o `--seed` pero sin `--top-k`, LiteRT-LM 0.21.0 elige siempre el token mas probable; anadir `--top-k 50` y temperatura (recomendada 0,7 con pensamiento, entre 0,0 y 0,7 sin el).
- Hardware: no cabe en telefono; no verificado en otros Mac, Windows, Linux, otras versiones de LiteRT-LM ni con otro programa usando la GPU.
- Sin datos de sesgos, alucinacion ni composicion del entrenamiento en la informacion disponible; licencia Apache 2.0 sin restricciones comerciales conocidas, pero el uso en produccion debe validarse localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Mistral-Small-4-119B-2603
- Modelo base original: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Utilidad uv: https://github.com/astral-sh/uv
- Qwen3.5-122B-A10B en LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-122B-A10B
- Documentacion adicional del autor (formato de chat): DETAILS.md (`DETAILS.md#chat-form`) dentro del repositorio del modelo
