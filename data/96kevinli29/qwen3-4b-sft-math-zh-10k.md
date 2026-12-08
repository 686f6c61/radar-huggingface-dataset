# 96kevinli29/Qwen3-4B-SFT-Math-zh-10k

## Resumen

Qwen3-4B-Math-SFT-Chinese-10k es un ajuste fino de supervisión (SFT) de Qwen3-4B realizado por Hongyang Li y colaboradores (96kevinli29) sobre 9.334 soluciones matematicas con cadena de pensamiento larga escritas en chino, traducidas de las trazas en ingles del dataset OpenR1-Math. El modelo no busca ser un asistente general, sino servir de control experimental en el articulo "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027), que investiga si entrenar en seis idiomas a la vez degrada el rendimiento frente a entrenar en uno solo.

La relevancia del checkpoint es metodologica: muchos modelos de razonamiento abiertos resuelven problemas planteados en espanol o frances pero razonan internamente en ingles, lo que impide al usuario verificar los pasos. Este modelo comprueba si el razonamiento visible puede forzarse a un unico idioma sin perder capacidad de resolucion. Es un checkpoint de la epoca 1, con licencia Apache 2.0 y pesos en safetensors.

Con 4.411 millones de parametros, arquitectura transformer causal densa heredada de Qwen3-4B y contexto de entrenamiento de hasta 32.768 tokens, esta pensado para experimentacion e investigacion, no como modelo de produccion. El autor recomienda explicitamente usar el modelo multilingue de seis idiomas para construir encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en entrenamiento; ventana nativa de Qwen3-4B no indicada en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bfloat16) |
| Idiomas soportados | chino (entrenamiento y evaluacion); evaluado tambien en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,8 GB |
| Objetivo de entrenamiento | entropia cruzada a nivel de token sobre la respuesta completa, razonamiento incluido |
| Dataset | open-r1/OpenR1-Math-220k (9.334 trazas traducidas al chino) |
| Epocas | 3 configuradas, solo publicada la epoca 1 |
| Hardware de entrenamiento | 4 x A100-40GB, MeluXina (LuxProvide) |
| Framework | verl SFT trainer con FSDP, parametros completos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con atencion estandar y plantilla de chat Qwen3 con modo de pensamiento activado; el razonamiento se emite entre etiquetas think. El ajuste fino es de parametros completos (full-parameter SFT) sobre 9.334 trazas largas de razonamiento matematico en chino, obtenidas por traduccion automatica de las trazas en ingles del dataset OpenR1-Math. No se aplica RLHF ni DPO: el objetivo es exclusivamente entropia cruzada a nivel de token sobre la respuesta completa, incluyendo la cadena de pensamiento.

La configuracion de entrenamiento usa AdamW con tasa de aprendizaje 2e-5 y decaimiento coseno hasta 0,1x, warmup del 1 %, weight decay 0,1, batches de 4 trazas con contexto de hasta 32.768 tokens, precision bfloat16 y recorte de gradiente 1.0. Se configuraron 3 epocas pero solo se publica la primera. El proposito del checkpoint es aislar el efecto del idioma: comparar el entrenamiento monolingue (chino) con el multilingue de seis idiomas sobre los mismos problemas, midiendo no solo acierto sino si el razonamiento visible esta en el idioma solicitado y si la respuesta termina.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion con cadena de pensamiento larga en chino.
- Resolucion de problemas de tipo AIME y AMC con presupuesto de hasta 24.576 tokens de generacion.
- Razonamiento visible en el idioma solicitado (chino), con capacidad de cambiar a ingles en la evaluacion.
- Modo de pensamiento de Qwen3 (etiquetas think) activado por defecto en la plantilla de chat.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre control de idioma en el razonamiento: sirve como condicion de control monolingue para medir el coste de entrenar en seis idiomas a la vez, comparando acierto, idioma del razonamiento y tasa de finalizacion.
- Auditoria de cadenas de pensamiento: al forzar el razonamiento visible en chino, permite a revisores que leen chino inspeccionar cada paso y detectar errores logicos que quedarian ocultos en un razonamiento en ingles.
- Evaluacion de modelos de razonamiento matematico: util para reproducir el benchmark Multilingual-Math-Reasoning-Eval con 70 problemas de competicion y 16 muestras por problema a temperatura 0,7.
- Estudio de bucles de repeticion: el modelo presenta tasas de no finalizacion del 12,1 % en ingles y 17,5 % en chino, lo que lo hace util para investigar fallos de terminacion en decodificacion larga.
- Generacion de soluciones matematicas paso a paso en chino: adecuado para crear material didactico o datasets sinteticos de razonamiento en ese idioma, dado que el 99,9 % de sus respuestas correctas estan en el idioma solicitado.
- Base para experimentos de ajuste fino posteriores: al ser un checkpoint Apache 2.0 de 4B, puede reentrenarse o destilarse en entornos con una sola GPU de 40 GB para probar variantes de datos o de idioma.
- Analisis de traduccion automatica en datos de entrenamiento: permite estudiar como afecta el ruido de traduccion ingles-chino al rendimiento en matematicas frente al control en ingles.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) del dataset Multilingual-Math-Reasoning-Eval, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) cuando es correcta (C), esta en el idioma solicitado (L) y termina (T).

| Metrica | Ingles | Chino |
|---|---|---|
| Correctas | 66,5 % | 60,4 % |
| En el idioma solicitado | 99,8 % | 99,9 % |
| No finalizadas | 12,1 % | 17,5 % |
| J@1 (entregadas) | 66,2 % | 60,2 % |
| J@16 | 88,6 % | 84,3 % |
| J@1, Qwen3-4B publicado | 80,4 % | 73,8 % |
| J@1, SFT multilingue (6 idiomas) | 71,7 % | 57,3 % |

El modelo fue evaluado solo en chino e ingles. Los resultados muestran que el ajuste monolingue en chino supera al modelo multilingue en chino (60,2 % frente a 57,3 % en J@1) pero queda por debajo del Qwen3-4B original en ambos idiomas, lo que sugiere cierta perdida de capacidad tras el SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,8 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens la cache KV anade varios GB, por lo que se recomienda al menos 16-24 GB en total.
- GPU recomendadas: A100-40GB u H100 para contexto completo y lotes grandes; RTX 4090 (24 GB) es suficiente para bfloat16 con contexto moderado o cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion a 8 bits o 4 bits, en GPUs de 12-16 GB, aunque no se publican pesos GGUF oficiales.
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference segun los tags del repositorio; llama.cpp u Ollama requeririan convertir los pesos, ya que no se distribuyen en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El presupuesto de generacion de hasta 24.576 tokens implica latencias altas en problemas largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 chino | J@1 ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Chinese-10k | 4,41B | 32.768 (entrenamiento) | 60,2 % | 66,2 % | Apache 2.0 | Hugging Face |
| Qwen3-4B (publicado) | 4,41B | no disponible | 73,8 % | 80,4 % | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | no disponible | 57,3 % | 71,7 % | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,41B | 32.768 (entrenamiento) | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las cifras de J@1 corresponden a la misma evaluacion de 70 problemas descrita en la model card. El modelo original Qwen3-4B obtiene el mejor resultado absoluto en ambos idiomas; el interes de este checkpoint es la comparacion controlada entre regimenes de entrenamiento, no el rendimiento bruto.

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una semilla, un idioma, solo matematicas y datos de entrenamiento traducidos automaticamente.
- Puede entrar en bucles de repeticion en problemas largos; la tasa de respuestas no finalizadas es del 12,1 % en ingles y del 17,5 % en chino.
- Rendimiento inferior al Qwen3-4B original en la evaluacion publicada, por lo que no es adecuado como sustituto directo del modelo base en produccion.
- Entrenado y evaluado solo en chino e ingles; no hay evidencia de comportamiento en otros idiomas, y los tags del repositorio declaran unicamente zh.
- Al estar especializado en matematicas, es probable que degrade capacidades generales de conversacion, codigo o conocimiento, aunque no se documenta una evaluacion especifica.
- Riesgo de alucinacion en pasos intermedios del razonamiento: el modelo puede producir cadenas plausibles con errores logicos, y el acierto final en chino es del 60,4 %.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda usar el modelo multilingue de seis idiomas para construir encima; conviene citar el articulo en trabajos derivados.
- Solo se publica la epoca 1 de 3 configuradas, por lo que el checkpoint no representa el punto final del entrenamiento previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-zh-10k
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control en espanol: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Control en frances: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Control en arabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control en ruso: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Control en ingles con 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
