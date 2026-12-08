# halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin es una cuantización de 4 bits de los expertos del modelo vision-language Nemotron 3.5 Super VL de NVIDIA, publicada por el usuario independiente halt95. El modelo base es un mixture-of-experts (MoE) de 120B parámetros totales con 12B activos por token, que combina capas Mamba-2, atención y MoE en una arquitectura híbrida, e incorpora un codificador visual para tareas image-text-to-text. La cuantización reduce el peso de los expertos enrutados a INT4 (g128 simétrico), manteniendo en BF16 la atención principal, los routers, los embeddings y el codificador visual.

El interés principal de esta ficha es práctico: el checkpoint pasa de 232 GiB en BF16 a unos 68 GiB, lo que permite servir el modelo completo con su ventana de 1M tokens sobre cuatro GPUs de consumo de 24 GB (RTX 3090), algo inviable con los pesos originales. Para ello se apoya en el motor de inferencia Merlin 3.0.2.5, que implementa decodificación especulativa con una capa MTP (multi-token prediction) y caché KV en FP8 E4M3.

Se trata de un derivado independiente no respaldado por NVIDIA, distribuido bajo licencia OpenMDW 1.1. No debe confundirse con el modelo oficial: la cuantización introduce aproximaciones numéricas y el rendimiento depende críticamente del motor Merlin, no de vLLM estándar pese a la etiqueta de librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba-2, atención y MoE (nemotron_h_omni), más codificador visual |
| Parametros totales | 128.958.078.472 (≈120B según nomenclatura del autor; 128,96B en safetensors) |
| Parametros activos | 12B (A12B, según nomenclatura del modelo base) |
| Longitud de contexto | 1.000.000 tokens (1M); pool KV de 1.856.367 tokens en 4× RTX 3090 |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simétrico; proyecciones Mamba-2 INT8 por canal; atención principal, routers, embeddings, lm_head y visión en BF16; caché KV en FP8 E4M3 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | safetensors (compressed-tensors), custom_code; servido con vLLM/Merlin |

## Arquitectura y entrenamiento

El modelo base es un MoE vision-language con 40 capas que intercala bloques Mamba-2 (state-space model) con capas de atención y capas MoE. Cada capa MoE contiene 512 expertos enrutados, y existe además una capa MTP (multi-token prediction) con sus propios 512 expertos, utilizada como cabecera de borrador para decodificación especulativa. La componente visual se compone de un codificador de imagen y un proyector que vierten las representaciones visuales en el espacio del modelo de lenguaje.

Esta publicación no entrena el modelo: es una cuantización post-entrenamiento del checkpoint BF16 de NVIDIA. La receta aplicada es selectiva: los expertos enrutados (el grueso de los parámetros) pasan a INT4 con grupos de 128 y simetría, las proyecciones de entrada y salida de Mamba-2 a INT8 por canal, y se preservan en BF16 los componentes sensibles a la precisión (atención de las 8 capas principales, proyecciones latentes, expertos compartidos, routers, convoluciones, embeddings, lm_head y todo el stack visual). La capa MTP recibe un tratamiento mixto: expertos en INT4, atención y proyecciones en INT8. La caché KV se almacena en FP8 E4M3, configurada por el motor. No hay información disponible sobre el volumen de tokens de entrenamiento del modelo base ni sobre las fases de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo de pensamiento activado (thinking on) en los benchmarks publicados.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y conversación sobre imágenes.
- Procesamiento de contexto muy largo: hasta 1M tokens, con pool KV que permite una sesión de 1M o cinco sesiones simultáneas de 262K en 4× RTX 3090.
- Decodificación especulativa mediante la capa MTP, integrada en el motor Merlin.
- Soporte multilingüe en inglés, español, francés, alemán, italiano y japonés.
- Conversación multimodal con historial largo, adecuada para documentos extensos con figuras.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso como agente autónomo; debe verificarse contra la model card del modelo base.

## Casos de uso

- Análisis de documentos extensos con imágenes: informes anuales, expedientes o manuales de cientos de miles de tokens donde el modelo puede correlacionar texto y figuras en una sola pasada gracias a la ventana de 1M tokens.
- Asistencia sobre repositorios de código con capturas de pantalla: revisión de parches y de interfaces a partir de imágenes adjuntas en conversaciones multi-turno.
- Digitalización y explotación de archivos históricos o técnicos escaneados: extracción de información de figuras, tablas y diagramas combinada con el texto circundante.
- Atención al cliente multimodal: gestión de conversaciones con imágenes adjuntas (capturas de error, fotos de producto) manteniendo contexto largo entre sesiones, con cinco sesiones de 262K concurrentes en el hardware de referencia.
- Evaluación de accesibilidad y contenido visual: generación de descripciones alternativas y resúmenes de material gráfico en varios idiomas (en, es, fr, de, it, ja).
- Investigación en modelos híbridos Mamba-MoE: banco de pruebas reproducible en hardware de consumo para estudiar el equilibrio precisión/rendimiento de cuantizaciones W4A16 con decodificación especulativa.
- Prototipado de asistentes de documentación técnica multilingüe en entornos con GPUs Ampere de 24 GB, donde el modelo BF16 no cabría.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de rendimiento de inferencia (no de calidad de tarea), medidos en 4× RTX 3090 con el motor Merlin 3.0.2.5 y modo thinking activado:

| Métrica | Valor |
|---|---|
| Decodificación, un stream (4K de contexto) | 105 tok/s |
| Decodificación, un stream (262K de contexto) | 101 tok/s |
| Decodificación agregada, 8 peticiones concurrentes | 444 tok/s |
| Prefill con prompt de 107K tokens | 5.082 tok/s |
| Contexto máximo | 1M tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MMMU u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa unos 68 GiB en disco; el despliegue probado usa 4× RTX 3090 de 24 GB (96 GB totales), suficiente para los pesos, el pool KV de 1.856.367 tokens en FP8 y el estado del motor.
- GPUs recomendadas: 4× RTX 3090 (probado); 4× RTX 4090 figura como "en pruebas" en la matriz de hardware del autor.
- Cabe en GPU de consumo: sí, en cuatro RTX 3090 o 4090 de 24 GB; no cabe en una sola GPU de consumo.
- Despliegue: motor Merlin 3.0.2.5 (servidor compatible con la API de OpenAI en 127.0.0.1:8000); la etiqueta de librería es vLLM, pero el procedimiento documentado es `setup.sh --model nemotron-super-vl` del repositorio de Merlin. No se documenta soporte en llama.cpp, Ollama ni TGI.
- RAM de sistema: no medida por el autor.
- Disco: aproximadamente 68 GiB más el motor y las cachés.
- Latencia y throughput: ver tabla de benchmarks; el prefill a 107K tokens ronda los 5.082 tok/s y la decodificación en un stream se mantiene cerca de 101-105 tok/s incluso con 262K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin (esta ficha) | 120B totales / 12B activos | 1M | INT4/INT8/BF16 mixta | OpenMDW 1.1 | 4× RTX 3090 |
| NVIDIA Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B totales / 12B activos | 1M | BF16 | OpenMDW 1.1 | No disponible en la información proporcionada (232 GiB de pesos) |
| Alternativas de otros fabricantes con visión y contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación de calidad frente a otros modelos de la misma categoría no está disponible: no hay benchmarks de tarea publicados en la información proporcionada.

## Limitaciones y advertencias

- Derivado independiente: no está respaldado por NVIDIA; los problemas de calidad deben atribuirse tanto al modelo base como a la cuantización.
- La cuantización INT4 de los expertos y la caché KV en FP8 introducen degradación numérica no cuantificada en la documentación; no hay evaluación publicada de la pérdida de calidad respecto al BF16.
- Dependencia del motor Merlin: el rendimiento y posiblemente la corrección dependen de una implementación concreta; no se garantiza funcionamiento en vLLM estándar pese a la etiqueta de librería.
- Riesgo de alucinación inherente a los modelos generativos, no medido en esta publicación.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas: solo se declaran en, es, fr, de, it y ja; el rendimiento fuera de ese conjunto no está verificado.
- Capacidades de tool calling y agentes no documentadas para este checkpoint.
- Licencia OpenMDW 1.1: deben revisarse las condiciones del archivo LICENSE antes de uso comercial; la licencia figura como "other" en los metadatos.
- Hardware: el despliegue probado requiere cuatro GPUs; el soporte en RTX 4090 está aún en pruebas según el autor.
- La RAM de sistema necesaria no ha sido medida, lo que dificulta planificar el aprovisionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/nemotron-super-vl/benchmarks/2026-11-12/BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Nemotron-3.5-Super-VL-120B-A12B-W4A16-Merlin/blob/main/LICENSE
