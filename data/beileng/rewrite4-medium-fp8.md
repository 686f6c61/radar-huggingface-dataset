# beileng/rewrite4-medium-fp8

## Resumen

`rewrite4-medium-fp8` es un modelo especializado en la reescritura de novelas web chinas para eliminar el llamado "sabor a IA" (八股, fórmulas repetitivas y calcos del inglés). Lo desarrolla el autor independiente beileng y se construye como un ajuste fino del modelo denso `Qwen/Qwen3.8-27B`, no como un modelo entrenado desde cero. Su tarea no es crear ni continuar ficción, sino recibir un texto ya generado por otro modelo (con puntuaciones de probabilidad de estilo artificial al final de cada frase) y devolver una versión reescrita con lenguaje más natural y humano, manteniendo la trama y la voz de los personajes.

La versión publicada es un cuantizado FP8 (W8A8) de 26.895.998.464 parámetros reales según safetensors, con un repositorio de 30,4 GB. Está pensada para servir en producción con vLLM y también para inferencia local en llama.cpp. Incorpora una cabeza de decodificación especulativa MTP (multi-token prediction) reentrenada con destilación KL on-policy, lo que acelera la generación.

La relevancia actual del modelo está en su enfoque muy concreto: es una de las pocas propuestas abiertas centradas exclusivamente en la "des-AI-ización" de texto narrativo en chino, con preservación de formato front-end (etiquetas HTML, barras de estado) y soporte de contenido NSFW, algo poco habitual en modelos ajustados. La licencia Apache 2.0 facilita su reutilización comercial, aunque el idioma soportado se limita al chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) con cabeza MTP de decodificación especulativa |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el autor recomienda configurar el servidor con 14336–16384 tokens |
| Tipos de cuantizacion | FP8 (W8A8) en este repositorio; el autor menciona además IQ4_XS (GGUF) y NVFP4 v3 en la familia |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en otras variantes de la familia |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de 27B parámetros, y se ajusta mediante LoRA estratificado con rangos efectivos calibrados por módulo sobre el dataset `v15` (publicado como `beileng/rewrite-v15`). Según la model card, el entrenamiento combina ajuste supervisado con una destilación KL on-policy para la cabeza MTP de decodificación especulativa, que predice varios tokens por paso y acelera la inferencia sin degradar la calidad del texto.

La innovación principal no está en la arquitectura base, sino en el pipeline de datos y en el objetivo de entrenamiento: el modelo aprende a diagnosticar y corregir fórmulas de "八股" (prosa estereotipada), calcos del inglés y ritmo deficiente, emitiendo primero una cadena de pensamiento de edición (etiquetas think) y después el texto reescrito. El autor documenta una revisión de los parámetros de muestreo recomendados: con `temperature=0.90`, `min_p=0.08`, `top_p=1.0`, `top_k=-1` y `repetition_penalty=1.0` se eliminan buena parte de los defectos gramaticales observados con muestreo nuclear. No se detallan el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a `v15`.

## Capacidades

- Reescritura de texto narrativo en chino con eliminación de fórmulas de IA, calcos y traducciones literales.
- Generación de una cadena de pensamiento de edición (etiquetas think) antes del texto final, con diagnóstico por párrafos.
- Preservación de formato front-end: etiquetas HTML, barras de estado tipo `<MagicStatus>` y estructuras similares, con una tasa de retención del 100 % reportada en las pruebas del autor.
- Expresión NSFW especializada, según la model card.
- Mantenimiento de idioma y dialecto del original (语种保持), incluyendo coherencia de personas gramaticales en escenas con múltiples personajes.
- Decodificación especulativa MTP integrada para acelerar la generación.
- Procesamiento de entradas con puntuaciones de estilo (`【0.xxx】`) o marcador `【NA】` cuando no hay clasificador disponible.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe capítulos generados por otros LLM y devuelve versiones con prosa más natural, manteniendo trama y personajes; encaja en flujos de publicación seriada donde el estilo artificial penaliza la retención de lectores.
- Limpieza de corpus para entrenamiento: se puede usar para normalizar textos sintéticos antes de incorporarlos a datasets de ajuste fino, reduciendo el sesgo de estilo repetitivo que contamina los datos generados.
- Preprocesado en pipelines de traducción: al eliminar calcos y estructuras anglicadas, mejora la calidad de partida antes de traducir ficción china a otros idiomas.
- Preservación de formato en publicaciones interactivas: su capacidad de mantener etiquetas HTML y barras de estado lo hace adecuado para novelas web con elementos de interfaz (estado de personaje, inventario) que no deben romperse al reescribir.
- Moderación y reescritura de contenido sensible: con su especialización NSFW, puede emplearse para reformular escenas explícitas hacia versiones publicables según la política de una plataforma, o al contrario, para adaptar el tono.
- Servicio de API de reescritura: desplegado con vLLM en FP8, permite ofrecer un endpoint de "humanización" de texto a herramientas de escritura asistida, con latencia reducida gracias a la cabeza MTP.
- Auditoría de estilo: la cadena de pensamiento de edición sirve como traza explicable de por qué un fragmento se considera artificial, útil en herramientas de control de calidad editorial.

## Benchmarks y rendimiento

El autor publica una evaluación propia basada en el clasificador `jevnovel3 0.8B` (probabilidad de estilo artificial por frase) sobre 13 muestras de alta dificultad y distintos géneros:

| Metrica | Original | rewrite4-medium (min_p) |
|---|---|---|
| JEV medio | 0.1692 | 0.1045 (-38,2 %) |
| Frases con JEV ≥ 0.20 | 173 | 54 (-68,8 %) |
| Frases con JEV ≥ 0.35 | 92 | no disponible tras la reescritura |
| Tasa de truncamiento | no aplica | 0/13 (0 %) |
| Solapamiento 4-gramas con el original | no aplica | 0.274 |
| Retención de `<MagicStatus>` | no aplica | 100 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- FP8 (este repositorio): pesos de 30,4 GB (28,3 GiB); se recomienda GPU de 32 GB o 48 GB (A100 40/80 GB, H100, L40S, RTX 6000 Ada).
- IQ4_XS (GGUF, variante de la familia): 14,4 GB; el autor indica que funciona con 16 GB de VRAM, por lo que cabe en RTX 4080/4090 y GPUs consumer de gama alta.
- No cabe en GPUs consumer de 8–12 GB en FP8; para ese rango el autor planifica `rewrite4-small` sobre un modelo de 9B.
- Despliegue recomendado: vLLM (con `VLLM_USE_FLASHINFER_SAMPLER=0` según el ejemplo de la model card) y llama.cpp; también es compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Contexto de servidor sugerido: 14336–16384 tokens; `max_tokens` de 10240.
- Latencia y throughput: no disponibles de forma numérica; la cabeza MTP está pensada para reducir el coste por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-fp8 | 26,9B (denso) | no disponible (recomendado 14k–16k) | Reescritura de novela web en chino | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B (denso) | no disponible | Modelo generalista multilingüe | según Qwen | Hugging Face |
| rewrite3 (generación anterior) | no disponible | no disponible | Reescritura de novela web en chino | no disponible | Hugging Face |
| rewrite4-flash | 3B activos (MoE, según la model card) | no disponible | Reescritura rápida en chino | no disponible | Hugging Face (colección) |

La comparación con modelos generalistas no es directa: rewrite4-medium está ajustado para una tarea concreta y no se han publicado métricas comunes (MMLU, HumanEval) que permitan situarlo frente a alternativas de propósito general.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no se garantiza un comportamiento correcto en otros idiomas.
- Es un modelo de reescritura, no de creación ni continuación: usarlo para generar ficción desde cero queda fuera de su diseño.
- Requiere el `INSTRUCTION.txt` específico de rewrite4; mezclar el prompt de rewrite3 o prescindir de él degrada notablemente el resultado, según el autor.
- El muestreo es delicado: activar `repetition_penalty`, `presence_penalty` o `frequency_penalty`, o usar `top_p`/`top_k`, provoca pérdida de caracteres, palabras extrañas y errores de concordancia.
- El autor reconoce confusión ocasional de referentes en escenas con cambios rápidos de personaje, por usar el dataset `v15` anterior a la actualización de anclajes de persona de `v16+`.
- Riesgo de alucinación y de alterar detalles de la trama: al reescribir puede introducir cambios no deseados en hechos o diálogos; conviene revisión humana en producción.
- Contenido NSFW: la especialización explícita puede generar material inapropiado y exige controles de moderación según el contexto de despliegue.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre novela web china, puede reproducir estereotipos de género y de personajes habituales en ese género.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene verificar; la model card no las detalla.
- El rendimiento de las variantes cuantizadas (IQ4_XS, NVFP4) no se ha evaluado con la batería JEV completa en esta generación, según el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
