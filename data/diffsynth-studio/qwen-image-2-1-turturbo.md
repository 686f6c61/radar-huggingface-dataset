# DiffSynth-Studio/Qwen-Image-2.1-TurTurbo

## Resumen

Qwen-Image-2.1-TurTurbo es un LoRA de aceleración por destilación publicado por DiffSynth-Studio para la familia de modelos de generación de imágenes texto-a-imagen Qwen-Image-2.1. El repositorio incluye dos variantes: Turbo-T2I-3steps, una destilación secundaria de 3 pasos construida sobre Qwen-Image-2.1-Turbo, y T2I-8steps, un LoRA de 8 pasos construido sobre Qwen-Image-2.1 base. El objetivo es reducir el número de pasos de denoising necesarios para generar una imagen sin degradar en exceso la fidelidad de composición, el renderizado de texto o los fondos transparentes.

El modelo se entrenó con destilación on-policy (OPD) mediante el framework DiffSynth-Studio sobre el dataset ImagePulseV2, con un coste declarado de 2 GPU·h para la variante de 3 pasos y 20 GPU·h para la de 8 pasos. El repositorio ocupa 1,4 GB y los pesos se distribuyen en ficheros safetensors.

Su relevancia es práctica: los LoRA de destilación permiten desplegar generación de imágenes de la familia Qwen-Image con latencias muy bajas (3 a 8 pasos frente a los 50 pasos del modelo base), lo que reduce de forma directa el coste por imagen en producción. La información pública disponible no detalla arquitectura interna, número de parámetros ni licencia concreta más allá de la etiqueta "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilación sobre modelos de difusión Qwen-Image-2.1 (arquitectura interna del base no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la documentación usa bfloat16 en el ejemplo de inferencia |
| Idiomas soportados | No disponible (el prompt de ejemplo está en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (Turbo-T2I-3steps.safetensors, T2I-8steps.safetensors) |

| Parametro adicional | Valor |
|---|---|
| Tamano del repositorio | 1,4 GB |
| Variantes incluidas | Turbo-T2I-3steps (3 pasos), T2I-8steps (8 pasos) |
| Modelos base | Qwen/Qwen-Image-2.1 y Qwen/Qwen-Image-2.1-Turbo (ModelScope) |
| Dataset de entrenamiento | ImagePulseV2 |
| Framework de entrenamiento | DiffSynth-Studio |
| Coste de entrenamiento | 2 GPU·h (3 pasos) y 20 GPU·h (8 pasos) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo completo, sino adaptadores LoRA de destilación que se aplican sobre los modelos base Qwen-Image-2.1 y Qwen-Image-2.1-Turbo. El entrenamiento emplea destilación on-policy (OPD) implementada en DiffSynth-Studio, una técnica que entrena al estudiante sobre trayectorias generadas por el propio estudiante para alinear la distribución de muestreo con la del profesor y acelerar la inferencia reduciendo el número de pasos de difusión. La arquitectura de red del modelo de difusión base no se describe en la información disponible.

Turbo-T2I-3steps parte de Qwen-Image-2.1-Turbo y aplica una segunda ronda de destilación para llegar a 3 pasos de inferencia, con un coste de entrenamiento de 2 GPU·h. T2I-8steps parte de Qwen-Image-2.1 base y se entrena durante 20 GPU·h para 8 pasos; según el autor, dedica más tiempo a la fase de bajo ruido, lo que tiende a generar más detalle, aunque en ocasiones produce composiciones algo más recargadas. Ambos adaptadores se entrenaron sobre el dataset ImagePulseV2. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen (T2I) mediante la familia Qwen-Image-2.1.
- Aceleración de inferencia: 3 pasos de denoising con Turbo-T2I-3steps y 8 pasos con T2I-8steps, frente a los 50 pasos del modelo base.
- Composición compleja de escenas: el autor muestra ejemplos con múltiples objetos y relaciones espaciales.
- Renderizado de texto en imagen: ejemplos con tipografía y títulos integrados en la escena.
- Fondos transparentes: ejemplos con salida PNG aislada sin fondo.
- Estilos diversos: ilustración anime, póster cinematográfico fotorrealista y vectorial minimalista.
- No disponible: tool calling, modo agente, multimodalidad de entrada (visión/audio), capacidades de razonamiento o edición de imagen.

## Casos de uso

- Generación masiva de miniaturas y banners: con 3 pasos por imagen, Turbo-T2I-3steps reduce el coste por imagen en pipelines que generan cientos de variantes para pruebas A/B o catálogos.
- Ilustración de artículos y blogs: T2I-8steps sobre Qwen-Image-2.1 ofrece mayor nivel de detalle con 8 pasos, adecuado cuando la calidad prima sobre la latencia.
- Activos con fondo transparente: el adaptador se muestra capaz de generar PNG aislados, útil para stickers, iconos y elementos de interfaz que se integran en aplicaciones.
- Rótulos y titulares generados: el renderizado de texto permite crear pósters o piezas con títulos integrados sin postproceso tipográfico en casos sencillos.
- Prototipado rápido de concepto visual: la reducción de pasos permite iterar prompts en segundos en lugar de decenas de segundos, acelerando la exploración creativa.
- Generación en entornos con presupuesto de GPU limitado: al requerir menos pasos, el cómputo por imagen se reduce drásticamente, lo que facilita su uso en GPUs de gama de consumo.
- Integración en flujos condicionados por prompt largo y detallado: los ejemplos del autor emplean prompts descriptivos extensos, adecuados para pipelines con plantillas de prompt reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente incluye comparaciones visuales cualitativas (ejemplos de composición compleja, renderizado de texto y fondo transparente) entre Turbo-T2I-3steps, T2I-8steps, Qwen-Image-2.1-Turbo y Qwen-Image-2.1, sin métricas cuantitativas como FID, CLIP Score o evaluación humana.

## Requisitos de hardware

- Los adaptadores LoRA pesan una fracción del modelo base, pero la inferencia requiere cargar por completo Qwen-Image-2.1 o Qwen-Image-2.1-Turbo junto con su text encoder.
- El ejemplo de código usa `torch_dtype=torch.bfloat16` sobre `device="cuda"`.
- La VRAM necesaria depende del modelo base: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; los modelos base de la familia Qwen-Image suelen requerir GPUs de gama alta (A100/H100 o RTX 4090) en bfloat16, pero este dato no está confirmado en la documentación del repositorio.
- Opciones de despliegue: el repositorio documenta DiffSynth-Studio (`QwenImage21Pipeline`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles como cifras; la reducción de 50 pasos a 3 u 8 implica teóricamente una mejora proporcional en el tiempo de denoising, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Pasos de inferencia | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-TurTurbo (Turbo-T2I-3steps) | 3 | LoRA destilado | Qwen-Image-2.1-Turbo | other | Hugging Face |
| Qwen-Image-2.1-TurTurbo (T2I-8steps) | 8 | LoRA destilado | Qwen-Image-2.1 | other | Hugging Face |
| Qwen-Image-2.1-Turbo | 3 (según ejemplos del autor) | Modelo base acelerado | - | No disponible | ModelScope |
| Qwen-Image-2.1 | 50 (referencia del autor) | Modelo base | - | No disponible | ModelScope |

No se dispone de datos de parámetros, contexto ni métricas de calidad para construir una comparativa cuantitativa con alternativas como Flux, Stable Diffusion XL o SD3.5; la información disponible solo permite comparar pasos de inferencia y modelo base.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos concretos de uso comercial; es imprescindible consultar la licencia completa antes de desplegar en producción.
- No es un modelo autónomo: sin el modelo base Qwen-Image-2.1 o Qwen-Image-2.1-Turbo y su text encoder, los LoRA no son utilizables.
- Al ser destilaciones, es esperable cierta pérdida de detalle o fidelidad frente a los modelos base con más pasos; el autor reconoce que T2I-8steps puede producir composiciones recargadas.
- No hay evaluación cuantitativa publicada (FID, CLIP, evaluación humana) ni comparación con alternativas de la misma categoría.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.
- No se documentan idiomas soportados ni comportamiento con prompts en castellano; los ejemplos son en inglés.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir elementos inconsistentes o texto ilegible en escenas complejas; los ejemplos del autor son seleccionados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-2.1-TurTurbo
- Framework DiffSynth-Studio (GitHub): https://github.com/modelscope/DiffSynth-Studio
- Modelo base Qwen-Image-2.1 (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen-Image-2.1
- Modelo base Qwen-Image-2.1-Turbo (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen-Image-2.1-Turbo
- Dataset ImagePulseV2 (ModelScope): https://modelscope.cn/collections/DiffSynth-Studio/ImagePulseV2
