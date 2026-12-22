# 1bit-MONSTER/ZAYA1-VL-8B-GGUF

## Resumen

ZAYA1-VL-8B-GGUF es la conversión a formato GGUF del modelo multimodal ZAYA1-VL-8B de Zyphra, realizada por el usuario 1bit-MONSTER. El modelo original combina el modelo de lenguaje ZAYA1-8B con una torre de visión Qwen2.5-VL, un LoRA aplicado únicamente a tokens de imagen y atención bidireccional dentro de cada imagen. Esta conversión GGUF permite ejecutar el modelo en entornos con llama.cpp, incluyendo el fork propio de 1bit-MONSTER, y no existía previamente en formato GGUF.

El paquete incluye cinco archivos: el modelo de lenguaje en F16, Q8_0, Q6_K y Q4_K_M, más la torre de visión en F16 (mmproj). El autor recomienda Q8_0 como el mejor equilibrio calidad/tamaño (9,71 GB, 96,81 % de coincidencia top-1 frente a F16). El modelo tiene 9.054.048.760 parámetros y licencia Apache 2.0.

Es relevante porque facilita el despliegue local de un modelo visión-lenguaje de 8B parámetros en hardware de consumo, con validación cuantitativa documentada mediante perplejidad y divergencia KL sobre wikitext-2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje ZAYA1 (transformer) + torre de visión Qwen2.5-VL con LoRA en tokens de imagen y atención bidireccional intra-imagen |
| Parámetros totales | 9.054.048.760 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la torre de visión Qwen2.5-VL tiene un límite de 4.096 tokens por imagen) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q4_K_M; torre de visión en F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-VL-8B de Zyphra integra el modelo de lenguaje ZAYA1-8B con una torre de visión Qwen2.5-VL. Sobre los tokens de imagen se aplica un LoRA específico de visión, y la atención dentro de cada imagen es bidireccional (no causal), configurada mediante `clip.vision.decode_non_causal` en el mmproj. La conversión GGUF fue realizada por 1bit-MONSTER con su propio fork de llama.cpp (PR #18), que escribe los pesos de la convolución agrupada en orden tap-major, requisito del grafo de ejecución. El modelo ZAYA no existe en llama.cpp upstream.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La validación de la conversión incluye: acuerdo top-1 de 100/101 tokens frente al código original de Zyphra en FP32, con atención causal y bidireccional; y verificación de que añadir la ruta de visión no altera el rendimiento en texto solo (perplejidad wikitext idéntica, 95/96 frente a FP32).

## Capacidades

- Generación de texto en modo conversacional.
- Comprensión de imágenes: descripción de contenido visual, colores, formas y texto en imágenes (validado con una imagen sintética con un cuadrado rojo, un círculo azul y el texto "HELLO 42").
- Atención bidireccional dentro de cada imagen, coherente con el entrenamiento del modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede procesar una imagen y generar descripciones textuales detalladas (colores, formas, texto visible) ejecutándose en CPU o GPU de consumo mediante llama.cpp con el mmproj.
- OCR básico y lectura de texto en imágenes: la validación demuestra que el modelo lee texto en imágenes ("HELLO 42"), lo que permite extraer texto de capturas o documentos escaneados en entornos sin conexión.
- Asistente multimodal de escritorio: integrado en aplicaciones locales mediante la API de llama.cpp o el motor 1bit, gestiona conversaciones con imágenes adjuntas sin depender de servicios en la nube.
- Evaluación y benchmarking de cuantizaciones: el paquete incluye cuatro niveles de cuantización con métricas de divergencia KL y coincidencia top-1 documentadas, útil para investigadores que comparan fidelidad frente a tamaño.
- Prototipado de pipelines visión-lenguaje: desarrolladores que necesitan un VLM de 8B parámetros ejecutable en hardware modesto (por ejemplo, Strix Halo con Radeon 8060S) para validar ideas antes de pasar a modelos mayores.
- Investigación en cuantización: los archivos F16, Q8_0, Q6_K y Q4_K_M con métricas publicadas permiten estudiar el impacto de la cuantización en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan métricas de calidad de cuantización y rendimiento de inferencia:

| Archivo | Tamaño | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| ZAYA1-VL-8B-F16.gguf (referencia) | 18,17 GB | 0,0000 | 100,00 % |
| ZAYA1-VL-8B-Q8_0.gguf | 9,71 GB | 0,0065 | 96,81 % |
| ZAYA1-VL-8B-Q6_K.gguf | 7,56 GB | 0,0194 | 92,75 % |
| ZAYA1-VL-8B-Q4_K_M.gguf | 5,71 GB | 0,0955 | 84,51 % |

Mediciones en AMD Ryzen AI Max+ 395 (Radeon 8060S, Vulkan/HRX) con Q4_K_M:

| Medición | tok/s |
|---|---|
| Prefill pp512 | 2.814 ± 371 |
| Decode tg128 | 141 ± 13,8 |

Decode en Strix Halo (Radeon 8060S, Vulkan) con F16: 38-51 tok/s.

## Requisitos de hardware

- VRAM estimada: F16 ~18,17 GB; Q8_0 ~9,71 GB; Q6_K ~7,56 GB; Q4_K_M ~5,71 GB; más el mmproj de visión en F16 (tamaño no especificado en la información).
- GPU recomendadas: no se especifican modelos concretos; se ha medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada).
- Cabe en GPU de consumo: Q4_K_M (5,71 GB) y Q6_K (7,56 GB) caben en GPUs con 8 GB de VRAM; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp (fork de 1bit-MONSTER, rama `1bit/hrx-vulkan-patched`), motor 1bit (`1bit serve`). No funciona en llama.cpp upstream. Para imágenes en la versión rc1 del motor 1bit se requiere la ruta CPU (`--device cpu`); en HRX GPU las peticiones con imagen fallan en la torre de visión (issue engine#3549).
- Latencia y throughput: prefill 2.814 tok/s y decode 141 tok/s con Q4_K_M en Radeon 8060S; decode F16 38-51 tok/s en el mismo hardware.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- En la versión rc1 del motor 1bit, las peticiones con imagen fallan en HRX GPU (issue engine#3549); es necesario usar la ruta CPU para imágenes. El texto no se ve afectado.
- Q6_K y Q4_K_M no alcanzan el umbral de calidad del autor (coincidencia top-1 ≥ 95 %); Q4_K_M es claramente más lossy (84,51 % de coincidencia top-1).
- Los GGUF deben provenir del conversor de 1bit-MONSTER: el orden tap-major de la convolución agrupada es requisito del grafo; no son compatibles con llama.cpp upstream.
- Para imágenes hay que decodificar cada una en un solo ubatch (`-b 4096 -ub 4096`) para cubrir el límite de 4.096 tokens de Qwen2.5-VL.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de licencia más allá de Apache 2.0.
- La velocidad de Q8_0 en HRX GPU no está medida.
- El rendimiento medido corresponde a una única ventana en una máquina compartida; puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-VL-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-VL-8B
- Fork de llama.cpp (PR #18): https://github.com/1bit-MONSTER/llama.cpp/pull/18
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue de visión en HRX: https://github.com/1bit-MONSTER/engine/issues/3549
- Issue de port ZAYA: https://github.com/1bit-MONSTER/engine/issues/3741
