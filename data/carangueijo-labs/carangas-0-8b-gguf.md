# Carangueijo-Labs/Carangas-0.8B-GGUF

## Resumen

Carangas-0.8B-GGUF es la distribución cuantizada en formato GGUF del modelo Carangas-0.8B, desarrollado por Carangueijo Labs. Se trata de un modelo denso de 752 millones de parámetros (aproximadamente 0,75B) orientado a portugués de Brasil e inglés, pensado para despliegue en dispositivos móviles, entornos edge y máquinas con recursos limitados. Deriva del modelo base Qwen/Qwen3.5-0.8B y se ha refinado mediante destilación de logits desde un modelo profesor denso de mayor tamaño (Qwen/Qwen3.8-27B).

La relevancia del modelo radica en su relación entre tamaño y rendimiento en tareas en portugués: según la model card, alcanza un 52,30% en el benchmark ENEM (frente al 40,71% del modelo base, una mejora de 11,59 puntos porcentuales), un 45,07% en BLUEX y un 37,20% en HumanEval pass@1. Todo ello con un peso de apenas 535 MB en cuantización Q4_K_M, lo que permite ejecutarlo en CPU o en GPU de consumo muy modestas.

El repositorio incluye dos archivos GGUF (Q4_K_M y q8_0) y está publicado bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en herramientas como llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (aproximadamente 0,75B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (535 MB) y q8_0 (812 MB) |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa heredada de Qwen/Qwen3.5-0.8B, con 752 millones de parámetros. El proceso de entrenamiento se basa en destilación de logits por buckets (Per-Bucket Top-64 Logit Distillation) desde el modelo profesor denso Qwen/Qwen3.8-27B, con valores reportados de 0,70 de divergencia KL en código y razonamiento y 0,65 de entropía cruzada en portugués de Brasil.

El corpus de entrenamiento, denominado Super-Corpus v3, contiene 44.531 ejemplos curados con la siguiente composición: 41,5% portugués de Brasil y cultura brasileña, 34,1% código, 16,1% razonamiento y matemáticas, y 8,2% tool calling. La model card indica que no se empleó destilación de modelos cerrados y que todos los datos y profesores son de pesos abiertos bajo Apache-2.0. También se menciona una política anti-sobrerrechazo (anti-over-refusal) y la ausencia de clichés y guiones largos en los datos generados.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Razonamiento y resolución de problemas matemáticos de nivel escolar (evaluado en ENEM y BLUEX).
- Generación de código (evaluado en HumanEval con 37,20% pass@1).
- Soporte de tool calling y function calling, según la composición del corpus de entrenamiento (8,2% de ejemplos dedicados).
- Capacidad multilingüe limitada a portugués e inglés.
- Modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional en portugués de Brasil para aplicaciones móviles: con 535 MB en Q4_K_M, el modelo cabe en un teléfono de gama media y puede gestionar diálogos multi-turno sin conexión a la nube.
- Generación de código en entornos con recursos limitados: su 37,20% en HumanEval lo hace adecuado para autocompletado y sugerencias en IDE ligeros o en entornos de desarrollo embebidos.
- Tutoría educativa en portugués: el rendimiento en ENEM (52,30%) y BLUEX (45,07%) permite usarlo como apoyo en preguntas de bachillerato y preparación de exámenes brasileños.
- Automatización de tool calling en agentes ligeros: el 8,2% de ejemplos de tool calling en el corpus le permite invocar funciones en flujos simples de automatización.
- Procesamiento de texto en edge computing: despliegue en Raspberry Pi, mini-PC o dispositivos IoT para tareas de clasificación, resumen o extracción de información en portugués.
- Prototipado rápido de aplicaciones conversacionales: gracias a su licencia Apache-2.0 y a la compatibilidad con llama.cpp y Ollama, se puede integrar en prototipos sin coste de licencia.
- Filtrado y moderación de contenido en portugués: la política anti-sobrerrechazo documentada lo hace apto para tareas de clasificación y respuesta directa en entornos de moderación.

## Benchmarks y rendimiento

| Modelo | Parametros | ENEM (1.432) | BLUEX (812) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-4B | 4,2B denso | 76,68% | 67,00% | 48,60% | 76,83% (126/164) | 67,28% |
| Carangas-26B | 26,4B MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| maritaca-ai/S5-nano | 4,2B denso | 79,50% | 69,50% | 45,80% | 65,80% (108/164) | 65,15% |
| Polygl0t/Tucano3-4B-Instruct | 4B denso | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |
| Carangas-0.8B | 0,75B denso | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B (base) | 0,75B denso | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B denso | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

Los datos proceden de la model card del autor, en modo `instruct` y con los splits completos de cada benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en Q4_K_M y 0,9 GB en q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en RTX 3050, GTX 1650, iGPU modernas y GPUs de portátil.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual y también en CPU (inferencia en CPU viable con llama.cpp).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ENEM | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Carangas-0.8B | 0,75B denso | No disponible | 52,30% | 37,20% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,75B denso | No disponible | 40,71% | 32,93% | No disponible | Hugging Face |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B denso | No disponible | 52,34% | 14,02% | No disponible | Hugging Face |
| maritaca-ai/S5-nano | 4,2B denso | No disponible | 79,50% | 65,80% | No disponible | Hugging Face |

Frente al modelo base Qwen/Qwen3.5-0.8B, Carangas-0.8B mejora 11,59 puntos en ENEM, 8,74 en BLUEX y 4,27 en HumanEval. Frente a Tucano3-0.5B, mejora 4,16 puntos en BLUEX y 23,18 en HumanEval, aunque queda ligeramente por debajo en ENEM (52,30% frente a 52,34%). El modelo de 4,2B maritaca-ai/S5-nano es de otra categoría de tamaño y supera a Carangas-0.8B en todos los benchmarks, como es esperable por su mayor número de parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con un 41,5% de datos de cultura brasileña, puede presentar sesgo hacia ese contexto cultural.
- Riesgo de alucinación: no se reportan tasas de alucinación; al ser un modelo de 0,75B, el riesgo de fabricar información en tareas de conocimiento abierto es relativamente alto, especialmente en MMLU-Pro (25,00%).
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a portugués e inglés, sin cobertura de otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica un uso comunitario muy limitado; conviene validar su comportamiento en el dominio concreto antes de desplegarlo. La model card menciona una política anti-sobrerrechazo que puede reducir la negativa a peticiones sensibles, algo a considerar en entornos con requisitos de seguridad estrictos. No se documentan detalles sobre el tokenizador, la ventana de contexto ni el rendimiento en tool calling medido con benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor mencionado: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia comparativa: https://huggingface.co/Polygl0t/Tucano3-0.5B-Instruct
- Referencia comparativa: https://huggingface.co/maritaca-ai/S5-nano
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
