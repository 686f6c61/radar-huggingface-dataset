# Aitroll/granite-4.2-8b-berea-GGUF

## Resumen

Granite 4.2 8B Berea RAG v2 (GGUF Q4_K_M) es una adaptación de IBM Granite 4.2 8B (`ibm-granite/granite-4.2-8b`) publicada por Aitroll, orientada específicamente a inferencia offline de GraphRAG en español sobre Apple Silicon e iOS mediante `llama.cpp`. El ajuste se realizó con QLoRA de rango 8, 80 pasos con schedule coseno y la librería `mlx-lm`, fusionando el adaptador en los pesos base y cuantizando el resultado a Q4_K_M (~5,35 GB). El objetivo es un asistente doctrinal que responda en prosa natural en castellano con citas exactas del tipo `[Libro capítulo:versículo]` y que se abstenga explícitamente cuando la respuesta no está en los pasajes recuperados.

El modelo es relevante porque combina una ventana de contexto amplia (heredada del base, 128K según la documentación pública de Granite 4.2) con un formato GGUF Q4_K_M ejecutable en portátiles y dispositivos con VRAM/NPU limitada, y demuestra que un ajuste mínimo (80 pasos LoRA r=8) basta para especializar un modelo generalista de 8B en una tarea de RAG con verificación de citas. Los pesos no contienen hechos de la base de datos: todo el conocimiento factual proviene del contexto SQLite inyectado en tiempo de inferencia, lo que reduce el riesgo de memorización pero obliga a disponer de un pipeline RAG fiable.

El repositorio tiene 294 descargas y 1 like en el momento de redactar esta ficha, con un tamaño total de 10,7 GB (incluyendo posiblemente variantes y ficheros claramente adicionales; el GGUF Q4_K_M declarado ocupa 5,35 GB). No se ha publicado pipeline ni datos de benchmarks formales más allá de la métrica interna de BereaAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso derivado de `ibm-granite/granite-4.2-8b`; sin datos adicionales del autor |
| Parámetros totales | 8B (heredados del modelo base; no verificado por el autor) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens según la documentación pública de Granite 4.2 (no confirmado en la model card del repositorio) |
| Tipos de cuantización | Q4_K_M (fichero principal, 5,35 GB) |
| Idiomas soportados | Español (`es`) según la model card; el base soporta multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también ficheros MLX/adaptador por el flujo de entrenamiento, no confirmados en el repo) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.2-8b`, un transformer decoder-only denso de 8B parámetros con soporte nativo de plantilla ChatML y modo de respuesta directa (etiquetas think vacías en modo directo). Sobre esa base se aplicó un QLoRA de rango 8 durante 80 pasos con schedule coseno y la librería `mlx-lm`, es decir, un ajuste muy ligero que no altera la arquitectura subyacente sino que especializa el comportamiento de generación hacia el dominio doctrinal en español.

El método de entrenamiento declarado es **Self-Distillation + Surgical Citation Verification**: se generan respuestas con el propio modelo y se filtran/verifican las citas `[Libro capítulo:versículo]` para construir el conjunto de entrenamiento. Tras el ajuste, el adaptador se fusiona en los pesos base y el resultado se cuantiza a GGUF Q4_K_M. El autor enfatiza que no se han incrustado hechos de la base de datos en los pesos: todo el grounding factual depende del contexto SQLite que se inyecta en tiempo de inferencia. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO sobre el base.

## Capacidades

- Generación de texto en español con prosa fluida y concisa, orientada a explicaciones doctrinales.
- RAG / GraphRAG sobre contexto SQLite inyectado, con citas exactas en formato `[Libro capítulo:versículo]`.
- Abstención explícita cuando la respuesta no está en los pasajes consultados (respuesta fija: "No aparece en los pasajes consultados."), lo que reduce alucinaciones en escenarios cerrados.
- Modo de respuesta directa con ChatML nativo y etiquetas think vacías (el modelo base soporta además modo razonamiento, no garantizado tras el ajuste).
- Conversación multi-turno (tag `conversational` en Hugging Face).
- Inferencia 100% offline sobre Apple Silicon e iOS vía `llama.cpp`, compatible con endpoints (tag `endpoints_compatible`).
- Capacidades heredadas del base: razonamiento, código, matemáticas y tool calling según la documentación de Granite 4.2; no verificado específicamente tras el ajuste LoRA.

## Casos de uso

- **Asistente doctrinal offline en iOS**: despliegue en una app móvil con `llama.cpp` que combina un índice GraphRAG en SQLite (por ejemplo, pasajes bíblicos y comentarios) y el modelo Q4_K_M; el modelo cita `[Libro capítulo:versículo]` y se abstiene si el pasaje no está en el contexto. El tamaño de 5,35 GB y la naturaleza GGUF permiten ejecución local sin red.
- **Estudio bíblico asistido en portátil**: aplicación de escritorio en Apple Silicon que responde preguntas sobre pasajes recuperados, ideal para investigadores que necesitan citas verificables y trazabilidad del grounding.
- **Pipelines RAG con verificación de citas**: integración del GGUF en un servidor de inferencia con `llama.cpp` o `vLLM` (si se convirtiera a safetensors) para responder consultas de dominios cerrados con abstención controlada, útil en entornos donde la alucinación tiene coste alto.
- **Chat multi-turno sobre corpus SQLite**: el formato ChatML nativo y el tag `conversational` permiten conversaciones con historial sobre un mismo conjunto de pasajes inyectados en cada turno.
- **Evaluación de adaptaciones LoRA de bajo coste**: el repositorio sirve como referencia de que 80 pasos QLoRA r=8 con self-distillation bastan para especializar un 8B en una tarea de RAG con citas, metodología replicable para otros dominios.
- **Despliegue en entornos sin GPU dedicada**: la cuantización Q4_K_M (5,35 GB) cabe en equipos con 8-16 GB de memoria unificada, incluyendo MacBook Air/Pro con Apple Silicon y servidores modestos con CPU AVX2.
- **Prototipado de asistentes especializados con coste mínimo**: para equipos que quieren validar un dominio vertical (legal, religioso, normativa interna) antes de invertir en un ajuste completo o en GPU de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| BereaAI doctrinal GraphRAG (held-out, 64 ítems) | 90,6% (58/64) | Comparado con Qwen3-8B-Q4_K_M, del que se informa +14,0 p.p. |
| MMLU | No disponible | No publicado en la información proporcionada |
| HumanEval | No disponible | No publicado en la información proporcionada |
| GSM8K | No disponible | No publicado en la información proporcionada |

El único dato cuantitativo publicado es la métrica interna de BereaAI sobre 64 ítems held-out. Es un conjunto pequeño y específico del dominio doctrinal; no sustituye a benchmarks generales y no debe extrapolarse a otras tareas.

## Requisitos de hardware

- **VRAM/RAM estimada**: ~5,35 GB para los pesos Q4_K_M en disco; en inferencia se recomienda al menos 8 GB de memoria unificada/VRAM para mantener contexto de varios miles de tokens, y 16 GB para aprovechar ventanas más amplias (128K declarados del base, no verificados tras la cuantización).
- **GPUs recomendadas**: Apple Silicon (M1/M2/M3/M4) con 8-16 GB de memoria unificada es el objetivo declarado; en CUDA, RTX 3060 12 GB o superiores pueden ejecutar el GGUF con `llama.cpp`/Ollama; A100/H100 son sobredimensionadas para este tamaño.
- **Consumer GPU**: sí, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y portátiles Mac con 8 GB o más.
- **Opciones de despliegue**: `llama.cpp` (principal), Ollama (compatible con GGUF), LM Studio y servidores compatibles con endpoint OpenAI. No se menciona soporte nativo de vLLM/TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada. En Apple Silicon con Q4_K_M se espera un rango típico de decenas de tokens/s en chips M-series recientes, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en BereaAI GraphRAG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.2 8B Berea RAG v2 GGUF (este) | 8B | 128K (base, no verificado tras el ajuste) | 90,6% (58/64) | Apache 2.0 | GGUF Q4_K_M en HF, 294 descargas |
| Qwen3-8B-Q4_K_M (referencia del autor) | 8B | 32K-128K según variante | 76,6% inferido a partir del delta de +14,0 p.p. | Apache 2.0 (según variante) | Ampliamente disponible en GGUF |
| IBM Granite 4.2 8B base | 8B | 128K | No disponible | Apache 2.0 | Disponible en HF (safetensors y GGUF comunitarios) |
| Llama 3.1 8B Instruct | 8B | 128K | No disponible | Llama 3.1 Community License | GGUF en múltiples repos |

La comparación directa solo es posible con Qwen3-8B-Q4_K_M, dado que el autor publica el delta. Para dominios generales no hay datos comparativos y el ajuste LoRA específico no garantiza ventaja fuera del dominio doctrinal en español.

## Limitaciones y advertencias

- **Dominio muy estrecho**: el ajuste está optimizado para GraphRAG doctrinal en español con citas `[Libro capítulo:versículo]`. Fuera de ese patrón de prompt y contexto, el comportamiento puede degradarse respecto al base.
- **Dependencia total del contexto recuperado**: los pesos no contienen hechos de la base; si el pipeline RAG falla o recupera pasajes irrelevantes, el modelo se abstendrá ("No aparece en los pasajes consultados") o responderá con información insuficiente.
- **Riesgo de alucinación**: aunque el entrenamiento incluye verificación de citas, no hay evaluación independiente de alucinación fuera del conjunto BereaAI; conviene monitorizar en producción.
- **Idioma**: la model card declara solo español (`es`). El uso en otros idiomas no está garantizado tras el ajuste LoRA, aunque el base sea multilingüe.
- **Contexto declarado no verificado**: los 128K tokens corresponden al modelo base; el autor no confirma que la ventana completa se mantenga tras la fusión y cuantización Q4_K_M.
- **Benchmark de muestra pequeña**: 64 ítems; la diferencia de +14,0 p.p. sobre Qwen3-8B-Q4_K_M tiene un intervalo de confianza amplio y no debe interpretarse como una ventaja general.
- **Licencia**: Apache 2.0 heredada del base, permisiva para uso comercial; no obstante, el autor no ofrece garantía sobre el uso del modelo en aplicaciones religiosas o sensibles y la responsabilidad recae en el desplegador.
- **Repositorio pequeño y reciente**: 294 descargas, 1 like, creado el 22 de diciembre de 2026. No hay pipeline declarado ni evaluación independiente; el soporte comunitario es limitado.
- **Falta de documentación técnica**: no se detallan tokens de entrenamiento, composición del dataset ni hiperparámetros completos; la reproducibilidad del ajuste depende de la model card y no de código publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aitroll/granite-4.2-8b-berea-GGUF
- Modelo base IBM Granite 4.2 8B: https://huggingface.co/ibm-granite/granite-4.2-8b
- Librería `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Librería `mlx-lm` (mencionada en el entrenamiento): https://github.com/ml-explore/mlx-lm
- Página del autor en Hugging Face: https://huggingface.co/Aitroll
