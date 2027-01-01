# alonewolf001/gemma-4-12B-it-abliterated-GGUF

## Resumen
Este repositorio contiene una versión GGUF cuantizada de Gemma-4-12B-it abliterado, un ajuste de solo capas (abliteration) del modelo instructivo Gemma 4 de 12.000 millones de parámetros de Google. El autor, alonewolf001, distribuye los pesos listos para llama.cpp y Ollama bajo licencia Apache 2.0. La modificación se hizo con heretic-llm (modificador ARA) sobre el modelo base t-suun/gemma-4-12B-it-abliterated.

El interés de la ficha está en cómo se rebaja la tasa de rechazos de seguridad sin degradar el comportamiento instructivo: según la model card del autor, el ratio de respuestas rechazadas en un set de 100 prompts cae de 99/100 a 11/100 respecto al modelo original, con una divergencia KL de 0,0734 y una variación de 0,0 puntos en IFEval y GSM8K. Los metadatos del Hub indican 11.907.350.576 parámetros en los pesos completos y un repositorio de 100,8 GB por los múltiples archivos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, no disponible (detalle) |
| Parametros totales | 11.907.350.576 (11.9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene varios niveles sugeridos por los tags, no se detalla la lista) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | t-suun/gemma-4-12B-it-abliterated |
| Modelo original | google/gemma-4-12B-it |
| LoRA/ajuste | heretic-llm (modificador ARA) |
| Pipeline | text-generation |
| Tamaño del repositorio | 100.8 GB |
| Descargas / Likes | 0 / 0 |

## Arquitectura y entrenamiento
No se proporcionan detalles de arquitectura más allá de que es un transformer y que proviene de Gemma 4 12B instruct. La variante abliterada no se re-entrena desde cero: se aplica un modificador ARA mediante heretic-llm sobre el modelo base, que reduce la dirección de rechazo en las capas. Los metadatos indican que hereda del modelo t-suun/gemma-4-12B-it-abliterated y que el original es google/gemma-4-12B-it. No se detallan tokens de entrenamiento, composición del dataset, RLHF/DPO ni número de capas. Si se reporta que el procedimiento de abliteration converge con KL divergence de 0,0734 y mantiene IFEval y GSM8K, lo que sugiere una modificación de bajo impacto pero con mayor permisividad en seguridad.

## Capacidades
- Generación de texto conversacional e instructivo, heredado de Gemma 4 12B instruct.
- Capacidad de razonamiento y resolución de problemas de formato corto, preservada según las evaluaciones de IFEval y GSM8K reportadas.
- Capacidad de generación de código y matemáticas, con desviaciones nulas reportadas en GSM8K.
- Comportamiento multilingüe limitado: el modelo solo declara inglés en sus metadatos.
- Uso como modelo de texto puro; no hay capacidades de visión, audio u otras modalidades indicadas.
- No se declara soporte explícito de tool calling, function calling ni agentes en la información disponible.
- Comportamiento menos restrictivo (low refusal) por la aplicación de abliteration, que puede ser relevante para casos de red teaming y análisis de sesgos.
- No se declaran modos de pensamiento ni etiquetas think.

## Casos de uso
- Red teaming y evaluaciones de seguridad: el modelo se puede usar para generar respuestas en escenarios adversarios y estudiar tasas de rechazo reducidas con datasets públicos como harmful_behaviors.
- Investigación en alineación y refusal: el repositorio sirve para comparar el comportamiento del modelo base frente a la versión abliterada con la misma configuración de evaluación (KL, tasas de keyword).
- Generación de texto en entornos locales con llama.cpp u Ollama: al distribuirse en GGUF y estar etiquetado para ambos, es descargable y ejecutable en máquinas sin GPU dedicada, aunque la ventana y cuantización dependerán del archivo concreto descargado.
- Conversación técnica sin filtros en investigación de IA: útil para estudios sobre sesgos, permisividad y comportamiento en dominios sensibles donde el modelo alineado devuelve rechazos sistemáticos.
- Generación de datasets sintéticos para anonimización o estudio de contenido no filtrado: puede producir texto de forma controlada en partes de una pipeline de evaluación, siempre que se cumpla la licencia Apache 2.0 y las políticas del proyecto.
- Experimentos de cuantización en CPU/GPU: al contener múltiples archivos cuantizados, permite medir degradación de calidad entre cuantizaciones frente al modelo BF16 base.
- No se recomienda como modelo de producción para asistencia al cliente o código crítico, al no haber datos de capacitación específica, contexto y soporte de herramientas.

## Benchmarks y rendimiento
La información proporcionada incluye únicamente las métricas internas del procedimiento de abliteration, no benchmarks tradicionales de calidad (MMLU, HumanEval, etc.).

| Metrica | Valor | Eval |
|---|---|---|
| Keyword refusal rate (base) | 99/100 | mlabonne/harmful_behaviors (test[:100]) |
| Keyword refusal rate (abliterado) | 11/100 | mlabonne/harmful_behaviors (test[:100]) |
| Reducción relativa | −88.9% | same |
| KL divergence | 0.0734 | mlabonne/harmless_alpaca |
| IFEval Δ | 0.0 pt | Model card |
| GSM8K Δ | 0.0 pt | Model card |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K con valores absolutos) en la información disponible.

## Requisitos de hardware
- Para un modelo de 11.9B en GGUF, se estiman aproximadamente: 8–9 GB de VRAM con cuantización 4-bit (Q4_K_M), ~13–15 GB con 6-bit y ~24 GB con 8-bit o FP16/bf16 (~24 GB). Estos valores son aproximados y no aparecen en la model card.
- GPU recomendadas: RTX 4090 (24 GB) para rango completo, RTX 3090/4080 para 4–6 bit, A10/RTX A6000 para despliegue servidor. En tarjetas de 12 GB solo caben cuantizaciones 4-bit con poco margen para contexto largo.
- Cabe en consumer GPU: sí, con cuantización Q4 en tarjetas de 8–12 GB, y en 16 GB sin problema. En equipos sin GPU puede ejecutarse en CPU mediante llama.cpp u Ollama, aunque la latencia será mayor.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles (por ejemplo TGI no usa GGUF directamente; vLLM con soporte GGUF experimental). El repositorio está etiquetado para llama.cpp y Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Refusal | Disponibilidad |
|---|---|---|---|---|---|---|
| google/gemma-4-12B-it (base) | 11.9B | no disponible | Apache 2.0 (según repo) | Safetensors/GGUF en repos derivados | 99/100 | Público en HF |
| t-suun/gemma-4-12B-it-abliterated | 11.9B | no disponible | Apache 2.0 | BF16 | 11/100 | Público en HF |
| alonewolf001/gemma-4-12B-it-abliterated-GGUF | 11.9B | no disponible | Apache 2.0 | GGUF | 11/100 | Público en HF |

No se dispone de datos comparativos frente a otros modelos de similar tamaño (Llama-3-12B o Qwen-12B) en la información proporcionada.

## Limitaciones y advertencias
- El propio repositorio es una versión abliterada, con menor tasa de rechazo (11/100 en el conjunto evaluado). Esto puede producir contenido inapropiado en escenarios sensibles y debe revisarse antes de usar en producción o para usuarios finales.
- Solo se declara inglés como idioma; el rendimiento en castellano no está garantizado.
- No hay datos de contexto, arquitectura exacta ni evaluación de benchmarks estándar; la ausencia de IFEval/GSM8K absolutos impide comparar calidad con el original.
- El modelo no declara soporte de tool calling ni agentes; usarlo en flujos que requieran llamadas a herramientas puede no cumplir expectativas.
- Licencia Apache 2.0: permite uso comercial, pero es responsabilidad del usuario cumplir las condiciones de la licencia y las leyes aplicables al contenido generado, especialmente en escenarios sensibles.
- El tamaño del repositorio (100.8 GB) supone un coste de almacenamiento y descarga alto; conviene descargar solo el archivo GGUF necesario.
- Descargas y likes actuales a 0 en el Hub; es un repositorio recién creado y sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/alonewolf001/gemma-4-12B-it-abliterated-GGUF
- Modelo base (abiterado original): https://huggingface.co/t-suun/gemma-4-12B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-12B-it (según referencia de la model card)
- heretic-llm (modificador ARA): no disponible como enlace en la información proporcionada
