# FINAL-Bench/Darwin-27B-RSI

## Resumen

Darwin-27B-RSI es un modelo de lenguaje de tipo transformer denso de 27.000 millones de parámetros, desarrollado por FINAL-Bench como evolución del modelo Darwin-27B-Opus. Su particularidad es el método de entrenamiento: se trata de un ejercicio de mejora recursiva (Recursive Self-Improvement, RSI) a nivel de modelo, en el que los pesos del propio modelo se refinan aprendiendo exclusivamente de soluciones generadas por él mismo, sin trazas de razonamiento ni respuestas escritas por humanos. La verificación de corrección se realiza de forma automática mediante el consenso entre muestras propias y la ejecución de código.

El modelo parte de la familia Qwen3.5-27B y está orientado a razonamiento científico de nivel postgrado, con modo de pensamiento (thinking) explícito y capacidades de cadena de razonamiento. Según la model card, mejora a su predecesor en GPQA Diamond en 5,24 puntos porcentuales con una sola muestra y 3,79 con votación mayoritaria, con significación estadística en pruebas emparejadas. Está publicado bajo licencia Apache 2.0 y pesos safetensors en BF16.

Su relevancia radica en demostrar que un bucle de auto-mejora puede producir ganancias medibles en un modelo de 27B sin etiquetas humanas, algo que hasta ahora se había explorado principalmente a nivel de harness (prompts, herramientas y flujos alrededor de un modelo fijo). El procedimiento de entrenamiento no se ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5-27B, tipo qwen3_5_text) |
| Parámetros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16; el autor distribuye una versión GGUF de otro modelo de la familia, no de este) |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 27B parámetros, heredado de Darwin-27B-Opus, que a su vez se basa en la familia Qwen3.5-27B. El modelo opera en BF16 y soporta modo de pensamiento con cadenas de razonamiento explícitas. No se han publicado detalles sobre número de capas, dimensión oculta, cabezas de atención ni longitud de contexto en la información disponible.

El entrenamiento constituye el elemento diferencial: un proceso de mejora recursiva en el que el modelo genera sus propias soluciones, las evalúa automáticamente mediante acuerdo entre muestras y ejecución de código, y aprende de las que resultan correctas. La model card declara explícitamente cero soluciones o trazas de razonamiento escritas por humanos, y una comprobación de contaminación en la que los problemas de entrenamiento no comparten elementos con los conjuntos de evaluación reportados. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El procedimiento de entrenamiento no se ha liberado.

## Capacidades

- Generación de texto conversacional en inglés, coreano y otros idiomas.
- Razonamiento científico de nivel postgrado, con resultados destacados en GPQA Diamond y SuperGPQA.
- Modo de pensamiento con cadenas de razonamiento explícitas (etiquetas think).
- Razonamiento matemático, con mejora reportada en GSM8K cuando actúa como motor de Darwin-27B-JEV.
- Razonamiento de opción múltiple de alta dificultad, con mejora en MMLU-Pro en el contexto del Decision Index.
- Auto-evaluación y verificación de corrección mediante consenso entre muestras y ejecución de código (capacidad empleada durante el entrenamiento).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modo thinking y la verificación por ejecución de código son compatibles con flujos agénticos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento científico asistido: el modelo puede resolver preguntas de nivel doctorado en física, química y biología, ámbito donde su mejora en GPQA Diamond (78,09 con una muestra) lo sitúa por encima de su predecesor. Adecuado para revisión de hipótesis y explicación de conceptos avanzados.
- Tutoría técnica especializada: con modo thinking y soporte multilingüe (inglés y coreano), puede desglosar problemas complejos paso a paso para estudiantes de posgrado.
- Motor de razonamiento dentro de sistemas compuestos: tal como demuestra su papel en Darwin-27B-JEV, puede integrarse como componente de razonamiento en pipelines que combinan varios modelos o módulos de decisión.
- Evaluación y verificación automática de respuestas: su capacidad de generar múltiples muestras y contrastarlas permite construir bucles de auto-consistencia para filtrar respuestas de baja confianza en producción.
- Investigación en auto-mejora de modelos: sirve como referencia reproducible para estudiar RSI a nivel de pesos, comparando su comportamiento con el del modelo padre bajo protocolos idénticos.
- Generación de datos sintéticos de razonamiento: al producir cadenas de pensamiento verificables, puede emplearse para crear datasets de entrenamiento en dominios científicos, con la cautela de revisar la corrección.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede incorporarse en productos comerciales sin las restricciones de licencias copyleft o de uso limitado.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos bajo el mismo protocolo para ambos modelos:

| Benchmark | Darwin-27B-Opus | Darwin-27B-RSI | Delta |
|---|---|---|---|
| GPQA Diamond (1 muestra) | 72,85 | 78,09 | +5,24 |
| GPQA Diamond (mayoría@16) | 79,80 | 83,59 | +3,79 |
| SuperGPQA (1 muestra) | No disponible | No disponible | +4,03 |

Como motor de razonamiento de Darwin-27B-JEV en el Decision Index:

| Habilidad | Antes | Después |
|---|---|---|
| GPQA Diamond | 0,31 | 0,71 |
| GSM8K | 0,61 | 0,97 |
| MMLU-Pro | 0,60 | 0,82 |

El Decision Index de Darwin-27B-JEV se sitúa en aproximadamente 61,1. No se han publicado resultados de benchmarks adicionales (MMLU estándar, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se requieren 60-70 GB.
- Cuantización a 8 bits: alrededor de 27 GB de pesos, viable en una GPU de 40 GB o en dos de 24 GB.
- Cuantización a 4 bits: alrededor de 14-16 GB de pesos, viable en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o dos RTX 4090 para 8 bits; RTX 4090, RTX 3090 o RTX 4080 para 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits y con contexto moderado.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para serving de alto rendimiento; llama.cpp u Ollama si se generan pesos GGUF (no publicados por el autor para este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-27B-RSI | 26,9B denso | No disponible | 78,09 (1 muestra) | Apache 2.0 | Hugging Face |
| Darwin-27B-Opus (padre) | 27B denso | No disponible | 72,85 (1 muestra) | Apache 2.0 | Hugging Face |
| Qwen3.5-27B (base de la familia) | 27B denso | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- El procedimiento de entrenamiento no se ha publicado, lo que dificulta la reproducibilidad del bucle de mejora recursiva.
- La evaluación se limita principalmente a razonamiento científico (GPQA Diamond, SuperGPQA) y a métricas del Decision Index; no hay datos publicados sobre código, matemáticas puras o tareas agénticas.
- Riesgo de alucinación inherente a los modelos generativos, potencialmente amplificado por el entrenamiento sobre soluciones propias sin supervisión humana directa.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5, puede heredar sesgos de su corpus base.
- Idiomas: la model card declara inglés, coreano y multilingüe, pero no se especifica el nivel de rendimiento por idioma; el castellano no está confirmado como idioma soportado de forma robusta.
- Longitud de contexto no documentada, lo que impide garantizar su idoneidad para tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los evaluados.
- El modelo no incluye pesos GGUF oficiales en el repositorio, lo que obliga a cuantizar por cuenta propia para despliegues en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-27B-RSI
- Modelo padre Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Organización FINAL-Bench: https://huggingface.co/FINAL-Bench
- Colección de la familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Darwin-27B-JEV Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Dataset del Decision Index: https://huggingface.co/datasets/FINAL-Bench/Darwin-27B-JEV-decision-index
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Versión GGUF de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- RRSI de Google Research (referencia sobre RSI a nivel de harness): https://github.com/google-research/rrsi
- Sitio del autor: https://vidraft.net
