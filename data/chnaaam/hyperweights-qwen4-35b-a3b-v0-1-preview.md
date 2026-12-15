# chnaaam/hyperweights-qwen4-35B-A3B-v0.1-preview

## Resumen

hyperweights-Qwen4-35B-A3B-v0.1-preview es una cuantización extrema del modelo Qwen4-35B-A3B de Alibaba (Qwen Team), publicada por el usuario chnaaam bajo el proyecto hyperweights. Comprime el modelo de lenguaje completo a 2,08 bits por peso, pasando de 112,75 GB en BF16 a un único archivo de 14,69 GB (7,68x de reducción), manteniendo todos los componentes del modelo original: capas MoE, embeddings y el módulo nativo de predicción multi-token (MTP).

El modelo está diseñado para reducir drásticamente los requisitos de memoria sin degradar la calidad. Según la model card, la retención media frente al modelo BF16 es del 100,28% en GPQA Diamond, BFCL, LongBench v2 y LiveCodeBench, con mejoras en tool calling (BFCL +3,39 puntos) e instrucciones (IFEval +3,57 puntos). Es relevante porque permite ejecutar un modelo MoE de clase 35B en menos de 15 GB, lo que lo hace viable en GPUs de consumo.

La publicación es una versión preview (v0.1) y el autor señala que todavía no hay soporte completo en runtimes estándar como llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con módulo nativo de predicción multi-token (MTP) |
| Parámetros totales | 35B (clase); 14.660.651.380 parámetros en los pesos del repositorio cuantizado |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2,08 bits por peso (formato propietario hyperweights, GGUF) |
| Idiomas soportados | no disponible (el autor indica que trabaja en mejorar calidad multilingüe, incluidos coreano y japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 14,69 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4 de Alibaba. El repositorio cuantizado conserva la arquitectura completa: capas MoE, embeddings y el módulo nativo de predicción multi-token (MTP). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica destacable es el esquema de compresión hyperweights, que reduce todos los tensores almacenados (incluidos embeddings, MTP, escalas y metadatos) a 2,08 bits por peso. El autor afirma que la cuantización mantiene calidad de nivel BF16 y que el archivo es autocontenido, sin necesidad de los pesos BF16 originales. No se detalla el algoritmo de cuantización ni si se aplicó ajuste posterior (fine-tuning) para recuperar calidad.

## Capacidades

- Generación de texto y razonamiento, con resultados destacados en matemáticas de competición (AIME 2025: 92,50 frente a 92,08 del BF16).
- Generación de código, con rendimiento casi idéntico al BF16 en LiveCodeBench (63,78 frente a 64,00).
- Tool calling y function calling, con mejora sobre el modelo original en BFCL (76,64 frente a 73,25).
- Seguimiento de instrucciones, con mejora en IFEval (84,84 frente a 81,27).
- Manejo de contexto largo, con mejora en LongBench v2 (70,71 frente a 70,26).
- Razonamiento de múltiples pasos y tareas agénticas, aunque con degradación en tareas de codificación agéntica larga (DeepSWE: 32,74 frente a 43,81, retención del 74,75%).
- Capacidades multilingües limitadas según el propio autor, que planea mejorarlas en coreano y japonés.
- No se mencionan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Despliegue en GPU de consumo: al ocupar menos de 15 GB, el modelo puede ejecutarse en tarjetas como RTX 4090 (24 GB) o RTX 3090, permitiendo razonamiento y generación de código de clase 35B en hardware local.
- Asistentes de código en local: el rendimiento en LiveCodeBench prácticamente idéntico al BF16 lo hace adecuado para autocompletado y generación de código en entornos sin conexión o con requisitos de privacidad.
- Tool calling en pipelines de agentes: la mejora en BFCL (+3,39 puntos) lo hace atractivo para sistemas que integran llamadas a funciones y herramientas en flujos automatizados.
- Procesamiento de documentos largos: el rendimiento en LongBench v2 ligeramente superior al BF16 permite resumir y analizar documentos extensos dentro de la ventana de contexto del modelo.
- Investigación y evaluación de cuantizaciones extremas: útil para estudiar el impacto de 2 bits por peso en modelos MoE y comparar con otras técnicas de compresión.
- Razonamiento matemático en entornos con recursos limitados: AIME 2025 al 100,45% de retención permite usar el modelo para tareas de matemáticas competitivas sin acceso a infraestructura de gran escala.
- Prototipado rápido de aplicaciones de texto: el archivo único y autocontenido simplifica la distribución y el despliegue en entornos de desarrollo.

## Benchmarks y rendimiento

| Benchmark | Qwen4 (BF16) | hyperweights | Retención |
|---|---:|---:|---:|
| GPQA Diamond | 84,28 | 81,06 | 96,18% |
| BFCL | 73,25 | 76,64 | 104,63% |
| LongBench v2 | 70,26 | 70,71 | 100,64% |
| LiveCodeBench | 64,00 | 63,78 | 99,65% |
| Media | | | 100,28% |
| AIME 2025 | 92,08 | 92,50 | 100,45% |
| IFEval | 81,27 | 84,84 | 104,40% |
| DeepSWE | 43,81 | 32,74 | 74,75% |
| KMMLU | 73,07 | 67,85 | 92,86% |

El autor indica que el extremo inferior del intervalo de confianza al 95% de la retención media se mantiene en 97,84%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB para cargar el archivo completo de 14,69 GB, más memoria adicional para el contexto KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o superiores; A100 y H100 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM.
- Opciones de despliegue: el autor indica que el soporte en runtimes estándar como llama.cpp está en desarrollo; no se especifican opciones de despliegue confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hyperweights-Qwen4-35B-A3B-v0.1-preview | 35B (clase) | no disponible | Apache 2.0 | GGUF, 2,08 bpw | Cuantización de Qwen4-35B-A3B |
| Qwen4-35B-A3B (BF16) | 35B (clase) | no disponible | Apache 2.0 | BF16, 112,75 GB | Modelo base original |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B (clase) | no disponible | Apache 2.0 | GGUF (Q4, Q8, etc.) | No se dispone de datos concretos en la información proporcionada |

No se dispone de información sobre benchmarks de otras cuantizaciones del mismo modelo base para una comparación directa.

## Limitaciones y advertencias

- Degradación notable en tareas de codificación agéntica larga: DeepSWE cae al 74,75% de retención (32,74 frente a 43,81), el punto más débil reportado.
- Caída en conocimiento multilingüe: KMMLU al 92,86% de retención; el autor reconoce que la calidad multilingüe necesita mejora.
- Estado preview (v0.1): no hay soporte completo en runtimes estándar como llama.cpp, lo que limita su uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas sobre alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B (también Apache 2.0) y no es una publicación oficial de Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación de la comunidad.
- No se detalla el algoritmo de cuantización ni la metodología de evaluación, lo que dificulta reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/chnaaam/hyperweights-qwen4-35B-A3B-v0.1-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
