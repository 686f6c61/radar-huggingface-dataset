# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kingjones777. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, que incorpora capacidades de visión y tool calling. Esta versión emplea el formato propietario ROCmFP4, pensado específicamente para acelerar la inferencia en las APU AMD "Strix Halo" (gfx1151), como el Ryzen AI Max+ 395 con 128 GiB de memoria unificada.

La relevancia de esta ficha radica en que el archivo no funciona con llama.cpp estándar: requiere el runtime Super ROC 0.22.0 o superior, que entiende los tipos de tensor ROCmFP4 (tipos GGUF 100 y superiores) y la arquitectura declarada `qwen4exp`. El autor reporta mejoras de rendimiento sustanciales frente al Q4_K_M oficial en el mismo hardware, con una perplejidad prácticamente idéntica.

El paquete incluye un archivo de modelo principal de 34,51 GB, un overlay opcional de 0,16 GB para expertos compartidos en Q8_0, y reutiliza el proyector de visión y el drafter MTP oficiales sin modificaciones. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcla SSM (etiqueta `qwen4exp`), visión y MTP |
| Parámetros totales | 35B (según model card; el campo safetensors del repo indica 146.882.560, dato no coherente con el modelo base) |
| Parámetros activos | ~3B (MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de uso; contexto nativo del modelo base no disponible |
| Tipos de cuantización | ROCmFP4 (tipos GGUF 100+), Q8_0 para hiperconexiones y overlay, F32 para mezcla SSM, Q6_K para cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (34,51 GB modelo principal + 0,16 GB overlay opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura de mezcla de expertos con componentes de mezcla SSM, según se deduce de la receta de cuantización del autor, que menciona "SSM output", "SSM mixing F32" y tensores de hiperconexión. Dispone de expertos enrutados y expertos compartidos, proyector de visión y un drafter MTP (multi-token prediction) para decodificación especulativa con verificación exacta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es la cuantización ROCmFP4 con matriz de importancia (imatrix) oficial, generada con la herramienta `superroc-quant` en modo STRIX_LEAN. Los expertos enrutados, expertos compartidos, proyecciones de atención, salida SSM, indexer y embeddings por capa se cuantizan a ROCmFP4; las hiperconexiones a Q8_0; la mezcla SSM a F32; y la cabeza de salida a Q6_K. El overlay opcional eleva a Q8_0 los expertos compartidos, el router y la compuerta de expertos compartidos para recuperar algo de calidad. El autor declara que la perplejidad queda dentro del 1 % del Q4_K_M oficial en dos corpus.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento configurables: `xhigh`, `high` (por defecto), `low` y `off`, ajustables por petición mediante `reasoning_effort`.
- Capacidad de visión: acepta entrada de imágenes mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` oficial.
- Tool calling y function calling, verificados por el autor tanto en modo requerido como automático.
- Decodificación especulativa con drafter MTP y verificación exacta: el texto generado es idéntico al de la inferencia sin drafter.
- Conversación multi-turno con caché de prompt (reutilización del 98 % de tokens en el turno de seguimiento en la prueba del autor).
- Capacidades multilingües: no disponible.
- Modo de agente y razonamiento multi-paso: soportado a través del chat template de Qwen4 y los niveles de esfuerzo de pensamiento, aunque no se detalla explícitamente en la información disponible.

## Casos de uso

- Inferencia local en equipos Strix Halo: el archivo está optimizado para el Ryzen AI Max+ 395 con memoria unificada de 128 GiB, permitiendo ejecutar un MoE de 35B en una APU sin GPU dedicada, con 95,5 tok/s de generación y 2.716 tok/s de procesamiento de prompt según las mediciones del autor.
- Asistente documental con preguntas sobre textos largos: con 65.536 tokens de contexto y caché de prompt que reutiliza el 98 % de tokens en turnos de seguimiento, es adecuado para responder preguntas sobre documentación técnica extensa en conversaciones multi-turno.
- Automatización con tool calling: integrable en pipelines que requieran llamadas a funciones (APIs, consultas a bases de datos, ejecución de comandos) gracias al soporte verificado de tool calls en modo requerido y automático.
- Análisis de imágenes con seguimiento conversacional: el proyector de visión oficial permite describir o razonar sobre imágenes y continuar la conversación con preguntas de seguimiento, según la prueba reportada por el autor.
- Servidor compatible con OpenAI: el runtime Super ROC expone un servidor HTTP compatible con la API de OpenAI, lo que facilita sustituir backends en aplicaciones existentes sin reescribir el cliente.
- Prototipado de agentes con razonamiento controlado: los niveles de esfuerzo de pensamiento permiten ajustar el coste computacional por petición, usando `low` u `off` para tareas simples y `high` o `xhigh` para razonamiento complejo.
- Despliegue en entornos AMD sin CUDA: alternativa para organizaciones con hardware AMD que necesitan un modelo de 35B con visión y tool calling sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Rendimiento medido por el autor el 2026-12-04 en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4), prompt de 3.231 tokens, temperatura 0, caché fría:

| Configuración | Procesamiento de prompt (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Este archivo, Super ROC 0.22.0, drafter MTP | 2.716 | 95,5 |
| Q4_K_M oficial, Super ROC 0.22.0, drafter MTP | 1.599 | 72,6 |
| Q4_K_M oficial, llama.cpp Vulkan, drafter MTP | 801 | 66,5 |
| Q4_K_M oficial, llama.cpp ROCm, drafter MTP | 1.004 | 60,2 |

Benchmark sintético sin drafter (128 tokens generados, 2 repeticiones):

| Motor, archivo | pp512 | pp2048 | pp8192 | tg128 | tg128 a 8K | tg128 a 32K |
|---|---:|---:|---:|---:|---:|---:|
| Super ROC, este archivo + overlay | 2.584,9 | 2.878,0 | 2.801,4 | 59,95 | 58,32 | 58,02 |
| Super ROC, Q4_K_M oficial | 1.515,9 | 1.660,6 | 1.605,4 | 52,42 | 50,62 | 50,41 |
| llama.cpp Vulkan, Q4_K_M oficial | 1.005,7 | 1.014,3 | 965,4 | 53,07 | 49,74 | 47,26 |
| llama.cpp ROCm, Q4_K_M oficial | 1.254,3 | 1.268,0 | 1.206,4 | 45,27 | 42,48 | 37,56 |

Perplejidad (decodificación token a token, segunda mitad de cada ventana evaluada):

| Archivo | Texto técnico mixto largo (2 × 4.096 tokens) | WikiText-2 test (3 × 2.048 tokens) |
|---|---:|---:|
| Q4_K_M oficial | 5,0917 | 7,3371 |
| Este archivo | 5,1323 (1,008 ×) | 7,3283 (0,999 ×) |
| Este archivo + overlay | 5,1112 (1,004 ×) | 7,3520 (1,002 ×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el archivo principal ocupa 34,51 GB; con el overlay opcional (0,16 GB), el proyector de visión y el drafter MTP se requiere holgadamente más de 40 GB de memoria. El autor lo ejecutó con offload completo en 128 GiB de memoria unificada.
- Hardware objetivo: APU AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con ROCm 7.2.4. No se documenta compatibilidad con otras GPUs.
- GPU consumer: no cabe en GPUs consumer convencionales de 24 GB (RTX 4090) por el tamaño del archivo; en el hardware objetivo (memoria unificada de 128 GiB) sí es viable.
- Motor de inferencia: exclusivamente Super ROC 0.22.0 o superior (servidor HTTP compatible con OpenAI). No funciona con llama.cpp estándar ni con Ollama, vLLM o TGI según la información disponible.
- Throughput medido: 95,5 tok/s de generación y 2.716 tok/s de procesamiento de prompt con drafter MTP y `--draft-tokens 2`; 59,95 tok/s sin drafter en el benchmark sintético.
- Latencia: no se proporcionan cifras de latencia por petición; el autor indica que `--draft-tokens 2` es el óptimo medido en este hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el hardware del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (ROCmFP4, Super ROC) | 35B totales / ~3B activos | 65.536 en el ejemplo | 95,5 tok/s gen; perplejidad 5,1323 | Apache 2.0 | Hugging Face, requiere Super ROC |
| Q4_K_M oficial (Super ROC) | 35B totales / ~3B activos | no disponible | 72,6 tok/s gen; perplejidad 5,0917 | Apache 2.0 | Hugging Face, Super ROC |
| Q4_K_M oficial (llama.cpp Vulkan) | 35B totales / ~3B activos | no disponible | 66,5 tok/s gen | Apache 2.0 | Hugging Face, llama.cpp |
| Q4_K_M oficial (llama.cpp ROCm) | 35B totales / ~3B activos | no disponible | 60,2 tok/s gen | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el archivo no funciona con llama.cpp estándar; requiere Super ROC 0.22.0 o superior, un motor menos extendido que llama.cpp, vLLM u Ollama.
- Hardware muy específico: optimizado para AMD Strix Halo (gfx1151); no se documenta su funcionamiento en otras GPUs o plataformas.
- Perplejidad ligeramente superior al Q4_K_M oficial (1,008 × en texto técnico), aunque dentro del margen declarado del 1 %.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe de esta cuantización.
- Modo de pensamiento: con el esfuerzo por defecto, un prompt creativo corto puede consumir más de 900 tokens de razonamiento, lo que exige configurar límites de tokens adecuados en producción.
- Incoherencia de metadatos: el campo de parámetros safetensors del repo (146.882.560) no coincide con los 35B declarados en la model card; conviene verificar el modelo base antes de confiar en ese dato.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y revisarse las condiciones del modelo base Qwen4-35B-A3B.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial con imatrix, drafter MTP y proyector de visión: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
