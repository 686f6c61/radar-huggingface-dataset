# Harsha001/LFM3-1.7B-ROCmFPX

## Resumen

LFM3-1.7B-ROCmFPX es una cuantización comunitaria del modelo LiquidAI/LFM3-1.7B, desarrollado originalmente por Liquid AI. El modelo base es un transformer de 1.728.801.742 parámetros diseñado para agentes locales, tool calling y salida estructurada, con una arquitectura tri-híbrida que combina convoluciones cortas con compuertas, atención de ventana deslizante y atención global, y una longitud de contexto de hasta 256K tokens.

Esta versión concreta, publicada por el usuario Harsha001, convierte los pesos originales a formato GGUF con tipos de cuantización de baja precisión propios del fork ROCmFPX de llama.cpp, orientados a GPUs AMD, Vulkan y HIP/ROCm. El objetivo es facilitar la ejecución del modelo en hardware de consumo y en plataformas AMD como Strix Halo, donde las herramientas estándar de cuantización no siempre ofrecen tipos optimizados.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue para un modelo de 1.7B con contexto muy largo; por otro, advierte de que se trata de una publicación no oficial, con archivos que requieren un fork específico de llama.cpp y que, según el autor, solo se han verificado en CPU, no en hardware AMD real. Además, el autor ha anunciado la retirada de los archivos en un plazo de una a dos semanas desde el 13 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido: convoluciones cortas con compuertas, atención de ventana deslizante y atención global |
| Parámetros totales | 1.728.801.742 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (el ejemplo de ejecución usa 32.768) |
| Tipos de cuantización | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4-bit para Strix Halo con atención y capa de salida en 8-bit |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura tri-híbrida que combina convoluciones cortas con compuertas (gated short convolutions) con dos mecanismos de atención: atención de ventana deslizante y atención global. Esta combinación busca reducir el coste computacional de la atención en contextos largos manteniendo la capacidad de modelar dependencias globales, lo que permite alcanzar una ventana de hasta 256K tokens en un modelo de solo 1.7B parámetros.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del autor de la cuantización no incluye estos datos, y la ficha se limita a lo documentado en el repositorio.

En cuanto al proceso de cuantización, el autor describe un flujo de tres pasos: conversión a GGUF BF16 con el script `convert_hf_to_gguf.py` del fork, generación de una importance matrix a partir del archivo BF16 sobre el texto de calibración `calibration_datav3` en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix`. El archivo de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos y se aplica en tiempo de ejecución sin configuración adicional, usando `--token-embedding-type q6_K`.

## Capacidades

- Generación de texto conversacional y salida estructurada, orientada a agentes locales.
- Tool calling y function calling, con recomendación de temperatura 0.1, top-k 50 y repetition penalty 1.1 para chat, herramientas y agentes.
- Razonamiento matemático, con parámetros de muestreo específicos recomendados: temperatura 1.0, top-p 0.95 y top-k 20.
- Soporte de contexto largo de hasta 256K tokens, adecuado para conversaciones multi-turno y documentos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en esta cuantización. La model card menciona que LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp y llegarán más adelante.

## Casos de uso

- Agentes locales de escritorio: el modelo puede ejecutarse en un equipo con GPU AMD mediante el fork ROCmFPX y gestionar bucles de tool calling con contexto de hasta 256K tokens, lo que permite mantener el estado de la conversación y los resultados de herramientas sin truncamientos frecuentes.
- Asistente de atención al cliente autoalojado: con una ventana de contexto amplia y salida estructurada, se puede integrar en un servidor `llama-server` para gestionar conversaciones multi-turno y extraer entidades o intenciones en formato JSON.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y salida estructurada permite conectarlo a herramientas de análisis estático o de ejecución de tests, devolviendo resultados parseables.
- Extracción de información de documentos largos: la ventana de 256K tokens permite procesar contratos, informes o expedientes completos en una sola pasada, reduciendo la necesidad de fragmentación.
- Prototipado en hardware AMD de consumo: la cuantización de 4 bits para Strix Halo (1.06 GB) y la de 6 bits (1.43 GB) permiten desplegar el modelo en equipos con memoria unificada limitada, útil para demos y pruebas de concepto.
- Razonamiento matemático asistido: con los parámetros de muestreo recomendados para matemáticas, puede emplearse en tutores o asistentes de resolución de problemas paso a paso.
- Evaluación comparativa de cuantizaciones: los datos de divergencia KL y coincidencia de token superior frente a BF16 permiten usar estos archivos como referencia en estudios de degradación por cuantización en modelos híbridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí proporciona métricas de fidelidad de la cuantización frente al modelo BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (test split) en CPU:

| Archivo | Tamaño | Divergencia KL vs BF16 (menor es mejor) | Mismo token superior que BF16 |
|---|---:|---:|---:|
| LFM3-1.7B-Q8_0_ROCMFPX.gguf | 1.80 GB | 0.0044* | 96.8%* |
| LFM3-1.7B-Q6_K_ROCMFPX.gguf (recomendado) | 1.43 GB | 0.0132 | 94.3% |
| LFM3-1.7B-Q4_0_ROCMFP4_STRIX_O8.gguf | 1.06 GB | 0.159* | 80.5%* |
| Q8_0 estándar (referencia, no subido) | 1.85 GB | 0.0031 | 97.2% |
| Q4_K_M estándar (referencia, no subido) | 1.10 GB | 0.0922 | 85.5% |
| Q6_K estándar (referencia, no subido) | 1.43 GB | 0.0160 | 93.8% |

*Los datos del archivo de 8 bits y del de 4 bits provienen de una ejecución de octubre con recetas casi idénticas; el autor indica que serán sustituidos por mediciones propias de los archivos nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB para el archivo de 4 bits, 1.5 GB para el de 6 bits y 1.9 GB para el de 8 bits, sin contar la caché KV, que crece con el contexto configurado.
- GPU recomendadas: el autor apunta a AMD Strix Halo (objetivo `gfx1151`) y RX 7900 (`gfx1100`) con compilación HIP/ROCm, además de Vulkan como alternativa multiplataforma.
- Cabe en GPU de consumo: sí, por tamaño de pesos; cualquier GPU con al menos 2-3 GB de VRAM libre puede cargar los archivos, aunque el rendimiento depende del soporte de los kernels del fork.
- Opciones de despliegue: `llama-server` del fork ROCmFPX (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`). llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar los archivos, según advierte el autor.
- Latencia y throughput: no disponibles. El autor indica que los archivos se verificaron en CPU y no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LFM3-1.7B-ROCmFPX (esta ficha) | 1.73B | 256K | GGUF (ROCmFPX) | LFM Open License v1.0 | Requiere fork ROCmFPX; archivos con retirada anunciada |
| LiquidAI/LFM3-1.7B (base) | 1.73B | 256K | Safetensors / GGUF estándar | LFM Open License v1.0 | Oficial en Hugging Face |
| Cuantizaciones GGUF estándar de LFM3-1.7B (Q4_K_M, Q6_K, Q8_0) | 1.73B | 256K | GGUF | LFM Open License v1.0 | Compatibles con llama.cpp estándar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a modelos de la misma categoría. La comparación se limita a parámetros, contexto, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Publicación no oficial: no es un lanzamiento de Liquid AI; todos los créditos del modelo corresponden a sus autores originales.
- Compatibilidad restringida: los archivos ROCmFPX requieren el fork HarshaVardhan3002/ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Verificación incompleta: el autor indica que los archivos se comprobaron en CPU y no se han probado en hardware AMD, por lo que el rendimiento real en GPU es desconocido.
- Retirada anunciada: el aviso del 13 de diciembre de 2026 indica que los archivos se eliminarán en una o dos semanas; el repositorio y el README permanecerán como documentación.
- Mayor deriva en 4 bits: el archivo para Strix Halo presenta una divergencia KL de 0.159 frente a BF16, superior a la del Q4_K_M estándar (0.0922), por lo que se recomienda el archivo de 6 u 8 bits cuando prime la calidad.
- Licencia restrictiva para uso comercial: la LFM Open License v1.0 permite uso comercial solo a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de esa cifra, el uso no está cubierto.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingüe a partir de la información disponible.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información proporcionada; como en cualquier modelo generativo, deben aplicarse validaciones en producción.
- Funcionalidades pendientes: LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp y no están disponibles en esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Licencia LFM Open License v1.0: incluida en el repositorio como archivo `LICENSE`
