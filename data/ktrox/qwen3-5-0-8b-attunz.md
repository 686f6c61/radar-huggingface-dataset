# KTrox/qwen3.5-0.8B-attunz

## Resumen

Qwen3.5-0.8B Attunz es un modelo de texto ultrafino (menos de 1 GB) derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario KTrox en Hugging Face. Está especializado en una única tarea: el post-procesado y enriquecimiento de texto dictado (dictation text-enhancement) para la aplicación Attunz. No es un modelo de propósito general, sino un ajuste fino con LoRA orientado a un contrato de prompt concreto y a un caso de uso muy delimitado sobre Apple Silicon.

El modelo parte del checkpoint base Qwen3.5-0.8B (licencia Apache-2.0), al que se le han eliminado los 153 tensores del `vision_tower` y se han remapeado los pesos al espacio `qwen3_5_text`. Sobre esa base se aplicó un SFT con LoRA internalizado en el prompt (r=16, 24 capas, lr=1e-4, 400 pasos) usando 2.310 ejemplos sintéticos de dictado sin datos personales. El resultado se fusionó de forma selectiva en precisión mixta 4/8 bits (84 de 186 módulos LoRA promovidos a 8 bits) para evitar la degradación típica de la recuantización a 4 bits.

Su relevancia es acotada pero clara: demuestra un patrón de despliegue local en Apple Silicon con MLX, con un peso de 539.998.998 bytes, un consumo de memoria activa en torno a 515 MB y velocidades de decodificación de 422–453 tok/s en el benchmark del autor. Es, por tanto, un ejemplo de modelo de bolsillo para una función concreta dentro de una app, no una alternativa a modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (espacio `qwen3_5_text`, sin vision tower) |
| Parametros totales | no disponible (el autor no publica el recuento; el tag indica 0.8B en el nombre, sin verificar) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fusion selectiva 4/8 bits (84 de 186 modulos LoRA en 8 bits); pesos en 4 bits mayoritarios |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, `model.safetensors` de 539.998.998 B) |

## Arquitectura y entrenamiento

El modelo es un transformer de texto derivado de Qwen3.5-0.8B. El autor eliminó los 153 tensores `vision_tower.*` del checkpoint original y remapeó los pesos al esquema `qwen3_5_text`, conservando la compatibilidad nativa con `mlx-swift-lm`. Sobre esa base se aplicó un ajuste fino supervisado con LoRA internalizado en el prompt: rango 16, aplicado a las 24 capas, learning rate 1e-4 y 400 pasos. El conjunto de entrenamiento son 2.310 ejemplos sintéticos públicos de dictado, limpios y sin datos personales, con cero fugas de contaminación según el autor.

La innovación técnica principal está en la fusión: en lugar de fusionar todos los adaptadores LoRA en 4 bits (lo que degradaría la calidad por recuantización), el autor promovió selectivamente 84 de los 186 módulos a 8 bits y mantuvo el resto en 4 bits, generando un único `model.safetensors` de aproximadamente 540 MB. El modelo espera el formato Attunz Compact Prompt (unos 200–550 tokens frente a los 3.871 del envelope de sistema completo), lo que reduce el coste de prefill y mantiene la latencia baja. No se documenta RLHF ni DPO; el ajuste es SFT puro sobre una tarea de reescritura y limpieza de dictado.

## Capacidades

- Reescritura y limpieza de texto dictado: corrección de puntuación, muletillas y formato a partir de transcripciones ASR.
- Aplicación de instrucciones compactas embebidas en el prompt (contrato Attunz Compact Prompt).
- Manejo de contexto hostil: el autor reporta un 94,4% en la métrica `hostile_context` del benchmark propio.
- Generación de texto breve de dominio restringido; no está entrenado para razonamiento abierto ni código.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Sin modo thinking, visión ni audio (el vision tower fue eliminado explícitamente).

## Casos de uso

- Dictado en aplicaciones de notas en macOS/iOS: el modelo recibe la transcripción ASR y devuelve el texto limpio con puntuación y formato, con latencia mediana de 71 ms en el benchmark del autor.
- Corrección de puntuación y muletillas en tiempo real: al decodificar a 422–453 tok/s y consumir unos 515 MB de memoria activa, puede ejecutarse en paralelo a la captura de audio sin bloquear la interfaz.
- Post-procesado de subtítulos y transcripciones de reuniones: el contrato de prompt compacto (200–550 tokens) permite encadenar muchos segmentos con bajo coste de prefill.
- Enrutado local en cascada: el autor documenta un `Sub1GBCascadeRouter` que resuelve localmente entre el 61,6% y el 68,5% de las peticiones antes de escalar a la nube, reduciendo coste y latencia.
- Asistente de escritura por voz en apps de terceros: al ser Apache-2.0 y pesar menos de 1 GB, puede empaquetarse dentro de una app distribuible sin fricción de licencia.
- Pruebas de concepto de modelos ultra pequeños en Apple Silicon: sirve como referencia de cuantización mixta 4/8 bits y de integración con MLX Swift para equipos que evalúen despliegue on-device.
- Filtrado y normalización de texto antes de un modelo mayor: puede actuar como preprocesador barato que limpia la entrada y reduce tokens enviados a un modelo en la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (benchmark propio `Gemini 4 Neon XHigh`, 549 casos). No son comparables con MMLU, HumanEval o GSM8K.

| Metrica | Resultado |
|---|---|
| Primary Weighted (standalone, 549 casos) | 66,96 |
| Primary Weighted base recortado | 38,36 (+28,60 de mejora) |
| hostile_context | 94,4% |
| Latencia mediana (standalone) | 71 ms |
| Memoria activa tras MLX (`afterMlxActiveMB`) | 514,96–515,03 MB |
| RSS maximo (`rssAfterMaxMB`) | 719–721 MB |
| Decodificacion (`decodeAvgTps`) | 422,88–453,35 tok/s |
| Pico Metal con prompt compacto (259 tok) | 812,60 MB |
| Cascada, regla `pre_only >= 65%` | 68,5% local, Primary Weighted 80,13, med 79 ms |
| Cascada, regla larga (`hasSelected || hasCaret || hints >= 1 || inputChars >= 500`) | 61,6% local, Primary Weighted 81,04, long_dictation 66,7%, med 101 ms |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 515 MB de memoria activa y 719–721 MB de RSS máximo en el benchmark del autor; pico Metal de 812,60 MB con prompt compacto de 259 tokens.
- Plataforma objetivo: Apple Silicon con MLX (librería `mlx`, integración `mlx-swift-lm`). No se documenta soporte para CUDA.
- GPU recomendadas: cualquier chip Apple Silicon con al menos 1 GB disponible para el proceso; no se especifican modelos concretos de Mac.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX y MLX Swift. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 71 ms por caso standalone y 422–453 tok/s de decodificación según el autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar para este modelo ni de alternativas directamente comparables en la informacion proporcionada. Como referencia cualitativa, se puede situar frente a su base y frente a otros ajustes ligeros, pero sin cifras verificables.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B Attunz | no disponible (nombre indica 0.8B) | no disponible | SFT LoRA para dictado, MLX 4/8 bits | Apache-2.0 | Hugging Face (KTrox) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B aprox. | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| Alternativas de dictado ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado solo para enriquecimiento de dictado con el contrato Attunz Compact Prompt; su comportamiento fuera de ese formato no está garantizado.
- Sin datos de benchmarks estandar: no hay MMLU, HumanEval ni GSM8K, por lo que no se puede comparar con modelos generalistas.
- Idiomas no declarados: no se especifica qué lenguas soporta el ajuste fino.
- Riesgo de alucinación en entradas fuera de distribución, especialmente con dictados largos o con contexto hostil; el propio autor reporta un 66,7% en `long_dictation` dentro de la cascada.
- Dependencia de plataforma: diseñado para MLX y Apple Silicon; no hay evidencia de funcionamiento en CUDA ni en otros runtimes.
- Recuento de parámetros sin verificar: el tag indica 0.8B, pero el autor no publica el número exacto; no debe inferirse VRAM a partir de él.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos sintéticos deben revisarse por separado si se redistribuye.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.
- El benchmark reportado es propio del autor y no ha sido replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/qwen3.5-0.8B-attunz
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Integración MLX Swift: https://github.com/ml-explore/mlx-swift
- Paper de LoRA: https://arxiv.org/abs/2106.09685
