# biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST

## Resumen

Qwen4-35B-A3B-Q4-VOLTA-FAST es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario biscet. Se trata de una variante orientada a velocidad de la edición Q4-VOLTA, construida sobre Swift-Qwen4-35B-A3B con los parches LangLeak v1 y Russian Fix fusionados, y pensada para ejecutarse con el runtime ThunderLLM (v2.2.1) en llama.cpp. El modelo mantiene el bloque MTP original, el tokenizador, la plantilla de chat y el proyector de visión en BF16.

La arquitectura es de tipo Mixture-of-Experts (MoE) con 35B de parámetros nominales y aproximadamente 3B activos por token (según la nomenclatura A3B). Los metadatos del Hub indican 56.376.690.560 parámetros totales en los pesos, lo que sugiere que el recuento real almacenado es mayor que el nominal de la etiqueta. El pipeline declarado es image-text-to-text, por lo que conserva capacidad de entrada de imagen. Está etiquetado como bilingüe inglés-ruso, con soporte de razonamiento, conversación y mezcla de idiomas.

Su relevancia radica en la optimización de inferencia: la variante FAST almacena directamente en el GGUF las proyecciones que usa ThunderLLM Volta v14 Fast (130 proyecciones y la cabeza de salida en Q8_0), ahorrando 1,56 GiB y evitando la conversión en tiempo de carga. Según el autor, genera un 8,73 % más de tokens por segundo que la edición Standard, a costa de posibles pérdidas de calidad en razonamiento y respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bloque MTP |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); nominal 35B |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (se mencionan pruebas con prompts de hasta 56.524 tokens) |
| Tipos de cuantización | Q4_K_M (cuerpo principal), Q8_0 (130 proyecciones y cabeza de salida), BF16 (proyector de visión) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 36,4 GB |
| Pipeline | image-text-to-text |
| Runtime recomendado | ThunderLLM v2.2.1 con flag `--fast` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con un bloque MTP (Multi-Token Prediction) preservado. Sobre la base Swift-Qwen4-35B-A3B se aplicaron dos parches denominados LangLeak v1 y Russian Fix, orientados a corregir la mezcla de idiomas y el comportamiento en ruso. La cuantización Q4-VOLTA-FAST incorpora en el propio GGUF las 130 proyecciones que ThunderLLM Volta v14 Fast usa en tiempo de ejecución, almacenadas en Q8_0, junto con la cabeza de salida en el mismo formato, mientras que el proyector de visión se mantiene en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la pre-conversión de tensores en el GGUF: el autor verificó que las 131 matrices convertidas coinciden byte a byte con la conversión en memoria que hace el loader de ThunderLLM, de modo que se elimina el coste de conversión en el arranque. El modelo conserva el tokenizador y la plantilla de chat originales.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiquetas think soportadas según la model card).
- Capacidad de entrada de imagen (pipeline image-text-to-text, proyector de visión en BF16).
- Soporte bilingüe inglés-ruso, con parches específicos para reducir la mezcla de idiomas (LangLeak v1) y corregir el ruso (Russian Fix).
- Modo conversacional con plantilla de chat original.
- Predicción multi-token (bloque MTP) para acelerar la decodificación.
- Compatibilidad con llama.cpp y con el runtime ThunderLLM v2.2.1.
- Soporte de LoRAs opcionales (según la model card).
- No se documenta explícitamente soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Generación de texto bilingüe inglés-ruso en producción: el modelo está ajustado para evitar la mezcla de idiomas y corregir el ruso, lo que lo hace adecuado para aplicaciones de atención al cliente o documentación en ambos idiomas.
- Inferencia de alta velocidad en GPU consumer: con cuantización Q4_K_M y el runtime ThunderLLM, el modelo alcanza 268,58 tokens/s en decodificación sobre una configuración con GPU Volta de 32 GiB y RTX 3060 de 12 GiB, lo que permite desplegarlo en estaciones de trabajo con hardware moderado.
- Procesamiento de prompts largos: las pruebas del autor con prompts de 19.734 y 56.524 tokens muestran velocidades de prefill de aproximadamente 2.667 tokens/s, útil para resumen de documentos extensos o análisis de contexto largo.
- Asistentes conversacionales con razonamiento: el bloque MTP y el modo de razonamiento permiten respuestas multi-paso en diálogos multi-turno.
- Aplicaciones multimodal imagen-texto: al conservar el proyector de visión en BF16, puede usarse para descripción de imágenes o preguntas sobre contenido visual.
- Experimentación e investigación en cuantización MoE: el repositorio incluye adaptadores y lanzadores para alternar entre modos fast y standard sobre los mismos archivos, útil para estudiar el impacto de la cuantización en calidad.
- Despliegue local con llama.cpp: al ser un GGUF con Q4_K_M, puede ejecutarse en entornos sin GPU dedicada o con GPUs de gama media mediante llama.cpp.

## Benchmarks y rendimiento

El autor publica resultados de velocidad (no de calidad) obtenidos en ejecuciones archivadas de ThunderLLM con una GPU Volta de 32 GiB y una RTX 3060 de 12 GiB:

| Ejecución archivada en V100 | VOLTA v13 | VOLTA v14 Standard | v14 Fast |
|---|---:|---:|---:|
| Decodificación con guía en ruso (tok/s) | 231,54 | 247,02 | 268,58 |
| Decodificación con plantilla original (tok/s) | 227,66 | 239,79 | 269,84 |
| Decodificación en ocho tareas adicionales (tok/s) | 213,94 | 223,56 | 244,42 |
| Prefill sin caché, 19.734 tokens (tok/s) | 1.920,33 | 2.684,44 | 2.668,73 |
| Prefill sin caché, 56.524 tokens (tok/s) | 1.946,97 | 2.667,01 | 2.651,27 |

Fast genera un 8,73 % más de tokens por segundo que v14 Standard en la ejecución principal; frente a v13, la generación sube un 16,00 % y el prefill largo un 36,17 %. El autor advierte que los archivos empaquetados no tienen medición de tiempo en GPU separada y que el tiempo de arranque no se midió.

En calidad, la model card menciona 79 solicitudes archivadas (54 comprobaciones automáticas, 24 muestras de escritura en ruso y una búsqueda de contexto largo), pero no se publican tablas de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,4 GB en GGUF; con Q4_K_M el cuerpo principal ronda los 20-25 GB, más Q8_0 en proyecciones y BF16 en el proyector de visión. El autor probó con una GPU Volta de 32 GiB y una RTX 3060 de 12 GiB en configuración combinada.
- GPU recomendadas: Volta de 32 GiB (usada en las pruebas), RTX 3060 de 12 GiB como GPU auxiliar; no se especifican A100 ni H100 en la información disponible.
- Cabe en GPU consumer: sí, con cuantización Q4_K_M y posible descarga parcial a RAM; el autor usó una RTX 3060 de 12 GiB junto a una Volta de 32 GiB.
- Opciones de despliegue: llama.cpp y ThunderLLM v2.2.1 (con flag `--fast`), además de adaptadores ZIP para alternar entre modos fast y standard.
- Latencia y throughput: 268,58-269,84 tokens/s en decodificación y ~2.667 tokens/s en prefill largo según las pruebas archivadas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4-VOLTA-FAST | 56,4B totales (~3B activos) | no disponible | 268,58 tok/s decodificación (V100) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Q4-VOLTA (Standard) | 56,4B totales (~3B activos) | no disponible | 247,02 tok/s decodificación (V100) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B nominales (~3B activos) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La variante FAST puede alterar la calidad del razonamiento y de las respuestas: según el autor, a veces pierde un detalle requerido, inventa una regla gramatical o repite una corrección en ruso.
- Para escritura cuidadosa o reproducción de respuestas anteriores se recomienda la edición Q4-VOLTA Standard, que conserva las 130 proyecciones del backbone en F16 y reprodujo las 79 salidas registradas.
- Retirar el flag `--fast` de un lanzamiento FAST deja los pesos Q8_0 en su sitio; para volver a F16 hay que usar la edición original.
- El modelo está etiquetado como bilingüe inglés-ruso; no se documenta soporte de otros idiomas, incluido el español.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el enlace de licencia apunta al repositorio de Qwen/Qwen4-35B-A3B, por lo que conviene verificar las condiciones del modelo base.
- No se han publicado mediciones de tiempo de arranque ni de rendimiento en GPU separadas para los archivos empaquetados.
- El modelo requiere el runtime ThunderLLM v2.2.1 para aprovechar el modo FAST; con llama.cpp estándar puede no obtener las mismas velocidades.

## Enlaces

- Hugging Face: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST
- Modelo base (Standard): https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA
- Perfil del autor: https://huggingface.co/biscet
- Repositorio ThunderLLM: https://github.com/biscet/ThunderLLM
- Release ThunderLLM v2.2.1: https://github.com/biscet/ThunderLLM/releases/tag/v2.2.1
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- SOURCES.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST/blob/main/SOURCES.md
- USAGE.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST/blob/main/USAGE.md
- ADAPTERS.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST/blob/main/ADAPTERS.md
- BENCHMARKS.md: https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST/blob/main/BENCHMARKS.md
- Lanzador Fast (ZIP): https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA-FAST/resolve/main/adapters/Q4-VOLTA-Fast-Adapter-v14.zip?download=true
