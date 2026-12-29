# goodmai/Qwen3-0.6B-IQ4_XS-GGUF

## Resumen
goodmai/Qwen3-0.6B-IQ4_XS-GGUF es una cuantización en formato GGUF del modelo Qwen3-0.6B, derivada de la variante FP8 publicada por Qwen (Qwen/Qwen3-0.6B-FP8), con un total de 751.632.384 parámetros de pesos. La cuantización, de tipo IQ4_XS, ha sido generada y validada con la herramienta Basalt (commit 812d08b2) específicamente orientada a Apple Silicon, según los tags del repositorio.

El interés práctico del artefacto radica en su huella de memoria extremadamente reducida: durante la verificación con Basalt se registró un pico de GPU de 1,159 GB, con velocidades de decodificación de 116,35 tok/s y de prefill de 895,77 tok/s. Esto lo convierte en un candidato para inferencia local en equipos de consumo, portátiles con chip Apple o entornos muy limitados de VRAM.

Se trata de un repositorio recién creado (29 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y sin licencia ni lista de idiomas declaradas en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3-0.6B-FP8; formato GGUF) |
| Parametros totales | 751.632.384 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (GGUF); modelo base en FP8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El repositorio no proporciona detalles sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento (datos, número de tokens, composición del dataset, RLHF/DPO). Lo único documentado es la cadena de derivación: el modelo parte de Qwen/Qwen3-0.6B-FP8 (revisión e5be08033360) y se cuantiza a IQ4_XS mediante Basalt, una herramienta con soporte para Apple Silicon.

La model card indica que la conversión se completó en 6,27 segundos y que la verificación "Gate C" (quant-matrix-1779-v026) registró 22.680 aciertos de kernels nativos, 0 fallbacks y silent_fallback: false. Es decir, la cuantización se ejecutó íntegramente con kernels nativos de Basalt para este formato y plataforma, sin recurrir a rutas de respaldo.

## Capacidades
- Generación de texto y conversación (pipeline: text-generation, tags: conversational), heredadas del modelo base Qwen3-0.6B.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, capacidades multilingües o modos especiales: no disponible en la información proporcionada.
- Ejecución optimizada en Apple Silicon mediante kernels nativos de Basalt (22.680 aciertos, 0 fallbacks).

## Casos de uso
- Inferencia local en portátiles Apple Silicon: el modelo cabe con un pico de GPU de 1,159 GB y alcanza 116,35 tok/s de decodificación con Basalt, lo que permite prototipar asistentes conversacionales sin conexión en equipos con memoria unificada limitada.
- Aplicaciones de escritorio con presupuesto de memoria reducido: al ocupar aproximadamente 1 GB en ejecución, puede integrarse en utilidades de autocompletado, resumen o clasificación de texto que convivan con otras cargas en la misma GPU.
- Pruebas de pipelines de cuantización: útil como caso de referencia para validar la cadena FP8 a IQ4_XS con Basalt (tiempos de conversión y verificaciones de kernels nativos).
- Entornos educativos y de experimentación: el tamaño reducido del repositorio (1,0 GB) facilita la distribución y el despliegue en laboratorios o aulas con hardware modesto.
- Generación de texto por lotes en CPU/GPU de bajo perfil cuando la latencia no es crítica: el prefill a 895,77 tok/s permite procesar prompts de forma ágil incluso en dispositivos de consumo.
- Evaluación comparativa de cuantizaciones: sirve para medir el impacto de IQ4_XS frente a otras cuantizaciones del mismo modelo base en tareas de generación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son las métricas de ejecución reportadas por el autor durante la verificación:

| Metrica | Valor |
|---|---|
| Decode | 116,35 tok/s |
| Prefill | 895,77 tok/s |
| Pico de GPU | 1,159 GB |
| Tiempo de conversión | 6,27 s |
| Aciertos de kernels nativos | 22.680 (0 fallbacks) |

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,16 GB de pico de GPU según la verificación del autor con Basalt.
- GPU recomendadas: Apple Silicon (plataforma objetivo declarada en los tags del repositorio).
- GPU de consumo: cabe con holgura en cualquier GPU con al menos 2 GB de VRAM; no se han publicado pruebas en GPUs NVIDIA concretas.
- Opciones de despliegue: Basalt (herramienta documentada por el autor); al ser formato GGUF, otros runners GGUF compatibles podrían utilizarlo, aunque no se ha verificado en esta información.
- Latencia y throughput: 116,35 tok/s en decodificación y 895,77 tok/s en prefill, medidos por el autor en su entorno de verificación con Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-IQ4_XS-GGUF | 751.632.384 | no disponible | 116,35 tok/s decode; 895,77 tok/s prefill (Basalt, Apple Silicon) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B-FP8 (modelo base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones del mismo modelo base | 751.632.384 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores o familias: la información proporcionada solo cubre este repositorio y la referencia a su modelo base.

## Limitaciones y advertencias
- Licencia no declarada en los metadatos de Hugging Face: debe verificarse la licencia del modelo base (Qwen3-0.6B-FP8) antes de cualquier uso comercial.
- Sin lista de idiomas declarada: no se puede confirmar el soporte multilingüe a partir de esta información.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantización IQ4_XS en la calidad de las respuestas frente al modelo base.
- Repositorio recién creado (0 descargas, 0 likes): no existe validación comunitaria ni ecosistema de reportes de uso.
- Plataforma objetivo Apple Silicon: el rendimiento reportado puede no trasladarse a GPUs NVIDIA u otras arquitecturas; no se han publicado mediciones en esas plataformas.
- Riesgo de alucinación y sesgos: no evaluados en esta ficha por falta de datos; serán los heredados del modelo base Qwen3-0.6B, no documentados aquí.
- Cualquier uso en producción debería validar primero la calidad de salida frente a la versión FP8 original del modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-IQ4_XS-GGUF
- Modelo base: Qwen/Qwen3-0.6B-FP8 (referenciado en la model card con revisión e5be08033360)
- Herramienta Basalt: https://github.com/goodmai/basalt (commit 812d08b2)
