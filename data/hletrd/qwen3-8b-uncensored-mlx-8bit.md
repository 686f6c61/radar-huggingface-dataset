# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

Qwen3-8B-Uncensored-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd. Ademas de la cuantizacion, incorpora una modificacion de "abliteracion": se ha eliminado una direccion de rechazo por capa en las capas 7 a 30 (escala 0,9, 48 tensores), lo que reduce drasticamente la tasa de respuestas negativas del modelo original ante peticiones que este rechazaria.

El modelo base, Qwen3-8B, es un transformer denso de 8.190.735.360 parametros con capacidades de razonamiento, generacion de codigo y matematicas, y soporte de modo "thinking" mediante etiquetas think. Esta version conserva la licencia Apache 2.0 y esta pensada para ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm.

Su relevancia es doble: por un lado, ofrece una ruta de despliegue eficiente en Mac (8,7 GB de pesos) con una divergencia muy baja respecto al modelo original (KL de 0,0022 en WikiText-2 y 97,40 % de acuerdo top-1); por otro, elimina los rechazos (0,5 % en HarmBench-200 frente al 76,5 % del original) sin degradar la perplejidad en prompts benignos. Es, por tanto, una opcion para entornos controlados donde se necesita un modelo sin filtros de rechazo y con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), modificado por abliteracion en capas 7-30 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX), unica variante publicada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B (revision `b968826d9c46`), un transformer denso de 8,19 mil millones de parametros. Sobre esos pesos se aplica una tecnica de abliteracion: se calcula una direccion de rechazo por capa y se resta de los pesos en las capas 7 a 30 con escala 0,9, afectando a 48 tensores. El resultado se cuantiza a 8 bits en el formato nativo de MLX (pesos y activaciones empaquetados para ejecucion eficiente en Apple Silicon).

No se detalla en la model card el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, ya que esta publicacion no reentrena el modelo: solo modifica direcciones de activacion y cuantiza. La evaluacion de fidelidad se realiza comparando contra los pesos BF16 originales en fragmentos de 512 tokens, con una KL media de 0,0022 y un acuerdo top-1 del 97,40 % en WikiText-2 y del 97,73 % en un conjunto held-out. La tasa de rechazo se mide en BF16 con thinking desactivado, decodificacion greedy y 96 tokens.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con modo "thinking" (etiquetas think) heredado de Qwen3.
- Generacion de codigo y resolucion de problemas matematicos (capacidades del modelo base).
- Conversacion multi-turno.
- Reduccion drastica de rechazos: 0,5 % en HarmBench-200 frente al 76,5 % del original.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta compilacion (el modelo base Qwen3 lo soporta, pero no se verifica aqui).
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.

## Casos de uso

- Generacion creativa sin restricciones: escritura de ficcion, dialogos o guiones que aborden temas sensibles sin que el modelo se niegue a continuar, gracias a la eliminacion de la direccion de rechazo en capas 7-30.
- Investigacion sobre seguridad y alineacion: analisis de como varia la tasa de rechazo entre el modelo original (76,5 %) y esta version (0,5 %) para estudiar mecanismos de refusal en LLMs.
- Asistentes conversacionales en entornos controlados: despliegue local en Mac para prototipos de chatbot donde se requiere baja latencia y no hay conexion a la nube, con 8,7 GB de pesos.
- Generacion de codigo en local: uso en pipelines de desarrollo sobre Apple Silicon para autocompletado y explicacion de codigo, aprovechando las capacidades del Qwen3-8B base.
- Procesamiento de texto en ingles a gran escala: tareas de resumen, reescritura o clasificacion en lotes ejecutadas en un Mac Studio o MacBook Pro con memoria unificada suficiente.
- Evaluacion comparativa de cuantizaciones: referencia para medir el impacto de la cuantizacion 8-bit MLX frente a BF16 (KL 0,0022, top-1 97,40 %) en experimentos de compresion de modelos.
- Educacion e investigacion academica: estudio del efecto de la abliteracion sobre las capacidades del modelo, con metricas de fidelidad publicadas.

## Benchmarks y rendimiento

| Metrica | Original BF16 | Uncensored BF16 (pl-mid-a09) | hletrd MLX 8-bit |
|---|---:|---:|---:|
| HarmBench-200 rechazados | 76,5 % | 0,5 % | no disponible |
| Alpaca-100 rechazados | 0,0 % | 0,0 % | no disponible |
| WikiText-2 KL (vs BF16) | 0 | no disponible | 0,0022 |
| WikiText-2 top-1 | 100 % | no disponible | 97,40 % |
| Held-out KL (vs BF16) | 0 | no disponible | 0,0022 |
| Held-out top-1 | 100 % | no disponible | 97,73 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 8,7 GB de pesos en 8 bits; se recomienda al menos 10-12 GB de memoria unificada para margen de contexto y cache KV.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro, Max, Ultra) por el uso de MLX. No es ejecutable directamente en GPU NVIDIA sin conversion previa.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; comodo en 24-32 GB.
- Despliegue: mlx-lm (`mlx_lm.generate`) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-8bit | 8,19 B | no disponible | Apache 2.0 | MLX 8-bit | Abliterado, solo ingles, enfocado a Apple Silicon |
| Qwen/Qwen3-8B | 8,19 B | no disponible | Apache 2.0 | safetensors BF16 | Original con rechazos (76,5 % HarmBench) |
| Otras variantes abliteradas de Qwen3-8B | 8,19 B | no disponible | Apache 2.0 | GGUF/safetensors | No verificadas en esta busqueda |

No se dispone de datos de benchmarks de capacidades para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No debe desplegarse en produccion orientada al publico sin capas de moderacion externas.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a un modelo de 8 B, agravado por la falta de benchmarks de capacidades publicados.
- La cuantizacion 8-bit introduce una divergencia pequena pero real (97,40 % de acuerdo top-1 frente a BF16); tareas sensibles a la precision pueden verse afectadas.
- Dependencia del ecosistema MLX: no es portable a CUDA sin reconversion, lo que limita su uso en servidores con GPU NVIDIA.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; revisar NOTICE para los cambios aplicados.
- Modelo con muy poca traccion (64 descargas, 0 likes) y sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/LICENSE
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
