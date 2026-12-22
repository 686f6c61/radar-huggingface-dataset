# mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-6bit

## Resumen

`mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-6bit` es una conversión cuantizada a 6 bits en formato MLX del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator`, un ajuste fino de `google/gemma-4-31B-it` orientado a la traducción japonés-inglés sin censura. El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería `mlx-vlm`, que preserva el codificador visual en BF16 mientras cuantiza el resto del modelo a 6 bits con grupo de cuantización de 64.

Se trata de un modelo multimodal (pipeline `image-text-to-text`) de 31B parámetros nominales según el nombre del identificador, con licencia Apache 2.0. Su relevancia radica en ofrecer una alternativa local y sin restricciones de contenido para tareas de traducción JP-EN, incluyendo entrada de imagen, sobre hardware de consumo de Apple. El repositorio ocupa 26,1 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4; detalles internos no disponibles |
| Parametros totales | 31B nominales (según identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit con grupo de cuantización gs64; codificador visual en BF16 |
| Idiomas soportados | no disponible (orientado a japonés e inglés por su propósito de traducción) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-4-31B-it` realizado por el usuario `llmfan46`, especializado en traducción japonés-inglés y con la censura eliminada ("uncensored-heretic"). Posteriormente, `mobiusNT` lo ha convertido a MLX cuantizado a 6 bits mediante `mlx-vlm`, manteniendo el codificador visual en BF16 para preservar la calidad de la entrada de imagen. La arquitectura concreta (número de capas, atención, mecanismos MoE o densos) no está documentada en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco hay información sobre innovaciones técnicas específicas más allá de la cuantización MLX con grupo 64.

## Capacidades

- Traducción japonés-inglés de texto y de contenido presente en imágenes (pipeline image-text-to-text).
- Generación de texto conversacional en modo chat (`-it`).
- Procesamiento de entradas multimodales (imagen + texto) gracias al codificador visual preservado en BF16.
- Salida sin censura de contenido, según el ajuste "uncensored-heretic".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües generales: no disponibles; el enfoque declarado es JP-EN.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Traducción de documentación técnica JP-EN en local: el modelo puede traducir manuales, fichas de producto o documentación de ingeniería del japonés al inglés ejecutándose íntegramente en un Mac con Apple Silicon, sin enviar contenido a servicios externos.
- Traducción de texto en imágenes (OCR + traducción): al aceptar entrada de imagen, resulta adecuado para traducir capturas de pantalla, carteles, menús o páginas escaneadas en japonés a inglés en un solo paso.
- Localización de contenido para videojuegos o manga: su orientación JP-EN y la ausencia de censura lo hacen útil para traducir diálogos, textos de interfaz o descripciones con lenguaje coloquial o soez que otros modelos filtrarían.
- Procesamiento por lotes de correos y tickets de soporte en japonés: puede integrarse en un pipeline local que traduzca automáticamente comunicaciones de clientes japoneses a inglés para equipos de soporte.
- Investigación en traducción automática: sirve como modelo base cuantizado para experimentos de evaluación de traducción JP-EN en entornos con recursos limitados, comparando el efecto de la cuantización 6-bit frente al modelo en precisión completa.
- Análisis de documentos japoneses con componentes visuales: informes, formularios o gráficos escaneados pueden procesarse directamente para extraer y traducir su contenido al inglés.
- Asistencia a la lectura de contenido japonés en tiempo real: en una aplicación de escritorio para macOS, el modelo puede traducir al vuelo texto o imágenes capturadas de la pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 26,1 GB, por lo que se requiere al menos ese espacio en memoria unificada para cargar los pesos en 6 bits; se recomienda margen adicional para el contexto y el codificador visual en BF16 (estimación orientativa de 32 GB o más de memoria unificada).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (Mac con chip M-series de 32 GB o superior); no está diseñado para GPU NVIDIA, ya que el formato MLX es específico de Apple.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon de gama alta (por ejemplo, Mac Studio o MacBook Pro con 32-64 GB o más); no es ejecutable en GPUs NVIDIA/AMD de consumo con este formato.
- Opciones de despliegue: `mlx-vlm` (librería declarada, con `python -m mlx_vlm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | 31B nominales | no disponible | MLX safetensors 6-bit | Apache 2.0 | Traducción JP-EN sin censura, multimodal, solo Apple Silicon |
| `llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator` | 31B nominales | no disponible | safetensors (precisión original) | Apache 2.0 | Modelo base sin cuantizar del que deriva este |
| `google/gemma-4-31B-it` | 31B nominales | no disponible | safetensors | Gemma (términos propios) | Modelo upstream oficial, con censura y sin especialización JP-EN |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored-heretic" elimina filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o dañino; no es adecuado para aplicaciones orientadas al público sin supervisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; en traducción puede inventar matices o términos no presentes en el original.
- La cuantización a 6 bits puede degradar la calidad respecto al modelo en precisión completa, especialmente en matices lingüísticos de la traducción JP-EN.
- El formato MLX limita el despliegue exclusivamente a hardware Apple Silicon; no es portable a entornos con GPU NVIDIA o servidores Linux estándar.
- La licencia Apache 2.0 del repositorio no exime de posibles restricciones derivadas de los términos de uso del modelo upstream de Google (Gemma); conviene verificar su compatibilidad para uso comercial.
- No hay información sobre sesgos conocidos, cobertura de idiomas ni longitud de contexto máxima.
- El modelo tiene 0 descargas y 0 valoraciones, por lo que no existe validación comunitaria de su calidad o estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-MLX-6bit
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Modelo upstream: https://huggingface.co/google/gemma-4-31B-it
