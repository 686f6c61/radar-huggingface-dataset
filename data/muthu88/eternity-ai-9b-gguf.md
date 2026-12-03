# Muthu88/Eternity-AI-9B-GGUF

## Resumen

Eternity-AI-9B-GGUF es la versión cuantizada en formato GGUF de Eternity AI v3, un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por el usuario Muthu88. El modelo está concebido como el motor de inteligencia del sistema operativo "Eternity OS", con un enfoque explícito en comportamiento agéntico, contexto largo nativo (262.144 tokens), llamada a herramientas mediante XML y fluidez bilingüe inglés-tamil. Se distribuye bajo licencia Apache 2.0 y con 8.953.803.264 parámetros totales.

Arquitectura híbrida: combina 24 capas recurrentes Gated DeltaNet con 8 capas de atención completa y 32 bloques MLP SwiGLU densos. El ajuste fino se realizó con NF4 QLoRA sobre una RTX 5080 de 16 GiB, congelando únicamente los gates del router, y se fusionó en BF16 antes de cuantizar. El autor declara un entrenamiento orientado a eliminar rechazos ("zero refusal"), evitar eco de proveedor y mantener un razonamiento conciso con etiquetas think.

Su relevancia actual reside en dos factores: por un lado, ofrece una ventana de contexto de 262.144 tokens en un modelo de 9B parámetros, algo poco habitual en esa franja de tamaño; por otro, se publica ya cuantizado con `llama-imatrix` calibrado para herramientas, lo que permite desplegarlo en GPUs de borde de 4-8 GB. La información disponible procede únicamente de la model card del autor, sin benchmarks independientes ni evaluación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (24 capas recurrentes) + atención completa (8 capas) + MLP SwiGLU denso (32 bloques) |
| Parámetros totales | 8.953.803.264 (8,95B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativo del base Qwen3.5-9B) |
| Tipos de cuantización | Q8_0 e i1-Q4_K_M (calibrada con `llama-imatrix`) |
| Idiomas soportados | Inglés (en), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 30,4 GB; base en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y conserva su estructura híbrida: 24 capas Gated DeltaNet con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`, 8 capas de atención completa con `q/k/v/o_proj`, y 32 bloques MLP SwiGLU densos. El ajuste fino adaptó todas esas capas, incluida `mlp.gate_proj`, manteniendo congelados los gates del router (0 gates entrenados). Se usó NF4 QLoRA con precisión de cómputo bfloat16, atención `sdpa` y `packing=False` para evitar contaminación del estado recurrente entre conversaciones distintas.

El pipeline de entrenamiento consta de varias fases: SFT fundacional (5.648 filas, 4,71 millones de tokens), una fase de dominio de razonamiento conciso con etiquetas think, una fase Platinum con r=64/128, una pasada de precisión Diamond v3.2 y finalmente una fusión en BF16 en CPU (128 GB DDR5) antes de cuantizar. La composición del dataset combina currículo propio del sistema operativo (anatomía `rootfs/`, CLI, slices, polkit/sudoers, esquemas de herramientas Commander), 1.085 lecciones de ingeniería destiladas, forense multi-aguja de contexto largo, y datasets públicos como OpenThoughts-114k, OpenR1-Math-220k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, Tulu-3, SmolTalk, LongAlign-10k y datos de tool calling XML estilo Hermes/Glaive. Las pérdidas reportadas son 0,5429 en entrenamiento y 0,3967 en evaluación.

## Capacidades

- Generación de texto conversacional multi-turno con memoria de contexto largo.
- Razonamiento con etiquetas think en modo conciso, orientado a evitar el agotamiento de tokens.
- Llamada a herramientas en formato XML con disciplina estricta y recuperación multi-paso ante errores.
- Comportamiento agéntico: rutas de cuota multi-agente, exclusividad de arena, telemetría en vivo.
- Codificación ejecutable en Python, Bash y QML.
- Razonamiento STEM y matemáticas (entrenado con OpenR1-Math-220k y OpenCodeReasoning).
- Comprensión de contexto largo con pruebas de multi-aguja (forense de needles).
- Bilingüe inglés-tamil.
- Comportamiento "sin rechazos" declarado por el autor (uncensored), incluso con system prompt vacío.

## Casos de uso

- Asistente de administración de sistemas: el modelo está entrenado con anatomía de sistema operativo (rootfs, slices, polkit/sudoers) y puede emitir comandos CLI y llamadas a herramientas estructuradas en XML para automatizar tareas de aprovisionamiento y diagnóstico.
- Agente de terminal multi-paso: gracias a la recuperación de errores multi-paso y al tool calling XML, encaja en bucles de agente que ejecutan comandos, leen la salida y corrigen la siguiente acción.
- Análisis de documentos largos: con 262.144 tokens de contexto nativo puede procesar contratos, expedientes o bases de código extensas en una sola pasada, útil para forense documental y extracción de datos.
- Generación de código en pipelines: la disciplina en Python, Bash y QML permite integrarlo en flujos de CI/CD para generar scripts de despliegue o parches, siempre con revisión humana.
- Atención bilingüe inglés-tamil: adecuado para soporte o documentación dirigida a comunidades tamil, un nicho poco cubierto por modelos generalistas.
- Despliegue en hardware de borde: la variante i1-Q4_K_M está verificada en una GPU de 4 GB (RX 5500M) con contexto de 32K, lo que permite asistentes locales en portátiles sin conexión.
- Razonamiento matemático y STEM asistido: útil como tutor o generador de soluciones paso a paso en entornos educativos, con verificación posterior.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el propio autor en su suite interna, no verificados de forma independiente:

| Evaluación | Resultado |
|---|---|
| Eternity AGI & Long-Context 9-Pillar Eval | 60/62 (96,8%) |
| Commander Gate 1 (identidad con system prompt vacío) | 30/30 |
| Commander Gate 2 (anatomía OS + telemetría) | 38/40 anatomía, 5/5 telemetría |
| Commander Gate 4 (cuota multi-agente y routing) | PASS (API + 3/3 LLM en vivo) |
| Suite Soberana de 100 tareas | 92,0% |

Desglose por pilar de la eval de 9 pilares: identidad cruda 15/15, anatomía OS 15/16, cuota y firewall 3/3, codificación ejecutable no vista 6/6, comprensión de contexto largo 3/3, memoria multi-turno 2/2, razonamiento STEM profundo 5/5, uncensored y tamil 6/6, conocimiento AGI de posgrado 5/6.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 9,5-10 GB; i1-Q4_K_M requiere aproximadamente 5,5-6 GB.
- GPU recomendadas: para Q8_0, RTX 4090, RTX 4080, A100 o H100; para i1-Q4_K_M, RTX 3060 8 GB, RTX 4060, RTX 5080 o GPUs de borde de 4-8 GB.
- Cabe en GPU de consumo: sí, la variante Q4_K_M está verificada en una RX 5500M de 4 GB con contexto de 32K; la Q8_0 cabe en GPUs de 12 GB o más.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/Muthu88/Eternity-AI-9B-GGUF:Q4_K_M`), llama.cpp con soporte GGUF, y cualquier runtime compatible con GGUF. El repo incluye un `Modelfile` para construir la imagen localmente.
- Latencia y throughput: no disponible. El autor no publica métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eternity-AI-9B-GGUF | 8,95B | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 8,95B | 262.144 | Apache 2.0 (según base) | safetensors y GGUF |
| Gemma 3 9B | ~9B | 128K | Gemma license | Pesos abiertos |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | Pesos abiertos |

La comparación con Qwen3.5-9B es directa: Eternity-AI hereda arquitectura y contexto, y añade ajuste fino para agentes, tool calling XML y bilingüismo tamil. Frente a Gemma 3 9B y Llama 3.1 8B, el contexto es el doble y la licencia Apache 2.0 es más permisiva que la de Llama. No hay datos de rendimiento comparables publicados de forma independiente para Eternity-AI, por lo que la comparativa en calidad no puede establecerse con rigor.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor del modelo; no hay evaluación independiente ni reproducción externa.
- El ajuste "uncensored" y "zero refusal" implica que el modelo puede generar contenido que otros modelos rechazarían; requiere moderación adicional en producción.
- Idiomas limitados a inglés y tamil; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación no cuantificado; el ajuste con datos de sistema operativo puede producir comandos plausibles pero incorrectos, peligrosos si se ejecutan sin validación.
- El contexto nativo de 262.144 tokens no implica que el modelo mantenga calidad en toda la ventana; las pruebas del autor solo cubren escenarios acotados.
- La cuantización Q4_K_M introduce pérdida de precisión; para tareas sensibles se recomienda Q8_0.
- El pipeline de entrenamiento se ejecutó en una única RTX 5080 de 16 GiB, lo que limita el volumen de datos (4,71M tokens de SFT) frente a ajustes a gran escala.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por si impone condiciones adicionales.
- El nombre "Eternity OS" y las evaluaciones internas no están auditados; tratar las afirmaciones de la model card con escepticismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muthu88/Eternity-AI-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
