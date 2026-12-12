# flitailabs/flitai-one-1.7b-turbo-mlx

## Resumen

Flitai One 1.7B-Turbo (MLX 8-bit) es un modelo de clasificación de texto y toma de decisiones de un solo paso (single-pass) desarrollado por Flitai Labs, diseñado específicamente para ejecutarse en Apple Silicon mediante el framework MLX. Se trata de la variante de baja latencia de la familia Flitai One, destilada a partir del modelo insignia Flitai One 30B-A3B sobre 18.957 muestras de decisión multitarea desidentificadas y comercialmente limpias. Su función no es la generación de texto libre, sino la evaluación de decisiones en un único forward pass mediante logits calibrados de un solo token.

El modelo aborda un problema concreto en arquitecturas de agentes y gateways de IA: la evaluación de seguridad de contenido, enrutamiento de intenciones, gradación de dificultad y predicados de negocio en cada turno de conversación. Frente a los LLM de chat con razonamiento en cadena o salidas JSON, que consumen entre 500 ms y 2 s o más por decisión, este modelo resuelve la misma tarea en aproximadamente 26,4 ms de mediana en un M4 Max para SST-2.

Con 1.720.574.976 parámetros y un peso de 1,71 GiB en memoria unificada, el modelo ocupa una ventana de contexto de 40K tokens y está disponible bajo licencia Apache 2.0. Su relevancia actual radica en la demanda creciente de inferencia privada en dispositivo para guardrails y routers en pipelines de agentes, donde la latencia y la residencia de datos sensibles son críticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3), MLX 8-bit |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantización | MLX 8-bit (repo principal); variantes FP8 E4M3 y GGUF Q8_0/Q4_K_M en otros repos de la familia |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF y FP8 en repos hermanos |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, adaptada y cuantizada a 8 bits para el framework MLX de Apple. Se trata de un transformer denso de 1,7B parámetros, no de una arquitectura MoE. La innovación principal no reside en la arquitectura sino en el paradigma de inferencia: el modelo emite un único token cuyo logit se calibra para producir probabilidades directamente utilizables como decisión, eliminando la necesidad de generación autoregresiva, razonamiento en cadena o formateo JSON.

El entrenamiento se realizó mediante destilación Soft-KL con compuerta de corrección (correctness-gated) a temperatura T=1.5, tomando como profesor al modelo Flitai One 30B-A3B sobre un corpus de 18.957 muestras multitarea de decisión, desidentificadas y comercialmente limpias. El modelo declara calibración mediante la métrica ECE de 0,0582 en SST-2, lo que indica que las probabilidades de salida son razonablemente fiables para umbrales de decisión en producción.

## Capacidades

- Clasificación multietiqueta y binaria (primitiva `choice`): enrutamiento de intenciones, análisis de sentimiento, clasificación temática y atributos de sesión.
- Guardrail de seguridad de contenido (primitiva `predicate` / `noul` en modo safety): moderación bilingüe de riesgos con 98,3 % de recall y 1,7 % de FPR en modo autónomo, y 0,0 % de FPR en cascada.
- Evaluación de predicados de negocio: verificación booleana de condiciones sobre texto de entrada.
- Gradación de dificultad: puntuación para decidir si una consulta requiere escalado a un modelo mayor.
- Enrutamiento y router de modelos: selección de la ruta de inferencia adecuada en un sistema multi-modelo.
- Soporte bilingüe chino-inglés.
- Inferencia de un solo paso con logits calibrados, sin overhead de razonamiento en cadena.
- Ejecución en proceso en cascada de doble vía con Flitai One 30B-A3B (MLX), con un total de ~19 GiB de memoria unificada.

## Casos de uso

- Guardrail de contenido en gateways de IA: el modelo evalúa cada turno de entrada con 98,3 % de recall y 1,7 % de FPR en 26,4 ms, permitiendo moderación en tiempo real sin añadir latencia perceptible a la conversación.
- Enrutamiento de intenciones en asistentes conversacionales: clasifica la consulta del usuario en una de las categorías de intención definidas y deriva al handler o modelo adecuado, aprovechando su ventana de 40K tokens para conversaciones con historial largo.
- Router de escalado en cascadas de modelos: puntúa la dificultad de cada consulta y decide si se responde con el modelo pequeño o se escala al flagship de 30B, reduciendo coste computacional en consultas simples.
- Moderación de contenido en plataformas comunitarias: clasificación bilingüe chino-inglés de publicaciones y comentarios para detectar riesgo, ejecutándose en dispositivo sin enviar datos de usuarios a servicios externos.
- Clasificación temática de noticias y documentos: etiquetado de artículos en categorías predefinidas, con 79,5 % de accuracy en AG News en modo zero-shot, adecuado para pipelines de ingesta y catalogación.
- Verificación de predicados de negocio en formularios y flujos: comprobación booleana de condiciones (por ejemplo, si un texto cumple una política interna) directamente sobre la entrada, sin generación de texto.
- Análisis de sentimiento en encuestas y reseñas: clasificación binaria o multietiqueta con probabilidades calibradas (ECE 0,0582), útil para umbrales de decisión ajustables y agregación estadística fiable.
- Inferencia privada en dispositivo para datos sensibles: al ejecutarse completamente offline en Apple Silicon, permite procesar prompts empresariales confidenciales sin salida a red.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | Accuracy (%) | 92,0 |
| Clasificación de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | ECE | 0,0582 |
| Clasificación temática zero-shot | AG News (subconjunto de 200 muestras, test) | Accuracy (%) | 79,5 |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200 muestras, validation_matched) | Accuracy (%) | 67,0 |
| QA booleana zero-shot | BoolQ (subconjunto de 200 muestras, validation) | Accuracy (%) | 79,5 |
| Clasificación de noticias en chino (15 clases) | TNews (subconjunto de 300 muestras, validation) | Accuracy (%) | 53,7 |
| Clasificación de noticias en chino (15 clases) | TNews (subconjunto de 300 muestras, validation) | Macro-F1 (%) | 53,9 |

Latencia declarada: 26,4 ms de mediana (p50) en Apple M4 Max para SST-2. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada: ~1,71 GiB en formato MLX 8-bit.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4, M5) mediante MLX.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Variantes alternativas: FP8 E4M3 para NVIDIA CUDA con vLLM/SGLang (~2,3 GiB); GGUF Q8_0/Q4_K_M para CPU/Metal/CUDA con llama.cpp u Ollama (1,2–2,0 GB).
- Despliegue: MLX (nativo), vLLM y SGLang (variante FP8), llama.cpp y Ollama (variante GGUF).
- Latencia: 26,4 ms p50 en M4 Max para SST-2 (dato del autor).
- Throughput: no disponible.
- Cascada: puede ejecutarse en proceso junto a Flitai One 30B-A3B (MLX) con ~19 GiB de memoria unificada total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (MLX 8-bit) | 1,72B | 40K | MLX 8-bit | Apache 2.0 | Decisión de un solo paso en Apple Silicon |
| Flitai One 1.7B-Turbo (FP8) | 1,72B | 40K | FP8 E4M3 | Apache 2.0 | Decisión de un solo paso en CUDA |
| Flitai One 1.7B-Turbo (GGUF) | 1,72B | 40K | GGUF Q8_0/Q4_K_M | Apache 2.0 | Decisión portátil en CPU/Metal/CUDA |
| Flitai One 30B-A3B (MLX) | 30,5B (3,3B activos) | 256K | Mixto BF16/4-bit | Apache 2.0 | Flagship de la misma familia, mayor precisión |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino e inglés; no se declara soporte para castellano ni otros idiomas.
- Está diseñado para clasificación y decisión, no para generación de texto libre; su uso como modelo conversacional no es adecuado.
- Los benchmarks se han evaluado sobre subconjuntos pequeños (200–300 muestras) y no están verificados de forma independiente, por lo que la precisión real en producción puede diferir.
- La calibración (ECE 0,0582) es razonable pero no perfecta; los umbrales de decisión deben validarse sobre datos propios antes de desplegar en producción.
- El rendimiento en TNews es moderado (53,7 % accuracy, 53,9 % Macro-F1 en 15 clases), lo que sugiere menor fiabilidad en clasificación fine-grained en chino.
- La variante principal está atada al ecosistema MLX y Apple Silicon; para otros hardware deben usarse los repos hermanos FP8 o GGUF.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza; se recomienda combinar con la cascada al modelo de 30B para casos críticos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor declara que el corpus de entrenamiento es "comercialmente limpio", extremo que no puede verificarse de forma independiente.
- No se han publicado análisis de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Variante flagship MLX: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante FP8 (CUDA): https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Variante FP8 flagship: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Variante GGUF flagship: https://huggingface.co/flitailabs/flitai-one-30b-a3b-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
