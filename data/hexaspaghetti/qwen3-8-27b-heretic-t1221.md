# HexaSpaghetti/Qwen3.8-27B-Heretic-T1221

## Resumen

Qwen3.8-27B-Heretic-T1221 es una variante "decensored" (abliterated) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario HexaSpaghetti mediante la herramienta Heretic v2.1.0. El objetivo es eliminar los comportamientos de rechazo del modelo original preservando al máximo sus capacidades, aplicando una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 5 a 52 de la red. El resultado declarado es una reducción de rechazos de 98/100 a 6/100 con una divergencia KL de solo 0,0220 respecto al original.

El modelo base es un transformer causal denso de 27.356 millones de parámetros con codificador de visión, pensado para tareas de razonamiento, código, trabajo profesional y agentes de horizonte largo. Emplea una arquitectura híbrida con capas Gated DeltaNet (atención lineal) intercaladas con capas de Gated Attention clásica, y soporta de forma nativa contexto de 262.144 tokens, extensible hasta 1.000.000.

Es relevante ahora porque combina tres elementos poco habituales: un modelo multimodal de 27B con contexto muy largo, un proceso de ablación reproducible (el autor publica los parámetros y el directorio de reproducción) y licencia Apache 2.0, lo que facilita su uso comercial e investigación sin las restricciones de los modelos con cláusulas de uso aceptable adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; layout híbrido 16 × (3 × Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); repo de 54,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con 64 capas, dimensión oculta de 5120 y embedding de 248.320 tokens (con padding). La innovación estructural es el layout híbrido: por cada bloque de cuatro capas, tres usan Gated DeltaNet (atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128) y una usa Gated Attention clásica (24 cabezas para Q, 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La FFN tiene dimensión intermedia de 17.408. Incorpora además Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa nativa.

El modelo original se entrena en dos fases (pre-entrenamiento y post-entrenamiento) e incluye un codificador de visión que le permite procesar imágenes y vídeos. Sobre esa base, esta variante aplica una ablación de rangos arbitrarios (ARA) con los parámetros declarados: start_layer_index 5, end_layer_index 52, preserve_good_behavior_weight 0,2171, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 1,0531 y neighbor_count 2. El proceso es reproducible y el autor incluye instrucciones en el directorio `reproduce` del repositorio. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" activado por defecto, desactivable por petición y ajustable mediante `reasoning_effort`.
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Generación y razonamiento de código, con mejoras declaradas en tareas de programación y trabajo profesional.
- Ejecución de agentes autónomos: planificación, manejo de feedback del entorno y finalización de tareas de horizonte largo.
- Soporte de tool calling y function calling, con compatibilidad con harnesses y herramientas de desarrollo populares.
- Retención de contexto de razonamiento entre mensajes históricos mediante `preserve_thinking`.
- Capacidades multilingües: no detalladas en la información disponible.
- Comportamiento "decensored": reducción drástica de rechazos (6/100 frente a 98/100 del original).

## Casos de uso

- Agentes de automatización de tareas largas: con 262.144 tokens de contexto nativo y planificación autónoma, el modelo puede mantener el estado de un flujo de trabajo de decenas de pasos sin perder el hilo, integrándose en orquestadores tipo LangGraph o similares.
- Análisis de documentos técnicos y diagramas: al ser vision-language nativo, permite extraer información de planos, gráficos STEM y PDFs escaneados en un mismo pipeline sin modelos auxiliares de OCR.
- Generación de código en producción: el soporte de tool calling y la compatibilidad con vLLM y SGLang permiten integrarlo en pipelines de CI/CD para revisión, generación de tests y refactorización automatizada.
- Investigación sobre alineación y seguridad: al ser una ablación reproducible con parámetros publicados, sirve como caso de estudio controlado para medir el efecto de la eliminación de rechazos sobre capacidades y sesgos.
- Asistencia conversacional sin fricción: útil en entornos donde los rechazos del modelo base interrumpen tareas legítimas (ficción, guiones, análisis de contenido sensible), con la advertencia de que requiere supervisión humana.
- Procesamiento de vídeo de larga duración: la ventana de contexto extensible a 1M tokens y la comprensión de vídeo permiten resumir o extraer eventos de grabaciones de hasta una hora en una sola pasada.
- Despliegue on-premise con requisitos de privacidad: la licencia Apache 2.0 y los pesos abiertos permiten ejecutarlo en infraestructura propia sin depender de APIs externas.

## Benchmarks y rendimiento

Los únicos datos de benchmarks publicados en la información disponible son los de la ablación, no los del modelo base:

| Metrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Rechazos | 6/100 | 98/100 |
| Divergencia KL | 0,0220 | 0 (por definición) |

La model card del modelo base incluye una tabla comparativa frente a Qwen3.6-27B y Qwen3.7-Plus, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 80 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 28-30 GB de VRAM, viable en una RTX 5090 (32 GB) o A6000 (48 GB).
- En cuantización de 4 bits: aproximadamente 14-16 GB, cabe en RTX 4090 (24 GB) y RTX 4080 (16 GB) con contexto reducido.
- GPU recomendadas para producción: H100 80GB, A100 80GB, L40S 48GB; para desarrollo, RTX 4090 o RTX 5090.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed según la model card del base; llama.cpp y Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de Gated DeltaNet (atención lineal) y MTP debería reducir el coste de contexto largo frente a atención cuadrática pura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-T1221 | 27,36B | 262K (1M ext.) | Si | Apache 2.0 | Variante abliterated, 6/100 rechazos |
| Qwen3.8-27B (original) | 27B | 262K (1M ext.) | Si | Apache 2.0 | 98/100 rechazos, referencia de comportamiento |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible | Generación anterior citada en la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | Modelo propietario de la familia, citado en la model card |

No se dispone de datos de benchmarks del modelo base ni de los comparadores en la información proporcionada, por lo que la comparación de rendimiento queda limitada a la métrica de rechazos y divergencia KL.

## Limitaciones y advertencias

- La ablación elimina los rechazos del modelo, lo que implica que puede generar contenido dañino, ilegal o NSFW sin filtro; no es apto para despliegues públicos sin moderación externa.
- La divergencia KL de 0,0220 indica un cambio medible en la distribución de salida; pueden aparecer degradaciones sutiles en tareas de razonamiento o código no capturadas por la métrica de rechazos.
- Riesgo de alucinación inherente a los modelos de 27B, no cuantificado en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante decensored puede chocar con políticas de plataformas, términos de servicio de proveedores cloud y normativa local sobre contenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente del proceso de ablación.
- La fecha de creación indicada (2026-12-05) es posterior a la fecha actual, lo que sugiere que los metadatos pueden no ser fiables; conviene verificar la integridad de los pesos antes de usarlos en producción.
- No hay información sobre sesgos específicos introducidos o amplificados por la ablación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HexaSpaghetti/Qwen3.8-27B-Heretic-T1221
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablación): https://heretic-project.org
- Qwen Cloud (servicio gestionado del base): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Directorio de reproducción: `reproduce/README.md` dentro del repositorio de Hugging Face
