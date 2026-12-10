# flitailabs/flitai-one-1.7b-turbo-fp8

## Resumen

Flitai One 1.7B-Turbo (FP8) es un modelo de decisión de un solo paso (single-pass, "system-one") desarrollado por flitailabs. No es un modelo conversacional al uso: su función es producir una única distribución de probabilidad calibrada sobre un conjunto cerrado de opciones (letras A–Z, dígitos 0–9 o 是/否) en un solo forward pass, sin generar cadenas de razonamiento. Está pensado para tareas de enrutamiento de intención, moderación de contenido, clasificación y puntuación de dificultad dentro de pasarelas de IA y pipelines de agentes.

El modelo deriva de la familia Flitai One y se ha destilado desde el modelo insignia Flitai One 30B-A3B mediante destilación Soft-KL con compuerta de corrección (T=1.5) sobre 18.957 muestras multitarea de decisión, comercialmente limpias y anonimizadas. La arquitectura base es Qwen3 (transformer denso), con 2.031.739.904 parámetros totales y cuantización blockwise FP8 E4M3 de 128×128.

Su relevancia práctica está en el coste: ocupa aproximadamente 2,3 GiB de VRAM en FP8, atiende peticiones en 3,9–5,2 ms en lote sobre una RTX 4090 y admite 40K tokens de contexto, lo que permite usarlo como router de alta frecuencia o guardrail de baja latencia emparejado con el modelo grande en una cascada de dos niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantizacion | FP8 E4M3 blockwise (128×128); existen variantes GGUF (Q8_0, Q4_K_M) y MLX 8-bit en otros repos de la familia |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); GGUF y MLX disponibles en repos separados |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,7B parámetros con arquitectura Qwen3, cuantizado en FP8 E4M3 con escalado blockwise de 128×128. No es un modelo MoE: los 2.031.739.904 parámetros se activan en cada forward pass. La innovación principal no está en el backbone sino en el modo de uso: el modelo está entrenado para evaluar `max_tokens=1` y exponer directamente las probabilidades normalizadas de los logits de las opciones candidatas, de modo que la decisión se obtiene en un único paso sin decodificación autorregresiva.

El entrenamiento se basa en destilación Soft-KL con compuerta de corrección (T=1.5) desde Flitai One 30B-A3B sobre 18.957 muestras de decisión multitarea, comercialmente limpias y anonimizadas. Esta destilación busca transferir la distribución de probabilidad calibrada del modelo grande al pequeño, preservando la capacidad de producir decisiones con confianza utilizable (métricas ECE en los benchmarks). El modelo está optimizado para vLLM y SGLang sobre CUDA, y la familia incluye variantes para Apple Silicon (MLX) y CPU/Metal (llama.cpp/Ollama).

## Capacidades

- Clasificación multiclase y binaria (`choice`): enrutamiento de intención, análisis de sentimiento, clasificación de tema y atributos de sesión.
- Guardrail de seguridad de contenido (`predicate` / `noul`, modo safety): moderación bilingüe de riesgos con baja tasa de falsos positivos en contenido benigno.
- Predicados de negocio generales (`predicate` / `noul`, modo general): aserciones arbitrarias de sí/no para cumplimiento o enrutamiento.
- Puntuación ordinal de dificultad y calidad (`score`): puntuación esperada y probabilidades por nivel sobre 0..K-1.
- Salida de un solo token con distribución de probabilidad calibrada, sin sobrecoste de tokens de razonamiento.
- Soporte bilingüe chino-inglés.
- Compatible con despliegue en vLLM y SGLang; integrable en cascadas de dos niveles junto a Flitai One 30B-A3B (FP8).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Enrutamiento de intención en pasarelas de IA: el modelo evalúa en un solo paso qué opción de un conjunto cerrado corresponde a la consulta del usuario, con 40K de contexto para incluir historial de sesión y con latencias de 3,9–5,2 ms en lote, lo que lo hace adecuado para el camino rápido de un gateway.
- Moderación de contenido como guardrail: usando el modo safety de `predicate`, clasifica contenido riesgoso en chino e inglés con una tasa baja de falsos positivos sobre contenido benigno, antes de que la petición llegue al modelo generativo.
- Puntuación de dificultad de consultas: mediante `score`, asigna una puntuación ordinal 0..K-1 que permite decidir si una consulta se resuelve con el modelo pequeño o se escala al modelo insignia en una cascada de dos niveles.
- Clasificación de sentimiento y tema en producción: con el primitivo `choice`, resuelve tareas de clasificación zero-shot (sentimiento, tema) en un único forward pass, sustituyendo llamadas a modelos conversacionales que consumirían cientos de milisegundos.
- Predicados de cumplimiento y negocio: evalúa aserciones sí/no arbitrarias (por ejemplo, si un texto cumple una política interna) con probabilidad calibrada, útil para flujos de compliance automatizados.
- Router de borde o portátil: la variante GGUF de la familia (1,2–2,0 GB) permite desplegar el mismo comportamiento de decisión en CPU, Metal o portátiles, manteniendo coherencia con el despliegue en GPU.
- Cascada en una sola GPU de 48 GB: desplegar el 1.7B-Turbo (FP8, ~2,3 GiB) junto al 30B-A3B (FP8, ~29,9 GiB) permite resolver aproximadamente el 90% del tráfico de alta frecuencia en dominio con el modelo pequeño y escalar solo el resto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), sobre subconjuntos de 200 muestras:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificación de sentimiento zero-shot | SST-2 (validation, 200 muestras) | Accuracy | 90,5% |
| Clasificación de sentimiento zero-shot | SST-2 (validation, 200 muestras) | ECE | 0,0713 |
| Clasificación de tema zero-shot | AG News (test, 200 muestras) | Accuracy | 80,5% |
| Clasificación de tema zero-shot | AG News (test, 200 muestras) | ECE | 0,12 |
| Inferencia de lenguaje natural zero-shot | MNLI (validation_matched, 200 muestras) | Accuracy | 72,0% |
| Inferencia de lenguaje natural zero-shot | MNLI (validation_matched, 200 muestras) | ECE | 0,0966 |
| QA booleana zero-shot | BoolQ (validation, 200 muestras) | Accuracy | 78,5% |
| QA booleana zero-shot | BoolQ (validation, 200 muestras) | ECE | 0,1408 |

No se han publicado en la información disponible resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) ni comparativas con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,3 GiB en FP8 E4M3 (2,5 GB en disco).
- GPU recomendadas: NVIDIA CUDA con soporte de FP8, como RTX 4090, A100 o H100; el modelo está validado en vLLM y SGLang.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA moderna con FP8 (por ejemplo, RTX 4090); la familia ofrece además variantes MLX 8-bit (1,71 GiB) para Apple Silicon y GGUF (1,2–2,0 GB) para CPU/Metal/CUDA.
- Opciones de despliegue: vLLM, SGLang, llama.cpp y Ollama (estas dos últimas mediante la variante GGUF); MLX para Apple Silicon.
- Latencia y throughput: 3,9–5,2 ms por petición en lote sobre una RTX 4090, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / memoria | Licencia | Rol |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (FP8) | 2,03B | 40K | FP8 E4M3, ~2,3 GiB | Apache 2.0 | Router / guardrail de baja latencia |
| Flitai One 30B-A3B (FP8) | 30,5B totales / 3,3B activos (MoE) | 256K | FP8 E4M3, ~29,9 GiB | Apache 2.0 | Modelo insignia y escalado en cascada |
| Flitai One 1.7B-Turbo (MLX) | 2,03B | 40K | 8-bit MLX, 1,71 GiB | Apache 2.0 | Camino rápido en Apple Silicon |
| Flitai One 1.7B-Turbo (GGUF) | 2,03B | 40K | Q8_0 / Q4_K_M, 1,2–2,0 GB | Apache 2.0 | Router portátil en CPU/Metal/CUDA |

No se dispone en la información proporcionada de comparativas de rendimiento frente a modelos de decisión o clasificación de otros desarrolladores.

## Limitaciones y advertencias

- Modelo de decisión de un solo token: no está diseñado para generación de texto libre, razonamiento multi-paso ni conversación abierta; su salida es una distribución sobre opciones predefinidas.
- Idiomas limitados a chino e inglés; el rendimiento en otros idiomas no está documentado.
- Los benchmarks publicados usan subconjuntos de solo 200 muestras y están declarados por el autor sin verificación independiente; la incertidumbre estadística es alta.
- Riesgo de calibración degradada fuera del dominio de entrenamiento: las métricas ECE reportadas (0,0713–0,1408) indican cierta desviación entre confianza y acierto incluso en los datasets evaluados.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de las dependencias del backbone Qwen3.
- La cuantización FP8 requiere hardware NVIDIA con soporte; para otros entornos hay que usar las variantes GGUF o MLX de la familia.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en esos escenarios sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Modelo insignia: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante MLX 1.7B: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante MLX 30B: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
