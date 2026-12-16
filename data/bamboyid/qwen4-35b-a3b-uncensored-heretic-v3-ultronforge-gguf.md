# Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF

## Resumen

`Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF` es una cuantización GGUF del checkpoint `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, publicada por el usuario Bamboyid mediante la herramienta UltronForge v4.2.3. El modelo base es una variante "uncensored/heretic" de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) de 35B parámetros totales y 3B activos por token, según indica el propio nombre del checkpoint. El repositorio contiene un único artefacto GGUF de 23,34 GB generado con un esquema de compresión mixta denominado ULTRON_GGUF_DYNAMIC / HYPERION-GGUF v2.

El interés de esta ficha radica en que documenta un caso de cuantización agresiva (3,414 bits por peso de media, con base Q2_K y capas sensibles en Q6_K) sobre un MoE grande, orientada a ejecución local en Ollama, LM Studio y llama.cpp. La model card declara una puerta de calidad por KL-divergencia de 0,03 y protección de embeddings y capa de salida en Q6_K, pero no se han publicado benchmarks, licencia ni idiomas en los metadatos del Hub.

Conviene señalar que el repositorio no tiene descargas ni likes en el momento de la consulta, que la licencia no está declarada y que el modelo base pertenece a una familia "Qwen4" cuyos detalles oficiales no aparecen en la información disponible. Todo lo que sigue se limita a lo que figura en la model card y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del checkpoint; detalles de capas no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: base Q2_K con protección Q6_K en embeddings y capa de salida; media 3,414 bpw |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (ULTRON_GGUF_DYNAMIC / HYPERION-GGUF v2) |
| Tamano del artefacto | 23,34 GB (el repo completo ocupa 49,8 GB) |
| Modelo base | OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card describe el modelo base como una arquitectura MoE con "41 2D + 41 3D MoE banks", lo que sugiere 41 bloques MoE con proyecciones 2D y 3D (probablemente atención y FFN expertos). El checkpoint cuantizado conserva la arquitectura nativa ("Architecture Mode: native") y el manejo de MTP ("MTP Handling: preserve"), es decir, se preservan las cabezas de predicción multi-token si el modelo original las incluye. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO o ajuste por preferencias.

La innovación técnica destacable está en el pipeline de compresión, no en el entrenamiento: UltronForge v4.2.3 aplica "offline-fusable orthogonal rotation", "KL-Knapsack mixed-precision plan", "BRECQ/OBC/DCD" y "On-Policy JSD", con una puerta de calidad de KL-divergencia menor o igual a 0,03 y "Sensitivity Mixed-Precision Protection" que fija embeddings y salida en Q6_K. El plan de precisión mixta resultante es de 3,414 bits por peso, con una distorsión declarada 1,191 veces menor que una cuantización uniforme. También se menciona "SwiGLU Balanced Gauge Sorting & Equalization" sobre 41 bancos 2D y 41 bancos 3D, con un reparto de columnas 1,122 veces más compacto y sin bytes adicionales.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: no hay evidencia publicada en la información disponible; el nombre del modelo base sugiere una variante "uncensored/heretic" sin filtros de seguridad, pero no se detallan capacidades concretas.
- Generación de código: no disponible en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados en el Hub).
- Capacidades especiales: no se mencionan visión, audio ni modo de razonamiento explícito. La model card sí indica compatibilidad con endpoints (`endpoints_compatible`) y ejecución nativa en Ollama, LM Studio y llama.cpp.

## Casos de uso

- Ejecución local en estación de trabajo con Ollama: el artefacto de 23,34 GB cabe en una GPU de 24 GB (RTX 4090) o en una de 32 GB (RTX 5090) con margen reducido, y permite servir el modelo con un solo comando (`ollama run hf.co/Bamboyid/...`). Es adecuado para prototipado y pruebas de conversación sin depender de la nube.
- Despliegue en servidor con llama.cpp: `llama-server` expone una API compatible con OpenAI; útil para integrar el modelo en aplicaciones internas con presupuesto de VRAM limitado gracias a la cuantización de 3,414 bpw.
- Evaluación de técnicas de cuantización: el repositorio incluye `ultron_manifest.json` con telemetría de compresión y un comando `ultronforge eval-hf`, lo que lo convierte en un caso de estudio reproducible para investigar el impacto de la rotación ortogonal y el plan KL-Knapsack en MoE.
- Generación de texto creativo sin filtros: al tratarse de una variante "uncensored/heretic", encaja en escenarios de escritura creativa o roleplay donde se busca menor rechazo de temas sensibles, siempre que el usuario asuma la responsabilidad legal y ética del contenido generado.
- Chat multi-turno en LM Studio: la etiqueta `conversational` y el formato GGUF permiten cargarlo directamente en LM Studio para pruebas de conversación con interfaz gráfica.
- Investigación sobre alineación y seguridad: el contraste entre el modelo base "uncensored" y sus variantes alineadas puede servir para estudiar cómo la cuantización agresiva afecta al comportamiento y a la fidelidad de la distribución de logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara métricas internas de compresión (KL-divergencia menor o igual a 0,03; 3,414 bpw; distorsión 1,191 veces menor que cuantización uniforme), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto GGUF pesa 23,34 GB; con overhead de contexto y KV cache, se estima un consumo de 26-30 GB para contextos moderados (estimación propia, no publicada en la model card).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 (32 GB) para ejecución completa en GPU; A100 40/80 GB, H100 o L40S para servidores con mayor contexto y concurrencia.
- Cabe en consumer GPU: sí, en GPUs de 24 GB o más si se limita el contexto; en GPUs de 16 GB requeriría offload parcial a CPU o una cuantización aún más agresiva.
- Opciones de despliegue: Ollama (comando directo con `hf.co/...`), LM Studio, llama.cpp (`llama-cli` / `llama-server`). No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card afirma "Max tok/s" como recomendación de runtime, pero no aporta cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones oficiales del modelo base en la información proporcionada, por lo que la comparativa se limita a parámetros y formato.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF | 56,38B totales (nombre: 35B-A3B) | no disponible | GGUF (3,414 bpw, 23,34 GB) | no disponible | Hugging Face, Ollama, llama.cpp |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B-A3B (según nombre) | no disponible | safetensors (presumible) | no disponible | Hugging Face (modelo base) |
| Modelos MoE comparables de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una variante "uncensored/heretic", es esperable una menor aplicación de filtros de seguridad, lo que puede producir contenido sensible, sesgado o inapropiado; no hay evaluación publicada al respecto.
- Riesgo de alucinación: no cuantificado. La cuantización a 3,414 bpw con base Q2_K puede degradar la fidelidad en tareas de razonamiento y código frente al checkpoint original, aunque la model card declara una puerta de KL-divergencia de 0,03.
- Limitaciones de contexto o idioma: no se declaran ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está declarada en el Hub, por lo que no se puede asumir uso comercial sin verificar la licencia del modelo base y del checkpoint original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no incluye benchmarks ni evaluación independiente, y el pipeline de compresión (UltronForge v4.2.3) no es un estándar ampliamente auditado. El nombre del modelo base ("Qwen4") no se corresponde con una familia oficial publicada conocida en la información disponible, lo que añade incertidumbre sobre su procedencia y calidad.
- El tamaño del repo (49,8 GB) es mayor que el del artefacto GGUF (23,34 GB), probablemente por archivos auxiliares o duplicados; conviene revisar el contenido antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Ejecución en Ollama: `ollama run hf.co/Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF`
- Ejecución con llama.cpp: `llama-cli -hf Bamboyid/Qwen4-35B-A3B-Uncensored-Heretic-v3-UltronForge-GGUF:ULTRON_GGUF_DYNAMIC`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
