# flitailabs/flitai-one-1.7b-turbo-fp8

## Resumen

Flitai One 1.7B-Turbo (FP8) es un modelo de decisión de un solo paso ("System-1") desarrollado por Flitai Labs, destilado del modelo MoE Flitai One 30B-A3B. Su propósito no es generar texto conversacional largo, sino emitir una única decisión con distribución de probabilidad calibrada: clasificación multietiqueta, guardarraíles de seguridad, enrutamiento de intenciones o predicados de negocio. Está construido sobre una base Qwen3 de aproximadamente 2.030 millones de parámetros y se distribuye en formato FP8 E4M3 con cuantización por bloques de 128×128.

La propuesta técnica es sustituir la generación autorregresiva de varios tokens (con su coste y fragilidad de formato JSON) por una única pasada hacia delante que evalúa `max_tokens=1` y extrae probabilidades normalizadas directamente de los logits de opciones candidatas (A–Z, 0–9 o 是/否). Esto reduce la latencia a 3,9–5,2 ms por petición en batching sobre una RTX 4090 y el consumo a unos 2,3 GiB de VRAM, lo que lo hace apto como router de primera línea en pasarelas de IA y pipelines de agentes.

El modelo está pensado para emparejarse en cascada con el modelo insignia Flitai One 30B-A3B (FP8): el 1.7B resuelve el caso rápido y solo se escala al 30B cuando la confianza es baja. Soporta únicamente chino e inglés, se publica bajo licencia Apache 2.0 y su contexto declarado es de 40K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3, con cuantización por bloques FP8 E4M3 (128×128) |
| Parámetros totales | 2.031.739.904 (≈2,03B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantización | FP8 E4M3 por bloques (128×128); existen variantes GGUF (Q8_0, Q4_K_M) y MLX 8-bit en repos separados |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); variantes GGUF y MLX en repos independientes |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer densa de tipo Qwen3 con aproximadamente 2,03 mil millones de parámetros, cuantizada en FP8 E4M3 con escalado por bloques de 128×128, lo que permite ejecución nativa en vLLM y SGLang sobre GPUs CUDA. Su entrenamiento se basa en destilación de conocimiento desde el modelo MoE Flitai One 30B-A3B (30,5B totales, 3,3B activos) mediante destilación Soft-KL con control de corrección ("correctness-gated") y temperatura T=1,5, sobre un conjunto de 18.957 muestras multitarea de decisión, desidentificadas y comercialmente limpias.

La innovación principal no está en el entrenamiento sino en el modo de inferencia: el modelo está optimizado para producir una distribución calibrada sobre tokens candidatos en una sola pasada, sin generar cadenas de razonamiento. La model card lo describe como motor de decisión "System-1" con cuatro primitivas unificadas: clasificación multiclase y binaria (`choice`), guardarraíl de seguridad de contenido (`predicate`/`noul` en modo safety) y predicados de negocio generales (`predicate`/`noul` en modo general). No se detalla en la información disponible la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Clasificación multietiqueta y binaria en una sola pasada, con probabilidades calibradas extraídas de los logits de opciones candidatas (A–Z, 0–9, 是/否).
- Guardarraíles de seguridad de contenido bilingüe (chino/inglés) con baja tasa de falsos positivos en contenido benigno.
- Enrutamiento de intenciones y atribución de sesión en pasarelas de IA.
- Puntuación de dificultad de consultas para decidir escalado a modelos mayores.
- Evaluación de predicados de negocio arbitrarios del tipo sí/no (cumplimiento, routing condicional).
- Modo de decisión sin coste de tokens de cadena de razonamiento (sin etiquetas think).
- Soporte de clasificación zero-shot sobre categorías definidas en el prompt.
- Capacidad multilingüe limitada a chino e inglés.
- Integración con vLLM y SGLang; también disponible en GGUF (llama.cpp/Ollama) y MLX.

## Casos de uso

- Guardarraíl de entrada en pasarelas de IA: el modelo evalúa cada prompt entrante en una sola pasada (unos 4–5 ms en RTX 4090) y devuelve una probabilidad calibrada de riesgo, lo que permite bloquear contenido antes de invocar el modelo generativo principal.
- Enrutamiento de intenciones en asistentes conversacionales: clasifica la consulta del usuario en categorías predefinidas (soporte, ventas, facturación) con distribución de probabilidad, evitando el coste de una generación completa para decidir el flujo.
- Router de cascada hacia el modelo insignia: al puntuar la dificultad de la consulta, decide si responder con el propio 1.7B o escalar a Flitai One 30B-A3B, reduciendo el coste medio por petición.
- Moderación de contenido en plataformas UGC: el modo `predicate`/`noul` en modo safety evalúa comentarios y publicaciones con baja tasa de falsos positivos sobre contenido benigno, apto para pre-filtrado a gran volumen.
- Clasificación de tickets y correo entrante: asignación de etiquetas de tema o sentimiento con probabilidades calibradas (ECE entre 0,07 y 0,14 en los benchmarks declarados), útil para triaje automático.
- Verificación de predicados de cumplimiento: comprobaciones booleanas del tipo "¿cumple esta solicitud la política X?" integradas en pipelines de CI/CD o sistemas de compliance, con salida determinista de una sola etiqueta.
- Despliegue en edge o portátil: la variante GGUF (1,2–2,0 GB) permite ejecutar el router en CPU, Metal o GPU de consumo sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre subconjuntos de 200 muestras:

| Tarea | Dataset | Accuracy (%) | ECE |
|---|---|---|---|
| Clasificación de sentimiento zero-shot | SST-2 (validation, 200 muestras) | 90,5 | 0,0713 |
| Clasificación de tema zero-shot | AG News (test, 200 muestras) | 80,5 | 0,12 |
| Inferencia de lenguaje natural zero-shot | MNLI (validation_matched, 200 muestras) | 72,0 | 0,0966 |
| QA booleana zero-shot | BoolQ (validation, 200 muestras) | 78,5 | 0,1408 |

El autor declara además una latencia de 3,9–5,2 ms por petición en batching sobre una única RTX 4090 y un consumo de aproximadamente 2,3 GiB de VRAM. No se han publicado en la información disponible resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GiB en FP8 (2,5 GB en disco); la variante GGUF ocupa entre 1,2 y 2,0 GB según cuantización; la variante MLX 8-bit, 1,71 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte FP8 para vLLM/SGLang (RTX 4090, L40S, A100, H100). Cabe holgadamente en GPUs de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM; también en CPU vía llama.cpp/Ollama con la variante GGUF.
- Opciones de despliegue: vLLM y SGLang (CUDA, formato nativo FP8), llama.cpp/Ollama (GGUF), MLX (Apple Silicon), transformers.
- Latencia y throughput: 3,9–5,2 ms por petición en batching sobre RTX 4090 según el autor; no se especifica throughput en tokens por segundo porque el modelo emite un único token de decisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (FP8) | ≈2,03B denso | 40K | Decisión de un token, probabilidades calibradas | Apache 2.0 | Hugging Face (FP8, GGUF, MLX) |
| Flitai One 30B-A3B (FP8) | 30,5B totales / 3,3B activos (MoE) | 256K | Decisión zero-shot y escalado, misma familia | Apache 2.0 | Hugging Face (FP8, GGUF, MLX) |
| Qwen3 base de tamaño similar | ≈2B denso | No disponible en la información | Generación de texto conversacional | No disponible en la información | Hugging Face |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a modelos de clasificación dedicados (por ejemplo, encoders tipo DeBERTa) ni frente a routers especializados de otros fabricantes. La comparación más directa es interna a la familia Flitai One, donde el 1.7B actúa como primera línea y el 30B-A3B como escalado.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se declara soporte para castellano ni otras lenguas, por lo que su uso en producción en español no está validado.
- Los benchmarks proceden de subconjuntos de solo 200 muestras y están marcados como no verificados; la precisión real puede diferir y el margen de error estadístico es amplio.
- El modelo no es un generador conversacional: está diseñado para emitir una única decisión; usarlo para generación libre de texto produciría resultados pobres.
- Las probabilidades calibradas dependen de que las opciones candidatas se presenten en el formato esperado (A–Z, 0–9, 是/否); prompts fuera de ese esquema pueden degradar la calibración (ECE de hasta 0,14 en BoolQ).
- Riesgo de alucinación en la interpretación de predicados complejos: al no razonar paso a paso, puede fallar en consultas que requieran inferencia multi-paso.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor declara que el entrenamiento usó datos "comercialmente limpios", pero no se detalla la procedencia exacta del dataset de destilación.
- La versión FP8 requiere GPUs con soporte de esa precisión para funcionar de forma nativa; en hardware sin FP8 hay que recurrir a las variantes GGUF o MLX.
- El modelo tiene muy poca tracción pública (90 descargas, 0 likes en el momento de la consulta), lo que limita la validación independiente y el soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Modelo insignia de la familia: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante MLX del 1.7B: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante MLX del 30B: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante GGUF del 1.7B: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Variante GGUF del 30B: https://huggingface.co/flitailabs/flitai-one-30b-a3b-gguf
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
