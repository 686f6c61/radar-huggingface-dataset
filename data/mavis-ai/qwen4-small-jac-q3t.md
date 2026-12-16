# mavis-ai/Qwen4-Small-JAC-Q3T

## Resumen

mavis-ai/Qwen4-Small-JAC-Q3T es una cuantización sin entrenamiento (data-free) del checkpoint Qwen4-35B-A3B-ja-clean de SkillBridge Inc., que a su vez es un fine-tune del Qwen4-35B-A3B del equipo Qwen de Alibaba. El modelo original es un transformer híbrido con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de imagen-texto a texto, con una longitud de contexto nativa de 1.048.576 tokens.

La particularidad de este empaquetado es que los expertos enrutados se almacenan como tensores con codificación trellis (Q3T), lo que exige los kernels de decodificación trellis del motor Q.E.L.V.A.R.I. integrado en R.E.V.I.S., la plataforma de IA local para macOS (Apple Silicon) de mavis-ai. Además, el modelo requiere una tabla de embeddings de n-gramas externa (bigramas y trigramas, 160.003.584 filas de 128 valores) que debe descargarse como repositorio aparte.

Es relevante porque ilustra una tendencia creciente: cuantizaciones específicas para hardware Apple Silicon con formatos propietarios (trellis) y decodificación especulativa mediante el módulo MTP del modelo original. No obstante, su compatibilidad está restringida a un único motor de inferencia, lo que limita su adopción fuera del ecosistema R.E.V.I.S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; 256 expertos enrutados con 8 activos por token + 1 experto compartido |
| Parametros totales | 35B (más 20B de tabla de embeddings de n-gramas y 2B del módulo MTP; el repo pesa 17,3 GB) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q3T (trellis-coded, 4-bit según tags); tabla NGram en Q8 (8-bit affine, grupo 32) o BF16 |
| Idiomas soportados | Japonés (fine-tune orientado a respuestas en japonés sin fragmentos mezclados de chino, hangul o inglés); idiomas del modelo base no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tensores trellis); tabla NGram en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, con un tamaño oculto de 2048, 256 expertos enrutados con 8 activos por token más un experto compartido, tamaño intermedio de experto de 512, vocabulario de 248.320 tokens y una tabla de embeddings de n-gramas de 20B parámetros leída en la capa 2 (bigramas y trigramas). Incluye un módulo MTP (multi-token prediction) de 2B parámetros que actúa como drafter para decodificación especulativa.

El fine-tune Qwen4-35B-A3B-ja-clean de SkillBridge Inc. se entrenó para evitar que las respuestas en japonés incluyeran fragmentos mezclados de chino, hangul o inglés. Según la model card de SkillBridge, el fine-tune obtiene 0,7613 en pfgen-bench frente a 0,7320 del modelo base, y reduce el chino simplificado mezclado a 5 de 300 respuestas en japonés frente a 138 de 300 del base (sin modo thinking, presence penalty 1,5). mavis-ai no reprodujo estas cifras. Sobre este checkpoint, mavis-ai aplicó únicamente cuantización trellis sin entrenamiento adicional (source revision `d5e2377554931fe176acede04299d147dbb3fc18`).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto de entrada.
- Razonamiento de múltiples pasos y capacidad de agente.
- Generación de código, matemáticas y seguimiento de instrucciones (según los benchmarks reportados por SkillBridge para el modelo base).
- Japonés como idioma principal del fine-tune, con menor contaminación de chino, hangul e inglés.
- Decodificación especulativa mediante el módulo MTP incluido.
- Contexto largo de 1.048.576 tokens.
- No se menciona soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente local en japonés sobre Mac: el modelo está diseñado para R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Apple Silicon; su fine-tune evita mezclar caracteres chinos o hangul en respuestas japonesas, algo crítico para aplicaciones japonesas de cara al usuario.
- Procesamiento de documentos largos con imágenes: con 1.048.576 tokens de contexto y entrada image-text-to-text, puede analizar contratos, informes o manuales extensos acompañados de figuras en una sola pasada.
- Agentes autónomos locales con privacidad: al ejecutarse íntegramente en macOS mediante R.E.V.I.S., es adecuado para flujos multiagente que no pueden enviar datos a la nube (sanidad, legal, finanzas).
- Generación de código asistida en japonés: el modelo mantiene capacidades de código del base (según SkillBridge) y responde en japonés limpio, útil para equipos de desarrollo japoneses.
- Atención al cliente en japonés con contexto largo: la ventana de 1M tokens permite mantener historiales extensos de conversación multi-turno sin truncar.
- Investigación sobre cuantización trellis y decodificación especulativa: el empaquetado sirve como referencia técnica para estudiar formatos Q3T y el uso del drafter MTP en Apple Silicon.
- Evaluación de modelos MoE con atención lineal (Gated DeltaNet) en entornos de recursos limitados: 3B parámetros activos reducen el coste computacional por token frente a modelos densos de tamaño comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible. La model card cita cifras del fine-tune de SkillBridge (no reproducidas por mavis-ai) medidas en NVIDIA H200 con vLLM:

| Benchmark | Qwen4-35B-A3B-ja-clean | Qwen4-35B-A3B (base) |
|---|---|---|
| pfgen-bench | 0,7613 | 0,7320 |
| Chino simplificado mezclado en respuestas japonesas | 5 de 300 | 138 de 300 |

Condiciones: sin modo thinking, presence penalty 1,5.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 17,3 GB, más la tabla NGram obligatoria (23,04 GB en Q8 o 40,96 GB en BF16). En total, aproximadamente 40 GB en Q8 o 58 GB en BF16 de memoria unificada.
- Hardware objetivo: Apple Silicon con macOS 27 o posterior (el motor Q.E.L.V.A.R.I. de R.E.V.I.S. v1.3.6). No se especifican modelos de chip concretos.
- GPU NVIDIA: no soportado; el modelo no funciona en vLLM, transformers, mlx-lm ni mlx-vlm.
- Opciones de despliegue: exclusivamente Q.E.L.V.A.R.I. (integrado en R.E.V.I.S. v1.3.6). Requiere colocar el repositorio NGram en una carpeta hermana del pack; si falta, la carga se rechaza con el código `unsupportedProfile`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor de inferencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-JAC-Q3T | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Solo Q.E.L.V.A.R.I. (R.E.V.I.S.) | Hugging Face |
| satost112/Qwen4-35B-A3B-ja-clean | 35B totales / 3B activos | 1.048.576 | No disponible | vLLM, transformers (según model card) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | No disponible | vLLM, transformers, mlx | Hugging Face |

La diferencia clave es la compatibilidad: el modelo original y el fine-tune de SkillBridge son ejecutables en stacks estándar, mientras que esta cuantización Q3T queda restringida a R.E.V.I.S. en Apple Silicon. No se dispone de benchmarks del modelo cuantizado para comparar rendimiento real.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere Q.E.L.V.A.R.I. en macOS 27 o posterior.
- Dependencia obligatoria de una tabla NGram externa (23 GB en Q8 o 41 GB en BF16); sin ella la carga se rechaza.
- La cuantización Q3T puede degradar la calidad respecto al checkpoint original; no hay benchmarks publicados del modelo cuantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, no evaluado en esta versión.
- El fine-tune está orientado al japonés; el comportamiento en otros idiomas no está documentado.
- Aunque la licencia es Apache 2.0, los derechos subyacentes pertenecen a SkillBridge Inc. y al equipo Qwen; mavis-ai no reclama propiedad.
- El modelo se distribuye sin entrenamiento adicional; cualquier problema de sesgo del modelo base persiste.
- Los datos de benchmarks citados provienen de SkillBridge y no han sido reproducidos por mavis-ai.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-JAC-Q3T
- Modelo base (fine-tune): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla NGram Q8 (estándar): `mavis-ai/Qwen4-Small-NGram-Q8`
- Tabla NGram BF16: `mavis-ai/Qwen4-Small-NGram`
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter): https://x.com/mavis_ai_jp
