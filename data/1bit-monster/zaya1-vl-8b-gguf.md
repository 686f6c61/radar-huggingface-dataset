# 1bit-MONSTER/ZAYA1-VL-8B-GGUF

## Resumen

ZAYA1-VL-8B-GGUF es la conversión a formato GGUF del modelo multimodal Zyphra/ZAYA1-VL-8B, publicada por el usuario 1bit-MONSTER. El modelo original combina el modelo de lenguaje ZAYA1 de Zyphra con una torre de visión Qwen2.5-VL, un LoRA aplicado únicamente a los tokens de imagen y atención bidireccional dentro de cada imagen. El resultado es un modelo de 9.054.048.760 parámetros (aproximadamente 9,05 mil millones) capaz de procesar texto e imágenes de forma conjunta.

Esta conversión es relevante porque, según la model card, ZAYA1-VL-8B no estaba disponible en formato GGUF antes de este repositorio, lo que impedía su despliegue en runtimes ligeros como llama.cpp o el motor 1bit. El repositorio publica cuatro cuantizaciones del modelo de lenguaje (F16, Q8_0, Q6_K y Q4_K_M) más la torre de visión en F16 (mmproj), con validación numérica frente al modelo original y mediciones de rendimiento en hardware AMD Strix Halo.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 66,4 GB en total. La model card advierte de un fallo conocido en la ruta GPU HRX para peticiones con imagen (issue engine#3549), mientras que la ruta CPU funciona correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje ZAYA1 (Zyphra) + torre de visión Qwen2.5-VL; LoRA solo en tokens de imagen; atención bidireccional dentro de cada imagen |
| Parametros totales | 9.054.048.760 (~9,05 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la torre de visión Qwen2.5-VL tiene un límite de 4.096 tokens por imagen según la model card) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M (modelo de lenguaje); torre de visión en F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal que empareja el modelo de lenguaje ZAYA1 de Zyphra con una torre de visión Qwen2.5-VL. Sobre los tokens de imagen se aplica un LoRA específico de visión, y la atención dentro de cada imagen es bidireccional (no causal), tal como se entrenó el modelo. La conversión a GGUF se realizó en un fork de llama.cpp del proyecto 1bit engine (PR #18), que escribe los pesos de la convolución agrupada en orden tap-major, requisito del grafo de ejecución. El modelo base no está soportado en el llama.cpp upstream; requiere el fork `1bit/hrx-vulkan-patched`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del repositorio GGUF no los incluye. La validación publicada compara la conversión F16 contra el código original de Zyphra (rama `zaya1-vl` de transformers, FP32 en CPU) con teacher forcing sobre tres preguntas con imagen (101 tokens): coincidencia top-1 de 100/101, tanto con atención causal como bidireccional. Añadir la ruta de visión no altera el comportamiento solo-texto del ZAYA1-8B original (misma perplejidad en wikitext, 95/96 frente a FP32).

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta `conversational` en el Hub).
- Comprensión de imágenes: descripción de contenido visual, identificación de colores, lectura de texto en imágenes (validado con una imagen sintética con formas y el texto "HELLO 42").
- Procesamiento conjunto texto-imagen con atención bidireccional dentro de cada imagen.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el modelo puede generar descripciones textuales de contenido visual (formas, colores, texto incrustado) gracias a la torre Qwen2.5-VL y al LoRA de visión, útil en pipelines de catalogación de activos digitales.
- Extracción de texto en imágenes (OCR ligero): la validación con el texto "HELLO 42" demuestra capacidad de lectura de texto en imágenes; aplicable a digitalización de documentos simples o capturas.
- Asistentes conversacionales con entrada visual: al ser un modelo conversacional multimodal, puede gestionar diálogos donde el usuario adjunta imágenes, por ejemplo soporte técnico con capturas de pantalla.
- Despliegue en hardware de consumo: las cuantizaciones Q8_0 (9,71 GB) y Q4_K_M (5,71 GB) permiten ejecutar el modelo en GPUs de consumo o en equipos con memoria unificada como AMD Strix Halo (medido: 141 tok/s de decode con Q4_K_M en Radeon 8060S).
- Evaluación e integración en llama.cpp: al ser la única conversión GGUF disponible de ZAYA1-VL-8B, sirve para probar el modelo en runtimes ligeros mediante el fork de llama.cpp o el motor 1bit.
- Investigación sobre cuantización multimodal: el repositorio publica métricas KLD y coincidencia top-1 por cuantización, lo que lo convierte en referencia para estudiar el impacto de la cuantización en modelos visión-lenguaje.
- Procesamiento por lotes en CPU: la ruta CPU (`--device cpu`) funciona para imágenes según la model card, adecuada para entornos sin GPU donde se prioriza la corrección sobre la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de calidad de cuantización (perplejidad y divergencia KL frente a F16 en wikitext-2) y de rendimiento en hardware:

| Fichero | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| ZAYA1-VL-8B-F16.gguf (referencia) | 18,17 GB | 0,0000 | 100,00 % |
| ZAYA1-VL-8B-Q8_0.gguf (recomendado) | 9,71 GB | 0,0065 | 96,81 % |
| ZAYA1-VL-8B-Q6_K.gguf | 7,56 GB | 0,0194 | 92,75 % |
| ZAYA1-VL-8B-Q4_K_M.gguf | 5,71 GB | 0,0955 | 84,51 % |

El umbral de calidad del autor es KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 %; solo Q8_0 lo cumple. Mediciones en AMD Ryzen AI Max+ 395 (Radeon 8060S) con Q4_K_M: prefill pp512 de 2.814 ± 371 tok/s y decode tg128 de 141 ± 13,8 tok/s. En Strix Halo con Vulkan y F16: 38-51 tok/s de decode.

## Requisitos de hardware

- VRAM estimada: ~18,2 GB para F16, ~9,7 GB para Q8_0, ~7,6 GB para Q6_K, ~5,7 GB para Q4_K_M (solo modelo de lenguaje; la torre de visión mmproj F16 añade memoria adicional no cuantificada en la información disponible).
- GPU recomendadas: no hay recomendaciones explícitas en la model card. Las cuantizaciones Q8_0 y Q4_K_M caben en GPUs de consumo con 12-16 GB de VRAM; F16 requiere ~24 GB.
- Hardware validado: AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada), con 141 tok/s de decode en Q4_K_M y 38-51 tok/s en F16 con Vulkan.
- Opciones de despliegue: motor 1bit (`1bit serve -m ZAYA1-VL-8B-Q8_0.gguf --mmproj mmproj-ZAYA1-VL-8B-F16.gguf --device cpu`) y fork de llama.cpp `1bit/hrx-vulkan-patched` (rama `1bit/hrx-vulkan-patched`). El llama.cpp upstream no soporta ZAYA.
- Latencia y throughput: prefill 2.814 tok/s y decode 141 tok/s (Q4_K_M, Strix Halo HRX); decode F16 38-51 tok/s (Strix Halo Vulkan).
- Nota: para imágenes en la ruta GPU HRX existe un fallo conocido (engine#3549) en 1bit OS v2026.49-rc1; usar `--device cpu`. Para decodificar cada imagen en un solo ubatch, usar `-b 4096 -ub 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1-VL-8B-GGUF (este) | 9,05 B | no disponible | GGUF | Apache 2.0 | Hugging Face (1bit-MONSTER) |
| Zyphra/ZAYA1-VL-8B (base) | 9,05 B (metadatos) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face (Zyphra) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de modelos competidores, por lo que no es posible establecer una comparativa cuantitativa. El modelo base Zyphra/ZAYA1-VL-8B es la referencia directa; la diferencia principal de este repositorio es la disponibilidad en GGUF con cuantizaciones validadas frente al original.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo multimodal puede producir descripciones incorrectas de imágenes, por lo que conviene validar en producción.
- Limitación de contexto en visión: la torre Qwen2.5-VL tiene un límite de 4.096 tokens por imagen; cada imagen debe decodificarse en un único ubatch (`-b 4096 -ub 4096`).
- Fallo conocido en GPU HRX: las peticiones con imagen abortan en la torre de visión en 1bit OS v2026.49-rc1 (engine#3549); usar la ruta CPU para imágenes. El texto no se ve afectado.
- Compatibilidad restringida: los GGUF solo funcionan con el fork de llama.cpp del autor (el upstream no soporta ZAYA) y deben provenir de su conversor, que escribe los pesos de la convolución agrupada en orden tap-major.
- Calidad de cuantización: Q6_K y Q4_K_M no alcanzan el umbral de calidad del autor (coincidencia top-1 de 92,75 % y 84,51 %); usar solo cuando el tamaño importe más que la fidelidad.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Rendimiento de Q8_0 en HRX no medido según la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/ZAYA1-VL-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-VL-8B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PR de portabilidad: https://github.com/1bit-MONSTER/llama.cpp/pull/18
- Issue de fallo en visión HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Issue de seguimiento del port: https://github.com/1bit-MONSTER/engine/issues/3741
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
