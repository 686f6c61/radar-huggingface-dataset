# donedynamics/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una conversión cuantizada a 6 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario donedynamics para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35B parámetros nominales, 3B activos por token, una ventana de contexto de 1.048.576 tokens y atención híbrida lineal/dispersa. Esta build concreta es text-only: no procesa imágenes.

La relevancia de esta ficha radica en que la conversión no es un `mlx_lm.convert -q` estándar. El autor documenta que una cuantización uniforme a 4 bits degrada la perplejidad en un tercio en esta arquitectura, por lo que la receta de 6 bits se presenta como el punto de equilibrio entre tamaño en disco (45,2 GB) y fidelidad numérica (perplejidad 8,923 frente a 8,913 del bf16). Incluye además la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, que eleva el rendimiento hasta 195,4 tok/s en un M3 Ultra.

El modelo requiere una versión parcheada de mlx-lm, ya que la versión publicada (0.32.2) no reconoce la arquitectura `qwen4_moe`. El soporte está en un pull request abierto en el repositorio oficial de ml-explore. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (`qwen4_moe`), cabeza MTP |
| Parametros totales | 56.376.690.595 (según safetensors); 35B nominales en la denominación del modelo |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso en esta build); el repo ofrece también 4bit, 8bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), layout de runtime de oMLX |
| Tamano en disco | 45,2 GB |
| Memoria pico | 47,8 GB a 16K de contexto |
| Vision | no (existe una variante VL separada) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Emplea atención híbrida que combina mecanismos lineales y dispersos, y una ventana de contexto de 1.048.576 tokens. La model card menciona "cuatro streams residuales" que se mezclan mediante módulos denominados hyper-connection mixers, un componente que resulta especialmente sensible a la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La build incluye la cabeza de predicción multi-token (MTP) de Qwen: una capa MoE de 31 tensores que redacta tokens por adelantado para que el modelo completo los verifique en un solo forward pass. Cada token sigue siendo elegido por el modelo completo; la cabeza solo determina cuántos se comprueban a la vez.

La receta de cuantización documenta que la cuantización uniforme a 4 bits con grupo 64 (lo que hace `mlx_lm.convert -q`) eleva la perplejidad de 8,913 a 11,945. Mantener los hyper-connection mixers en bf16 la baja a 9,361; poner embeddings y `lm_head` a 8 bits la lleva a 9,201; y usar grupo 32 la sitúa en 8,926. La build de 6 bits es uniforme y ya iguala al bf16 (8,923).

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que soporta modo de razonamiento (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Razonamiento multi-paso: la plantilla razona por defecto antes de responder.
- Generación de código: la batería de sanity incluye una prueba de código superada.
- Aritmética y matemáticas básicas: prueba de aritmética superada en la sanity check.
- Capacidades multilingües parciales: la sanity check incluye turco y ruso, ambos superados.
- Salida estructurada en JSON: prueba de JSON superada.
- Decodificación especulativa mediante la cabeza MTP, con tasas de aceptación de redacción del 90 % al 100 % según el tipo de prompt.
- No soporta visión. No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o multi-step reasoning más allá del modo de razonamiento de la plantilla.

## Casos de uso

- Asistente conversacional de contexto largo: con 1.048.576 tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar, adecuado para atención al cliente sobre bases de conocimiento amplias.
- Edición y revisión de textos: la prueba de "copy edit" alcanza 396,6 tok/s con MTP activado y 100 % de aceptación de redacción, lo que lo hace idóneo para tareas de reescritura y corrección sobre Apple Silicon.
- Generación de código en local: la sanity check de código se supera; puede integrarse en flujos de desarrollo en Mac para autocompletado y generación de fragmentos, con la salvedad de que no se documenta tool calling.
- Procesamiento de documentos largos en estación de trabajo: con 47,8 GB de memoria pico a 16K de contexto y prefill de 2.485 tok/s, es viable para resumir o extraer información de contratos, informes o expedientes en un Mac Studio.
- Razonamiento estructurado con salida JSON: útil para pipelines que necesitan respuestas parseables, como extracción de entidades o clasificación, dado que la prueba de JSON se supera.
- Despliegue local con API compatible con OpenAI: mediante `omlx serve` se expone el modelo como servicio, lo que permite sustituir llamadas a APIs en la nube por inferencia local en hardware Apple.
- Investigación y experimentación con MoE y decodificación especulativa: la build incluye la cabeza MTP de Qwen y scripts de conversión y evaluación publicados, lo que facilita reproducir los experimentos de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos por el autor son de rendimiento y perplejidad:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Medido en Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de la familia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar son ruido.

Rendimiento con la cabeza MTP:

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de redacción |
|---|---|---|---|---|---|
| 4K | off | 126,3 tok/s | 195,4 tok/s | 1,55x | 90 % |
| copy edit | off | 127,2 tok/s | 396,6 tok/s | 3,12x | 100 % |

La respuesta codiciosa de 384 tokens es idéntica token a token con la cabeza activada y desactivada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 47,8 GB de pico a 16K de contexto para la build de 6 bits; 45,2 GB en disco.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente. Las mediciones se hicieron en un Mac Studio con M3 Ultra de 512 GB. No se documentan pruebas en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- No cabe en GPUs de consumo con 24 GB ni en Mac con 32 GB de memoria unificada; requiere al menos 48 GB de memoria unificada para la build de 6 bits a 16K de contexto.
- Opciones de despliegue: mlx-lm (rama `qwen4-moe` del repositorio de jundot, fijada al commit 7b35ab57159442082a64f0a8282ea61b4940cd17) y oMLX, que expone una API compatible con OpenAI. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,4 tok/s en decodificación y 2.485,2 tok/s en prefill a 16K en la build de 6 bits; hasta 195,4 tok/s con MTP en prompt de 4K y 396,6 tok/s en edición de texto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar de modelos comparables en la información proporcionada. La comparación más directa es entre las propias builds del mismo modelo:

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit | 56,4B totales / 3B activos | 1.048.576 | 45,2 GB | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-MLX-4bit | 56,4B totales / 3B activos | 1.048.576 | 35,7 GB | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-MLX-8bit | 56,4B totales / 3B activos | 1.048.576 | 59,0 GB | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-MLX-bf16 | 56,4B totales / 3B activos | 1.048.576 | 111,1 GB | apache-2.0 | MLX safetensors |

Comparación con modelos de otras familias: no disponible.

## Limitaciones y advertencias

- Requiere una versión parcheada de mlx-lm: la versión publicada 0.32.2 no reconoce la arquitectura `qwen4_moe`. El soporte está en un pull request abierto (ml-explore/mlx-lm#2140) y la instalación debe hacerse desde la rama `qwen4-moe` fijada a un commit concreto.
- El tokenizador es código remoto, por lo que es necesario pasar `trust_remote_code`, lo que implica ejecutar código no auditado del repositorio.
- Modelo text-only: no procesa imágenes; para ello existe una variante VL separada.
- El modo de razonamiento está activado por defecto en la plantilla de chat; con `max_tokens` pequeño puede devolver únicamente razonamiento y ninguna respuesta. Es necesario pasar `enable_thinking=False` para respuestas directas.
- La cabeza MTP solo se aprovecha en oMLX; la rama de mlx-lm la ignora.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible; la sanity check solo verifica turco y ruso de forma superficial por subcadena.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- Las mediciones proceden de una sola máquina y ejecuciones únicas; el propio autor las describe como orientativas, no como una suite de benchmarks.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
