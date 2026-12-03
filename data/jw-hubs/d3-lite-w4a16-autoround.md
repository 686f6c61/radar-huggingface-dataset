# JW-Hubs/d3-lite-W4A16-AutoRound

## Resumen

d3-lite-W4A16-AutoRound es una versión cuantizada a 4 bits (W4A16) del modelo vllm-sr/d3-lite, el modelo fundacional multimodal de decisión de 0,8B parámetros de Decision 3.0 (vLLM Semantic Router). A diferencia de un LLM generativo convencional, d3-lite no produce tokens: evalúa una entrada (texto, JSON, imágenes o clips de vídeo) contra una o varias preguntas de decisión y devuelve directamente probabilidades en un único forward pass. Esa naturaleza discriminativa lo convierte en un componente de enrutamiento y clasificación de baja latencia.

La cuantización la ha realizado el usuario JW-Hubs con Intel AutoRound, manteniendo el encoder de visión sin cuantizar en FP16/BF16 para preservar la fidelidad del grounding visual y de vídeo. El resultado reduce la huella de pesos del backbone de lenguaje en aproximadamente 3-3,5 veces respecto a BF16, lo que habilita despliegue en aceleradores de borde y GPUs de gama media.

El modelo es relevante ahora porque el enrutamiento semántico en pipelines de agentes y RAG exige decisiones rápidas y baratas (clasificar intención, validar condiciones, puntuar urgencia) sin pagar el coste de generar texto. Con licencia Apache-2.0 y 435 millones de parámetros reales, se posiciona como una alternativa ligera para capas de decisión en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5) con atención lineal, encoder de visión y cabeza de decisión; pipeline zero-shot-classification |
| Parametros totales | 435.562.560 (aprox. 0,44B; la model card lo describe como 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la calibración usa seqlen 4096) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simétrica; encoder de visión sin cuantizar (FP16/BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con custom_code y trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-lite es un transformer multimodal de la familia qwen3_5 con atención lineal, pensado como "foundation decision model": recibe un estado (texto, JSON, imágenes o vídeo) junto con un conjunto de preguntas tipadas (Choice, Yes/No —etiquetada como "noul" en la API— y Score) y emite probabilidades directamente en un solo forward pass, sin decodificación autoregresiva. Dispone de un encoder de visión para grounding visual y de vídeo.

El entrenamiento del modelo base no está documentado en la información disponible (número de tokens, composición del dataset, RLHF/DPO: no disponible). Lo que sí se detalla es el proceso de cuantización posterior con Intel AutoRound: W4A16, grupo 32, simétrico, 1200 iteraciones, 512 muestras de calibración, batch 4, seqlen 4096, con torch.compile activado y con quant_nontext_module a False para mantener el encoder visual en precisión completa y evitar deriva visual.

## Capacidades

- Clasificación zero-shot mediante preguntas de decisión de tipo Choice (elegir entre criterios), Yes/No y Score (puntuación ordinal).
- Procesamiento multimodal: texto, JSON, imágenes (rutas, URLs, PIL o base64) y clips de vídeo.
- Salida de probabilidades directas en un único forward pass, sin generación de tokens.
- API system_one para consultar varias preguntas simultáneamente sobre un mismo estado.
- Grounding visual preservado gracias al encoder de visión sin cuantizar.
- Enrutamiento semántico para pipelines de agentes y RAG (vllm-semantic-router).
- No dispone de tool calling generativo ni de razonamiento multi-paso en el sentido de un LLM; su función es la decisión/clasificación.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta entrante entre equipos (devoluciones, facturación, técnico) con una pregunta Choice; la ventana de calibración de 4096 tokens permite estados con historial de conversación.
- Validación de condiciones en flujos de negocio: preguntas Yes/No como "¿el cliente tiene recibo?" devuelven probabilidad directamente, integrándose en reglas de decisión sin generar texto.
- Triaje y priorización: preguntas Score ("urgencia: rutina / pronto / hoy") para ordenar colas de atención con una puntuación calibrada.
- Verificación documental multimodal: adjuntar una imagen de recibo o factura y comprobar si el producto aparece listado, aprovechando el encoder de visión en FP16.
- Moderación y filtrado de contenido en vídeo: evaluar clips contra criterios de política mediante preguntas de decisión, con grounding visual preservado.
- Guardrails de agentes: capa previa que decide si una petición es segura, está dentro de dominio o requiere escalado, con latencia de un solo forward pass.
- Clasificación de intención en asistentes conversacionales: sustituir llamadas a LLM generativos por este modelo en la fase de routing, reduciendo coste y latencia.

## Benchmarks y rendimiento

La model card afirma "cero degradación" en los benchmarks visuales CV-Bench y Perception Test respecto al modelo base, pero no publica cifras numéricas. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,0 GB; con pesos W4A16 y encoder de visión en 16 bits, la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPUs recomendadas: GPUs de estación de trabajo (RTX 3060/4060, RTX 4090), aceleradores de borde y GPUs discretas de baja memoria; también A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM.
- Despliegue: transformers 5.17.0 con trust_remote_code, auto-round, accelerate; opcional flash-linear-attention para acelerar la atención lineal. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card destaca la reducción de huella de pesos de 3-3,5 veces frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| d3-lite-W4A16-AutoRound | 0,44B | no disponible | Decisión multimodal cuantizado | Apache-2.0 | Este modelo; encoder de visión en FP16 |
| vllm-sr/d3-lite | no disponible | no disponible | Decisión multimodal (base) | Apache-2.0 | Modelo original sin cuantizar |
| LLMs generativos pequeños (p. ej. clasificadores zero-shot) | variable | variable | Generativo/clasificación | variable | Requieren generar tokens; mayor latencia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un LLM generativo: no produce texto libre ni admite tool calling; su salida son probabilidades sobre preguntas predefinidas.
- Idiomas soportados no documentados; el rendimiento fuera del inglés (o del idioma de entrenamiento del base) es incierto.
- Longitud de contexto real no especificada; la calibración se hizo a 4096 tokens, por lo que estados más largos pueden degradar la precisión.
- Riesgo de calibración: aunque la cuantización AutoRound es de alta precisión, las probabilidades W4A16 pueden desviarse ligeramente del modelo BF16 en dominios alejados de los datos de calibración.
- Requiere trust_remote_code y transformers 5.17.0, lo que añade dependencia de código personalizado y riesgo de compatibilidad.
- Sesgos: no documentados en la información disponible; al derivar de un modelo base sin ficha de sesgos, conviene auditar en el dominio de aplicación.
- Uso comercial permitido por Apache-2.0, pero la atribución al modelo base vllm-sr/d3-lite es recomendable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JW-Hubs/d3-lite-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
