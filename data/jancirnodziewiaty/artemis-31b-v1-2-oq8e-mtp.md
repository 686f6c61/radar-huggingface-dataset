# jancirnodziewiaty/Artemis-31B-v1.2-oQ8e-mtp

## Resumen

Artemis-31B-v1.2-oQ8e-mtp es una cuantización mixta de precisión del modelo Artemis-31B-v1.2 de TheDrummer, publicada por jancirnodziewiaty el 1 de diciembre de 2026. Se distribuye en formato MLX con safetensors, lo que la hace ejecutable en Apple Silicon, e incluye además un cabezal MTP (multi-token prediction) tomado de TheDrummer/Artemis-31B-v1.2-MTP, pensado para decodificación especulativa.

La cuantización se ha generado con la herramienta oQ de oMLX (oMLX v0.8.5.dev1) aplicando precisión mixta: el 96,722 % de los pesos lógicos (30,702B) está en 8 bits afín con grupo de 64, mientras que el 3,278 % restante (1,040B) se mantiene en BF16. El checkpoint completo ocupa 34,7 GB en disco (32,319 GiB) y su media efectiva es de 8,746 bits por peso sobre 31,743B de pesos lógicos.

El modelo está etiquetado con la arquitectura gemma4 (base de 31B) y soporta visión (0,570B de pesos dedicados), además de un cabezal MTP de 0,470B. Es relevante porque permite ejecutar un modelo de 31B con calidad cercana a 8 bits en equipos con memoria unificada de 64 GB o más, motivo por el cual las cuantizaciones MLX de este tipo tienen un nicho claro entre desarrolladores con Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer), etiquetada como `gemma4` |
| Parametros totales | 31,743B (pesos lógicos); 30,704B en el modelo de lenguaje, 0,570B en visión y 0,470B en el cabezal MTP |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 (96,722 %) + BF16 (3,278 %); media efectiva 8,746 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors en formato MLX (`mlx` como librería) |

## Arquitectura y entrenamiento

La ficha pública describe un modelo basado en Gemma 4 con tres componentes diferenciados: un modelo de lenguaje de 30,704B de pesos lógicos, un módulo de visión de 0,570B y un cabezal MTP de 0,470B. El primero y el segundo provienen del checkpoint base TheDrummer/Artemis-31B-v1.2; el cabezal MTP proviene de TheDrummer/Artemis-31B-v1.2-MTP y se ha incorporado para soportar decodificación especulativa, una técnica que permite generar varios tokens por paso de verificación y reducir la latencia en modelos grandes.

No se dispone de información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones adicionales más allá de la cuantización. La cuantización oQ emplea asignación mixta de precisión: la mayoría de las matrices queda en 8 bits con grupo de 64 (8,50 bits efectivos), mientras que una fracción pequeña (1,040B) se conserva en BF16 (16 bits) para preservar capas sensibles a la cuantización. El modelo base de TheDrummer no indica detalles técnicos adicionales en la información disponible.

## Capacidades

- Generación de texto y razonamiento general derivados del modelo base de 30,704B de parámetros.
- Capacidad de visión gracias al módulo de 0,570B de pesos incluido en el checkpoint.
- Decodificación especulativa mediante el cabezal MTP de 0,470B, que acelera la generación sin protección contra errores de razonamiento.
- Ejecución en Apple Silicon a través de la librería MLX.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial de "thinking mode": no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint pesa 34,7 GB y está pensado para memoria unificada de 64 GB o superior, lo que permite ejecutar un modelo de 31B con calidad cercana a 8 bits sin depender de servicios en la nube.
- Análisis de imágenes en aplicaciones de escritorio: el módulo de visión de 0,570B permite describir capturas, documentos escaneados o diagramas desde una app MLX local.
- Prototipado de decodificación especulativa: el cabezal MTP incluido sirve para experimentar con técnicas de aceleración en pipelines MLX y medir la mejora de throughput respecto a generación autoregresiva estándar.
- Generación de código en entornos de desarrollo local: un modelo de 31B con cuantización 8-bit mantiene calidad cercana a BF16 y puede integrarse en plugins de editor que corren completamente en el Mac del usuario.
- Procesamiento de documentos largos: aunque no se publica la ventana de contexto, la arquitectura Gemma 4 suele soportar ventanas amplias, por lo que es adecuado para tareas de resumen y extracción sobre textos extensos en local.
- Evaluación comparativa de cuantizaciones: útil como referencia intermedia entre BF16 y cuantizaciones de 4 bits (oQ4, Q4_K_M, etc.) al medir degradación de calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~35 GB para cargar el checkpoint (32,319 GiB de pesos + overhead), por lo que se recomienda un mínimo de 48 GB y preferiblemente 64 GB en Apple Silicon.
- GPU recomendadas: Apple M-series con 64 GB o más de memoria unificada (M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra). En plataformas CUDA no se distribuye versión nativa (formato MLX).
- Cabe en consumer GPU: sí, en Mac con memoria unificada de 64 GB; no es viable en GPUs consumer típicas de 16-24 GB de VRAM sin cuantizaciones adicionales.
- Opciones de despliegue: MLX (librería indicada en la ficha), oMLX, y transformaciones a formatos compatibles con llama.cpp/GGUF si se requiere inferencia en otro caso.
- Latencia y throughput: no disponibles en la información proporcionada. El cabezal MTP está pensado precisamente para mejorar el throughput mediante decodificación especulativa, pero no se han publicado mediciones.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible. Como referencia estructural, este checkpoint deriva de TheDrummer/Artemis-31B-v1.2 (BF16, mismo modelo base) y su cabezal MTP proviene de TheDrummer/Artemis-31B-v1.2-MTP; ambas variantes son las alternativas directas más cercanas.

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-oQ8e-mtp (este) | 31,743B lógicos | No disponible | 8-bit afín + BF16 | No disponible | Safetensors MLX |
| TheDrummer/Artemis-31B-v1.2 | 31B (aprox.) | No disponible | No cuantizado (BF16) | No disponible | Safetensors |
| TheDrummer/Artemis-31B-v1.2-MTP | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se especifica licencia: antes de cualquier uso comercial hay que comprobar los términos del modelo base TheDrummer/Artemis-31B-v1.2 y heredar sus restricciones.
- El recuento de parámetros está marcado como "sin verificar" en la metadata de Hugging Face; no debe usarse para inferir VRAM exacta.
- El formato MLX limita la portabilidad: no es directamente ejecutable en CUDA sin conversión previa.
- Riesgo de alucinación inherente a un modelo de 31B sin datos de benchmarks publicados que permitan cuantificarlo.
- No hay información sobre idiomas soportados ni sobre ventana de contexto, por lo que no se recomienda su uso en producción multiidioma sin validación previa.
- El cabezal MTP acelera la decodificación, pero no corrige errores semánticos; la calidad final depende del modelo base.
- El uso de 8 bits afín con grupo de 64 introduce una degradación menor frente a BF16, no medida en la información disponible.
- Repositorio con 205 descargas y 0 likes: comunidad muy pequeña, lo que reduce la fiabilidad de reportes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jancirnodziewiaty/Artemis-31B-v1.2-oQ8e-mtp
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Cabezal MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
