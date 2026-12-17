# chen0430tw/APT-124M

## Resumen

APT-124M es un modelo de lenguaje de 124 millones de parámetros desarrollado desde cero por chen0430tw, publicado bajo el paraguas del proyecto APT (Autopoietic Transformer, "自生成变换器"). Se trata de un modelo experimental de generación de texto orientado a conversación bilingüe chino-inglés, entrenado íntegramente en una sola GPU H100 mediante un pipeline por fases (pretraining multilingüe, refuerzo de chino, datos de conocimiento, SFT y ajuste de autoconocimiento).

Su relevancia no reside en el rendimiento —el propio autor reconoce que los hechos, la aritmética y la traducción son poco fiables— sino en su valor como experimento arquitectónico: sustituye la autoatención causal estándar por una convolución larga implementada mediante FFT causal, con normalización RMSNorm post-norm y residuales con "suavizado levógiro" (left-rotation smoothing). El modelo tiene una ventana de contexto de 512 tokens, un vocabulario BPE propio de 65.536 tokens y se distribuye en formato safetensors en float32 con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo decodificador (8 capas, ancho 768, FFN SwiGLU 3072, RMSNorm post-norm) con mezcla de tokens por convolución larga FFT causal en lugar de autoatención |
| Parametros totales | 124.373.792 (según model card); 124.766.976 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 8 capas y dimensión 768, con FFN SwiGLU de dimensión intermedia 3072, RMSNorm en configuración post-norm y un mecanismo de mezcla de tokens basado en convolución larga implementada con FFT causal, que reemplaza a la autoatención. No incluye la rama autogenerativa ("自生成") de la arquitectura APT original. Aplica además residuales con suavizado levógiro (left-rotation smoothing) con alpha 0,1 y tau 1,0. El tokenizador es un BPE propio de 65.536 tokens entrenado por el autor; la capa de salida comparte pesos con el embedding de entrada (50,3 M de parámetros en el embedding).

El entrenamiento se realizó en una única H100 en fases secuenciales de 10.000 pasos cada una: base lingüística, refuerzo de chino, fuentes de conocimiento, conocimiento extra en inglés, conocimiento extra en chino y una fase "think" (desplazamiento de frecuencias y asociación). Después se aplicó SFT durante 6.000 pasos y un ajuste final de autoconocimiento de 1.000 pasos. Los datos de pretraining incluyen C4, FineWeb, C4 en chino, Wikipedia en chino e inglés, Baidu Baike, Cosmopedia, corpus de SmolLM, FineMath, arXiv, código y datos jerárquicos HLBD. El SFT emplea COIG-CQIA, Belle multirronda, SmolTalk, repetición de QA de HLBD y preguntas factuales generadas por procedimiento (capitales, fórmulas químicas). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en chino y en inglés sencillo, con plantilla de diálogo `用户：{pregunta}\n助手：` y terminación con `<eos>` (id 102).
- Autoconocimiento básico: puede describir su identidad, autor y arquitectura en chino.
- Capacidad limitada de responder preguntas factuales sencillas (capitales, fórmulas químicas), con tasas de acierto bajas (63 % en capitales de países del conjunto de entrenamiento, 67 % en países reservados).
- Traducción de palabras chino-inglés muy limitada (18 % en entrenamiento, 0 % en reserva).
- Aritmética de dos dígitos prácticamente inexistente (2 % en entrenamiento, 1 % en reserva).
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación arquitectónica sobre alternativas a la autoatención: el modelo sirve como banco de pruebas reproducible para estudiar convoluciones largas FFT causales, RMSNorm post-norm y residuales con suavizado levógiro en un tamaño de 124 M, compara el impacto de cada decisión frente a un transformer estándar con el mismo presupuesto de cómputo.
- Experimentos de tokenización: al incluir un tokenizador BPE propio de 65.536 tokens y scripts de entrenamiento en el repositorio APT-Transformer, permite evaluar el efecto del vocabulario y del pipeline por fases sobre corpus mixtos chino-inglés.
- Docencia y divulgación: por su tamaño reducido y su entrenamiento documentado paso a paso (log de pérdidas y evaluaciones en `docs/APT_FFT_MAINLINE_TRAINING_LOG.md`), es útil para explicar el ciclo completo de entrenamiento de un LLM desde cero en una sola GPU.
- Prototipado de chatbots de dominio restringido en chino: con 512 tokens de contexto y una plantilla de diálogo sencilla, puede usarse como base para experimentos de SFT sobre un dominio acotado donde no se requiera precisión factual, siempre con verificación humana.
- Evaluación de técnicas de ajuste fino: el autor emplea SFT y ajuste de autoconocimiento; el modelo sirve para reproducir y comparar recetas de fine-tuning sobre un backbone pequeño y barato de reentrenar.
- Pruebas de pipelines de inferencia personalizados: al requerir el código de APT-Transformer para cargar los pesos, es un caso práctico para validar integraciones de modelos no estándar en herramientas propias.

## Benchmarks y rendimiento

Evaluaciones del autor con decodificación greedy sobre un conjunto de prueba propio y pequeño:

| Prueba | Entrenamiento | Reserva |
|---|---|---|
| Capitales | 63 % | 67 % |
| Fórmulas químicas | 52 % | 25 % |
| Traducción chino→inglés de palabras | 18 % | 0 % |
| Aritmética de dos dígitos | 2 % | 1 % |
| Autoconocimiento (recall 4-gram frente a respuesta estándar, preguntas reservadas) | 21 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,5 GB para los pesos (124 M × 4 bytes), más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una H100, pero la inferencia es viable en RTX 3060, RTX 4060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en muchas integradas.
- Opciones de despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; la carga requiere el código de APT-Transformer (`python generate.py --repo APT-Transformer --model-dir . --prompt "..."`) con PyTorch y safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| APT-124M | 124 M | 512 | MIT | Convolución FFT causal en lugar de atención; experimental; requiere código propio |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Transformer estándar; ampliamente soportado en llama.cpp y transformers |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Mayor tamaño y contexto; rendimiento factual y multilingüe muy superior |
| GPT-2 (124 M) | 124 M | 1.024 | MIT | Referencia histórica; solo inglés |

No se dispone de comparativas publicadas por el autor frente a estos modelos; la tabla recoge únicamente diferencias de especificaciones.

## Limitaciones y advertencias

- Conocimiento factual muy limitado y propensión documentada a inventar hechos plausibles; no debe usarse como fuente de verdad.
- Aritmética y traducción prácticamente no funcionales (1-2 % y 0-18 % respectivamente en las pruebas del autor).
- Al preguntar por detalles propios (número de parámetros, capas) tiende a repetir la plantilla de presentación en lugar de responder.
- En inglés y con decodificación greedy produce repeticiones en respuestas largas.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos o conversaciones extensas.
- Soporte idiomático limitado a chino e inglés sencillo; no se documenta rendimiento en castellano.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción por su fiabilidad.
- La carga requiere el repositorio APT-Transformer; no hay integración documentada con runtimes estándar como llama.cpp, vLLM u Ollama.
- El autor desaconseja explícitamente usar sus respuestas como consejo médico, legal o financiero.

## Enlaces

- Hugging Face: https://huggingface.co/chen0430tw/APT-124M
- Repositorio de código: https://github.com/chen0430tw/APT-Transformer
- Log de entrenamiento (referenciado en la model card): `docs/APT_FFT_MAINLINE_TRAINING_LOG.md` dentro del repositorio APT-Transformer
- Datos de autoconocimiento (referenciados en la model card): `data/APT_SelfCognition.md` dentro del repositorio APT-Transformer
