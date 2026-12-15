# kingjones777/Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF es una cuantizacion en formato GGUF con precision ROCm-FP4 del modelo richmondsin/Qwen3.5-9B-Post-Reasoning, publicada por el usuario kingjones777. Se trata de un build optimizado especificamente para Super Roc, un motor de inferencia local orientado a la plataforma Strix Halo (Ryzen AI Max+ 395, gfx1151), lo que lo convierte en una pieza de infraestructura practica para ejecutar modelos de 9B en hardware de consumo con memoria unificada.

El modelo base es multimodal (pipeline image-text-to-text) y conserva la capacidad de razonamiento del linaje Qwen3.5, con soporte de modo thinking configurable por peticion mediante `chat_template_kwargs.enable_thinking`. El repositorio ocupa 6,3 GB e incluye dos ficheros: un GGUF cuantizado Q4_0 en formato ROCm-FP4 (5,36 GB) y un proyector multimodal `mmproj` en BF16 (0,92 GB).

Su relevancia radica en que demuestra la viabilidad de servir un modelo multimodal de 9B con contexto de 131.072 tokens en una APU de consumo, con throughput medido de 40,61 tok/s en generacion y 1.878,1 tok/s en procesamiento de prompt, a costa de una perdida minima de perplejidad (8,30 frente a 8,20 del Q4_K_M estandar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, familia transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible (el ID indica 9B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | Q4_0 en formato ROCm-FP4 (imatrix); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/ggml) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo base, richmondsin/Qwen3.5-9B-Post-Reasoning, pertenece al linaje Qwen3.5 y su nombre sugiere un ajuste posterior orientado a razonamiento, pero no se aportan datos tecnicos sobre el metodo de post-entrenamiento.

La innovacion tecnica destacable de esta publicacion es la cuantizacion ROCm-FP4, un formato de 4 bits desarrollado por el equipo ROCmFPX que permite ejecutar pesos de baja precision sobre GPUs AMD. El autor reporta una perplejidad de 8,30 sobre un documento tecnico en ingles de 11.000 tokens con contexto de 4096, frente a 8,20 del Q4_K_M estandar del mismo modelo, lo que indica una degradacion muy contenida. La cuantizacion emplea calibracion imatrix. El paquete incluye ademas un proyector multimodal BF16 para el pipeline image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Procesamiento de imagenes y texto (pipeline image-text-to-text); la prueba de vision del autor figura como "pass".
- Tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en automaticos.
- Razonamiento multi-paso y uso en agentes, implicito en la combinacion de thinking mode y tool calling.
- Contexto largo de hasta 131.072 tokens, con cache de prompt funcional (6.961 de 6.986 tokens reutilizados en el segundo turno de la medicion).
- Generacion de codigo: throughput medido de 41,2 tok/s (media de dos prompts de codigo).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local con vision en hardware de consumo: el modelo procesa imagenes y texto en una APU Strix Halo sin GPU dedicada, lo que permite montar un asistente multimodal privado con contexto de 131.072 tokens para analizar documentos extensos con figuras.
- Atencion al cliente automatizada: la ventana de 131.072 tokens y la cache de prompt (reutilizacion de casi 7.000 tokens en el segundo turno) permiten mantener conversaciones multi-turno con historial largo sin recalcular el prefijo.
- Agentes con tool calling: los resultados de 7/8 en llamadas a herramientas lo hacen apto para flujos de agente que consultan APIs o ejecutan funciones, con modo thinking para descomponer tareas complejas.
- Generacion de codigo asistida en local: 41,2 tok/s en prompts de codigo permiten integrarlo en editores o pipelines de CI/CD para revision y generacion de codigo sin enviar datos a la nube.
- Analisis de documentacion tecnica: la perplejidad medida sobre un documento tecnico en ingles de 11.000 tokens (8,30) respalda su uso para resumen y preguntas sobre manuales y especificaciones largas.
- Despliegue via Lemonade: el flujo `lemonade pull` y `lemonade chat` documentado facilita la integracion en entornos de escritorio con backend llama.cpp sobre ROCm.
- Procesamiento por lotes en un solo equipo: con 1.878,1 tok/s de prompt processing a 1.000 tokens y 1.957,7 tok/s a 8.000 tokens, es viable procesar lotes de documentos moderados en una sola APU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias de inferencia y calidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad (documento tecnico 11K tokens, ctx 4096) | 8,30 | Q4_K_M estandar del mismo modelo: 8,20 |
| Prompt processing (p1k) | 1.878,1 tok/s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2 |
| Prompt processing (p8k) | 1.957,7 tok/s | misma plataforma |
| Generacion (p1k) | 40,61 tok/s | misma plataforma |
| Generacion (p8k) | 114,29 tok/s | misma plataforma |
| Generacion de codigo | 41,2 tok/s | media de 2 prompts |
| Tool calls (requeridos / automaticos) | 7/8 / 7/8 | misma plataforma |
| Cache de prompt, turno 2 | 6.961 / 6.986 tokens | misma plataforma |
| Tiempo de carga | 7 s | misma plataforma |
| Vision | pass | misma plataforma |

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 6,3 GB; el GGUF principal ocupa 5.362.721.504 bytes (unos 5,0 GiB) y el proyector multimodal 921.704.384 bytes (unos 0,86 GiB). El autor no infiere VRAM a partir del recuento de parametros.
- Plataforma de referencia: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, ejecutando Super Roc 0.20.2 con contexto de 131.072 tokens.
- GPU recomendadas: el build esta optimizado para GPUs AMD con soporte ROCm (formato ROCm-FP4); no se han publicado requisitos para NVIDIA ni para GPUs de consumo discretas.
- Cabe en hardware de consumo: si, en APUs Strix Halo con memoria unificada; no hay datos sobre su ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Super Roc (motor propio del autor, `superroc serve`), Lemonade con backend llama.cpp ROCm (`lemonade pull` / `lemonade chat`), y en general llama.cpp/ggml (el formato GGUF y la cuantizacion ROCm-FP4 derivan de ese ecosistema).
- Latencia y throughput: 7 s de carga; 1.878,1 tok/s de prompt a 1K y 1.957,7 tok/s a 8K; 40,61 tok/s de generacion a 1K y 114,29 tok/s a 8K; 41,2 tok/s en codigo. Medido con una peticion a la vez, drafter desactivado.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para construir una comparativa con alternativas de la misma categoria. La unica referencia interna es la cuantizacion Q4_K_M estandar del mismo modelo base:

| Modelo / cuantizacion | Parametros | Contexto | Perplejidad (doc. 11K, ctx 4096) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF (Q4_0 ROCm-FP4) | no disponible | 131.072 | 8,30 | Apache 2.0 | GGUF |
| Qwen3.5-9B-Post-Reasoning Q4_K_M estandar | no disponible | no disponible | 8,20 | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no se aportan metricas de fidelidad; como cualquier modelo de 9B cuantizado a 4 bits, el riesgo existe y debe mitigarse con verificacion en produccion.
- Limitaciones de contexto o idioma: el contexto maximo medido es de 131.072 tokens, pero no hay datos sobre idiomas soportados ni sobre calidad fuera del ingles (la perplejidad de referencia se midio sobre un documento en ingles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base richmondsin/Qwen3.5-9B-Post-Reasoning y del linaje Qwen3.5 antes de desplegar.
- Caveat de plataforma: el build esta optimizado para ROCm-FP4 y Super Roc sobre Strix Halo; su rendimiento en otros backends o GPUs no esta documentado.
- Caveat de cuantizacion: la perdida de perplejidad frente al Q4_K_M estandar es de 0,10 puntos (8,30 frente a 8,20); aceptable, pero medible en tareas sensibles.
- Tool calling imperfecto: 7/8 en llamadas requeridas y automaticas implica un 12,5% de fallo en la medicion del autor; los agentes en produccion deben validar y reintentar.
- Datos incompletos: no se publican arquitectura, parametros activos, idiomas ni benchmarks estandar; el tamaño de 9B solo consta en el nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-9B-Post-Reasoning
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
