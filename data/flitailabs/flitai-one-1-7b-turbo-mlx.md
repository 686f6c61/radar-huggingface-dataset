# flitailabs/flitai-one-1.7b-turbo-mlx

## Resumen

Flitai One 1.7B-Turbo (MLX 8-bit) es un modelo de clasificación de texto y toma de decisiones de un solo paso (single-pass, 1 token) desarrollado por Flitai Labs, diseñado específicamente para Apple Silicon. Se trata de la variante "fast-path" de la familia Flitai One, destilada a partir del modelo insignia Flitai One 30B-A3B mediante destilación Soft-KL con compuerta de corrección (T=1.5) sobre 18.957 muestras de decisión multitarea, desidentificadas y comercialmente limpias. Con 1.720.574.976 parámetros y solo 1,71 GiB de memoria unificada, resuelve el problema de latencia en pasarelas de IA y flujos de agentes, donde evaluar seguridad, enrutado de intención, dificultad o predicados de negocio con LLM conversacionales cuesta entre 500 ms y 2 s por decisión.

El modelo evalúa decisiones en un único pase forward, emitiendo logits calibrados en un solo token, lo que elimina la sobrecarga de Chain-of-Thought y de salidas JSON estructuradas. Está construido sobre arquitectura Qwen3 y se distribuye en formato MLX de 8 bits, con un contexto declarado de 40K tokens. Su relevancia actual radica en que permite inferencia privada, offline y sub-30 ms en Macs M1 a M5, además de funcionar como router o guardrail en cascada con el modelo de 30B en el mismo proceso.

La licencia Apache 2.0 y su naturaleza ligera lo posicionan como componente de infraestructura para sistemas agénticos que necesitan decisiones deterministas y calibradas en el borde, no como un generador de texto generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3), decision engine de un solo pase |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantizacion | MLX 8-bit (este repo); variantes GGUF Q8_0 y Q4_K_M y FP8 E4M3 blockwise en otros repos de la familia |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 8-bit); GGUF y FP8 disponibles en repos separados |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer basada en Qwen3, adaptada como motor de decisión de "System-1": en lugar de generar texto libre, produce logits calibrados en un único token que codifican la respuesta a una decisión. Se entrenó mediante destilación Soft-KL con compuerta de corrección (temperatura T=1.5) desde Flitai One 30B-A3B, sobre un conjunto de 18.957 muestras multitarea de decisión, desidentificadas y con limpieza comercial. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de esa cifra de muestras.

La innovación técnica principal es la evaluación de cuatro primitivas de decisión unificadas en un solo pase forward: clasificación multiclase y binaria (choice), guardia de seguridad de contenido (predicate en modo safety), predicados de negocio arbitrarios (predicate en modo general) y puntuación ordinal de dificultad o calidad (score) con distribución calibrada por nivel de 0 a K-1. El modelo declara calibración explícita (ECE de 0,0582 en SST-2) y está pensado para integrarse en una cascada de doble pista en proceso junto al modelo de 30B, sumando unos 19 GiB de memoria unificada en total.

## Capacidades

- Clasificación multiclase y binaria (choice): enrutado de intención, análisis de sentimiento, clasificación temática y atributos de sesión.
- Guardia de seguridad de contenido (predicate, modo safety): moderación de riesgo bilingüe con 98,3% de recall y 1,7% de FPR en modo aislado; 0,0% de FPR en cascada.
- Predicados de negocio generales (predicate, modo general): aserciones sí/no arbitrarias de cumplimiento o flujo de trabajo.
- Puntuación ordinal de dificultad y calidad (score): puntuación esperada y distribución calibrada por nivel de 0 a K-1.
- Decisión en un solo pase forward con logits calibrados en un token, sin Chain-of-Thought.
- Capacidades multilingües limitadas a chino e inglés.
- Integración en cascada en proceso con Flitai One 30B-A3B (MLX) como vía de escalado.
- No se declaran capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Guardrail de contenido en pasarelas de IA: el modelo evalúa cada turno de entrada y salida con 98,3% de recall y 1,7% de FPR en modo aislado, y 0,0% de FPR al operar en cascada con el modelo de 30B, bloqueando contenido riesgoso antes de llegar al LLM principal.
- Enrutado de intención en asistentes conversacionales: clasifica la intención del usuario en una sola pasada de 26,4 ms p50 en M4 Max, permitiendo dirigir cada consulta al agente o herramienta adecuada sin latencia perceptible.
- Moderación de sesiones en entornos empresariales: al ejecutarse completamente offline en Apple Silicon, mantiene los prompts sensibles en el dispositivo, cumpliendo requisitos de privacidad y soberanía de datos.
- Filtrado de temas en pipelines de noticias o contenido: con 79,5% de accuracy zero-shot en AG News, clasifica temáticamente artículos antes de su procesamiento posterior o indexación.
- Puntuación de dificultad para encaminamiento de consultas: mediante la primitiva score, asigna un nivel ordinal de dificultad a cada petición y decide si resolverla con el modelo rápido o escalarla al modelo de 30B en la cascada.
- Verificación de cumplimiento y predicados de negocio: evalúa aserciones sí/no arbitrarias (por ejemplo, si una respuesta cumple una política interna) en un solo token, integrándose en flujos de validación automatizada.
- Clasificación de sentimiento en encuestas o reseñas: con 92% de accuracy zero-shot en SST-2 y calibración ECE de 0,0582, permite umbrales de confianza fiables en sistemas de monitorización.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | Accuracy | 92,0% |
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | ECE | 0,0582 |
| Clasificacion tematica zero-shot | AG News (subconjunto de 200 muestras, test) | Accuracy | 79,5% |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200 muestras, validation_matched) | Accuracy | 67,0% |
| QA booleana zero-shot | BoolQ (subconjunto de 200 muestras, validation) | Accuracy | 79,5% |
| Clasificacion de noticias en chino (15 clases) | TNews (subconjunto de 300 muestras, validation) | Accuracy | 53,7% |
| Clasificacion de noticias en chino (15 clases) | TNews (subconjunto de 300 muestras, validation) | Macro-F1 | 53,9% |

Rendimiento de latencia declarado: 26,4 ms p50 en Apple M4 Max para SST-2. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,71 GiB en formato MLX 8-bit.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4, M5) mediante MLX.
- Cabe en cualquier Mac con Apple Silicon; el requisito de memoria unificada es inferior a 2 GiB.
- Opciones de despliegue: MLX para Apple Silicon; variantes GGUF (Q8_0 y Q4_K_M) para llama.cpp y Ollama en CPU, Metal y CUDA; variante FP8 E4M3 blockwise para vLLM y SGLang en NVIDIA CUDA.
- Latencia declarada: 26,4 ms p50 en M4 Max para SST-2. No se dispone de datos de throughput en la información proporcionada.
- Despliegue en cascada: junto a Flitai One 30B-A3B (MLX) suma aproximadamente 19 GiB de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Rol |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (MLX 8-bit) | 1,72B | 40K | MLX 8-bit, Apple Silicon | Apache 2.0 | Fast path local |
| Flitai One 1.7B-Turbo (FP8) | 1,72B | 40K | FP8 E4M3, CUDA (vLLM/SGLang) | Apache 2.0 | Router CUDA / edge |
| Flitai One 1.7B-Turbo (GGUF) | 1,72B | 40K | GGUF Q8_0/Q4_K_M, CPU/Metal/CUDA | Apache 2.0 | Router portatil |
| Flitai One 30B-A3B (MLX) | 30,5B totales / 3,3B activos (MoE) | 256K | MLX mixto, Apple Silicon | Apache 2.0 | Flagship local |

No se dispone en la información proporcionada de comparativas con modelos de clasificación de terceros (por ejemplo, clasificadores BERT o LLM conversacionales) en términos de accuracy o latencia.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se declara soporte para castellano ni otros idiomas.
- El modelo es un motor de decisión de un token, no un generador de texto: no debe emplearse para generación libre, código, matemáticas ni razonamiento multi-paso.
- Los benchmarks proceden de subconjuntos pequeños (200-300 muestras) y están declarados por el autor sin verificación independiente, por lo que su generalización es incierta.
- El rendimiento en TNews es bajo (53,7% de accuracy y 53,9% de Macro-F1 en 15 clases), lo que sugiere limitaciones en clasificación fina en chino.
- Riesgo de alucinación en la interpretación de predicados de negocio arbitrarios: la calibración declarada (ECE 0,0582) es específica de SST-2 y puede no transferirse a otros dominios.
- Dependencia del ecosistema MLX y de hardware Apple Silicon para esta variante concreta; para otros entornos deben usarse las variantes FP8 o GGUF.
- Aunque la licencia es Apache 2.0, el uso en producción de guardrails de seguridad exige validación propia, dado que las métricas de recall y FPR no están verificadas de forma independiente.
- El modelo está diseñado para operar en cascada; su uso aislado en tareas de alta complejidad puede degradar la precisión frente al modelo de 30B.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Flitai One 30B-A3B (MLX): https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Flitai One 1.7B-Turbo (FP8): https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Flitai One 30B-A3B (FP8): https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Flitai One 1.7B-Turbo (GGUF): https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
