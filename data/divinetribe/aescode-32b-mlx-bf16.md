# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es una conversión a formato MLX, en precisión completa bfloat16, del modelo microsoft/AesCode-32B para su ejecución nativa en Apple Silicon. AesCode-32B es a su vez un ajuste fino de Qwen/Qwen3-VL-32B-Instruct (arquitectura Qwen3VLForConditionalGeneration) desarrollado por el equipo de Microsoft, especializado en generar artefactos visuales ricos en información (diapositivas, pósteres, dashboards, páginas de producto) como HTML y CSS a partir de un prompt y una imagen de referencia.

El modelo resuelve el problema de la generación de código estético y visualmente fiel: dado un screenshot o una referencia visual, produce el código HTML/CSS que lo reproduce o lo mejora. Con 33.357.390.064 parámetros totales, mantiene intacta la torre de visión (351 tensores vision_tower.*), lo que permite el procesamiento real de imágenes en lugar de un pipeline solo-texto.

Esta conversión concreta no altera el comportamiento del modelo: son los mismos pesos bf16 re-fragmentados para cargarse con mlx-vlm en un Mac de la serie M sin PyTorch ni inferencia en la nube. Es relevante para desarrolladores que quieren ejecutar localmente un modelo multimodal de 32B con capacidades de generación de código visual, de forma privada y offline, en hardware de consumo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), vision tower + decoder de lenguaje |
| Parametros totales | 33.357.390.064 (33,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 66,7 GB; ~62 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo Qwen3-VL, con una torre de visión acoplada a un decoder de lenguaje de 32B parámetros. La conversión a MLX conserva los 351 tensores `vision_tower.*`, así como `vision_config` y las configuraciones del procesador, garantizando que la ruta de visión funcione en la inferencia con mlx-vlm. El ajuste fino de Microsoft (AesCode) parte de Qwen3-VL-32B-Instruct y está orientado a la generación de código HTML/CSS visualmente rico.

El entrenamiento de AesCode se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone recompensas multimodales desacopladas para optimizar de forma separada el cumplimiento de reglas y la calidad visual. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO más allá de la mencionada señal de recompensa. Esta build MLX no introduce cambios en el comportamiento del modelo: solo re-fragmenta los pesos bf16.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen de referencia (screenshot a código).
- Generación de artefactos visuales: diapositivas, pósteres, dashboards, páginas de producto.
- Comprensión de imágenes y razonamiento visual (image-text-to-text): auditorías SEO, marketing y accesibilidad sobre capturas de páginas reales.
- Generación de texto alt para imágenes y descripción de elementos de interfaz.
- Conversación multi-turno (pipeline conversational).
- Generación de código en general (tag code-generation).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Recreación de interfaces a partir de screenshots: el modelo recibe una captura y devuelve un único archivo HTML con CSS inline, útil para prototipado rápido de UI o migración de diseños a código.
- Generación de páginas de producto: a partir de una imagen de referencia produce el HTML/CSS de una página comercial con estructura, precios y llamadas a la acción, como se valida en la prueba con ineedhemp.com.
- Auditoría de accesibilidad y SEO sobre capturas: el modelo analiza una screenshot de una web y redacta recomendaciones de metadatos, schema markup y textos alternativos para imágenes.
- Creación de dashboards e infografías: genera maquetación HTML/CSS de paneles de datos e infografías con calidad visual, aprovechando el ajuste estético de AesCode.
- Prototipado de presentaciones y pósteres: convierte una referencia visual en diapositivas o pósteres en HTML, adecuado para equipos de diseño que trabajan con flujos basados en web.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm en Apple Silicon sin nube ni telemetría, encaja en entornos con requisitos de confidencialidad del código o de las imágenes procesadas.
- Integración en asistentes de código locales: la model card menciona su uso dentro de Claude Code Local para generación de código offline en el propio Mac.

## Benchmarks y rendimiento

Los datos provienen del paper de AesCode y de la model card del modelo base, sobre un benchmark de 300 muestras de estilo infográfico puntuadas por cumplimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

AesCode-32B supera en 22,4 puntos la calidad visual del Qwen3-VL-32B base a la misma escala. No existe un leaderboard público independiente que liste AesCode; para evaluaciones generales de visión del backbone, la model card remite a las evaluaciones oficiales de Qwen3-VL.

## Requisitos de hardware

- VRAM/unified memory: la build bf16 ocupa unos 62 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda un Mac con 64 GB o más. La variante 8-bit reduce el tamaño aproximadamente a la mitad y la 4-bit a un cuarto.
- GPU recomendadas: Apple Silicon de la serie M (M-series) con memoria unificada suficiente; la build está pensada exclusivamente para MLX, no para CUDA.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo por el formato MLX; en Mac, modelos con 64 GB+ de memoria unificada.
- Opciones de despliegue: mlx-vlm (librería oficial de esta build); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33,4B | no disponible | Generación de código visual HTML/CSS, multimodal | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| Qwen3-VL-32B-Instruct | 32B (aprox.) | no disponible | Visión-lenguaje general | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Modelo cerrado frontier | Propietaria | API |
| GPT-5.5 | no disponible | no disponible | Modelo cerrado frontier | Propietaria | API |

En el benchmark de AesCode, el modelo supera al Qwen3-VL-32B base con referencia (85,89 frente a 61,10 overall) y se sitúa por encima de los modelos cerrados comparados, aunque estos últimos se evaluaron sin imagen de referencia.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no documentada en la información disponible; conviene verificarla antes de usos con entradas largas.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles de la imagen o del código; la model card enfatiza que la calidad depende de la referencia visual.
- Sesgos: no se documentan sesgos específicos; al derivar de Qwen3-VL y entrenarse con datos no descritos, pueden heredarse sesgos del backbone.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución a Microsoft, Qwen y los contribuidores de MLX.
- Formato exclusivo MLX: no es directamente utilizable en CUDA ni en la mayoría de stacks de servidor; requiere Apple Silicon y mlx-vlm.
- La build bf16 exige mucha memoria unificada (unos 62 GB); para equipos menores deben usarse las variantes 8-bit o 4-bit.
- Existen variantes "abliterated" (sin censura) del mismo autor; no deben confundirse con esta build.
- No se documenta soporte de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
