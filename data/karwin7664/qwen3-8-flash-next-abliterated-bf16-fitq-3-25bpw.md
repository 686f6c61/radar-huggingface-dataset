# karwin7664/Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw

## Resumen

Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw es una cuantización de terceros del checkpoint BF16 immiq/Qwen3.8-Flash-Next-Abliterated-BF16, publicada por el usuario karwin7664 el 13 de diciembre de 2026 y actualizada dos semanas después. El modelo está orientado a la tarea image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto, y hereda la licencia qwen-community-1.0 de su modelo base.

La particularidad de esta publicación no es el modelo en sí, sino el formato: emplea FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantización trellis de anchura mixta automática con un presupuesto declarado de 24 GiB de VRAM, contexto de 256k y KV cache en q8. El repo pesa 106,8 GB, lo que resulta coherente con un checkpoint de gran tamaño cuantizado a una tasa efectiva etiquetada como 3,25 bpw.

Su relevancia es acotada pero real: permite ejecutar una variante grande de la familia Qwen 3.8 en GPUs de 24 GB mediante un formato portable entre arquitecturas CUDA (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal, sin reconversión específica por arquitectura. No obstante, el modelo tiene 37 descargas y 0 likes, y no incluye datos verificables de parámetros, idiomas ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Qwen3.8-Flash-Next-Abliterated-BF16; no se detalla en la información) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 256k (declarado en la conversión FITQ) |
| Tipos de cuantización | FITQ 1.0, anchura mixta automática, 3,25 bpw efectivos, KV q8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (categoría "other", heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (.fitq) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento en la información disponible. El bloque de documentación del repo describe exclusivamente la conversión de cuantización, no el diseño del transformer ni el dataset de preentrenamiento o ajuste.

Sí se detalla el método de cuantización: FITQ 1.0, una cuantización trellis con asignación automática de anchura mixta, generada en la "EPYC2 FITQ Model Factory" con la herramienta wjsghk7664/fitq-Volta, derivada de Morrowmake/fitq. El presupuesto de memoria (24 GiB VRAM), la longitud objetivo (256k) y el tipo de KV (q8) son los tres parámetros que determinan la asignación de bits. El checkpoint es determinista y neutral respecto al hardware: el mismo archivo .fitq funciona en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 y en Apple Metal sin reconvertir. Se declara una verificación de integridad superada (`fitq verify PASS`) con SHA-256, y el repo incluye un fichero SHA256SUMS.txt.

## Capacidades

- Generación de texto y procesamiento de imágenes más texto (pipeline image-text-to-text).
- Conversación multiturno (etiqueta "conversational").
- Capacidad de razonamiento multilingüe inferida del nombre "Abliterated", pero los idiomas concretos no están disponibles.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de audio o visión específica más allá de image-text-to-text: no disponible.

## Casos de uso

- Análisis de capturas de pantalla y documentos con imagen: el modelo acepta pares de imagen y texto; puede usarse para extraer y resumir texto de capturas, fotos de documentos o gráficos.
- Atención al cliente con contexto extenso: el presupuesto declarado de 256k permite mantener conversaciones de muchas interacciones con historial completo y adjuntar imágenes del cliente.
- Asistentes de accesibilidad: descripción de imágenes en tiempo real para personas con discapacidad visual dentro de un pipeline con presupuesto de 24 GB VRAM.
- Documentación técnica con diagrams: interpretar diagramas de arquitectura o de red y generar explicaciones en texto para equipos de desarrollo.
- Despliegue en hardware no NVIDIA: el formato .fitq es portable a Apple Metal, por lo que puede ejecutarse en Macs con memoria unificada sin convertirlo de nuevo.
- Despliegue en GPUs de consumo: al declararse un presupuesto de 24 GiB VRAM, encaja en RTX 3090, RTX 4090 y RTX 5090 con KV q8, útil para prototipado local de un modelo grande.
- Evaluación de cuantización en investigación: medir la pérdida de calidad de 3,25 bpw frente al checkpoint BF16 inm iq/Qwen3.8-Flash-Next-Abliterated-BF16 en tareas de understanding de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB según el presupuesto declarado, con KV cache en q8 y contexto de 256k; el repo pesa 106,8 GB en disco, lo que obliga a almacenamiento NVMe amplio.
- GPUs recomendadas: el autor válida explícitamente Volta (V100 / Titan V), Ampere (A100 / RTX 30 / CMP 170HX), Ada (RTX 40 / L40S / RTX 6000 Ada), Hopper (H100) y Blackwell (B200 / RTX PRO 6000 / RTX 50 / DGX Spark).
- Compatibilidad en GPU de consumo: sí, se ha diseñado para 24 GiB de VRAM, lo que cubre RTX 3090, RTX 4090, RTX 5090 y DGX Spark.
- Opciones de despliegue: motores de la familia Xceed (CUDAXceed como hub principal, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed y BlackwellXceed); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| karwin7664/Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw | FITQ 1.0 | 106,8 GB en repo | 256k | qwen-community-1.0 | Checkpoint cuantizado, 37 descargas |
| immiq/Qwen3.8-Flash-Next-Abliterated-BF16 | BF16 | no disponible | no disponible | qwen-community-1.0 | Modelo base; requiere mucha más VRAM |
| Otras cuantizaciones de Qwen 3.8 Flash Next | GGUF, AWQ, GPTQ | no disponible | no disponible | qwen-community-1.0 | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Es una cuantización de terceros con autoría de un usuario (karwin7664) y no está verificada en cuanto a calidad por el publicador del modelo base.
- El modelo base lleva "Abliterated" en el nombre, lo que apunta a una modificación de safety filtering; no se describe cuáles son esas modificaciones ni sus consecuencias.
- La licencia qwen-community-1.0 impone condiciones de uso comercial que no se detallan en la información disponible; hay que leer el fichero LICENSE antes de desplegar.
- Los 106,8 GB del repo con un presupuesto de 24 GiB VRAM implican que el archivo .fitq requiere flujo de memoria desde almacenamiento (offloading) o streaming de pesos, con impacto en latencia no cuantificado.
- No hay datos de parámetros totales, composición del dataset, idiomas ni benchmarks, por lo que la calidad real del checkpoint no puede evaluarse numéricamente.
- Al ser FITQ y no GGUF, no es ejecutable con las herramientas habituales (llama.cpp, Ollama); depende de los motores Xceed del autor.
- Riesgo de alucinación típico de los modelos generativos sin datos de evaluación disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw
- Modelo base: https://huggingface.co/immiq/Qwen3.8-Flash-Next-Abliterated-BF16
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización: https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ base: https://github.com/Morrowmake/fitq
