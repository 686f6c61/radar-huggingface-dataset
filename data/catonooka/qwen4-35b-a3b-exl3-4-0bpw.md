# catonooka/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantización del modelo multimodal Qwen4-35B-A3B publicada por el usuario catonooka en Hugging Face. No se trata de un modelo nuevo, sino de una conversión de los pesos originales de Qwen a formato EXL3 (exllamav3) con un objetivo de 4 bits por peso para los expertos enrutados, manteniendo el tronco y la cabeza de salida a 6 bits. El resultado es un paquete de aproximadamente 30 GB que cabe en una única GPU de 24 GB para contextos moderados, lo que lo hace atractivo para despliegue local en hardware de consumo.

El modelo base, Qwen4-35B-A3B, es un modelo de lenguaje y visión de tipo Mixture-of-Experts con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, desarrollado por el equipo Qwen. Emplea una arquitectura híbrida de atención lineal y atención dispersa que habilita una ventana de contexto nativa de 1.000.000 de tokens, junto con decodificación especulativa mediante una cabeza MTP (multi-token prediction) de una capa. La cuantización conserva esa cabeza MTP a 4 bits, de modo que el modelo cuantizado sigue pudiendo usar decodificación especulativa.

La relevancia de esta ficha radica en que documenta una receta de cuantización concreta y verificable para un modelo MoE multimodal de gran contexto, con mediciones funcionales publicadas por el autor. Es importante subrayar que el autor no ha publicado métricas de perplejidad, KL divergence ni resultados de benchmarks estándar; la batería presentada es una prueba funcional cualitativa, no una evaluación de rendimiento comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), con cabeza MTP para decodificación especulativa y torre de visión |
| Parametros totales | 35B nominales en el modelo base; 10.427.451.888 parámetros almacenados en el checkpoint cuantizado |
| Parametros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | 1.000.000 de tokens nativo en el modelo base; el autor sugiere `-cs 16384` en su ejemplo de carga |
| Tipos de cuantizacion | EXL3 a 4.08 bpw efectivos en el decodificador: expertos enrutados a 4.0 bpw, tronco y cabeza de salida a 6 bpw, cabeza MTP a 4 bpw, torre de visión y embeddings en BF16 |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el conjunto de calibración incluye inglés, vietnamita y contenido multilingüe) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors en formato EXL3 (exllamav3), 3 shards del modelo más un archivo separado `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa y 40 capas, combinando atención lineal con atención dispersa para reducir el coste computacional y el tamaño de la caché KV en secuencias largas. Incluye además una tabla de embeddings n-grama con codificación hash (K = 4) de 10,56 GB, que se distribuye como archivo independiente y puede mantenerse en RAM o transmitirse desde disco durante la inferencia. La torre de visión y los embeddings de tokens permanecen sin cuantizar en BF16.

La cuantización fue realizada con `convert.py` de exllamav3 (configuración de cuantización formato 1.6.9) sobre la revisión upstream `c06f0c19d9411aba77f8d5948f69ae825c7161cb`. Se usó un conjunto de calibración de 250 filas por 2048 columnas (aproximadamente 350.000 tokens) con plantilla de chat renderizada, compuesto por no_robots (100), Magicoder (35), chat vietnamita (30), GSM8K con thinking (20), multilingüe (25), Wikipedia (25) y aleatorio (15). Se aplicaron hessianos por experto con `-mae 0.01` y 262.000 tokens muestreados por capa, Hessiano escalado y regularización de Hessiano de 0.025. La conversión se ejecutó en 3× RTX 3090 durante 1 hora y 46 minutos. No se detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo, gracias a la ventana nativa de 1.000.000 de tokens del modelo base.
- Razonamiento con modo thinking controlable mediante la plantilla de chat (`enable_thinking`, `reasoning_effort`), verificado en pruebas de lógica y aritmética.
- Visión e imagen-texto: el pipeline declarado es `image-text-to-text`; el autor verificó OCR de hojas sintéticas, listado de formas, aritmética sobre tablas y lectura-multiplicación de dígitos.
- Razonamiento matemático y resolución de problemas aritméticos, con soporte de modo thinking.
- Decodificación especulativa mediante la cabeza MTP conservada a 4 bits, que acelera la generación.
- Capacidades multilingües: el conjunto de calibración incluye vietnamita e inglés, y el modelo base se presenta como multilingüe, aunque no se enumeran idiomas oficiales.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada, aunque el modelo base se distribuye compatible con vLLM, SGLang y TokenSpeed.

## Casos de uso

- Despliegue local en una sola GPU de 24 GB: el cuerpo del modelo ocupa aproximadamente 21 GB de VRAM, por lo que cabe en una RTX 3090 o RTX 4090 con contexto moderado (el autor sugiere `-cs 16384`), manteniendo la tabla n-grama en RAM con `-ngr`. Es adecuado para desarrolladores que quieren probar un MoE multimodal de 35B sin infraestructura de servidor.
- Asistente conversacional de contexto largo: la ventana de 1.000.000 de tokens del modelo base permite procesar documentos extensos, historiales de conversación largos o bases de código completas en una sola pasada, algo útil para resumen y análisis de documentación técnica.
- Procesamiento de documentos con OCR y extracción estructurada: las pruebas del autor muestran OCR exacto sobre hojas sintéticas y aritmética sobre tablas, lo que lo hace apto para digitalización de facturas, formularios o tablas escaneadas en pipelines locales.
- Razonamiento matemático asistido: el modo thinking con `reasoning_effort` ajustable permite resolver problemas aritméticos y lógicos paso a paso, útil en herramientas educativas o de verificación de cálculos.
- Generación de código en local: el conjunto de calibración incluye Magicoder y el modelo base está pensado para tareas de código; puede integrarse en entornos de desarrollo sin conexión para autocompletado y explicación de fragmentos.
- Experimentación con decodificación especulativa: al conservar la cabeza MTP a 4 bits, sirve para estudiar el impacto de la cuantización en el drafter y medir aceleraciones en hardware de consumo.
- Investigación sobre cuantización EXL3: la receta publicada (hessianos por experto, calibración mixta, bpw diferenciados por componente) es reproducible y sirve como referencia para cuantizar otros MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no se ejecutó paridad KL ni top-1 contra el modelo base en BF16, y que la tabla presentada es una batería funcional, no una puntuación de perplejidad o benchmark.

| Prueba funcional | Resultado |
|---|---|
| Prosa (historia EN 342 tokens, descripción sensorial EN, mañana en Saigón VI 120 palabras, explicación de analogía EN) | 4/4 limpias, sin bucles ni palabras rotas |
| Razonamiento (bat-and-ball, manzanas en 3 cajas a `high` y `low`, 2^100 vs 100^20, 17 ovejas) | 5/5 correctas, 24-301 tokens de thinking |
| Visión: OCR sintético, listado de formas, aritmética de tabla (12.6), lectura y multiplicación (7391 × 3 = 22173) | 4/4 exactas |
| Visión: descripción de foto de gato y dibujo de fresa | Coherentes, sujetos correctos |
| Velocidad | 30-127 t/s según el prompt (los cortos están limitados por prefill); 102 s para toda la batería incluyendo carga |

Medido en 4× RTX 3090 con tensor parallel, drafter MTP activado y tabla n-grama en RAM.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21 GB para el cuerpo del modelo (3 shards), más la tabla n-grama de 10,56 GB que puede residir en RAM o transmitirse desde disco con `-ngr`.
- GPU recomendadas: 4× RTX 3090 (24 GB) en tensor parallel es la configuración medida por el autor; una sola RTX 3090 o RTX 4090 (24 GB) admite el cuerpo con contexto pequeño; A100 o H100 permiten contextos mayores y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3090 o RTX 4090 con contexto moderado (el autor usa `-cs 16384` en su ejemplo).
- Opciones de despliegue: exllamav3 (librería nativa del formato EXL3); el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización concreta requiere exllamav3 con soporte para `Qwen4MoeForConditionalGeneration`.
- Latencia y throughput: 30-127 tokens por segundo según la longitud del prompt en la configuración de 4× RTX 3090; los prompts cortos están limitados por prefill.
- Comando de carga de ejemplo del autor: `python examples/chat.py -m <this-model> -tp -gs 18,18,18,18 -mtp -ngr -cs 16384`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.0bpw (este) | 35B nominales, ~3B activos, 10.4B almacenados | 1.000.000 nativo (16k sugerido en ejemplo) | Apache 2.0 | Hugging Face, formato EXL3 | Cuantización comunitaria, sin benchmarks estándar publicados |
| Qwen4-35B-A3B (base, BF16) | 35B nominales, ~3B activos | 1.000.000 nativo | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang | Pesos completos, mayor VRAM; referencia de calidad |
| Qwen4-Max | No disponible | No disponible | No disponible | Qwen Cloud | Modelo insignia ultra-disperso para agentes de largo horizonte; no es open weights |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No se ha medido paridad KL ni top-1 contra el modelo base en BF16; la calidad de la cuantización a 4 bpw en los expertos no está cuantificada objetivamente.
- No hay resultados de MMLU, HumanEval, GSM8K ni de tasa de rechazo; no se puede afirmar que el comportamiento sea idéntico al del modelo original.
- La cuantización puede introducir degradación en tareas sensibles a precisión numérica, especialmente con 4 bpw en expertos y cabeza MTP.
- El modelo base es de tipo MoE con 256 expertos por capa; el enrutamiento puede verse afectado por la cuantización por experto, aunque el autor aplicó hessianos por experto para mitigarlo.
- La tabla n-grama de 10,56 GB debe gestionarse aparte (RAM o disco); si se mantiene en RAM, el requisito total de memoria del sistema aumenta considerablemente.
- La ventana de 1.000.000 de tokens es nativa del modelo base, pero el autor solo verificó con `-cs 16384`; no hay mediciones de calidad ni velocidad a contextos muy largos en esta cuantización.
- El modelo requiere una build de exllamav3 que incluya la arquitectura `Qwen4MoeForConditionalGeneration`; no funciona con versiones estándar de Transformers, vLLM o llama.cpp sin conversión adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y no está afiliado a Qwen ni a turboderp.
- Riesgo de alucinación y sesgos: no se han medido; el autor indica que es el modelo original sin modificar su comportamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/catonooka/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/catonooka
- X / Twitter del autor: https://x.com/catonooka
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Perfil de turboderp: https://github.com/turboderp
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
