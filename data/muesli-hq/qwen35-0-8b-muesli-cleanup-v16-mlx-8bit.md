# Muesli-HQ/qwen35-0.8b-muesli-cleanup-v16-mlx-8bit

## Resumen

Qwen3.5-0.8B Muesli Cleanup v16 (MLX 8-bit) es una variante destilada y podada del modelo Qwen3.5-0.8B orientada a una tarea muy concreta: la limpieza de texto dictado (dictation cleanup) dentro del ecosistema Muesli, un motor de procesamiento que postprocesa transcripciones de voz. El modelo lo publica Muesli-HQ y se deriva de `Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-mlx-8bit` mediante una poda de vocabulario en inglés que preserva el cierre (closure-preserving) y no requiere recuantización, reduciendo el tokenizador de 248.320 a 65.536 tokens manteniendo un fallback de bytes UTF-8 perdido para todos los valores de byte.

La relevancia de esta versión está en el ahorro de recursos sin pérdida apreciable de calidad: el repositorio pasa de 820,0 MB a 603,4 MB (-216,6 MB, -26,4%), la carga en frío con MLX se acelera unas 4 veces (de 3,61 s a 0,90 s) y el RSS máximo baja 320 MB (-31,2%), con un incremento del 24,5% en velocidad de decodificación (180,8 tok/s). La calidad medida es de un 97,2% de identidad exacta de caracteres respecto al v15 sin podar sobre 1.147 filas de evaluación, sin salidas defectuosas y con paridad total entre los tokenizadores de Swift y Python.

Es un modelo base Qwen3.5 de arquitectura transformer, con aproximadamente 0,8B parámetros (según la nomenclatura del ID), cuantizado en 8 bits para MLX, y está pensado como actualización directa para Cleanup Lite (`qwen35-postproc-v4`). No es un modelo de propósito general: su ámbito es la limpieza de dictado en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | ~0,8B (segun nomenclatura del ID; recuento no verificado, no se debe inferir tamaño de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

Datos adicionales del repositorio: tamaño 0,6 GB, librería MLX, pipeline no disponible, 0 descargas y 0 likes en el momento de la consulta. Fecha de creación 2026-12-29, última actualización 2026-12-29.

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`), con alrededor de 0,8B parámetros. La información disponible no detalla la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO; tampoco se especifica el número de tokens de entrenamiento. Lo que sí se documenta es el proceso de derivación: el modelo se obtiene de `qwen35-0.8b-muesli-cleanup-v15-mlx-8bit` mediante una poda de vocabulario en inglés con preservación de cierre y sin recuantización, que reduce el vocabulario de 248.320 a 65.536 tokens.

La innovación técnica principal es esa poda de vocabulario: se mantiene un fallback de bytes UTF-8 perdido para los 256 valores de byte, símbolos, emojis y texto no latino, de modo que no se pierde la capacidad de representar entradas fuera del vocabulario reducido. El resultado es un tokenizador de 2,3 MB frente a los 20,0 MB originales, lo que se traduce en las mejoras de tamaño, carga en frío y memoria documentadas. No se mencionan técnicas como decodificación especulativa ni atención lineal en la información proporcionada.

## Capacidades

- Limpieza y postprocesado de texto dictado en inglés: la tarea principal para la que se ha ajustado el modelo (Cleanup Lite, `qwen35-postproc-v4`).
- Generación de texto en inglés dentro del dominio de limpieza de dictado.
- Fallback de bytes UTF-8 para todos los 256 valores de byte, símbolos, emojis y texto no latino, de modo que puede procesar y devolver ese tipo de caracteres pese a la poda de vocabulario.
- Compatibilidad con el motor `Qwen35MetalEngine` de Muesli sobre Metal (Apple Silicon), con un rendimiento documentado de 180,8 tok/s en decodificación.
- Paridad de tokenización entre Swift y Python (100% en la evaluación reportada).
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling ni uso de agentes; el modelo está especializado en dictation cleanup y no se presenta como modelo generalista.
- Etiquetas `think`: no se hace mención en la información disponible.

## Casos de uso

- Limpieza de transcripciones de voz en aplicaciones de dictado: el modelo recibe el texto bruto producido por ASR y devuelve una versión corregida (puntuación, mayúsculas, muletillas), sustituyendo a Cleanup Lite v4 como actualización directa sin cambios de integración.
- Aplicaciones de notas por voz en Apple Silicon: al ejecutarse en MLX con 0,6 GB de repositorio y una carga en frío de 0,90 s, el modelo cabe en un flujo de escritorio donde el arranque rápido y el bajo RSS (320 MB menos que v15) son críticos.
- Postprocesado en pipelines de ASR en producción: con 180,8 tok/s en el motor `Qwen35MetalEngine`, es adecuado para corregir dictados en tiempo casi real, siempre que el texto esté en inglés.
- Integración en herramientas de escritorio multiplataforma con tokenizadores nativos: la paridad 100% entre Swift y Python permite usar el mismo modelo y tokenizador desde aplicaciones macOS (Swift) y servicios de evaluación (Python) sin discrepancias.
- Evaluación y despliegue con restricciones de memoria: la reducción de 320 MB de RSS máximo y de 216,6 MB en disco lo hace viable en dispositivos con presupuesto de memoria ajustado dentro del ecosistema Muesli.
- Benchmarking de técnicas de poda de vocabulario: su métrica de 97,2% de identidad carácter a carácter frente a v15 sobre 1.147 filas sirve como caso de estudio reproducible de poda sin recuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento documentados son internos del proyecto:

| Metrica | v15 (sin podar) | v16 | Variacion |
|---|---|---|---|
| Tamaño de descarga / disco | 820,0 MB | 603,4 MB | -216,6 MB (-26,4%) |
| `tokenizer.json` | 20,0 MB | 2,3 MB | -17,7 MB |
| Carga en frio (MLX) | 3,61 s | 0,90 s | ~4x mas rapida |
| RSS maximo | referencia | -320 MB | -31,2% |
| Velocidad de decodificacion | referencia | 180,8 tok/s | +24,5% |
| Pico de footprint | referencia | +178 MB delta | - |
| Identidad exacta de caracteres vs v15 | - | 97,2% (1.147 filas, 0 salidas defectuosas) | - |
| Paridad tokenizador Swift/Python | - | 100% | - |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. La información advierte explícitamente de que el recuento de parámetros no está verificado y no deben inferirse tamaños de pesos ni VRAM a partir de él. Como referencia del propio repositorio, el pupitre de 8 bits ocupa 603,4 MB en disco.
- GPU recomendadas: la inferencia está orientada a MLX, es decir, Apple Silicon con Metal (a través de `Qwen35MetalEngine`). No se documentan requisitos para GPUs NVIDIA o AMD.
- Cabida en GPU de consumo: no disponible (no se especifica soporte fuera de macOS/Apple Silicon).
- Opciones de despliegue: librería MLX y el motor propietario `Qwen35MetalEngine` de Muesli. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío de 0,90 s y 180,8 tok/s de decodificación en MLX sobre el motor de Muesli, con un RSS máximo 320 MB inferior a v15. La latencia de extremo a extremo no está informada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B Muesli Cleanup v16 (MLX 8-bit) | ~0,8B (no verificado) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Vocabulario EN podado a 65.536 tokens; 180,8 tok/s; 97,2% identidad vs v15 |
| Qwen3.5-0.8B Muesli Cleanup v15 (MLX 8-bit) | ~0,8B (no verificado) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Version base sin podar: 820,0 MB, carga 3,61 s, tokenizador de 20,0 MB |
| Cleanup Lite (`qwen35-postproc-v4`) | no disponible | no disponible | no disponible | no disponible (dentro del ecosistema Muesli) | Producto al que v16 sirve de actualizacion directa |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: el modelo está ajustado para limpieza de dictado en inglés y no se presenta como modelo de propósito general; no hay evidencia de capacidades de razonamiento, código, matemáticas, visión ni tool calling.
- Idioma: la tarjeta declara únicamente `en`. El fallback de bytes UTF-8 permite representar texto no latino, pero no garantiza un rendimiento equivalente al de inglés en esas entradas.
- La poda de vocabulario implica una pérdida de identidad del 2,8% (97,2% de identidad exacta de caracteres) frente a v15 sobre 1.147 filas de evaluación; en dominios no cubiertos por esa evaluación el impacto no está cuantificado.
- El recuento de parámetros no está verificado y no debe usarse para estimar pesos ni VRAM.
- Despliegue limitado al ecosistema MLX/Metal de Apple Silicon y al motor `Qwen35MetalEngine`; no se documenta compatibilidad con frameworks de inferencia estándar.
- Riesgo de alucinación en la salida de limpieza: la información no incluye datos sobre tasas de alucinación ni sobre comportamiento ante entradas fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se documentan restricciones adicionales en la ficha.
- Las búsquedas web sobre "Muesli" solo devuelven referencias al alimento (Wikipedia, recetas); no son información relacionada con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-0.8b-muesli-cleanup-v16-mlx-8bit
- Modelo base: https://huggingface.co/Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-mlx-8bit
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la información disponible.
