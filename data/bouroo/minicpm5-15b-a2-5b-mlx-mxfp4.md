# bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp4

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por OpenBMB / ModelBest, con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. Esta ficha describe la build cuantizada publicada por el usuario bouroo, que adapta el modelo original al ecosistema MLX de Apple Silicon mediante cuantizacion MXFP4 (4,40 bits por peso), reduciendo el peso en disco a 7,8 GB.

El modelo resuelve el problema de ejecutar un MoE de 15B en hardware de consumo con memoria unificada, manteniendo un contexto de 524.288 tokens y una ventana de vocabulario de 130.560 entradas. La arquitectura consta de 28 capas con 160 expertos y enrutamiento top-16, lo que explica la elevada relacion entre parametros totales y activos.

La relevancia de esta build concreta es practica: demuestra que un MoE de 15B puede correr a cerca de 100 tokens por segundo en un Apple M4 Pro de 48 GB, con una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe), 28 capas, 160 expertos, top-16 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | MXFP4 (group_size 32) en cuerpo; MXFP8 en embed_tokens y lm_head; 4,40 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards), formato MLX; sin GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos: 28 capas, 160 expertos por capa y enrutamiento top-16, con un vocabulario de 130.560 tokens. El modelo base es openbmb/MiniCPM5-15B-A2.5B, publicado por OpenBMB / ModelBest bajo Apache-2.0. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se incluye en la informacion disponible.

La innovacion tecnica de esta publicacion es la cuantizacion: el autor uso `mlx_vlm.convert` para generar un cuerpo MXFP4 con group_size 32 y mantener en MXFP8 las tablas de embedding y la cabeza de salida (277 tensores MXFP4 y 2 MXFP8). Se probo y descarto una variante con MXFP8 en las proyecciones v y down: resultaba 1,9 GB mas grande y un 11 % mas lenta. La implementacion de la arquitectura `minicpm5_moe` en MLX proviene del repositorio mlx-vlm y requiere la version 0.8.2 o superior.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable mediante la variable `enable_thinking` de la plantilla de chat.
- Generacion de codigo: la model card verifica 3/3 prompts de Python correctos (Fibonacci, palindromo, suma de lista) en modo greedy.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: la API de ejemplo usa `num_images=0` y la arquitectura se etiqueta como MoE de texto; no se confirma soporte de vision en esta build.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo genera funciones Python correctas en modo greedy y corre a 99,8 tok/s en un M4 Pro, lo que permite usarlo como autocompletado o generador de snippets sin conexion a la nube.
- Procesamiento de documentos largos: con 524.288 tokens de contexto se pueden analizar manuales tecnicos, expedientes o bases de codigo completas en una sola pasada, sin trocear el contenido.
- Chat multi-turno con historial extenso: la ventana de contexto permite mantener conversaciones prolongadas con memoria de todo el historial, util para tutoria o soporte tecnico.
- Prototipado de agentes en Apple Silicon: la velocidad de inferencia y el bajo peso en disco (7,8 GB) facilitan iterar sobre pipelines de agentes en un portatil, aunque el soporte de tool calling debe validarse contra el modelo base.
- Despliegue en estaciones de trabajo con memoria unificada: equipos con 32-48 GB pueden servir el modelo en local para equipos pequenos, con licencia Apache-2.0 sin coste por uso comercial.
- Generacion de codigo en pipelines de CI: el modelo puede integrarse como paso de generacion o revision de parches en flujos automatizados, siempre que se valide la salida con tests, dado que no hay benchmarks publicados de HumanEval.
- Investigacion sobre cuantizacion MoE: esta build sirve como referencia reproducible para estudiar el impacto de MXFP4 en calidad y throughput frente a alternativas afines de 4 bits.

## Benchmarks y rendimiento

La model card solo publica mediciones de velocidad en Apple M4 Pro de 48 GB con `mlx_vlm` 0.8.2, modo greedy, `enable_thinking=False`, 3 prompts de codigo x 3 ejecuciones, mediana de tokens por segundo, sin reutilizacion de cache de prefijo:

| Build | Tamano | tok/s | Relativo a oQ4e |
|---|---:|---:|---:|
| Esta build (MXFP4) | 7,8 GB | 99,8 | 1,20x |
| bouroo/MiniCPM5-15B-A2.5B-oQ4e (4-bit afín mixto) | 8,5 GB | 83,3 | 1,00x |
| MXFP4 + tensores MXFP8 (5,62 bpw) | 9,9 GB | 88,6 | 1,06x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La comprobacion 3/3 en prompts de Python es una validacion de cordura, no un benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,8 GB de pesos en disco; en ejecucion se requiere margen adicional para KV cache y activaciones, por lo que se recomienda al menos 16 GB de memoria unificada y 32-48 GB para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones publicadas corresponden a un M4 Pro de 48 GB. No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX no es compatible con CUDA.
- GPU de consumo: cabe en Mac con chip M-series y 16 GB o mas; no aplica a GPU NVIDIA o AMD por la dependencia de MLX.
- Opciones de despliegue: `mlx_vlm` >= 0.8.2 (obligatorio, la 0.8.1 no incluye `minicpm5_moe`). LM Studio no carga el modelo todavia porque su motor `omlx@0.8.0` empaqueta `mlx_vlm` 0.8.1 y falla con `Model type minicpm5_moe not supported`. No hay soporte de llama.cpp, Ollama, vLLM ni TGI para este formato.
- Latencia y throughput: 99,8 tok/s en M4 Pro 48 GB con las condiciones descritas; no hay datos de latencia por token ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Esta build (MiniCPM5-15B-A2.5B MXFP4) | 15B | 2,5B | 524.288 | Apache-2.0 | MLX safetensors | 99,8 tok/s en M4 Pro |
| bouroo/MiniCPM5-15B-A2.5B-oQ4e | 15B | 2,5B | 524.288 | Apache-2.0 | MLX safetensors | 4-bit afín mixto, 83,3 tok/s |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | 524.288 | Apache-2.0 | safetensors | Pesos sin cuantizar, referencia de calidad |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estas variantes; la comparacion se limita a tamano, velocidad medida y formato.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados para esta cuantizacion; la validacion se reduce a 3 prompts de codigo. La degradacion frente al modelo base en tareas complejas es desconocida.
- El modo de pensamiento viene activado por defecto y, en modo greedy, produce parafrasis divagantes del prompt en lugar de codigo; es necesario pasar `enable_thinking=False` para tareas de generacion directa.
- Dependencia estricta de `mlx_vlm` >= 0.8.2: versiones anteriores y motores que la empaqueten (como LM Studio con `omlx@0.8.0`) no cargan el modelo.
- Solo funciona en Apple Silicon; no hay pesos GGUF ni soporte para CUDA, lo que excluye su uso en GPU NVIDIA o AMD.
- Los idiomas soportados no estan documentados en la informacion disponible; se desconoce el comportamiento en castellano.
- No se confirma soporte de tool calling, agentes o vision en esta build; deben validarse contra el modelo base antes de usarlos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de evaluaciones de calidad en esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor de la build no ofrece garantias sobre los pesos cuantizados.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build alternativa oQ4e: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-oQ4e
- Implementacion MLX de minicpm5_moe: https://github.com/Blaizzy/mlx-vlm
