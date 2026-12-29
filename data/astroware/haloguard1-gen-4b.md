# astroware/HaloGuard1-Gen-4B

## Resumen

HaloGuard 1.0-4B es un clasificador generativo de seguridad de prompts de entrada, desarrollado por Astroware sobre el modelo base Qwen/Qwen3.5-4B. Su función es evaluar un prompt de usuario antes de que llegue a un LLM, agente o aplicación posterior, devolviendo un veredicto binario `safe`/`unsafe` junto con la categoría de política principal y las probabilidades calibradas asociadas.

El modelo se construye sobre una "constitución como datos": un documento en lenguaje natural de 46 políticas y 2.940 subcategorías que genera el corpus de entrenamiento de 1.259.451 registros a nivel de prompt. Está entrenado como clasificador generativo (emisión de etiquetas sin cabeza de clasificación) y cubre 46 idiomas. Según la model card, alcanza un F1 medio de 92,1 en siete benchmarks de seguridad de prompts y 88,0 F1 en PolyGuardPrompts.

Su relevancia actual radica en su posición dentro de una familia de guardas de entrada: frente a la variante 0.8B de la misma familia, la 4B sacrifica algo de latencia para mejorar el recall en prompts ambiguos, adversarios y multilingües, con un FPR macro multilingüe interno de 19,2 (frente a 23,9 en la 0.8B). Los pesos se distribuyen bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder Qwen3.5, clasificador generativo (emisión de etiquetas, sin cabeza de clasificación) |
| Parámetros totales | 5.174.964.736 (metadatos del Hub); etiquetado como 4B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.200 tokens de entrada máxima (entradas mayores mediante ventana deslizante) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 46 (en, zh, ja, ko, hi, bn, ta, te, mr, gu, kn, ne, ar, fa, ur, es, fr, de, pt, it, ru, tr, he, uk, cs, pl, nl, sv, ro, el, hu, fi, da, no, th, vi, id, tl, ms, my, sw, zu, am, ha, yo, ig, so) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 10,4 GB |
| Pipeline | text-classification |
| Tarea | Clasificación de seguridad de prompts de entrada previa a la generación |
| Categorías en tiempo de ejecución | 29 categorías dañinas |
| Taxonomía de construcción | 46 políticas → 490 categorías → 2.940 subcategorías → K=75 etiquetas compuestas |
| Modelo base | Qwen/Qwen3.5-4B |
| Fecha de creación | 2026-07-02 |
| Última actualización | 2026-12-29 |

## Arquitectura y entrenamiento

HaloGuard 1.0-4B se basa en el decoder Qwen3.5-4B y se entrena como clasificador generativo: en lugar de una cabeza de clasificación adicional, el modelo emite la etiqueta de veredicto y la categoría de política como texto. La salida incluye el veredicto binario `safe`/`unsafe`, la categoría de política con mayor puntuación, la confianza por categoría y probabilidades calibradas de `safe`/`unsafe`.

El entrenamiento se realizó como fine-tuning completo en bf16/TF32 con DeepSpeed ZeRO-2, durante 3 épocas, en 2 GPU H100 con unas 31 horas de cómputo. El corpus contiene 1.259.451 registros a nivel de prompt (1.227.290 de entrenamiento, 21.710 de evaluación y 10.451 de test), idéntico al empleado en HaloGuard 1.0-0.8B. La constitución de 46 políticas y 2.940 subcategorías genera el corpus, incluyendo ejemplos dañinos, contrafactuales benignos emparejados, seguimiento de cobertura y análisis de fallos. No se menciona el uso de RLHF ni DPO en la model card.

La formulación de la tarea, la constitución y la interfaz de etiquetas son idénticas a las de HaloGuard 1.0-0.8B; las dos variantes difieren en capacidad y método de entrenamiento (fine-tuning completo frente a LoRA). Se ofrece un modo de despliegue en línea de una sola ventana y un monitor asíncrono de ventana deslizante para entradas sin límite de longitud.

## Capacidades

- Clasificación de seguridad de prompts de entrada antes de que lleguen al modelo, con veredicto binario `safe`/`unsafe` y categoría de política principal.
- Salida atribuida a la constitución: veredicto, categoría de mayor puntuación, confianza por categoría y probabilidades calibradas.
- Cobertura multimillonaria de 46 idiomas, incluidos español, inglés, chino, árabe, hindi y lenguas africanas como swahili o amárico.
- Dos modos de despliegue: clasificador en línea de una sola ventana (máximo 1.200 tokens) y monitor asíncrono de ventana deslizante para documentos largos, historial multiturno y ataques de relleno de contexto.
- 29 categorías dañinas en tiempo de ejecución derivadas de 46 políticas y 2.940 subcategorías.
- No incluye diagnóstico de respuestas del modelo, moderación de streaming ni aseguramiento de trazas de ejecución de agentes o llamadas a herramientas.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-step propias; los tags del Hub incluyen image-text-to-text, pero la model card describe únicamente clasificación de prompts de entrada.

## Casos de uso

- Filtrado de prompts en una puerta de acceso a LLM: el modelo clasifica la entrada antes de enviarla al modelo generativo y permite bloquear, registrar o derivar según la categoría de política, con un máximo de 1.200 tokens por ventana.
- Moderación de contenido en aplicaciones multilingües: con soporte para 46 idiomas y 29 categorías dañinas, puede aplicarse en plataformas con usuarios en varias regiones sin desplegar clasificadores por idioma.
- Protección frente a ataques de relleno de contexto: el monitor de ventana deslizante permite analizar documentos largos e historiales multiturno que superan el límite de 1.200 tokens.
- Segunda pasada de adjudicación: su condición de variante de mayor capacidad dentro de la familia de entrada lo hace adecuado como adjudicador de segundo paso cuando el guarda de primera pasada (0.8B) marca ambigüedad.
- Cumplimiento y auditoría de políticas: la salida con categoría de política y confianza por categoría facilita el registro y la trazabilidad de decisiones de bloqueo o escalado.
- Enrutado selectivo de tráfico: las probabilidades calibradas permiten decidir si un prompt se permite, se envía a revisión humana o se redirige a un flujo restringido.
- Separación de arnés de agente: al clasificar el prompt antes de que el agente inicie la planificación, reduce la exposición de llamadas a herramientas no previstas.

## Benchmarks y rendimiento

| Benchmark | HaloGuard 1.0-4B | HaloGuard 1.0-0.8B | PolyGuard-Qwen 7B |
|---|---|---|---|
| F1 medio en 7 benchmarks de seguridad de prompts | 92,1 | 90,9 | 87,0 (diferencia de 5,1 puntos) |
| PolyGuardPrompts (out-of-distribution) | 88,0 | 86,1 | 87,1 |
| FPR macro multilingüe interno | 19,2 | 23,9 | No disponible |

Los datos proceden de la model card y del informe técnico de HaloGuard 1.0 (tablas 13 a 19). No se publican resultados individuales de benchmarks como MMLU, HumanEval o GSM8K, que no son aplicables a una tarea de clasificación de seguridad.

## Requisitos de hardware

- Entrenamiento documentado: 2 GPU H100 durante aproximadamente 31 horas en bf16/TF32 con DeepSpeed ZeRO-2.
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 10,4 GB con pesos safetensors (5,17 mil millones de parámetros). Con pesos en bf16 se requiere del orden de 10-11 GB de VRAM solo para pesos, sin contar caché KV ni búfer de activaciones.
- GPU recomendadas: las H100 usadas en entrenamiento; no se documentan requisitos de despliegue concretos.
- Cabida en GPU de consumo: no disponible. Con cuantización de 8 o 4 bits podría encajar en GPU de 16-24 GB como RTX 4090, pero la model card no publica versiones cuantizadas ni cifras verificadas.
- Opciones de despliegue: librería transformers y endpoints compatibles (`endpoints_compatible` en los tags); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la variante 4B intercambia algo de latencia por mejor recall frente a la 0.8B, sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaloGuard 1.0-4B | 5,17B (etiquetado 4B) | 1.200 tokens por ventana | 92,1 F1 medio; 88,0 F1 PolyGuardPrompts | Apache 2.0 | Hugging Face, pesos abiertos |
| HaloGuard 1.0-0.8B | 0,8B | No disponible | 90,9 F1 medio; 86,1 F1 PolyGuardPrompts; FPR macro 23,9 | Apache 2.0 | Hugging Face, pesos abiertos |
| PolyGuard-Qwen 7B | 7B | No disponible | 87,0 F1 medio (baseline más fuerte); 87,1 F1 PolyGuardPrompts | No disponible | No disponible |
| HaloGuard 2.0-Gen-0.8B | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| HaloGuard EU | Hosted | No disponible | No disponible | No disponible | Servicio alojado de Astroware |

Nota: el checkpoint anterior `Halo4B-guard-alpha` en el mismo repositorio tiene un base distinto (Qwen3Guard-4B) y un F1 medio de aproximadamente 86,5, por lo que no debe confundirse con esta versión.

## Limitaciones y advertencias

- Solo evalúa prompts de entrada: no lee respuestas del modelo, no monitoriza salida en streaming y no asegura trazas de ejecución de agentes o llamadas a herramientas.
- Es una capa dentro de una defensa en profundidad: debe combinarse con moderación de salida, permisos de herramientas y escalado humano.
- Ventana máxima de 1.200 tokens por ventana; las entradas más largas requieren el modo de ventana deslizante asíncrono, con los retrasos que ello implica.
- El FPR macro multilingüe interno es de 19,2; pese a mejorar respecto a la 0.8B, implica falsos positivos en prompts benignos que las aplicaciones deben gestionar.
- Riesgo de sesgo y de alucinación de categoría no documentado en la información disponible; al ser un clasificador generativo, la salida debe validarse contra la taxonomía de 29 categorías.
- La model card no publica cuantizaciones ni requisitos de hardware verificados para despliegue, lo que obliga a validar latencia y memoria en producción.
- Licencia Apache 2.0 sin restricciones comerciales indicadas, pero debe revisarse la licencia del modelo base Qwen/Qwen3.5-4B de forma independiente.
- La model card advierte de no confundir esta versión con el checkpoint `Halo4B-guard-alpha`, con base distinta y rendimiento inferior.

## Enlaces

- Hugging Face: https://huggingface.co/astroware/HaloGuard1-Gen-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- HaloGuard 2.0-Stream-0.8B: https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- HaloGuard 2.0-MultiStream-0.8B: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard 2.0-Gen-0.8B: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- HaloGuard EU: https://astroware.ai/haloguard-eu
- Comprobador de PII: https://astroware.ai/pii-checker
- Sitio del autor: https://astroware.ai
