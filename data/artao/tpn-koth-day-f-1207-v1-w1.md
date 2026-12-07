# artao/tpn-koth-day-f-1207-v1-w1

## Resumen

`artao/tpn-koth-day-f-1207-v1-w1` es una cuantización GGUF Q8_0 del modelo SmolLM2-135M-Instruct de Hugging Face, publicada por el usuario artao como participante en la competición "King of the TPN" (koth-day-f-1207, versión 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de una versión cuantizada y evaluada del modelo base de 135 millones de parámetros, orientada a medir fidelidad de cuantización y rendimiento en un banco de pruebas comparativo.

El modelo resuelve un problema concreto: ofrecer una variante de bajo coste computacional (589.824 KB de memoria GPU medida, aproximadamente 576 MB) de un modelo conversacional pequeño, con una pérdida de fidelidad respecto al original de solo 0,00514 KL media (99,5 % de retención de predicciones). Está pensado para entornos con recursos muy limitados: dispositivos edge, prototipado rápido y pipelines de generación de texto donde el espacio de VRAM es crítico.

Su relevancia es limitada y muy específica: se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. No debe confundirse con un modelo de propósito general listo para producción; es una entrada de benchmark que demuestra el proceso de cuantización y evaluación de TPN Workbench sobre SmolLM2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens según su model card original, no confirmado en esta ficha) |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `SmolLM2-135M-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parámetros, diseñado por Hugging Face para ejecución en dispositivos con recursos muy limitados. No se ha realizado entrenamiento adicional ni fine-tuning sobre el modelo base; la única transformación aplicada es la cuantización a Q8_0 en formato GGUF, con el objetivo de reducir el peso en disco y en memoria manteniendo la fidelidad respecto al original.

La model card documenta el proceso de evaluación de fidelidad mediante comparación token a token frente a SmolLM2-135M-Instruct en el commit `12fd25f`. La divergencia media de KL es de 0,00514 nats, lo que equivale a una retención del 99,5 % de las predicciones del siguiente token. El incremento de perplejidad es de solo +0,4 %. El modelo fue evaluado con lm-eval en modo 0-shot el 2 de diciembre de 2026, y la comparación de fidelidad se midió el 17 de noviembre de 2026. No se documentan datos de entrenamiento propios, RLHF ni DPO, ya que no se ha entrenado el modelo.

## Capacidades

- Generación de texto conversacional, heredada de SmolLM2-135M-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja, limitado por el tamaño del modelo (135M).
- Generación de código y matemáticas elementales, con calidad limitada por la escala.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el tamaño del modelo lo hace poco adecuado para tareas agénticas complejas.
- Capacidades multilingües: no disponibles (idiomas no especificados en la model card).
- Modo thinking, visión o audio: no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue mediante la infraestructura de Hugging Face.

## Casos de uso

- Prototipado rápido de chatbots: el modelo puede gestionar conversaciones multi-turno básicas en entornos de desarrollo con muy poca VRAM (menos de 1 GB), lo que permite iterar sin GPU dedicada.
- Despliegue en dispositivos edge: con 589.824 KB de memoria GPU medida y formato GGUF, cabe en Raspberry Pi, móviles de gama alta o sistemas embebidos con aceleración mínima.
- Generación de texto en pipelines de CI/CD: su bajo coste permite incluirlo como generador de texto auxiliar en pruebas automatizadas o generación de documentación sin afectar al presupuesto de cómputo.
- Filtrado y clasificación de texto ligero: tareas de etiquetado, resumen corto o reescritura de frases donde la latencia y el coste importan más que la calidad máxima.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q8_0 para medir el impacto de la cuantización en modelos pequeños dentro de TPN Workbench.
- Educación e investigación: ejemplo reproducible de cuantización GGUF y evaluación de fidelidad con lm-eval, útil para estudiar el trade-off entre tamaño y calidad.
- Asistente offline en aplicaciones de escritorio: integrable con llama.cpp u Ollama para generar respuestas sin conexión en equipos con 2 GB de RAM o menos.

## Benchmarks y rendimiento

| Benchmark | Score | ± stderr | Setting | Medido |
|---|---:|---:|---|---|
| Fluid Knowledge · Q8_0 | 1,9 | – | 0-shot | 2026-12-02 |

| Check de fidelidad | Comparado con | Cuantización | KL media | Retención | Perplejidad | Medido |
|---|---|---|---:|---:|---|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento es el score de Fluid Knowledge (1,9) y las métricas de fidelidad frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 576 MB (589.824 KB medidos por TPN Workbench) en Q8_0.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 3050, Apple Silicon (M1 en adelante) y aceleradores integrados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente vLLM o TGI con soporte GGUF (no confirmado en la información disponible). La etiqueta `endpoints_compatible` sugiere despliegue vía Hugging Face Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja (decenas de tokens por segundo en CPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artao/tpn-koth-day-f-1207-v1-w1 | 134,5 M | no disponible | Q8_0 GGUF | no disponible | Hugging Face (0 descargas) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | 8.192 tokens (según model card original) | safetensors, GGUF | Apache 2.0 (según model card original) | Hugging Face (modelo base) |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (según model card original) | safetensors, GGUF | Apache 2.0 (según model card original) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 tokens (según model card original) | safetensors, GGUF | Apache 2.0 (según model card original) | Hugging Face |

La comparativa se limita al modelo base y a alternativas de escala similar; no se dispone de datos de rendimiento comparables (MMLU, HumanEval) para esta variante cuantizada más allá del score de Fluid Knowledge.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la model card, lo que impide confirmar si el uso comercial está permitido. Se recomienda consultar la licencia del modelo base (SmolLM2-135M-Instruct) antes de cualquier uso en producción.
- Idiomas no especificados: no se documenta qué idiomas soporta; se asume que hereda los del modelo base, pero no está confirmado.
- Riesgo de alucinación elevado: con 135 M de parámetros, el modelo tiene una capacidad limitada de razonamiento y factualidad; no es adecuado para tareas que requieran precisión factual.
- Contexto no documentado: no se indica la longitud de contexto efectiva en esta variante; el modelo base soporta 8.192 tokens, pero no se confirma en esta ficha.
- Artefacto de competición: 0 descargas y 0 likes, sin mantenimiento ni soporte documentado; no es un modelo recomendado para producción sin validación previa.
- Cuantización Q8_0: aunque la fidelidad es alta (99,5 % de retención), la cuantización introduce una divergencia de 0,00514 KL media que puede acumularse en generaciones largas.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo o toxicidad en la información disponible.
- Sin soporte explícito de tool calling ni agentes: no se documentan capacidades de function calling, lo que limita su uso en pipelines agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-day-f-1207-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio fuente citado: https://huggingface.co/artao/c53-3
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
- Gráfico de benchmark (claro): https://bench.trueperformancenetwork.com/api/coordinator/charts/bec40f7e89876b0da869d76f99ebbbdd8e7913632c7b92d7f08c8058407bf36f.png
- Gráfico de fidelidad (claro): https://bench.trueperformancenetwork.com/api/coordinator/charts/fc81f98a072ee955317169700be9ae78b2c0b95d3504061968ef299c9aff873c.png
