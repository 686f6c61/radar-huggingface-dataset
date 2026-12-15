# myalla/myT-LLM-35M-Tiny

## Resumen

myT-LLM-35M-Tiny es un modelo de lenguaje decoder-only de 35,1 millones de parámetros desarrollado por Mahanth Yalla (M.Tech en IA, IISc Bengaluru) bajo el proyecto myT-LLM. Se trata de un modelo entrenado desde cero (from-scratch) en PyTorch sobre una sola GPU AMD MI300X, con una arquitectura transformer de 12 capas, dimensión oculta de 256 y atención con GQA (8 cabezas de consulta y 4 de clave/valor) más RoPE. Su ventana de contexto es de 512 tokens y el vocabulario emplea un tokenizador BPE propio (`cl100k_maha`) de 100.352 entradas.

El modelo fue preentrenado con 6.500 millones de tokens a una velocidad declarada de 474.000 tokens por segundo, lo que lo convierte en un ejercicio de eficiencia y de escalado a pequeña escala más que en un modelo de propósito general. Por su tamaño extremadamente reducido, su relevancia radica en servir como base educativa y de investigación para estudiar el diseño, las ablaciones y el preentrenamiento de LLMs desde cero, así como para experimentar con inferencia en hardware muy limitado.

Su licencia MIT y su formato de pesos en PyTorch (`model.pt` acompañado de `model_config.pt` y código de arquitectura y tokenizador en el propio repositorio) facilitan la reproducción y la modificación del pipeline completo. No obstante, el modelo solo está entrenado en inglés y su capacidad de razonamiento y generación es muy limitada en comparación con modelos contemporáneos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y RoPE |
| Parametros totales | 35,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt` + `model_config.pt`), con código de arquitectura y tokenizador incluidos en el repositorio |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 12 capas con dimensión oculta de 256 y dimensión intermedia de 768 en una FFN con SwiGLU fusionado. La atención emplea 8 cabezas de consulta y 4 de clave/valor (GQA) con codificación posicional rotatoria (RoPE), lo que reduce el coste de memoria de la caché KV frente a una atención multi-cabeza completa. El vocabulario es de 100.352 tokens mediante un tokenizador BPE propio denominado `cl100k_maha`. Los pesos se publican en `bfloat16`.

El preentrenamiento se realizó desde cero en PyTorch sobre una única GPU AMD MI300X, procesando 6.500 millones de tokens a una velocidad declarada de 474.000 tokens por segundo. La model card no detalla la composición del dataset de entrenamiento, ni si hubo fases de ajuste supervisado, RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El repositorio incluye un informe técnico y una sección de benchmarks con curvas por checkpoint y registros de ablaciones, lo que sugiere un enfoque experimental orientado a estudiar el escalado y las decisiones de diseño.

## Capacidades

- Generación de texto autoregresiva en inglés con prompts cortos (hasta 512 tokens de contexto).
- Continuación de texto y generación condicionada por prompt mediante muestreo configurable (temperatura, top-k, top-p y penalización por repetición).
- Capacidad muy limitada de razonamiento, matemáticas y código, coherente con un modelo de 35 M de parámetros y 6,5 B de tokens de entrenamiento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.
- Multilingüismo no soportado: el modelo está entrenado únicamente en inglés.

## Casos de uso

- Investigación educativa sobre preentrenamiento desde cero: el repositorio incluye arquitectura, tokenizador, configuración y pesos, lo que permite reproducir el pipeline completo y estudiar el efecto de decisiones de diseño (GQA, SwiGLU, RoPE) en un modelo pequeño.
- Experimentos de ablación y escalado: al ser un modelo de 35 M con curvas por checkpoint documentadas, sirve para validar metodologías de evaluación con `lm-evaluation-harness` antes de escalar a modelos mayores.
- Prototipado rápido de pipelines de generación de texto: su tamaño permite cargarlo y ejecutarlo en una GPU consumer o incluso en CPU, lo que facilita probar integraciones de tokenización, muestreo y decodificación sin infraestructura dedicada.
- Docencia y demostraciones de tokenización BPE: el tokenizador `cl100k_maha` incluido en el repositorio permite ilustrar cómo se construye y se aplica un vocabulario BPE de 100.352 entradas en un modelo real.
- Evaluación comparativa de cuantización y precisión: los pesos en `bfloat16` y el código de carga permiten medir el impacto de distintas precisiones y estrategias de memoria en un modelo pequeño con coste mínimo.
- Generación de texto de baja latencia en entornos con recursos muy restringidos: para tareas de continuación de texto en inglés donde no se requiera calidad alta, el modelo puede ejecutarse en dispositivos con poca VRAM o en CPU.
- Base para fine-tuning experimental: al ser un modelo pequeño con licencia MIT, es adecuado para probar técnicas de ajuste (LoRA, full fine-tuning) en dominios muy acotados antes de aplicarlas a modelos mayores.

## Benchmarks y rendimiento

La model card menciona una comparativa zero-shot de la familia `myT-LLM-390M` evaluada localmente en una RTX 4060 en `bfloat16` con `lm-evaluation-harness` v0.4.13, y remite a `BENCHMARKS.md` y al informe técnico para métricas detalladas. Sin embargo, no se incluyen en la información proporcionada los valores numéricos concretos de dichos benchmarks para el modelo `myT-LLM-35M-Tiny`.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70 MB para los pesos en `bfloat16` (35,1 M de parámetros), más la memoria de la caché KV para 512 tokens de contexto, que es muy reducida gracias a GQA (4 cabezas KV). En la práctica, el consumo total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor reporta entrenamiento en una AMD MI300X y evaluación en una RTX 4060.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: el repositorio proporciona código PyTorch propio (`architecture.py`, `tokenizer.py`) para carga directa con `torch`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponible para inferencia; el autor reporta 474.000 tokens/s durante el entrenamiento en una MI300X, dato no extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| myT-LLM-35M-Tiny | 35,1 M | 512 | MIT | PyTorch (`model.pt`) | Hugging Face |
| GPT-2 (small) | 124 M | 1024 | MIT | PyTorch / safetensors | Hugging Face |
| TinyStories-33M | ~33 M | 512 | MIT | PyTorch / safetensors | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | safetensors / GGUF | Hugging Face |

La comparativa se ofrece a nivel de especificaciones; no se dispone de resultados de benchmarks del modelo en la información proporcionada para comparar rendimiento numérico con estas alternativas. Frente a GPT-2 small y SmolLM-135M, myT-LLM-35M-Tiny es notablemente más pequeño y con menor contexto, pero comparte con TinyStories-33M el enfoque de modelo mínimo entrenado desde cero y con licencia permisiva.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (35,1 M de parámetros) y solo 6,5 B de tokens de entrenamiento: la calidad de generación, el razonamiento y el conocimiento factual serán muy limitados.
- Riesgo alto de alucinación y de incoherencias gramaticales o semánticas, especialmente fuera de dominios sencillos.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- No se documentan fases de alineación (SFT, RLHF, DPO), por lo que no hay garantías de seguimiento de instrucciones ni de seguridad en las respuestas.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos y contaminación de benchmarks.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y la calidad limitada hacen desaconsejable su uso en producción sin validación exhaustiva.
- El formato de pesos es PyTorch con código propio incluido en el repositorio; no hay pesos en safetensors ni GGUF, lo que limita la compatibilidad con herramientas estándar de despliegue.
- La fecha de creación del repositorio (2026-12-12) y el número reducido de descargas (267) indican un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-35M-Tiny
- Colección myT-LLM en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Sitio del proyecto: https://mahanthyalla.in/myt-LLM/
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Benchmarks: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Autor: https://mahanthyalla.in
