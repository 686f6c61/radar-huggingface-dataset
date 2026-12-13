# GriMedya/Elif-Bilge-9B-v0.2.0-GGUF

## Resumen

Elif-Bilge-9B-v0.2.0 es un modelo de lenguaje de 9.031 millones de parámetros especializado en conversación en turco, desarrollado por GriMedya sobre la base BILGEM-AI/Bilge-9B-base del consorcio público turco BILGEM. Su objetivo declarado es producir respuestas en turco de Estambul cuidado, sostener conversaciones multi-turno con coherencia de contexto y evitar presentar información no verificada como certeza, además de mantener una persona conversacional consistente sin afirmar conciencia real ni recuerdos personales vividos.

La versión v0.2.0 se centra en tres frentes: pulido del registro lingüístico, disciplina de parada mediante el token de fin de turno y una validación ciega de higiene estilística sobre 5.000 preguntas en turco. El modelo se distribuye únicamente en formato GGUF (Q8_0 y Q4_K_M) y está pensado para despliegue local con llama.cpp u Ollama, así como para uso con transformers 5 o superior.

Su relevancia actual radica en ser una de las pocas iniciativas abiertas centradas exclusivamente en turco con evaluación publicada en benchmarks nativos (TurBLiMP, Belebele-TR, XCOPA-TR, INCLUDE-TR, TurkishMMLU). No obstante, sus resultados en razonamiento matemático y seguimiento de instrucciones formales son muy limitados en esta versión, por lo que debe evaluarse como un modelo conversacional de nicho y no como un asistente generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta qwen3 en el repositorio; detalles no disponibles) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 y Q4_K_M publicados; bfloat16 en transformers |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | GGUF; safetensors en el modelo base |
| Tokenizer | BOS=0, EOS=1, PAD=2; plantilla de chat con etiquetas im_start e im_end |
| Tamaño del repositorio | 15,6 GB |
| Fecha de publicación | 2026-12-13 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3 y del pipeline text-generation. El recuento de parámetros (9.031 millones) y el uso de una plantilla de chat con etiquetas im_start e im_end son compatibles con un transformer decoder-only de la familia Qwen3, pero no se confirma oficialmente. Tampoco se publican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado.

El modelo se presenta como un ajuste sobre BILGEM-AI/Bilge-9B-base, con un plan de versiones explícito: v0.1.0 estableció el esqueleto de diálogo y la consistencia de identidad; v0.2.0 añadió el registro de turco de Estambul, la disciplina de parada con el token de fin de turno y una validación ciega de 5.000 preguntas; v0.3.0 (planificada) abordará conocimiento y coherencia multi-turno; v0.4.0 (planificada) se centrará en resolución numérica y cumplimiento formal de instrucciones. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en turco con registro cuidado y respuestas naturales.
- Conversación multi-turno con uso del contexto previo y respuesta a preguntas de seguimiento.
- Adaptación del nivel de detalle: respuestas breves o explicaciones extendidas según la petición.
- Expresión de incertidumbre y solicitud de aclaración cuando la información es ambigua.
- Abstención de presentar información no verificada como certeza.
- Directrices de seguridad, privacidad personal y comunicación respetuosa.
- Persona conversacional consistente (Elif Bilge) sin afirmar conciencia real ni recuerdos vividos.
- Comprensión lectora en turco y razonamiento de sentido común moderados (ver benchmarks).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo mantiene el hilo en conversaciones multi-turno y expresa incertidumbre cuando no dispone de datos, lo que reduce respuestas inventadas en consultas de soporte de primer nivel.
- Chatbot educativo de acompañamiento: puede adaptar el nivel de detalle a la petición del estudiante y pedir aclaraciones, adecuado para tutoría informal en turco.
- Prototipado local de interfaces de voz o texto en turco: al distribuirse en GGUF Q4_K_M (~5,6 GB) se puede ejecutar en estaciones de trabajo sin GPU de datacenter, útil para demos y pruebas de UX.
- Generación de respuestas de estilo controlado: su validación ciega de higiene estilística (sin filtraciones de marcas ni extranjerismos en 5.000 preguntas) lo hace apto para entornos donde se exige un turco cuidado y consistente.
- Asistente de escritura y reformulación en turco: puede reescribir o ampliar textos manteniendo un registro formal, aunque requiere revisión humana por su tendencia a la alucinación en datos factuales.
- Despliegue con Ollama en equipos de desarrollo: la model card incluye un Modelfile listo para usar, lo que facilita la integración en flujos internos de prueba y evaluación.
- Filtrado y clasificación conversacional ligera: puede mantener diálogos de aclaración antes de derivar a un sistema especializado, siempre que no se le exija razonamiento numérico ni seguimiento estricto de formatos.

## Benchmarks y rendimiento

Resultados 0-shot publicados por el autor con EleutherAI lm-evaluation-harness:

| Benchmark | Puntuación 0-shot | Nota |
|---|---:|---|
| TurBLiMP | 95,51 % | Formas irregulares 100 %; marcadores 100 %; sufijos colgantes 100 % |
| Belebele-TR | 70,56 % | Comprensión lectora en turco |
| XCOPA-TR | 68,00 % | Sentido común y causalidad |
| INCLUDE-TR | 53,28 % | Empresa 58,43 %; Ciencias Sociales 54,05 %; Ciencias 54,00 % |
| TurkishMMLU — Filosofía | 62,00 % | Muestra por asignatura |
| TurkishMMLU — Religión y Ética | 54,00 % | Muestra por asignatura |
| TurkishMMLU — Geografía | 49,00 % | Muestra por asignatura |
| TurkishMMLU — Historia | 42,00 % | Muestra por asignatura |
| TurkishMMLU — Lengua y Literatura Turca | 39,00 % | acc_norm |
| TurkishMMLU — Física/Biología/Matemáticas/Química | 33,00–37,00 % | Línea base v0.2.0 |
| XNLI-TR | 42,41 % | Inferencia en lenguaje natural |
| GSM8K | 0,68 % | Matemáticas verbales en inglés, 0-shot, flexible-extract |
| IFEval | Instrucción: laxa 36,09 %, estricta 33,24 %; prompt: laxa 25,59 %, estricta 21,48 % | Seguimiento formal de instrucciones 0-shot |

No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0 (~9,5 GB de pesos): en torno a 10–12 GB de VRAM para inferencia completa en GPU, más overhead de contexto.
- VRAM estimada para Q4_K_M (~5,6 GB de pesos): en torno a 7–8 GB de VRAM, apto para GPUs de consumo de gama alta.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0 con contexto amplio; RTX 4070 Ti / 4080 (12–16 GB) para Q4_K_M; A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 8 GB o más y con Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (Modelfile incluido), transformers ≥5 con torch y accelerate en bfloat16; no se documenta soporte nativo de vLLM ni TGI para los GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. Como referencia estructural, se puede contrastar con otros modelos abiertos de tamaño similar (7–9B) y enfoque multilingüe o específico de turco, pero sin cifras publicadas por el autor no es posible establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Elif-Bilge-9B-v0.2.0 | 9,03B | no disponible | bilge-community-1.0 | tr | GGUF en HF |
| Alternativas 7–9B genéricas | 7–9B | variable | variable | multilingüe | safetensors/GGUF |
| Modelos específicos de turco | no disponible | no disponible | no disponible | tr | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en matemáticas verbales (GSM8K 0,68 %) y en seguimiento formal de instrucciones (IFEval estricto 21–33 %), lo que desaconseja su uso en tareas que exijan cómputo numérico o formatos estrictos.
- Resultados moderados en conocimiento factual y cultural (INCLUDE-TR 53,28 %, TurkishMMLU en ciencias 33–37 %), con riesgo de alucinación en preguntas de dominio.
- Modelo monolingüe en turco: no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada; debe verificarse en la configuración del archivo concreto antes de desplegarlo en producción.
- Licencia bilge-community-1.0: es necesario revisar los términos en bilge.gov.tr/license antes de cualquier uso comercial; no es una licencia OSI estándar.
- No debe usarse como sustituto de evaluación experta en salud, derecho, seguridad u otras decisiones de alto impacto; las salidas importantes deben verificarse con fuentes independientes.
- La persona conversacional (Elif Bilge) no implica conciencia ni experiencia personal; debe encuadrarse como recurso de estilo.
- Sin datos publicados sobre sesgos demográficos o culturales más allá de la validación de estilo.
- Arquitectura, tokenizer y mapeo BOS/EOS/PAD deben confirmarse contra la configuración del archivo descargado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/GriMedya/Elif-Bilge-9B-v0.2.0-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Repositorio del autor en Hugging Face: https://huggingface.co/GriMedya
