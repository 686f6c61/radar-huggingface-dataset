# KrynexAI/KrynexAI-1.3-50M-Mobile-Model

## Resumen

KrynexAI-1.3-50M-Mobile-Model es un modelo de lenguaje de aproximadamente 50 millones de parametros desarrollado por KrynexAI y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo base (base-model) afinado a partir de basically-experimental/Pebble-50M-Chat-beta, orientado a generacion de texto en ingles y disenado para despliegue en entornos con recursos muy limitados, incluida la ejecucion en CPU o GPU de gama baja.

Su principal singularidad tecnica es la arquitectura hibrida Mamba2/Transformer: combina bloques de espacio de estados (Mamba2) con bloques de atencion en un patron repetitivo de 3 bloques Mamba2 por cada bloque de atencion. El modelo declara una ventana de contexto de 16.384 tokens con un vocabulario BPE a nivel de byte tambien de 16.384 tokens, lo que resulta inusualmente amplio para su escala de parametros y lo hace adecuado para tareas que requieren contexto relativamente largo sin necesidad de infraestructura dedicada.

La relevancia actual del modelo radica en su perfil de eficiencia: ~50M de parametros, pesos en safetensors dentro de un repositorio de 0,2 GB y una implementacion que, segun la model card, no requiere la libreria `mamba-ssm` y puede ejecutarse con PyTorch estandar en CUDA, ROCm, Intel y CPU. No obstante, se trata de un modelo recien publicado (0 descargas y 0 likes en el momento de la ficha) y de un modelo base, por lo que su rendimiento cualitativo esta por validar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion) |
| Parametros totales | ~49.334.448 segun model card; 61.917.360 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (entrenado en fp32 master weights con autocast bf16; no se documentan checkpoints cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

Otras especificaciones declaradas: dimension oculta de 768, 8 capas en total (6 bloques Mamba2 y 2 bloques de atencion), vocabulario de 16.384 tokens (Byte-Level BPE personalizado), ~25.000 millones de tokens de entrenamiento y optimizador Muon para pesos bidimensionales junto con AdamW para embeddings, normalizaciones y escalares.

## Arquitectura y entrenamiento

La arquitectura es un modelo hibrido de tipo secuencia que intercala bloques Mamba2 (espacios de estados selectivos con coste lineal en la longitud de secuencia) y bloques de atencion estandar. Con 8 capas repartidas en 6 bloques Mamba2 y 2 bloques de atencion, el diseno reduce el coste cuadratico de la atencion y permite sostener una ventana de 16.384 tokens en un modelo de ~50M de parametros. La atencion aporta capacidad de recuperacion exacta de informacion a larga distancia, mientras que los bloques Mamba2 resultan mas economicos en memoria durante la inferencia. El tokenizador es un Byte-Level BPE personalizado de 16.384 entradas, lo que amplia la cobertura de subpalabras respecto a vocabularios mas pequenos tipicos en este rango de tamano.

El entrenamiento se realizo sobre aproximadamente 25.000 millones de tokens procedentes de varios conjuntos de datos, segun los porcentajes declarados en la model card: FineWeb-Edu (30%, 7,50B tokens), DCLM (20%, 5,00B), Cosmopedia-v2 (15%, 3,75B), FineMath-4+ (15%, 3,75B), FinePhrase (12%, 3,00B) y NPset (8%, 2,00B). La mezcla prioriza contenido educativo y web de calidad, con una cuota relevante de matematicas sinteticas y datos de codigo. El optimizador combina Muon (para matrices bidimensionales de las capas ocultas) con AdamW (embeddings, normalizaciones y escalares), un enfoque cada vez mas comun en modelos pequenos por su eficiencia de convergencia. La precision de entrenamiento fue fp32 en pesos maestros con autocast en bf16. No la model card no indica si hubo fases de RLHF, DPO o instruction tuning; el modelo se presenta como base-model, y no se describe ningun mecanismo de decodificacion especulativa ni optimizacion de inferencia especifica.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 16.384 tokens.
- Modelo base: no se documenta instruction tuning, por lo que el seguimiento de instrucciones y el dialogo requieren prompting especifico o un ajuste posterior.
- Razonamiento y matematicas: la mezcla de entrenamiento incluye un 15% de FineMath-4+, lo que sugiere cierta exposicion a contenido matematico, aunque sin benchmarks que lo respalden.
- Codigo: FinePhrase aporta un 12% de datos de codigo; no se documentan capacidades de tool calling ni function calling.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidad especial: no se documentan modos de razonamiento del tipo etiquetas think, vision ni audio.
- Inferencia portable: segun la model card, no requiere la libreria `mamba-ssm` y puede ejecutarse con PyTorch estandar en CUDA, AMD, Intel y CPU utilizando `trust_remote_code=True`.

## Casos de uso

- Inferencia en el borde y dispositivos moviles: con ~50M de parametros y pesos de ~0,2 GB en safetensors, el modelo cabe en memoria de dispositivos con pocos cientos de megabytes disponibles, para tareas de autocompletado o generacion de texto corto sin conexion.
- Prototipado rapido de pipelines de texto en CPU: es viable en entornos de desarrollo sin GPU para validar flujos de generacion, tokenizacion o integracion con frameworks antes de escalar a un modelo mayor.
- Completado de documentos largos en ingles: la ventana de 16.384 tokens permite procesar articulos, informes o fragmentos de codigo extensos en una sola pasada, algo poco frecuente en modelos de 50M.
- Filtrado y clasificacion ligera de texto: puede usarse para puntuar continuaciones o generar resumenes muy breves en pipelines de procesamiento masivo donde el coste por token importa.
- Investigacion sobre arquitecturas hibridas Mamba2/Transformer: sirve como referencia reproducible (codigo y pesos abiertos con Apache 2.0) para estudiar el equilibrio entre bloques de estado y atencion a escala pequena.
- Base para fine-tuning especifico: al ser un modelo base con licencia permisiva, es adecuado como punto de partida para ajustes de dominio (chat, clasificacion, completado de codigo) en tareas acotadas en ingles.
- Experimentos de educacion e investigacion academica: su tamano permite entrenar o evaluar tecnicas de post-entrenamiento (LoRA, DPO, etc.) en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni otras evaluaciones, y el repositorio no registra descargas ni likes que permitan inferir validaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100-200 MB con pesos en bf16 (alrededor de 0,12 GB solo de pesos), mas el estado KV/SSM y el overhead del framework; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU moderna, incluidas NVIDIA (CUDA), AMD (ROCm) e Intel, segun declara el autor; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de gama media o baja (por ejemplo, GTX 1650, RTX 3060, incluso iGPU con memoria compartida), ya que el modelo es de ~50M de parametros.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` es la via documentada. No se documentan conversiones a GGUF, vLLM, TGI, Ollama ni llama.cpp; al ser una arquitectura hibrida Mamba2 personalizada, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.3-50M-Mobile-Model | ~50M (61,9M en metadatos) | 16.384 | Hibrida Mamba2/Transformer | Apache 2.0 | Base-model afinado de Pebble-50M-Chat-beta |
| basically-experimental/Pebble-50M-Chat-beta | ~50M | No disponible en la informacion | No disponible | No disponible en la informacion | Modelo base declarado por el autor |
| Alternativas de ~50M (p. ej., modelos tipo GPT-2 small de 124M) | 117-124M | 1.024-2.048 | Transformer denso | MIT / Apache 2.0 en variantes | Mayor tamano y menor contexto; comparativa cualitativa, sin datos de benchmark del modelo KrynexAI |

No se dispone de datos de rendimiento del modelo para establecer una comparativa cuantitativa con alternativas de la misma categoria; cualquier comparacion de calidad seria especulativa.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no debe esperarse un comportamiento fiable de asistente o de chat sin prompting adecuado o fine-tuning previo.
- Solo ingles: no hay soporte multilingue declarado, por lo que el rendimiento en castellano u otros idiomas sera deficiente.
- Riesgo de alucinacion alto por escala: con ~50M de parametros y 25B tokens de entrenamiento, la capacidad de retener hechos es limitada; no es apto para usos donde la precision factual sea critica.
- Discrepancia en el numero de parametros: la model card declara ~49,3M y los metadatos del Hub 61,9M; conviene verificar al cargar el modelo.
- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; revisar el codigo antes de desplegar en produccion.
- Compatibilidad limitada con motores de inferencia populares: no se documentan conversiones a GGUF ni soporte en vLLM, Ollama o llama.cpp, lo que puede complicar el despliegue estandarizado.
- Repositorio recien publicado: 0 descargas y 0 likes, sin validacion independiente; el autor ha publicado un identificador de tokenizador distinto en el ejemplo de uso (`KeynexLabs/KrynexAI-50M-Mobile-Model`), lo que sugiere posibles erratas en la documentacion.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Pebble-50M-Chat-beta conviene verificar que la licencia del modelo base sea compatible (la model card no detalla la licencia del modelo base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.3-50M-Mobile-Model
- Modelo base declarado: https://huggingface.co/basically-experimental/Pebble-50M-Chat-beta
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repositorios de codigo o demos).
