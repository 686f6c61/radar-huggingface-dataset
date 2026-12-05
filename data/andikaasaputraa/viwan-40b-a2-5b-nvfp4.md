# Andikaasaputraa/viwan-40b-a2.5b-nvfp4

## Resumen

VIWAN 1 - 40B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Andikaasaputraa, con 39.785 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. Está diseñado para ofrecer respuestas concisas, estructuradas y directas, con capacidades de programación, resolución de problemas técnicos, análisis, escritura y conversación tanto en inglés como en indonesio.

El modelo emplea una arquitectura transformer con 49 capas (2 densas y 47 MoE), 256 expertos con 6 activos por token más un experto compartido, y una ventana de contexto de 262.144 tokens (256K). Combina atención completa en 14 capas con atención de ventana deslizante en 35 capas, lo que reduce el coste de la caché KV.

Su relevancia actual radica en la combinación de una ventana de contexto muy amplia con un coste de inferencia reducido (solo 2.5B parámetros activos), empaquetado en cuantización NVFP4 de 23 GB, lo que lo hace desplegable en GPUs de 32 GB. Incluye modo de razonamiento (thinking), soporte de tool calling y una licencia Apache 2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador: viwan) |
| Parámetros totales | 39.785.323.896 (~39.8B) |
| Parámetros activos | ~2.5B (6 de 256 expertos + 1 experto compartido por token) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | NVFP4, Q4_1, QAT-INT4, GGUF-NVFP4, MLX-BF16 |
| Idiomas soportados | Inglés e indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NVFP4), safetensors, MLX |

Otras especificaciones: 49 capas (2 densas + 47 MoE), hidden size 2.048, intermediate size denso 6.144, moe_intermediate_size 512, shared_expert_intermediate_size 1.024, 32 cabezas de consulta y 4 de KV (GQA) con head_dim 128, vocabulario de 150.144 tokens, atención mixta (14 capas full-attention + 35 de ventana deslizante con ventana 513). Solo texto, sin visión. Fecha de publicación: 21 de octubre de 2026.

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 49 capas, de las cuales 2 son densas y 47 son capas de mezcla de expertos. Cada capa MoE dispone de 256 expertos con 6 activos por token más un experto compartido siempre activo, lo que resulta en aproximadamente 2.5B parámetros activos sobre 39.8B totales. La atención es mixta: 14 capas usan atención completa y 35 usan atención de ventana deslizante con ventana de 513 tokens, lo que limita el coste de la caché KV a 28 KiB por token (solo las capas full-attention almacenan KV) más una caché constante de ventana deslizante de unos 35 MiB. El vocabulario es de 150.144 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. El modelo incluye un modo de razonamiento (thinking) para preguntas que requieren razonamiento paso a paso, y soporta tool calling. La model card indica que el modelo está diseñado para ser "honesto y crítico", declarando explícitamente cuando una suposición es errónea o la información es incompleta.

## Capacidades

- Generación de texto en inglés e indonesio con respuestas estructuradas y concisas.
- Programación y resolución de problemas técnicos (la model card cita SWE-bench y LiveCodeBench).
- Análisis y escritura.
- Modo de razonamiento (thinking) para preguntas que requieren razonamiento paso a paso.
- Soporte de tool calling / function calling.
- Conversación multi-turno con contexto de hasta 256K tokens.
- Declaración explícita de incertidumbre: el modelo indica cuando no sabe algo.
- Sin capacidades de visión (modelo solo texto).

## Casos de uso

- Asistencia de programación en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código y generación de parches, apoyándose en sus resultados en SWE-bench Verified (74.2%) y LiveCodeBench v6 (80.3%).
- Agentes de terminal y automatización: con Terminal-Bench 2.1 en 54.9% y soporte de tool calling, es adecuado para agentes que ejecutan comandos y resuelven tareas multi-paso en entornos de línea de comandos.
- Análisis de documentos largos: la ventana de 256K tokens permite procesar repositorios completos, contratos o informes extensos en una sola pasada, con una caché KV de solo 7 GiB a contexto completo.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo en inglés e indonesio, con respuestas directas y declaración de límites cuando la información es incompleta.
- Despliegue en hardware de consumo: la cuantización NVFP4 de 23 GB permite ejecutar el modelo en una GPU de 32 GB, lo que habilita asistentes locales de programación y análisis sin infraestructura de centro de datos.
- Generación y revisión de documentación técnica: redacción estructurada y concisa en inglés e indonesio, con capacidad de señalar supuestos erróneos en la documentación existente.
- Evaluación de instrucciones y formato: con IFEval de 95.1% en BF16, es adecuado para tareas que exigen cumplimiento estricto de formato e instrucciones (extracción estructurada, generación de JSON, etc.).

## Benchmarks y rendimiento

Resultados publicados por el autor para los pesos completos (no para la variante cuantizada de Ollama). Metodología: temperatura 1.0, top-p 0.95, top-k 20; las puntuaciones agénticas son medias pass@1 de al menos 5 ejecuciones.

| Benchmark | BF16 | NVFP4 |
|---|---|---|
| IFEval | 95.1% | 94.6% |
| SWE-bench Pro v2 | 89.7% | 88.5% |
| IFBench | 89.2% | 88.1% |
| LiveCodeBench v6 | 80.3% | 80.8% |
| SWE-bench Verified | 74.2% | 74.1% |
| Terminal-Bench 2.1 | 54.9% | 53.7% |

Las mediciones propias del autor (Identity, Custom, Multilingual, GSM8K, MATH, AIME, Speed) figuran como "coming soon" en la model card, por lo que no hay datos disponibles de matemáticas ni de velocidad.

## Requisitos de hardware

Cifras estimadas por el autor a partir del tamaño de archivo y la configuración del modelo, no medidas directamente.

- VRAM mínima con contexto corto (~4K): ±25 GB, es decir, una GPU de 32 GB en la práctica.
- RAM en modo solo CPU con contexto corto (~4K): ±27 GB.
- VRAM con contexto completo de 256K: ±32 GB.
- Caché KV: 28 KiB por token (solo capas full-attention) más una caché constante de ventana deslizante de ±35 MiB. Por contexto: 112 MiB a 4.096 tokens, 896 MiB a 32.768, 3.5 GiB a 131.072 y 7 GiB a 262.144.
- GPU recomendadas: no especificadas por el autor; por VRAM, una GPU de 32 GB (por ejemplo, clase RTX 5090 o profesional de 32 GB) es el mínimo práctico indicado.
- Cabe en GPU de consumo de 32 GB con cuantización NVFP4 (23 GB de pesos).
- Opciones de despliegue: Ollama (requiere v0.40.9 o superior), GGUF (llama.cpp), MLX (BF16, 80 GB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con alternativas de la misma categoría, y no se han facilitado datos de otros modelos MoE de tamaño similar para contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo solo texto: no admite visión, audio ni otras modalidades.
- Idiomas limitados a inglés e indonesio; no se declara soporte de castellano ni de otros idiomas.
- Los benchmarks publicados proceden del propio autor; no hay verificación independiente en la información disponible.
- No hay datos publicados de matemáticas (GSM8K, MATH, AIME), velocidad ni evaluación multilingüe; figuran como pendientes.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card afirma que el modelo declara cuando no sabe algo, pero no se aportan métricas de calibración.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Las cifras de hardware son estimaciones derivadas del tamaño de archivo y la configuración, no mediciones reales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo tiene fecha de publicación futura (octubre de 2026), lo que limita la evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos completos del repositorio por si el autor añade restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-40b-a2.5b-nvfp4
- Ollama: `NJIR/viwan:1.0-40b-a2.5b` (no se ha proporcionado URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
