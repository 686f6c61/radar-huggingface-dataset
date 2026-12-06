# heykorshun/Qwen3.5-4B-MLX-4bit-text

## Resumen

Qwen3.5-4B-MLX-4bit-text es una redistribucion del modelo Qwen3.5-4B de Alibaba Qwen, convertido a formato MLX y cuantizado a 4 bits por la comunidad mlx-community, y posteriormente podado por el usuario heykorshun para eliminar la torre de vision. El resultado es un checkpoint de 4.205.751.296 parametros (2,39 GB en disco) que conserva intactos todos los tensores del modelo de lenguaje y descarta los 297 tensores `vision_tower.*` junto con los procesadores de imagen y video.

El problema que resuelve es concreto: la conversion MLX original de Qwen3.5-4B incluye aproximadamente 667 MB de pesos de vision que una aplicacion de texto (resumen, extraccion, chat) descarga y nunca ejecuta. Esta variante reduce la descarga un 22 % sin alterar una sola salida de texto, segun la verificacion del autor con 23 llamadas reales de extraccion de contexto largo sobre dos transcripciones de reuniones, con decodificacion greedy y modo thinking desactivado, obteniendo respuestas identicas byte a byte.

Es relevante para desarrolladores que despliegan LLM en Apple Silicon con `mlx-lm` (Python) o `mlx-swift-lm` (Swift), especialmente en apps on-device donde el tamano del bundle y el ancho de banda de descarga importan. La licencia Apache-2.0 se mantiene sin cambios respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura `qwen3_5` declarada en `config.json`, que conserva `vision_config` aunque los pesos no esten presentes) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor menciona pruebas de "long-context extraction" sin cifra) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (unico formato publicado en este repo) |
| Idiomas soportados | multilingue (etiqueta generica; lista de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 2,4 GB; descarga de 2,39 GB frente a 3,06 GB del original) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia Qwen3.5, con 4.205.751.296 parametros. El autor no aporta detalles sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO); esa informacion corresponderia a la model card de Qwen/Qwen3.5-4B, que no forma parte de los datos disponibles aqui. Lo que si se documenta es el proceso de derivacion: se parte de `mlx-community/Qwen3.5-4B-4bit` en la revision `0e7ffd5c`, se eliminan los 297 tensores `vision_tower.*` de `model.safetensors` y se borran `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`.

La innovacion tecnica es puramente de empaquetado, no de modelado: todos los tensores del modelo de lenguaje, la cuantizacion 4-bit, `config.json`, el tokenizer y la plantilla de chat se mantienen byte a byte. Los cargadores de texto de MLX ignoran los pesos de vision, de modo que el repo carga tal cual con `mlx_lm.load` y con `LLMModelFactory` de `mlx-swift-lm`. La plantilla de chat expone el parametro `enable_thinking`, que permite desactivar el modo de razonamiento extendido en generacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con el formato Qwen.
- Resumen y extraccion de informacion sobre contextos largos (el autor valida el caso con transcripciones de reuniones).
- Modo thinking activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Capacidad multilingue heredada del modelo base (sin lista explicita de idiomas).
- Razonamiento, codigo y matematicas: heredados de Qwen3.5-4B, aunque no se documentan resultados concretos en este repo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Vision y audio: no soportados. La torre de vision ha sido eliminada deliberadamente.

## Casos de uso

- Resumen de reuniones on-device: el modelo procesa transcripciones largas y genera resumenes de una frase o por bloques; el autor lo verifica con 23 llamadas de extraccion sobre dos transcripciones reales, lo que lo hace adecuado para apps de notas que no pueden enviar audio a la nube.
- Extraccion de campos estructurados: a partir de correos, contratos o informes, se usa con plantilla de chat y `enable_thinking=False` para obtener JSON o pares clave-valor con baja latencia y sin coste de API.
- Chat de asistencia en apps macOS/iOS: integrado via `mlx-swift-lm` con `LLMModelFactory`, permite un asistente conversacional embebido en la app sin dependencia de red, con un bundle de 2,39 GB en lugar de 3,06 GB.
- Clasificacion y etiquetado de texto por lotes: al ser texto puro y 4-bit, se puede ejecutar en scripts Python con `mlx-lm` sobre lotes de documentos para categorizacion o analisis de sentimiento sin GPU dedicada.
- Prototipado rapido de pipelines de NLP: investigadores que necesitan un LLM multilingue de 4B en un MacBook pueden iterar sobre prompts y plantillas sin aprovisionar infraestructura CUDA.
- Preprocesado en pipelines RAG locales: el modelo genera consultas reformuladas o respuestas extractivas sobre fragmentos recuperados, aprovechando la ventana de contexto del base para concatenar varios pasajes.
- Educacion y demos offline: aplicaciones de aprendizaje o demos en ferias que requieren inferencia completamente local en hardware Apple, sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es cualitativo y de equivalencia: 23 llamadas de extraccion de contexto largo sobre dos transcripciones de reuniones, con decodificacion greedy y thinking desactivado, produjeron respuestas identicas byte a byte a las del repo MLX original. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 2,39 GB en disco; en ejecucion hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto y no se documenta. Como referencia practica, un equipo con 8 GB de memoria unificada deberia poder cargarlo, y 16 GB dan margen holgado para contextos largos.
- GPU recomendadas: Apple Silicon exclusivamente (el formato MLX no se ejecuta en CUDA). Cualquier chip M-series; los chips con mas ancho de banda de memoria (M-series Pro, Max y Ultra) ofreceran mejor throughput.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no es compatible con GPUs NVIDIA o AMD via este formato.
- Opciones de despliegue: `mlx-lm` (Python) mediante `mlx_lm.load` y `generate`; `mlx-swift-lm` (Swift) mediante `LLMModelFactory` con `ModelConfiguration(id:)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no cargan MLX safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heykorshun/Qwen3.5-4B-MLX-4bit-text | 4.205.751.296 | no disponible | MLX safetensors 4-bit | No | Apache-2.0 | Hugging Face, 103 descargas |
| mlx-community/Qwen3.5-4B-4bit | mismo base | no disponible | MLX safetensors 4-bit | Si | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | mismo base | no disponible | safetensors (original) | Si | Apache-2.0 | Hugging Face |

La diferencia frente a las dos alternativas es unicamente el empaquetado: 2,39 GB frente a 3,06 GB, sin torre de vision y con salidas de texto identicas segun la verificacion del autor. No se dispone de datos de rendimiento comparado con otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Sin entrada de imagen ni video: para trabajo multimodal hay que usar el repo original Qwen/Qwen3.5-4B o la conversion completa de mlx-community.
- Hereda todas las capacidades y limitaciones de Qwen3.5-4B; el autor remite explicitamente a la model card original antes de usar en produccion.
- `config.json` sigue declarando `vision_config` aunque los pesos no existan: un cargador que intente inicializar la torre de vision fallara o requerira gestion explicita.
- Riesgo de alucinacion y sesgos: no documentados en esta ficha; son los del modelo base y no se han caracterizado aqui.
- Idiomas: la etiqueta es "multilingual" sin lista concreta, por lo que la cobertura real por idioma no esta verificada.
- Longitud de contexto: no se especifica en la informacion disponible, lo que impide planificar cargas de memoria para escenarios de contexto largo.
- Uso comercial: permitido por Apache-2.0, con la condicion de conservar el aviso de licencia y atribucion al equipo Qwen y a mlx-community.
- Dependencia de plataforma: al ser MLX, queda restringido a Apple Silicon; no hay ruta de despliegue en servidores x86 con GPU NVIDIA.
- Madurez: 103 descargas y 1 like en el momento de la consulta; es un artefacto de comunidad, no una publicacion oficial de Qwen.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/heykorshun/Qwen3.5-4B-MLX-4bit-text
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversion MLX de origen: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Licencia en el repo: https://huggingface.co/heykorshun/Qwen3.5-4B-MLX-4bit-text/blob/main/LICENSE
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-examples
