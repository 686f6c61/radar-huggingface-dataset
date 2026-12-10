# ldd19/Qwen4-35B-A3B-W4A16-RTN

## Resumen

Qwen4-35B-A3B-W4A16-RTN es una cuantización no oficial en int4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ldd19. El objetivo declarado es permitir ejecutar un modelo MoE de gran tamaño en dos GPU Ampere de 20 GB (por ejemplo, 2x RTX 3080) usando los kernels Marlin int4 para MoE de vLLM y SGLang. No está hecha ni respaldada por Qwen; es un trabajo de terceros derivado del checkpoint BF16 original.

La cuantización afecta únicamente a los expertos enrutados de las 40 capas del decodificador (proyecciones gate, up y down de cada experto), en esquema int4 simétrico con grupo de tamaño 128 y sin punto cero, mientras que las activaciones permanecen en BF16. El resto de componentes (embeddings, lm_head, router, expertos compartidos, atención, Gated DeltaNet, torre de visión y capa MTP) se mantiene bit a bit igual que en el checkpoint BF16.

El modelo base es un MoE multimodal con pipeline image-text-to-text, licencia Apache 2.0 y 56.823.261.843 parámetros totales según los safetensors. El repo ocupa 65,8 GB, de los cuales 38 GB corresponden a una tabla n-gram (PLE) en BF16 que ambos motores de inferencia mantienen en memoria de host fijada, no en la GPU. Su relevancia práctica es que permite servir un MoE multimodal de este tamaño en hardware consumer de gama alta con dos GPU de 20 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet, torre de vision y capa MTP (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B activos, no confirmado en la informacion) |
| Longitud de contexto | 32K en la configuracion de referencia; hasta 262.144 tokens con `--max-model-len 262144` en vLLM |
| Tipos de cuantizacion | int4 W4A16 (pesos int4 simetricos, grupo 128, sin punto cero; activaciones BF16); formato compressed-tensors pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decodificador, atención con componente Gated DeltaNet, expertos compartidos y una torre de visión que habilita el pipeline image-text-to-text. Incluye además una capa MTP (multi-token prediction) usada para decodificación especulativa. La cuantización de esta ficha no modifica la arquitectura: solo sustituye los pesos de los expertos enrutados por versiones int4.

El proceso de cuantización es round-to-nearest (RTN) con búsqueda de recorte por grupo (ratios de escala de 1,0 a 0,8), sin datos de calibración y sin GPTQ ni AWQ. El error cuadrático relativo medio sobre los pesos de los expertos es de 1,17e-2. Todo lo demás se copia bit a bit del checkpoint BF16 en la revisión `c06f0c19`, incluida la tabla n-gram (PLE) de 38 GB, embeddings, lm_head, router, expertos compartidos, atención, Gated DeltaNet, torre de visión y capa MTP. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text; evaluación con ChartQA y MVBench en la model card).
- Razonamiento matemático: evaluado en GSM8K con 5-shot.
- Decodificación especulativa mediante la capa MTP incluida (un token draft, longitud de aceptación de 1,69 a 1,76).
- Contexto largo: recuperación de agujas en prompts de 8K a 250K y preguntas sobre documentos reales de 52K y 93K tokens.
- Modo thinking: la model card menciona evaluación con thinking off, lo que implica que el modelo base soporta etiquetas think.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en hardware consumer de gama alta: servir el modelo en 2x RTX 3080 de 20 GB con tensor parallel 2 y los kernels Marlin int4 de vLLM o SGLang, evitando el coste de GPU de datacenter.
- Procesamiento de documentos largos: con `--max-model-len 262144` en vLLM, el modelo recupera información en prompts de hasta 250K tokens y responde preguntas sobre documentos reales de 52K y 93K, adecuado para análisis de contratos, informes o expedientes.
- Análisis de gráficos e imágenes: la torre de visión y los resultados en ChartQA (0,798-0,825 de precisión relajada) lo hacen útil para extracción de datos de gráficos y tablas en pipelines de documentación técnica.
- Comprensión de vídeo: los resultados en MVBench (0,710-0,713 en esta cuantización) permiten tareas de descripción y respuesta a preguntas sobre clips de hasta 20 s a 2 fps.
- Razonamiento matemático en producción: GSM8K con 0,869-0,875 en modo estricto 5-shot lo sitúa como opción para resolución de problemas aritméticos y verificación de cálculos en flujos automatizados.
- Servicio multi-usuario con throughput moderado: 704-747 tok/s de salida con 16 usuarios concurrentes en vLLM y 911 tok/s con 64 usuarios, suficiente para un asistente interno o una API de equipo pequeño.
- Prototipado de agentes con contexto largo: la ventana de 32K por defecto y el soporte de decodificación especulativa MTP (154,4 tok/s con un usuario en vLLM) facilitan iteraciones rápidas en entornos de investigación con presupuesto de hardware limitado.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando esta cuantización W4A16 con RadixArk/Qwen4-35B-A3B-NVFP4 en 2x RTX 3080 20 GB, tensor parallel 2, contexto 32K:

| Metrica | vLLM NVFP4 | vLLM W4A16 | SGLang NVFP4 | SGLang W4A16 |
|---|---|---|---|---|
| Pesos por GPU | 11,6 GiB | 10,9 GiB | 12,2 GiB | 11,8 GiB |
| KV cache (tokens) | 214.481 | 268.101 | 200.704 | 246.528 |
| tok/s salida, 1 usuario | 108 | 110 | 93,9 | 95,3 |
| tok/s salida, 4 usuarios | 321 | 332 | 284,4 | 287,7 |
| tok/s salida, 16 usuarios | 678 | 704-747 | 633,6 | 640,3 |
| tok/s salida, 64 usuarios | 812 | 911 | 1.019,1 | 1.037,8 |
| TTFT, prompt 8K | 1,94 s | 1,92 s | 1,97 s | 1,97 s |
| tok/s con MTP, 1 usuario | 152,7 | 154,4 | 128,3 | 128,0 |
| tok/s con MTP, 16 usuarios | 719,8 | 734,3 | 645,3 | 655,2 |
| GSM8K (1.319 preguntas, 5-shot, estricto) | 0,886 | 0,869 | 0,863 | 0,875 |
| ChartQA (200 items) | 0,825 | 0,825 | 0,830 | 0,798 |
| MVBench (200 items, media de 2 ejecuciones) | 0,662 | 0,713 | 0,680 | 0,710 |

Notas de la model card: la diferencia frente a NVFP4 está dentro del ruido en GSM8K (-0,017 ± 0,010 en vLLM, +0,012 ± 0,010 en SGLang), es superior en MVBench (+0,05 ± 0,022 en vLLM, +0,030 ± 0,022 en SGLang) e inferior en ChartQA con SGLang (-0,033 ± 0,018). No hay referencia BF16 que quepa en estas GPU, por lo que no se puede medir la cercanía al modelo original. En contexto largo con vLLM, se encontraron las 45 agujas en prompts de 8K a 250K, con TTFT de 28,6 s a 127K y 58,4 s a 250K.

## Requisitos de hardware

- VRAM estimada: 10,9 GiB de pesos por GPU en vLLM y 11,8 GiB en SGLang con tensor parallel 2; la tabla n-gram de 38 GB se mantiene en memoria de host fijada, no en VRAM.
- GPU recomendadas: 2x RTX 3080 de 20 GB (SM86) es la configuración de referencia; cualquier par de GPU Ampere de 20 GB con soporte de kernels Marlin int4 para MoE.
- GPU consumer: sí, cabe en 2x RTX 3080 20 GB; no se documenta funcionamiento en una sola GPU consumer.
- Opciones de despliegue: vLLM (PR #71659, aún no en release; probado con el commit `dae9b505`) y SGLang (build de desarrollo con PRs #55182, #54686, #54445 y #46336).
- Latencia y throughput: TTFT de 1,92 s con prompt de 8K en vLLM; 110 tok/s de salida con un usuario y 911 tok/s con 64 usuarios en vLLM; 154,4 tok/s con MTP y un usuario. Con MTP la concurrencia se limita a 32; para 64 usuarios hay que servir sin MTP. La capa MTP añade 0,85 GiB por GPU en vLLM y 1,72 GB en SGLang.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MVBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ldd19/Qwen4-35B-A3B-W4A16-RTN (esta ficha) | 56,8B totales | 32K (hasta 262K en vLLM) | 0,869-0,875 | 0,710-0,713 | Apache 2.0 | Hugging Face, 265 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo modelo base | 32K en la comparativa | 0,863-0,886 | 0,662-0,680 | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 original) | 56,8B totales | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa con NVFP4 muestra un rendimiento en precisión equivalente dentro del ruido en GSM8K, superior en MVBench e inferior en ChartQA con SGLang, con mayor KV cache disponible (268.101 frente a 214.481 tokens en vLLM) y throughput ligeramente superior en la mayoría de regímenes de concurrencia. No se dispone de datos de benchmarks del checkpoint BF16 original en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no está hecha ni respaldada por Qwen; para producción conviene validar el comportamiento frente al modelo original.
- Sin referencia BF16 en el hardware de prueba: no se puede cuantificar la degradación real respecto al checkpoint original.
- Solo se cuantizan los expertos enrutados; el resto de pesos permanece en BF16, lo que mantiene el consumo de VRAM y el tamaño del repo elevados (65,8 GB, con 38 GB de tabla n-gram en memoria de host).
- Requiere versiones de desarrollo de vLLM y SGLang con PRs no fusionadas; la estabilidad y el soporte a largo plazo no están garantizados.
- Con MTP la concurrencia se limita a 32 usuarios; además, la actualización de pesos MTP de Qwen del 2026-12-07 (commit e45bb95) no está incluida en este checkpoint.
- El rendimiento en ChartQA con SGLang es inferior al de NVFP4 (-0,033 ± 0,018); conviene evaluar la tarea concreta antes de elegir motor.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada; se heredan los del modelo base.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de terceros conviene revisar los términos del modelo base y citar adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ldd19/Qwen4-35B-A3B-W4A16-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de comparación NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- PR de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
- PR de soporte Qwen4 en SGLang: https://github.com/sgl-project/sglang/pull/55182
- PR de atención sparse en decode para SM8x en SGLang: https://github.com/sgl-project/sglang/pull/54686
- PR de imagen y vídeo en GPU de 20 GB en SGLang: https://github.com/sgl-project/sglang/pull/54445
- PR de capas compressed-tensors en SGLang: https://github.com/sgl-project/sglang/pull/46336
