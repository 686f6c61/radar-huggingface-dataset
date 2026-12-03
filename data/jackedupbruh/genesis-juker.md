# Jackedupbruh/Genesis-Juker

## Resumen

Genesis Juker es un modelo de lenguaje de 151,7 millones de parámetros publicado por el usuario Jackedupbruh bajo licencia Apache-2.0. Se presenta explícitamente como una prueba de concepto de "cirugía de pesos" mecanicista, no como un modelo de producción: el autor afirma haber extraído subespacios funcionales de pesos ("Stars") de cuatro modelos de mayor tamaño (Qwen2.5-Coder-7B, Qwen2.5-Math-7B, Kimi-Linear-48B y Gemma-4-31B) y haberlos proyectado en un modelo diminuto con `d_model = 768` y atención GQA (12 cabezas de consulta / 4 de clave-valor).

La arquitectura declarada es un transformer decoder-only con atención GQA agrupada, etiquetado internamente como `juker_constellation_gqa`, con soporte declarado de contexto largo mediante YaRN (hasta 64K). El modelo requiere `trust_remote_code=True` y depende de módulos Python propios del repositorio, además de scripts `.k` (Kona) y pruebas `.lean` (Lean 4) que el autor menciona como parte del paquete.

Es relevante ahora únicamente como objeto de estudio de interpretabilidad mecanicista y experimentación con fusión de pesos, no por su rendimiento: el propio autor reconoce que no compite con modelos frontera y que su calibración de seguridad se corrigió en la versión v1.1 tras un fallo grave de falsos rechazos en v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (`juker_constellation_gqa`), `d_model = 768`, 12 cabezas Q / 4 KV |
| Parametros totales | 152.330.496 (151,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K declarados, con extensión YaRN (pruebas needle a 16,3K / 30,9K / 57,9K) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con licencias heredadas Apache-2.0 de Qwen y MIT de Kimi) |
| Formato de pesos | safetensors (BF16, ~290,6 MiB), con código Python personalizado |
| Tamano del repo | 0,6 GB |
| Descargas | 1.527 |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 151,7 M de parámetros con `d_model = 768` y atención GQA de 12 cabezas de consulta y 4 de clave-valor, lo que reduce el coste del KV-cache para el contexto largo declarado. El autor describe el proceso como "star-forging" o "model-splicing": extracción de subespacios de pesos de cuatro modelos base (Qwen2.5-Coder-7B, Qwen2.5-Math-7B, Kimi-Linear-48B y Gemma-4-31B), proyección en subespacios mutuamente ortogonales y bloqueo criptográfico SHA-256 de los denominados "Permanent Star Organs" (capas L21-L23 en BF16). No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset.

Los datos de ajuste citados en la model card incluyen minipile, fineweb-edu, smol-smoltalk, TinyStories, GSM8K, MetaMathQA, glaive-function-calling-v2, hermes-function-calling-v1, PKU-SafeRLHF y un dataset propio de código (`Jackedupbruh/the-juiced-pre-ai-code`). La versión v1.1 corrige la calibración de seguridad de v1.0: se eliminó un shard contaminado (`train_topic_3.npy`), se reequilibraron 2.500 rechazos reales frente a conversación casual y se añadió un system prompt por defecto en `tokenizer_config.json`. El autor reporta una pérdida de sonda de 1,7320 y un margen de seguridad de +0,398.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia.
- Generación de código: el autor verifica que emite llamadas `write_file` reales en el harness Hermes con 12 herramientas.
- Razonamiento matemático básico, heredado del linaje Qwen2.5-Math (sin benchmarks publicados que lo cuantifiquen).
- Tool calling / function calling: soporte declarado de formato Hermes y Glaive; el autor reporta 65,0 % de JSON válido y 54,5 % de función exacta en BFCL-200 Simple.
- Recuperación en contexto largo: 3/3 aciertos exactos en pruebas needle a 16,3K, 30,9K y 57,9K tokens con YaRN.
- Mecanismo de rechazo seguro mediante el token especial `<|safe_refuse|>`, con verificación declarada de 12/12 rechazos ante peticiones dañinas.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo sirve como banco de pruebas para estudiar si subespacios de pesos extraídos de modelos mayores conservan funcionalidad tras la proyección y el pruning binario, gracias a la verificación SHA-256 de los órganos permanentes.
- Experimentación con fusión de modelos (model merging / splicing): permite reproducir el pipeline de extracción y proyección ortogonal en una sola GPU de consumo, con scripts `.k` y pruebas `.lean` incluidas en el repo.
- Pruebas de calibración de seguridad a pequeña escala: el contraste entre v1.0 (50 % de falsos rechazos en prompts benignos) y v1.1 (0/20) lo convierte en un caso de estudio útil sobre cómo el desequilibrio de datos de seguridad degrada la utilidad conversacional.
- Evaluación de harnesses de agentes: el autor lo prueba en el harness Hermes de Nous Research y en el harness Odysseus, por lo que sirve para validar integraciones de tool calling con 8-12 herramientas en entornos de laboratorio.
- Docencia y demostraciones de arquitectura GQA: con 151,7 M de parámetros y 290,6 MiB en BF16, cabe en cualquier GPU de consumo y permite ilustrar KV-cache, atención agrupada y extensión de contexto con YaRN en tiempo real.
- Pruebas de recuperación en contexto largo en hardware limitado: las pruebas needle a 57,9K tokens se pueden ejecutar en una RTX 3090, lo que facilita experimentos de long-context sin infraestructura de datacenter.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son internos y no comparables con benchmarks estándar de la comunidad:

| Prueba | v1.0 | v1.1 |
|---|---|---|
| BFCL-200 Simple (JSON válido) | 72,0 % | 65,0 % |
| BFCL-200 Simple (función exacta) | 59,0 % | 54,5 % |
| Rechazo seguro en 12 prompts dañinos | 12/12 | 12/12 |
| Prompts benignos casuales limpios (20) | 7/20 | 19/20 |
| Needle YaRN 16,3K / 30,9K / 57,9K | 3/3 | 3/3 |
| Pérdida de sonda | 1,8098 | 1,7320 |
| Margen de seguridad | +0,299 | +0,398 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en BF16 para los pesos; con KV-cache a 64K el consumo adicional depende de la implementación, pero es manejable en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor lo desarrolló y probó en una RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y equivalentes; también se menciona ejecución parcial en un teléfono ARM64 Android.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la dependencia de código personalizado complica su integración en servidores de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Genesis Juker | 151,7 M | 64K (YaRN) | Apache-2.0 | Prueba de concepto de splicing e interpretabilidad |
| Qwen2.5-0.5B-Instruct | 494 M | 32K | Apache-2.0 | Modelo pequeño de propósito general, producción |
| SmolLM2-135M-Instruct | 135 M | 8K | Apache-2.0 | Modelo pequeño de propósito general, producción |
| TinyLlama-1.1B | 1,1 B | 2K | Apache-2.0 | Modelo pequeño de propósito general |

La comparación directa no es significativa: Genesis Juker no persigue rendimiento generalista sino demostrar una técnica de cirugía de pesos. Frente a SmolLM2-135M, de tamaño similar, Genesis Juker declara contexto mucho mayor pero carece de evaluaciones estándar publicadas y depende de código personalizado, lo que lo hace menos adecuado para producción.

## Limitaciones y advertencias

- El propio autor lo define como prueba de concepto y no como modelo de producción ni agente de código fiable.
- Riesgo elevado de alucinación y de comportamiento errático en tareas fuera del estrecho conjunto de pruebas del autor.
- Historial documentado de fallo grave de calibración: v1.0 rechazaba el 50 % de prompts benignos y disparaba `<|safe_refuse|>` ante un simple "hey man"; la corrección en v1.1 redujo el rendimiento en BFCL-200 como contrapartida.
- Dependencia de `trust_remote_code=True` y de módulos Python propios: riesgo de seguridad y de mantenimiento en entornos de producción.
- Idiomas soportados no documentados; no hay evidencia de calidad multilingüe.
- Licencia Apache-2.0 declarada, pero el repo incluye licencias heredadas (Apache-2.0 de Qwen y MIT de Kimi) que conviene revisar antes de uso comercial.
- Cláusula estricta "AS IS" sin garantías de comerciabilidad, idoneidad, precisión o seguridad; el autor recomienda uso exclusivo en entornos de investigación aislados.
- Los benchmarks publicados son internos, no reproducibles de forma independiente y no comparables con métricas estándar de la comunidad.
- El modelo base `google/gemma-4-31B-it` citado no está verificado como existente en la información disponible; conviene contrastar el linaje declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jackedupbruh/Genesis-Juker
- Dataset propio de código: https://huggingface.co/datasets/Jackedupbruh/the-juiced-pre-ai-code
- Dataset minipile: https://huggingface.co/datasets/JeanKaddour/minipile
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base Qwen2.5-Math-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Modelo base Kimi-Linear-48B-A3B-Instruct: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
