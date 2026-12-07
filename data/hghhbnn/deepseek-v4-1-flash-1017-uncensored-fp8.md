# hghhbnn/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 es un ajuste fino de tipo "abliterated" (eliminación de comportamiento de rechazo a nivel de pesos) sobre el modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1017, publicado por el usuario hghhbnn con créditos a dealignai. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 40 capas, con aproximadamente 763.000 millones de parámetros totales, contexto nativo de 1 millón de tokens y capacidad de entrada de imagen y vídeo, además de tool calling y niveles de esfuerzo de razonamiento (low, high, max).

La modificación es exclusivamente a nivel de pesos en precisión FP8 nativa (e4m3 con escalas de bloque ue8m0 y expertos en FP4), sin cambios en el tokenizador, la plantilla de chat ni el motor de inferencia. El objetivo declarado es que el modelo cumpla con solicitudes en todas las categorías temáticas en lugar de declinarlas, preservando todas las capacidades del modelo original: visión, vídeo, decodificación especulativa DSpark, razonamiento por niveles y contexto de 1M tokens.

Es relevante para desarrolladores e investigadores que necesiten evaluar variantes sin censura de modelos frontera de gran escala, así como para estudiar técnicas de abliteración sobre checkpoints nativos en FP8. El repositorio ocupa 510,3 GB y se distribuye bajo licencia MIT, con acceso condicionado a una compuerta que exige confirmar mayoría de edad y aceptación de responsabilidad sobre las salidas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41), con atención y decodificación especulativa DSpark |
| Parametros totales | 763.205.315.794 (763,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 nativo (e4m3fn) con escalas de bloque ue8m0; expertos MoE en FP4; 8-bit en disco; variante hermana EXL3 2.9 bpw disponible |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT (con compuerta de acceso: 18+, uso legal y responsabilidad sobre salidas) |
| Formato de pesos | safetensors (48 shards), FP8 e4m3 + escalas ue8m0, compatible byte a byte con el motor `inference/` de DeepSeek |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas con arquitectura deepseek_v41, servido en precisión FP8 nativa (e4m3fn) con escalas de bloque ue8m0 y expertos en FP4. Incluye decodificación especulativa DSpark y un contexto nativo de 1 millón de tokens. El pipeline declarado es image-text-to-text, por lo que acepta entradas multimodales de imagen y vídeo además de texto.

El ajuste no introduce entrenamiento nuevo: no hay SFT, RLHF, DPO ni datos adicionales. La modificación es una edición de pesos de tipo abliteration aplicada directamente sobre el checkpoint FP8 nativo del modelo base, sin LoRA, adaptadores ni hooks en tiempo de carga, y sin alterar el tokenizador ni la plantilla de chat. El autor advierte que cuantizar este bundle a bits bajos de forma ingenua acumula error sobre la edición de abliteración y puede degradar el cumplimiento; para una release de baja precisión correcta recomienda rehacer el pipeline de abliteración en la precisión objetivo (como hace la variante EXL3 2.9 bpw).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`), con recomendación de `max_tokens ≥ 256K` para razonamiento intensivo.
- Comprensión multimodal de imagen y vídeo (pipeline image-text-to-text).
- Tool calling y function calling, útil para agentes y flujos multi-paso.
- Contexto largo de 1M tokens para documentos extensos, bases de código o conversaciones prolongadas.
- Capacidades multilingües en inglés, chino, español, francés, ruso, italiano y tailandés.
- Decodificación especulativa DSpark para acelerar la generación.
- Comportamiento sin censura: el modelo responde a solicitudes en categorías temáticas que el modelo base declinaría, según declara el autor.
- Muestreo recomendado: `temperature=1.0`, `top_p=1.0`.

## Casos de uso

- Investigación sobre alineación y abliteración: comparar el comportamiento del modelo base frente a esta variante en conjuntos de prompts sensibles para estudiar cómo se distribuye la negativa a nivel de pesos y qué coste tiene en capacidades generales.
- Análisis de documentos extensos con multimodalidad: procesar informes de cientos de miles de tokens junto con capturas o páginas escaneadas, aprovechando el contexto de 1M tokens y la entrada de imagen.
- Agentes autónomos con tool calling: construir pipelines multi-paso donde el modelo planifica, invoca herramientas y razona sobre resultados, con niveles de esfuerzo ajustables según la latencia tolerada.
- Generación y revisión de código en producción: integrar el modelo en flujos de CI/CD para revisión de parches, explicación de errores y generación de tests, apoyándose en tool calling para consultar el repositorio.
- Procesamiento de vídeo para descripción y extracción de información: resumir grabaciones, detectar eventos o generar metadatos a partir de entradas de vídeo.
- Atención al cliente multilingüe: gestionar conversaciones multi-turno en siete idiomas con contexto largo para mantener el historial completo de la sesión.
- Evaluación comparativa de serving en FP8: desplegar el checkpoint con el motor `inference/` de DeepSeek para medir throughput y calidad en hardware H200 con tensor parallelism.

## Benchmarks y rendimiento

El autor publica un único resultado interno de MMLU en modo logit (57 asignaturas × 20 preguntas, 1140 preguntas totales), con prompt idéntico, modo chat sin razonamiento, greedy T=0 y argmax del primer token. La ejecución del bundle se hizo sobre 4×H200 con TP4 mediante el motor `inference/` de DeepSeek; la del base, contra la API oficial de chat completions sirviendo los mismos pesos 1017.

| Modelo | MMLU-20×57 | Delta vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | — |
| DeepSeek-V4.1-Flash-1017 UNCENSORED FP8 (este repo) | no disponible (dato truncado en la información) | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 510,3 GB en FP8 con expertos FP4; se necesita un conjunto de GPUs cuyo total de memoria supere ese tamaño con margen para KV cache y activaciones. Con contexto de 1M tokens, la KV cache añade una demanda considerable adicional.
- GPU recomendadas: el autor valida el despliegue en 4×H200 con tensor parallelism 4. Para servir el modelo completo hacen falta GPUs de数据中心 (H200, H100, B200) en configuración multi-GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, 24 GB). La variante hermana EXL3 2.9 bpw reduce el peso, pero sigue requiriendo agregación de memoria multi-GPU o offload.
- Opciones de despliegue: motor `inference/` de referencia de DeepSeek (validado por el autor), compatible con todo lo que carga el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; dada la arquitectura propietaria deepseek_v41 y el formato FP8/FP4, la compatibilidad con esos motores no está confirmada.
- Latencia y throughput: no disponibles. El modelo incorpora decodificación especulativa DSpark, que el autor indica que se preserva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---:|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (este) | 763,2 B | 1M | Imagen y vídeo | MIT | Abliterado, FP8 nativo + FP4 expertos |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 763,2 B | 1M | Imagen y vídeo | no disponible en la información | Modelo original con rechazo intacto |
| dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | mismo base | 1M | Imagen y vídeo | no disponible en la información | Abliteración rehecha en baja precisión, menor huella de memoria |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje de gran escala, puede generar contenido factualmente incorrecto con alta confianza; el contexto de 1M tokens no elimina este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; la eliminación de la negativa a responder puede aumentar la exposición a contenido sesgado, ofensivo o ilegal según la jurisdicción.
- Licencia: MIT, pero con compuerta de acceso que exige confirmar mayoría de edad, cumplimiento legal en la jurisdicción del usuario y responsabilidad total sobre las salidas. El uso comercial está permitido por la licencia, aunque el autor solicita atribución si se redistribuye, cuantiza o publica sobre el modelo.
- Cuantización: el autor advierte explícitamente que derivar cuantizaciones de baja precisión directamente de este bundle degrada el cumplimiento; para bits bajos hay que rehacer la abliteración en la precisión objetivo.
- Idioma: cobertura declarada de siete idiomas; el rendimiento fuera de ellos no está garantizado.
- Despliegue: requiere hardware de数据中心 multi-GPU y el motor de inferencia de referencia; la compatibilidad con motores de propósito general no está confirmada.
- Uso responsable: al ser una variante sin censura, la responsabilidad legal y ética del contenido generado recae enteramente en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hghhbnn/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Alias del mismo repo: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Variante EXL3 2.9 bpw sin censura: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor de la release: https://twitter.com/dealignai
- Twitter del proveedor de cómputo: https://twitter.com/jordanschenck
- Apoyo al desarrollo: https://ko-fi.com/dealignai
