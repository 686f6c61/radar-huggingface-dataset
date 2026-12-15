# duc130406cp/fin-ocrfix-qwen3.5-0.8b

## Resumen

fin-ocrfix Qwen3.5-0.8B es un modelo de lenguaje de 1.006.672.704 parámetros (aproximadamente 1.000 millones) especializado en la corrección posterior de errores OCR en informes financieros en vietnamita e inglés. Lo desarrolla el usuario duc130406cp mediante un fine-tuning completo del modelo base Qwen/Qwen3.5-0.8B, y se publica bajo licencia Apache 2.0.

El modelo aborda un problema muy concreto: los errores que introduce Tesseract 5.3.4 al digitalizar tablas y texto de informes financieros impresos, especialmente en vietnamita, donde los signos diacríticos y las cifras son propensos a corromperse. Se entrenó con unas 207.000 parejas de líneas OCR y líneas originales extraídas de informes públicos de 28 empresas, con un presupuesto de 240.000 ejemplos.

Su relevancia es limitada pero específica: es un experimento pequeño y reproducible que compara un LLM de 0,8B con ByT5-base para la misma tarea, y cuyos resultados muestran que el LLM queda por detrás de ByT5-base con el mismo presupuesto de entrenamiento. No obstante, sirve como referencia para pipelines de extracción documental financiera en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 1.006.672.704 (aproximadamente 1,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 (etiqueta de arquitectura `qwen3_5_text`), con 1.006.672.704 parámetros totales según los metadatos del Hub. Se obtuvo mediante fine-tuning completo (no LoRA) del checkpoint Qwen/Qwen3.5-0.8B.

El entrenamiento utilizó aproximadamente 207.000 parejas de líneas OCR (generadas con Tesseract 5.3.4) y líneas originales, extraídas de informes financieros públicos de 28 empresas y filtradas para eliminar solapamiento con los conjuntos de evaluación. El presupuesto de entrenamiento fue de 240.000 ejemplos, con learning rate 5e-5, batch efectivo de 64, precisión bf16 y semilla 2 (elegida por tener el CER mediano en validación entre tres semillas). La selección de checkpoint se hizo por CER en el conjunto de validación. El prompt de entrada se guarda en los ficheros `prompt_ocr_vi.txt` y `prompt_ocr_en.txt`, con una línea por ejemplo.

No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés del modelo está en el dominio de aplicación, no en la arquitectura.

## Capacidades

- Corrección de errores OCR en líneas de texto extraídas de informes financieros impresos, en vietnamita e inglés.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento de una línea por ejemplo mediante prompts específicos por idioma (`prompt_ocr_vi.txt`, `prompt_ocr_en.txt`).
- Capacidad multilingüe limitada a vietnamita e inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Corrección de líneas OCR en informes financieros vietnamitas: el modelo recibe una línea corrupta por Tesseract 5.3.4 y devuelve una versión corregida; es el caso para el que fue entrenado y donde se midió su rendimiento (CER de 11,92% a 10,94% en vietnamita con ruido severo).
- Corrección de líneas OCR en informes financieros en inglés: mismo flujo con el prompt en inglés, con CER que baja de 8,97% a 8,44% en el conjunto de test.
- Preprocesado en pipelines de extracción documental: se puede insertar como etapa intermedia entre Tesseract y un parser de tablas o un sistema de extracción de entidades financieras, siempre que la salida pase antes por la capa de protección de cifras del repositorio.
- Normalización de texto para búsqueda y recuperación: al reducir errores de acentuación y de caracteres, mejora la coincidencia en índices de búsqueda sobre corpus de informes financieros digitalizados.
- Evaluación comparativa de enfoques OCR post-correction: sirve como baseline LLM frente a ByT5-base en experimentos reproducibles con el mismo presupuesto de entrenamiento.
- Generación de conjuntos de datos corregidos: puede aplicarse en lote sobre digitalizaciones históricas de informes para producir texto limpio antes de un análisis posterior.
- Prototipado en entornos con recursos limitados: al ser un modelo de 1,0B parámetros, se puede ejecutar en una GPU de consumo para pruebas de concepto de corrección OCR.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son métricas de CER (Character Error Rate) sobre el conjunto de test del proyecto:

| Metrica | Antes (OCR) | Despues (modelo) | Idioma |
|---|---|---|---|
| CER con ruido severo | 11,92% | 10,94% | Vietnamita |
| CER con ruido severo | 8,97% | 8,44% | Ingles |

La model card indica que estos resultados son peores que los de ByT5-base con fine-tuning y el mismo presupuesto de entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos (el repositorio ocupa 2,0 GB), más overhead de activaciones y KV cache; en la práctica, entre 2,5 y 4 GB según longitud de secuencia.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,2-1,5 GB; en 4 bits, alrededor de 0,8-1,0 GB (cuantizaciones no publicadas oficialmente, estimación a partir del tamaño).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 4 GB o más de VRAM.
- Opciones de despliegue: al estar en safetensors y ser compatible con la arquitectura Qwen3.5, es desplegable con vLLM, TGI, Transformers y, tras conversión, con llama.cpp u Ollama; no se documentan recetas específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento (CER test) | Licencia |
|---|---|---|---|---|---|
| fin-ocrfix Qwen3.5-0.8B | 1,0B | no disponible | Correccion OCR financiera vi/en | 10,94% (vi), 8,44% (en) | Apache 2.0 |
| ByT5-base (fine-tune, mismo presupuesto) | aproximadamente 580M | no disponible | Correccion OCR financiera vi/en | Mejor que el modelo Qwen segun la model card (cifras no publicadas) | Apache 2.0 |
| Qwen/Qwen3.5-0.8B (base) | 1,0B | no disponible | Generacion de texto general | No evaluado en esta tarea | Apache 2.0 |

La comparativa se limita a los dos modelos mencionados en la model card y el propio modelo base; no se dispone de datos de otros modelos de corrección OCR financiera en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo ha aprendido los errores de Tesseract 5.3.4 sobre impresiones de informes financieros; su comportamiento fuera de ese dominio no está garantizado.
- La model card advierte explícitamente de que la salida debe pasar por la capa de protección de cifras del repositorio antes de usarse en textos con datos numéricos, para evitar que el modelo altere valores.
- Rendimiento inferior a ByT5-base con el mismo presupuesto de entrenamiento en la tarea objetivo.
- Idiomas limitados a vietnamita e inglés; no hay soporte documentado para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar entradas largas.
- Riesgo de alucinación: al ser un modelo generativo de 1,0B parámetros, puede introducir texto no presente en la línea original; no se han publicado evaluaciones de fidelidad más allá del CER.
- Sesgos conocidos: no disponibles.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantías sobre la exactitud de los datos corregidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duc130406cp/fin-ocrfix-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto: https://github.com/duc130406cp/fin-ocrfix
