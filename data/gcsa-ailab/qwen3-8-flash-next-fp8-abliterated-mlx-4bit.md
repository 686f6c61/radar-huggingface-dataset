# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit es una derivación comunitaria no oficial de Qwen/Qwen3.8-Flash-Next-FP8, publicada por GCSA-AiLab el 15 de diciembre de 2026. Se trata de un modelo multimodal experimental de tipo vision-language (entrada de texto, imagen y vídeo; salida de texto, código o peticiones de tool calling) que sirve como vista previa de la arquitectura prevista para Qwen4. El autor ha aplicado una cuantización de 4 bits en formato MLX y modificaciones experimentales de comportamiento de rechazo mediante la herramienta Abliterix.

El modelo base es un mixture of experts de 48 capas con un backbone de lenguaje de 125.000 millones de parámetros que activa 6.000 millones por token, más componentes separados de 51.000 millones para embeddings de n-gramas y 4.000 millones para predicción multi-token (MTP). La ventana de contexto es de 262.144 tokens nativos, ampliable hasta 1.000.000 con YaRN, y la atención dispersa del modelo base selecciona pasajes relevantes en bloques pequeños para reducir el coste en entradas largas.

Su interés actual para el ecosistema es doble: por un lado, permite probar arquitecturas tipo `qwen4_exp` sobre Apple Silicon con un repositorio de cuantización de 4 bits; por otro, ejemplifica los riesgos de las derivaciones abliteradas publicadas sin evaluaciones de capacidad ni de tasas de rechazo. El repositorio ocupa 174,1 GB y contiene 275 archivos de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts de 48 capas con atención dispersa; componentes separados de embeddings de n-gramas y de predicción multi-token (MTP) |
| Parametros totales | 125B en el backbone de lenguaje, más 51B de embeddings de n-gramas y 4B de MTP (cifras del modelo base) |
| Parametros activos | 6B por token (modelo base) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 4 bits (MLX); el checkpoint de origen está en FP8 |
| Idiomas soportados | Multilingüe (sin lista detallada en la información disponible) |
| Licencia | Qwen Community License 1.0 (`qwen-community-license-1.0`) |
| Formato de pesos | MLX safetensors, 275 archivos, 162,139 GiB en disco |
| Pipeline | image-text-to-text |
| Librería | mlx |
| Componentes adicionales | MTP en repositorio separado, mantenido en precisión original |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas: un backbone de lenguaje de 125.000 millones de parámetros que activa 6.000 millones por token, un componente de embeddings de n-gramas de 51.000 millones y un módulo de predicción multi-token (MTP) de 4.000 millones para decodificación especulativa. La innovación principal señalada es la atención dispersa: en lugar de atender a todos los tokens previos, selecciona pasajes relevantes en bloques pequeños, lo que reduce el coste de procesar entradas largas y habilita la ventana de 262.144 tokens nativos (1.000.000 con YaRN).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La derivación comunitaria aplica cuantización MLX de 4 bits sobre el checkpoint FP8 y modificaciones de comportamiento de rechazo mediante Abliterix; la documentación del autor describe el procedimiento pero no publica tasas de rechazo comparables ni puntuaciones de capacidad general. El componente MTP no está siendo utilizado por el cargador `qwen4_exp` de MLX en el momento de la publicación.

## Capacidades

- Generación de texto y código, con análisis de código distribuido en varios documentos.
- Comprensión de imágenes y vídeo como entrada (vision-language), interpretación de gráficas y tablas.
- Tool calling y function calling: el modelo puede emitir peticiones de llamada a herramientas.
- Razonamiento multi-paso y agentes, con esfuerzo de razonamiento ajustable (etiquetas think).
- Capacidades multilingües declaradas por el autor, sin lista de idiomas verificable.
- Predicción multi-token (MTP) presente en el modelo base, aunque no utilizable en este export MLX según la documentación.
- Modo conversacional con historial multi-turno gracias al contexto extendido.

## Casos de uso

- Revisión de documentación de API en pipelines internos: el modelo compara versiones de documentos extensos y localiza parámetros obsoletos, sustituciones y tests a añadir, aprovechando la ventana de 262.144 tokens para cargar varios ficheros completos sin troceado.
- Análisis de gráficas y vídeo en investigación aplicada: la entrada multimodal permite extraer series de valores de figuras y resúmenes de clips de vídeo en cuadernos de experimentación sobre Apple Silicon.
- Evaluación de tool calling en agentes: sirve como banco de pruebas para validar esquemas de herramientas y razonamiento multi-paso antes de migrar a un despliegue compatible con `qwen4_exp`.
- Experimentos de investigación sobre comportamiento de rechazo: al ser una derivación abliterada, es útil para estudiar cómo varía la tasa de rechazo y qué efectos colaterales aparecen en precisión, ya que el propio autor advierte que la reducción de rechazo no implica mejor exactitud.
- Prototipado local de asistentes de código multifichero: con 6.000 millones de parámetros activos el coste por token es reducido respecto a un denso de tamaño equivalente, lo que facilita iterar en local y medir latencia antes de escalar.
- Generación de informes técnicos a partir de código y documentación: combinar análisis de repositorios con redacción de resúmenes y comparativas en un único contexto largo.
- Pruebas de cuantización 4 bits MLX: el repositorio permite comparar degradación de calidad frente al checkpoint FP8 de origen en tareas concretas de código y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones oficiales corresponden únicamente al modelo sin modificar, y no reporta métricas propias para esta versión cuantizada y abliterada.

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX: el repositorio ocupa 162,139 GiB en disco (174,1 GB contando todo), por lo que la carga completa en memoria exige máquinas con memoria unificada de al menos ese orden y margen adicional para el contexto KV.
- No es un modelo apto para GPU de consumo con VRAM discreta pequeña: los pesos completos no caben en tarjetas de 24 GB ni de 48 GB; el rango es el de Mac Studio o Mac Pro con memoria unificada grande.
- En GPUs NVIDIA (A100, H100) no se puede ejecutar directamente esta exportación MLX; sería necesario usar el checkpoint FP8 original o la versión GGUF abliterada del autor.
- Opciones de despliegue: librería `mlx` / `mlx-vlm` (requiere soporte `qwen4_exp`), y para el modelo base, servidores CLI/GUI de MLX. No aplica vLLM, TGI ni Ollama a los archivos de este repositorio.
- Decodificación especulativa con MTP: no disponible en el cargador MLX `qwen4_exp` actual, por lo que no debe asumirse aceleración por esa vía.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit | 125B activos 6B en backbone, más 51B + 4B (base) | 262.144 nativos / 1M con YaRN | Texto, imagen, vídeo → texto | Qwen Community License 1.0 | Repo MLX 4 bits, 162,139 GiB |
| Qwen/Qwen3.8-Flash-Next-FP8 (base) | Mismo recuento | Mismo | Mismo | Qwen Community License 1.0 | Checkpoint FP8 oficial, con benchmarks publicados |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF | Mismo recuento | Mismo | Texto y código (sin proyector de visión separado en la versión GGUF) | Qwen Community License 1.0 | Repo GGUF del mismo autor |

No hay disponibles otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Derivación no oficial: no procede del proveedor del modelo base y no cuenta con garantías de soporte ni de calidad.
- Riesgo de alucinación: la cuantización de 4 bits y las modificaciones de comportamiento pueden alterar la precisión; el autor indica que los resultados pueden ser inexactos.
- Modificaciones de rechazo: se han ajustado los comportamientos de seguridad del modelo base, por lo que las salvaguardas pueden no operar como en el original. Para uso en producción hay que validar las salidas y añadir controles propios.
- No hay evaluaciones de tasa de rechazo ni de capacidad para esta versión; la reducción de rechazo no demuestra mejor exactitud.
- Restricciones de licencia: Qwen Community License 1.0, licencia distinta de Apache 2.0; deben conservarse avisos de autoría y atribución al redistribuir. Evaluar términos antes de uso comercial.
- Compatibilidad de runtime limitada: requiere soporte `qwen4_exp`; el componente MTP no se usa en MLX, y el tamaño de disco descarga completa no es opcional (275 archivos).
- Contexto largo dependiente del backend: los 262.144 tokens y el millón con YaRN son especificaciones del modelo base; la memoria disponible y el runtime determinan el contexto realmente utilizable.
- Idiomas: se declara multilingüe sin lista explícita, por lo que el rendimiento por idioma no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Documentación en inglés de la derivación: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit/blob/main/docs/en.md
- Documentación en castellano no disponible; versiones en chino simplificado, chino tradicional, japonés, coreano, francés y portugués en `docs/`.
- Notas técnicas de cuantización y ficheros (MLX): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Notas técnicas (GGUF): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Repositorio del componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Guía original del autor: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
