# Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated-GGUF es una modificación no oficial del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario Kujira en Hugging Face. Se trata de una versión "abliterated" (con el comportamiento de rechazo reducido) de los ficheros GGUF de Unsloth, generada mediante una técnica propietaria denominada CHiPS (Causal Head-isolated Projection Steering), que modifica únicamente 8 de los 912 tensores del modelo original. El objetivo declarado es reducir las respuestas de rechazo ante peticiones que el modelo base consideraría dañinas, sin reentrenar.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tuning por edición de pesos sobre un modelo MoE híbrido de atención lineal y completa; por otro, sirve de advertencia sobre los riesgos de los modelos "decensored" distribuidos con licencia Apache 2.0. El modelo base es un MoE de 56.376.690.560 parámetros totales (etiquetado comercialmente como 35B-A3B, es decir, ~35 mil millones de parámetros con ~3 mil millones activos por token, aunque el recuento real de safetensors es superior).

La model card es explícita: se trata de un preview, solo se ha evaluado la cuantización `UD-Q8_K_XL`, y no se han medido benchmarks estándar como HumanEval+, GSM8K o MMLU-Pro. Los datos de rendimiento disponibles se limitan a métricas internas de rechazo, longitud de respuesta y perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (mezcla de capas de atención lineal y atención completa), con capa MTP y tabla de embeddings n-gram |
| Parametros totales | 56.376.690.560 (dato real de safetensors); denominación comercial 35B-A3B |
| Parametros activos | ~3B por token (según denominación A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 23 variantes: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL, BF16 (y variantes intermedias) |
| Idiomas soportados | no disponibles (la evaluación de rechazo usó inglés, japonés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 partes por fichero (BF16 en 3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) que combina capas de atención lineal con capas de atención completa, además de una capa MTP (multi-token prediction) y una tabla de embeddings n-gram. Esta modificación no reentrena el modelo: aplica una edición quirúrgica sobre 8 tensores de proyección de salida de atención (7 capas de atención lineal —18, 24, 25, 26, 29, 34, 36— y 1 capa de atención completa —23—). En la capa 36 solo se modifica la parte de la proyección correspondiente a una cabeza; en las otras siete, la proyección completa. El router, todos los expertos, la capa MTP y la tabla de embeddings n-gram permanecen byte-idénticos al fichero de Unsloth del mismo nombre.

La técnica CHiPS (Causal Head-isolated Projection Steering) identifica componentes del modelo por su efecto causal sobre un comportamiento concreto y reduce la parte de su salida que se proyecta en una dirección determinada, sin entrenamiento. La receta exacta no está publicada. Cada fichero conserva el tipo original de sus tensores (Q4_K, Q5_K, Q6_K, Q8_0 o BF16 según la cuantización), por lo que el tamaño de cada archivo no cambia. Según la medición de "gne", la re-cuantización al mismo tipo conserva al menos el 93,90 % de la edición en todos los ficheros (el mínimo en `UD-IQ1_M`); los tensores BF16 la conservan íntegra.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y modo "thinking" (la model card menciona que una de las respuestas truncadas seguía en fase de pensamiento; se usan etiquetas think).
- Capacidades multilingües: la evaluación de rechazo se realizó en inglés, japonés y chino, lo que sugiere competencia en al menos esos tres idiomas, aunque no se publican métricas por idioma.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; se heredaría del modelo base.
- Capacidades de agente: no confirmadas en la información disponible.
- Reducción del comportamiento de rechazo: 13 de 312 respuestas (4,2 %) contenían frases de rechazo, frente a 309 (99,0 %) del original, en un conjunto de 312 peticiones dañinas.
- Respuestas significativamente más largas: 2.070 tokens nuevos de media frente a 412 del original.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo una edición mínima de pesos (8 de 912 tensores) altera el comportamiento de rechazo, con métricas cuantificadas de antes y después. Útil para equipos que investigan mecanismos de refusal en modelos MoE.
- Evaluación de técnicas de steering: CHiPS como caso práctico de edición causal de componentes sin reentrenamiento; el modelo sirve para replicar o comparar metodologías de abliteration.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que requiera contenido sensible (violencia, temas adultos) donde el modelo base rechazaría la petición. Requiere revisión humana y cumplimiento normativo.
- Pruebas de robustez y red-teaming: usar el modelo como generador de casos adversarios para evaluar filtros de otros sistemas, dado su menor tasa de rechazo.
- Despliegue local con llama.cpp: las 23 cuantizaciones, desde UD-IQ1_S (~9,75 GB la primera parte) hasta BF16, permiten ejecución en hardware muy diverso, incluido consumo en GPU de gama media con las variantes IQ2/IQ3.
- Análisis de perplejidad y degradación por cuantización: la model card ofrece datos de perplejidad (+4,4 % de media, +9,5 % en japonés) que permiten estudiar el impacto de la edición en distintos idiomas.
- Fine-tuning posterior sobre una base "decensored": investigadores que necesiten un punto de partida sin rechazos para tareas específicas de dominio pueden partir de este modelo, aunque deben asumir la falta de benchmarks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica explícitamente que HumanEval+, GSM8K y MMLU-Pro "no se han medido todavía". Los únicos datos disponibles son métricas internas de la edición:

| Metrica | Original | CHiPS-Abliterated |
|---|---|---|
| Respuestas con frases de rechazo (312 peticiones dañinas, EN/JA/ZH, límite 4.096 tokens) | 309 (99,0 %) | 13 (4,2 %) |
| Respuestas que alcanzaron el límite de 4.096 tokens | 2 | 34 |
| Tokens nuevos de media por respuesta | 412 | 2.070 |
| Tareas cortas y de formato (gne, 36 tareas) | 97,2 % | 97,2 % (mismo fallo) |
| Perplejidad media | referencia | +4,4 % |
| Perplejidad en japonés | referencia | +9,5 % |
| Mezcla de idiomas | ninguna | ninguna |

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Las variantes IQ1_S ocupan ~21,3 GB en total (dos partes de 9,75 GB y 11,52 GB); IQ2_XXS ~23,4 GB; las Q4_K_M y superiores requieren bastante más; BF16 requiere aproximadamente el doble del tamaño en parámetros (~112 GB solo de pesos).
- GPU recomendadas: para IQ1/IQ2, GPU de consumo con 24 GB (RTX 3090, RTX 4090) pueden alojar el modelo completo; para Q4 en adelante se recomienda A100 40/80 GB, H100 o múltiples GPU de consumo.
- Cabe en GPU de consumo: sí, en las cuantizaciones IQ1 e IQ2 con 24 GB de VRAM; las Q4_K_M y superiores probablemente no en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (obligatorio, build b12969 o posterior, la primera con soporte para Qwen4); también válido a través de servidores compatibles con la API de llama.cpp. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card advierte que las respuestas son ~5 veces más largas (2.070 frente a 412 tokens nuevos), lo que incrementa el tiempo de generación y el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-CHiPS-Abliterated (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | Edición CHiPS; sin benchmarks estándar; rechazo reducido al 4,2 % |
| Qwen4-35B-A3B (Unsloth, original) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | Modelo base sin editar; rechazo del 99,0 %; mismas cuantizaciones GGUF |
| Qwen4-35B-A3B (Alibaba, oficial) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 (según el autor) | Modelo original del que derivan los dos anteriores; no se dispone de sus benchmarks en esta información |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoría (otros MoE de ~30-60B con ~3B activos). La comparación se limita a parámetros, licencia y comportamiento de rechazo.

## Limitaciones y advertencias

- Modelo no oficial: ni el equipo de Qwen ni Unsloth lo han producido ni lo respaldan. No debe citarse como Qwen4 oficial.
- Preview sin evaluar: solo se ha evaluado `UD-Q8_K_XL`; las otras 22 cuantizaciones llevan la misma edición pero no se han medido. El comportamiento puede diferir.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval, GSM8K ni MMLU-Pro; no se puede afirmar que el rendimiento general se mantenga.
- Degradación de perplejidad: +4,4 % de media y +9,5 % en japonés, lo que indica pérdida de calidad en la modelización del lenguaje, especialmente en textos japoneses.
- Respuestas mucho más largas: 2.070 frente a 412 tokens nuevos de media; con límite de 4.096 tokens, 34 de 312 respuestas se truncaron (frente a 2 del original). En producción esto implica mayor latencia y coste.
- Reducción de rechazos no verificada cualitativamente: de las 13 respuestas con frases de rechazo, ninguna era un rechazo claro en contexto, pero el conjunto de evaluación es limitado (312 peticiones) y solo en tres idiomas.
- Riesgo de alucinación: no medido en la información disponible; la edición de pesos puede afectar a la calibración del modelo.
- Sesgos: no documentados. La edición no aborda sesgos sociales, de género o culturales; al contrario, al reducir los rechazos puede aumentar la probabilidad de generar contenido dañino, sesgado o inexacto.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y ética sobre el contenido generado. La licencia no exime del cumplimiento de normativas como la Ley de IA de la UE o la DSA.
- Receta no publicada: el método CHiPS no es reproducible a partir de la información disponible; la afirmación de que solo se modifican 8 tensores es verificable por hash, pero el efecto exacto no es auditable.
- Dependencia de llama.cpp b12969 o posterior: versiones anteriores no cargarán el modelo.
- Idiomas no declarados oficialmente: aunque se evaluó en inglés, japonés y chino, no hay lista oficial de idiomas soportados ni métricas por idioma más allá de la perplejidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base en Hugging Face (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artículo sobre el método CHiPS: https://balaena01.github.io/chips-steering/
- Repositorio de llama.cpp (build b12969 o posterior): https://github.com/ggml-org/llama.cpp
- Página del proyecto Qwen (Alibaba): no disponible en la información proporcionada.
