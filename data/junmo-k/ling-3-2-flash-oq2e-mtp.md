# junmo-k/Ling-3.2-flash-oQ2e-mtp

## Resumen

Ling-3.2-flash-oQ2e-mtp es una cuantización de 2 bits (oQ2e) del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por el usuario junmo-k para su ejecución en Apple Silicon mediante oMLX. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 572.572.234.288 parámetros totales y capacidad de entrada de imagen y texto (pipeline image-text-to-text). Esta versión comprime el checkpoint FP8 original de 574,7 GB hasta 180,7 GiB (194,0 GB), con una media de aproximadamente 2,67 bits por peso en los pesos de texto.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un MoE de gran escala con visión y capa MTP (multi-token prediction) en hardware de consumo de gama alta (Apple M5 Ultra con 256 GB de memoria unificada), manteniendo una calidad de texto e imagen muy cercana a la del plan de cuantización por defecto. No es un modelo nuevo, sino una receta de cuantización optimizada que redistribuye los bits entre atención, MLP densas y expertos enrutados.

Es importante señalar que esta versión requiere una compilación de oMLX con soporte específico para Ling 3.2 Flash, todavía no incluida en una release oficial, y que no ha sido probada en máquinas con menos de 256 GB de memoria ni con entrada de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl), 72 capas (63 KDA + 9 MLA), 512 expertos enrutados, top-8, un experto compartido |
| Parametros totales | 572.572.234.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (probado con exito con 30.868 tokens) |
| Tipos de cuantizacion | oQ2e (media ~2,67 bits por peso en texto); proyecciones de atencion y MLP densas a 4 bits (grupo 64), lm_head a 6 bits, 21 capas de expertos enrutados a 3 bits, resto de expertos a 2 bits, expertos compartidos y embeddings a 8 bits; torre de vision y linear_proj en BF16; capa MTP conservada |
| Idiomas soportados | no disponible (la evaluacion incluye coreano, ingles y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 72 capas que combina 63 capas de atención KDA (Kimi Delta Attention, atención lineal) y 9 capas de MLA (Multi-head Latent Attention). Dispone de 512 expertos enrutados con activación top-8 y un experto compartido, además de una torre de visión que procesa imágenes y las proyecta al espacio de texto mediante una linear_proj. Incorpora una capa MTP (nextn) para decodificación especulativa multi-token. La configuración liberada incluye un clamp SwiGLU de expertos (`expert_swiglu_limit_list` con valor 10 en las capas 64-71), que esta cuantización reproduce; la capa MTP no aplica clamp, en línea con vLLM.

Esta versión concreta no ha sido reentrenada: es una cuantización del checkpoint FP8 (bloque 128) de 574,7 GB. El proceso emplea oQ nivel 2 con calibración oQe (imatrix y sensibilidad medida), transmitiendo capa a capa desde el origen FP8. El conjunto de calibración es el "Balanced Code + Multilingual + Tool/Reasoning" de oQe, con 128 muestras de 512 tokens. La innovación principal es la asignación de bits: frente al plan oQ2e por defecto (que eleva a 8 bits las proyecciones de atención KDA y MLA, las MLP densas y lm_head), este checkpoint fija atención y MLP densas a 4 bits y lm_head a 6 bits, y dedica el presupuesto liberado a subir 21 capas de expertos enrutados de 2 a 3 bits, seleccionadas por sensibilidad medida, manteniendo el mismo tamaño total. La capa MTP se calibra sobre el hidden normado del tronco que recibe en servicio.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable.
- Generación de código, incluyendo pruebas unitarias (4 prompts de código con tests en la evaluación).
- Tool calling y function calling (3 prompts específicos en la evaluación).
- Entrada de imagen y texto: lectura de texto en imágenes, color, posición, conteo y conversaciones multiturno imagen-texto.
- Capacidades multilingües, con evaluación en coreano, inglés y chino.
- Decodificación especulativa mediante capa MTP (nextn), con tasas de aceptación del 67% en prosa y 72% en código.
- Contexto largo: recuperación de información (needle) en prompts de hasta 30.868 tokens verificada en 3 de 3 ejecuciones.
- Compatibilidad con API OpenAI (`/v1/chat/completions`) a través de oMLX, con imágenes en el campo `image_url`.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: despliegue de un MoE de 572.000 millones de parámetros en un Mac con 256 GB de memoria unificada, útil para investigadores que necesitan un modelo grande sin acceso a clústeres de GPU.
- Asistencia de código en local: el modelo genera código y pruebas unitarias con una velocidad de 52,7 tok/s en decodificación de código sobre M5 Ultra, adecuado para iteración interactiva en el editor.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite extraer texto, colores y posiciones de capturas o diagramas, integrándose en flujos de procesamiento documental mediante la API compatible con OpenAI.
- Agentes con tool calling: la evaluación incluye 3 prompts de tool calling superados, lo que permite construir agentes que invocan funciones externas en un entorno local controlado.
- Procesamiento de contexto largo: con recuperación verificada a ~31.000 tokens, sirve para resumir o consultar contratos, informes o bases de código extensas.
- Experimentación con cuantización extrema: sirve como referencia metodológica para estudiar el impacto de la asignación de bits por capa en MoE, comparando el plan por defecto con esta variante.
- Escritura multilingüe: la evaluación incluye 3 pruebas de escritura en coreano con comprobaciones de reglas, aplicable a generación de contenido en varios idiomas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en oMLX sobre Apple M5 Ultra (256 GB), MLX 0.32.5 y mlx-vlm 0.8.1, comparando este checkpoint con el plan oQ2e por defecto al mismo tamaño:

| Metrica | oQ2e por defecto | Este checkpoint |
|---|---:|---:|
| NLL en held-out, 174 ventanas de 448 tokens (relativo) | baseline | -0,08% (IC 95%: -0,32% a +0,19%) |
| Paso de decodificacion, 1 token, sin MTP (ms) | 37,5 | 30,7 |
| Decodificacion, prosa, MTP activo (tok/s) | 41,4 | 46,5 |
| Decodificacion, codigo, MTP activo (tok/s) | 50,2 | 52,7 |
| Calidad de texto, 13 prompts x 4 ejecuciones | 50/52 | 51/52 |

Rendimiento absoluto de este checkpoint (mediana de 3 ejecuciones, greedy, thinking desactivado):

| Metrica | Valor |
|---|---:|
| Prefill, 30.868 tokens (tok/s) | 1.089 |
| Decodificacion, prosa (tok/s) | 46,5 |
| Decodificacion, codigo (tok/s) | 52,7 |
| Aceptacion MTP, prosa / codigo | 67% / 72% |
| Memoria cableada maxima a 31K de contexto (GiB) | 201,1 |

Calidad cualitativa: 51 de 52 ejecuciones de texto superadas; 8 de 8 pruebas de imagen superadas; needle encontrado en 3 de 3 ejecuciones sobre 30.868 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 201,1 GiB de memoria cableada máxima medida a 31K de contexto; el repositorio ocupa 194,0 GB en disco. Se requiere un Mac con 256 GB de memoria unificada según las pruebas del autor.
- GPU recomendadas: Apple M5 Ultra (256 GB) es el único hardware validado. No probado en Macs con menos de 256 GB.
- GPU de consumo: no aplica en el sentido tradicional; no cabe en GPUs consumer tipo RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales sin sharding adicional no documentado.
- Despliegue: exclusivamente mediante oMLX con soporte para Ling 3.2 Flash (pull request pendiente, no incluido en release). Comando: `omlx serve --model-dir <directorio>`. No probado con mlx-lm ni mlx-vlm estándar.
- Latencia y throughput: prefill de 1.089 tok/s a 30.868 tokens; decodificación de 46,5 tok/s en prosa y 52,7 tok/s en código con MTP activo; paso de decodificación de 30,7 ms sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-oQ2e-mtp (este) | 572.572.234.288 | no disponible (probado a ~31K) | MIT | Hugging Face, requiere oMLX con soporte pendiente | Cuantización 2,67 bits para Apple Silicon |
| inclusionAI/Ling-3.2-flash (FP8) | no disponible (checkpoint de 574,7 GB) | no disponible | MIT | Hugging Face | Modelo base sin cuantizar; requiere hardware de servidor |
| Plan oQ2e por defecto | mismo tamano (180,7 GiB) | no disponible | MIT | Disponible como receta de cuantizacion | Peor rendimiento medido: 41,4 tok/s en prosa, 50,2 en codigo |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere una versión de oMLX con soporte para Ling 3.2 Flash que aún no está en ninguna release; el pull request está pendiente. Sin ella, el modelo no es utilizable.
- Solo validado en Apple M5 Ultra con 256 GB; no probado en Macs con menos memoria ni con entrada de vídeo.
- La cuantización a ~2,67 bits por peso implica pérdida de precisión frente al checkpoint FP8 original, aunque la NLL relativa medida sea prácticamente neutra (-0,08% con intervalo de confianza que cruza cero).
- El autor detectó un fallo en una prueba de escritura en coreano (mapeo a bloque Unicode incorrecto); el plan por defecto falló el mismo prompt dos veces, lo que sugiere una debilidad heredada del modelo base en esa tarea.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas de sesgo o robustez.
- Idiomas soportados no documentados formalmente; la evaluación cubre coreano, inglés y chino, pero no castellano.
- Licencia MIT permite uso comercial, pero el autor declara no estar afiliado a inclusionAI; conviene verificar la licencia del modelo base para producción.
- El despliegue depende de una cadena de herramientas (oMLX, mlx-vlm) con versiones concretas (MLX 0.32.5, mlx-vlm 0.8.1); cambios de versión pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/Ling-3.2-flash-oQ2e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio oMLX: https://github.com/jundot/omlx
