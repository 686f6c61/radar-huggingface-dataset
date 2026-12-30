# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit

## Resumen

LFM3-1.7B-Uncensored-MLX-8bit es una exportación cuantizada a 8 bits en formato MLX del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab el 15 de diciembre de 2026. Se trata de una variante "uncensored" (con el filtrado de rechazo reducido mediante la técnica Abliterix) pensada para despliegue en dispositivos Apple Silicon, con un tamaño de repositorio de 1,9 GB y un único archivo de pesos.

El modelo base, desarrollado por Liquid AI, es un transformer híbrido de 1,73B parámetros y 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención con ventana deslizante y 6 capas de atención global. Su ventana de contexto es de 262.144 tokens compartidos entre entrada y salida, una cifra muy superior a la habitual en modelos de su tamaño. Está orientado a agentes locales, uso de herramientas y salida estructurada.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en local con soporte explícito de tool calling y extracción de campos estructurados, pero con menor resistencia a peticiones sensibles. La model card advierte de que el modelo base está pensado para tareas acotadas y puede fallar en razonamiento de varios pasos o programación autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atención con ventana deslizante y 6 capas de atención global |
| Parametros totales | 1,73B (especificación upstream) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida (especificación upstream) |
| Tipos de cuantizacion | 8 bits en formato MLX (única versión publicada en este repositorio) |
| Idiomas soportados | Inglés y chino según los metadatos del repo; el modelo base declara 16 idiomas, incluidos inglés, chino y japonés |
| Licencia | LFM Open License v1.0 (campo `license: other`) |
| Formato de pesos | safetensors en formato MLX (8 bits), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida de secuencias en la que alterna convoluciones cortas con compuerta y capas de atención (5 de ventana deslizante y 6 globales) a lo largo de 24 capas, con 1,73B parámetros totales. Esta combinación busca reducir el coste computacional de la atención sobre contextos muy largos manteniendo capacidad de recuperación de información a largo plazo. La model card upstream también menciona entrenamiento específico para uso de herramientas y salida estructurada.

Sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), la información disponible no detalla nada al respecto. Sí se describe que la variante publicada por GCSA-AiLab fue modificada con Abliterix para reducir el comportamiento de rechazo: sobre un conjunto fijo de 100 prompts, el modelo BF16 original rechazó 15, y la evaluación comparó distribuciones de siguiente token a plena vocabulario sobre otros 100 prompts benignos (una posición por prompt), obteniendo una KL media de aproximadamente 0,022028 respecto al original. Ese agregado no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida.

## Capacidades

- Generación de texto y formatos estructurados (JSON, argumentos de función).
- Extracción de campos a partir de conversaciones, orientada a datos estructurados.
- Tool calling y generación de argumentos compatibles con una definición de función.
- Soporte de agentes locales sencillos y flujos acotados.
- Capacidad multilingüe: el repo declara inglés y chino; el modelo base declara 16 idiomas, con inglés, chino y japonés mencionados explícitamente.
- Compatible con el runtime MLX (Apple Silicon) para inferencia local.
- No se documentan capacidades de visión, audio, modo "thinking" ni razonamiento multi-paso extendido; la model card advierte explícitamente que el modelo pequeño puede fallar en razonamiento complejo de varios pasos y en programación autónoma.

## Casos de uso

- Extracción de campos de conversaciones: el modelo puede devolver JSON con claves como `owner`, `task` y `deadline` usando `null` cuando falta información, según el ejemplo de la model card. Es adecuado por su entrenamiento en salida estructurada.
- Enrutamiento de llamadas a funciones en agentes locales: genera argumentos que coinciden con la definición de la función, aprovechando el soporte de tool calling y su tamaño reducido para ejecutarse en portátiles Apple Silicon.
- Clasificación y etiquetado de texto con contexto largo: sus 262.144 tokens de ventana permiten procesar documentos extensos, aunque la ventana usable dependerá de la memoria y el runtime.
- Asistente de documentación o reescritura en entornos acotados: con una cuantización de 8 bits y ~1,7 GiB en disco, encaja en aplicaciones de escritorio sin GPU dedicada.
- Ajuste fino (fine-tuning) sobre terminología y formatos de dominio propios, tal y como sugiere la model card del modelo base.
- Prototipado de agentes conversacionales en investigación o entornos controlados, donde el menor filtrado de rechazo permite estudiar el comportamiento sin restricciones previas.
- Escenarios de privacidad local: al ejecutarse con MLX en dispositivos Apple, no requiere enviar datos a un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los únicos datos de evaluación documentados son los del proceso de Abliterix:

| Prueba | Resultado |
|---|---|
| Tasa de rechazo sobre conjunto fijo (100 prompts) | 15 rechazos en el modelo BF16 original |
| KL media respecto al original (100 prompts benignos, siguiente token a vocabulario completo) | ~0,022028 |

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio ocupa 1,9 GB y contiene un único archivo de pesos; el consumo en memoria dependerá del runtime y de la longitud de contexto (la model card no ofrece cifras de pico para 256K).
- El formato MLX requiere Apple Silicon (M1/M2/M3/M4 o superiores) con runtime compatible con LFM3.
- No está destinado a GPUs NVIDIA/AMD con vLLM, llama.cpp o TGI; esos runtimes no están soportados por este export concreto.
- La model card advierte de que la evaluación original se hizo sobre BF16 y recomienda validar este export 8-bit en las tareas propias.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-8bit | 1,73B | 262.144 | LFM Open License v1.0 | MLX 8-bit | Export cuantizado con filtrado de rechazo reducido; declarado solo inglés/chino en el repo |
| LiquidAI/LFM3-1.7B (upstream) | 1,73B | 262.144 | LFM Open License v1.0 | BF16 | Modelo original sin modificación de rechazo |
| Alternativas de 1–2B de otros proveedores | No disponible | No disponible | No disponible | No disponible | No se ha proporcionado información sobre comparables en la búsqueda |

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido, por lo que puede generar contenido sensible, controvertido o inapropiado; la model card recomienda uso solo en investigación o entornos controlados.
- No es apto para audiencias amplias, menores ni aplicaciones que requieran filtrado de contenido estricto.
- El modelo base es pequeño y la propia documentación advierte de que puede fallar en razonamiento de varios pasos y en programación autónoma.
- La evaluación del proceso de Abliterix mide solo la KL en la distribución del siguiente token en una posición, no la calidad ni la retención de capacidades.
- Riesgo de alucinación: la model card recomienda incluir material de referencia en tareas intensivas en conocimiento.
- Licencia LFM Open License v1.0: debe consultarse antes de uso comercial y redistribución, y conservarse avisos de licencia, copyright y atribución.
- Solo se declara soporte para inglés y chino en este repositorio, pese a que el modelo base soporta más idiomas; conviene verificar el comportamiento en español.
- Runtime limitado: solo MLX, con soporte explícito de LFM3; no hay pesos GGUF ni safetensors en BF16 en este repositorio.
- No hay garantía de seguridad por defecto; el autor declara no asumir responsabilidad por los resultados generados.
- La ventana efectiva de 256K dependerá de la memoria disponible en el dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/pt.md
- Archivo de evaluación técnica: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- README original archivado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Archivos fuente archivados: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
