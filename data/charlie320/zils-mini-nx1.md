# Charlie320/zils-mini-nx1

## Resumen

zils-mini-nx1 es un modelo de decisión de 4.539 millones de parámetros publicado por Charlie320 como cuerpo ("body") para el pool de sopas de modelos d3-mini de Zils, en la subred 127 de Bittensor. Se construye como un fine-tune de Qwen/Qwen3.5-4B en el formato de chasis del ecosistema Zils, con pesos en BF16, pesos de lenguaje entrenados y la torre de visión heredada del modelo padre.

El punto de partida no es el modelo base original, sino la media uniforme de pesos de tres cuerpos previos del pool (Zayaan/zils-mini-hm4, qhoenix/zils-mini-decision-t2avg y joamCriff123/zils-mini-m1113b), todos bajo licencia Apache 2.0. Sobre esa media se aplica un único entrenamiento LoRA de rango 64 (learning rate 5e-5, una época) que posteriormente se fusiona en los pesos base.

El modelo está especializado en tareas de decisión en formato de examen, con datos de entrenamiento generados mediante la receta pública de autoría de Zils a partir de filas de conjuntos de datos públicos. Es relevante para quienes participan en el ecosistema de subredes de Bittensor y necesitan evaluar o reutilizar cuerpos especializados en razonamiento de decisión, aunque su naturaleza experimental y su nula tracción (0 descargas, 0 likes) aconsejan tratarlo con cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen/Qwen3.5-4B, adaptado al "chassis layout" del ecosistema Zils. El modelo conserva la torre de visión del modelo padre, mientras que los pesos de lenguaje son los que se han entrenado. El proceso de construcción es un fine-tune tipo "soup": se parte de la media uniforme de pesos de tres cuerpos del pool d3-mini del 14 de noviembre de 2026 y se aplica un único run de LoRA de rango 64 con learning rate 5e-5 durante una época, que después se fusiona en los pesos resultantes.

Los datos de entrenamiento consisten en ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de conjuntos de datos públicos. Para las familias de tareas conocidas se usaron los splits de entrenamiento; para las tareas de estilo de dominio nuevo se emplearon filas de los pools públicos correspondientes (archivos de tareas BIG-bench y splits de otros conjuntos, en su mayoría validación/test reservados, excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos), además de las respuestas del profesor de retransmisión público de Zils. No se usaron ítems de exámenes de validadores, ni ítems de exámenes semilla públicos, ni datos de clientes.

## Capacidades

- Generación de texto y razonamiento orientado a la toma de decisiones en formato de examen.
- Razonamiento multi-paso para ítems de decisión con opciones múltiples.
- Capacidades de visión heredadas de la torre del modelo padre Qwen/Qwen3.5-4B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de cuerpos en subredes Bittensor: el modelo puede desplegarse como cuerpo candidato en el pool d3-mini de la subred 127 para medir su rendimiento frente a otros cuerpos en tareas de decisión en formato de examen.
- Investigación sobre model soups: sirve como caso de estudio reproducible de fusión de pesos (media uniforme más LoRA fusionado) para analizar cómo afecta el "souping" a las capacidades de un modelo base de 4.500 millones de parámetros.
- Generación de ítems de examen sintéticos: dado que se entrenó con la receta de autoría de Zils, puede emplearse para explorar la generación de ítems de decisión en dominios nuevos a partir de pools públicos.
- Clasificación y decisión sobre opciones múltiples: adecuado para tareas donde la salida es una elección razonada entre alternativas, como evaluación de políticas o selección de respuestas en pipelines de anotación.
- Prototipado de asistentes con entrada visual: al conservar la torre de visión del padre, permite experimentar con tareas que combinan imagen y decisión, aunque sin garantías de calidad por la falta de datos de evaluación.
- Base para fine-tunes posteriores: al ser un modelo Apache 2.0 de tamaño medio, puede servir como punto de partida para adaptaciones LoRA específicas de dominio en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para inferencia en BF16 sin problemas de memoria.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con cuantización, en tarjetas de 8 GB como la RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para cuantización GGUF (no se confirma que existan pesos GGUF publicados); transformers para carga directa en BF16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-nx1 | 4.539 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | ~4.000 M | No disponible | No disponible | Hugging Face (modelo base) |
| Zayaan/zils-mini-hm4 | No disponible | No disponible | Apache 2.0 | Hugging Face (cuerpo del pool) |
| qhoenix/zils-mini-decision-t2avg | No disponible | No disponible | Apache 2.0 | Hugging Face (cuerpo del pool) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por terceros.
- Sesgos conocidos: no documentados por el autor; al entrenarse con datos generados por Claude Opus y un modelo abierto local, puede heredar sesgos de ambos generadores.
- Riesgo de alucinación: no cuantificado; la especialización en formato de examen no garantiza corrección factual fuera de ese dominio.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica ventana de contexto ni idiomas cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que se deben consultar los términos de los conjuntos de datos de origen antes de reutilizar los pesos.
- Caveat de producción: al ser un "body" de un pool de sopas, su comportamiento puede diferir del esperado si se usa fuera del pipeline de evaluación de Zils; no se recomienda su despliegue en producción sin una evaluación propia.
- El repositorio contiene solo pesos; no incluye código de entrenamiento ni configuración de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-nx1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo del pool: https://huggingface.co/Zayaan/zils-mini-hm4
- Cuerpo del pool: https://huggingface.co/qhoenix/zils-mini-decision-t2avg
- Cuerpo del pool: https://huggingface.co/joamCriff123/zils-mini-m1113b
