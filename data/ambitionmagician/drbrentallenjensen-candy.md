# ambitionmagician/drbrentallenjensen-candy

## Resumen

`ambitionmagician/drbrentallenjensen-candy` es un modelo de lenguaje de 1.543.714.304 parámetros publicado por el investigador independiente Dr. Brent Allen Jensen dentro de la línea «Deep Archives» de Radical Blueprinting Research. Se trata de un ajuste fino (LoRA) del modelo base `Qwen/Qwen2.5-1.5B-Instruct` entrenado exclusivamente con textos de dominio público sobre repostería histórica: jarabes hervidos, azúcar tirado, cremas, caramelos y el vocabulario técnico que empleaban los confiteros de época.

El modelo resuelve un problema muy concreto: responder preguntas sobre técnicas históricas de elaboración de dulces utilizando la terminología de la propia tradición (nombres de etapa del jarabe, temperaturas de trabajo, cristalización, tirado y moldeado) en lugar de paráfrasis modernas. Se distribuye en formato GGUF cuantizado Q4_K_M (repositorio de 1,0 GB) y es compatible con endpoints y con Ollama, lo que permite ejecutarlo en hardware de consumo.

Su relevancia es acotada pero clara: es un especialista de nicho, en inglés, con licencia Apache-2.0, y con una evaluación sellada (conjunto de 50 preguntas retenidas) que documenta la mejora frente a su modelo base (F1 de 0,126 a 0,243). No está pensado como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct; ajuste LoRA fusionado) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer denso de 1.5B parámetros. Sobre él se aplicó un ajuste fino LoRA limitado a las matrices q/v con rango 8 y alpha 16; posteriormente las adaptaciones se fusionaron en los pesos base y el resultado se cuantizó a GGUF Q4_K_M. No se documenta en la model card ningún cambio de arquitectura respecto al modelo original, ni extensiones de contexto, ni decodificación especulativa.

Los datos de entrenamiento son exclusivamente textos de dominio público sobre confitería histórica (se citan Project Gutenberg y recetarios de época en las etiquetas). El protocolo de evaluación es destacable: se retuvo el último 15 % de cada libro fuente antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuviera presente en los datos de entrenamiento. La model card no informa del número de tokens de entrenamiento ni de la composición exacta del dataset.

## Capacidades

- Generación de texto en inglés, con sesgo específico hacia la terminología histórica de confitería.
- Respuesta a preguntas técnicas sobre etapas del jarabe, temperaturas de trabajo, cristalización, tirado y moldeado.
- Uso conversacional (etiqueta `conversational` y herencia de las capacidades del modelo base instruct).
- Formato GGUF listo para inferencia local mediante Ollama (se incluye el comando `ollama run ambitionmagician/drbrentallenjensen-candy`).
- Compatibilidad con endpoints alojados (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso más allá de lo que herede el modelo base; no disponible en la información proporcionada.
- No se menciona soporte de modo «thinking» ni etiquetas think en la model card.

## Casos de uso

- Consulta histórica de recetas: el modelo responde qué significa una determinada etapa de jarabe o por qué se realiza un tirado concreto, usando los nombres que aparecían en los tratados de época; es adecuado porque el ajuste se ha hecho sobre ese vocabulario exacto y no sobre paráfrasis modernas.
- Digitalización y anotación de libros de recetas antiguos: sirve para desambiguar términos técnicos al transcribir o etiquetar pasajes de Project Gutenberg, ya que su F1 en preguntas selladas sobre esos textos dobla el del modelo base.
- Apoyo a historiadores de la alimentación: permite hacer preguntas de seguimiento en un chat sobre métodos de trabajo descritos en la literatura de dominio público, siempre que se contrasten las respuestas con las fuentes primarias.
- Prototipado de asistentes temáticos: al ser un GGUF de 1,5B cuantizado, se puede desplegar localmente como demostración de un chatbot especializado en confitería histórica sin coste de API.
- Enseñanza y divulgación: generar explicaciones en inglés del vocabulario histórico de la confitería para cursos de historia culinaria, marcando claramente que se trata de terminología de época y no de práctica profesional actual.
- Investigación sobre especialización de modelos pequeños: sirve como caso reproducible de ajuste LoRA sobre dominio estrecho con evaluación sellada, útil para estudiar hasta qué punto un modelo de 1,5B puede especializarse sin degradar el modelo base.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del examen sellado de 50 preguntas retenidas:

| Métrica | Modelo base (Qwen2.5-1.5B-Instruct) | drbrentallenjensen-candy |
|---|---|---|
| F1 en examen sellado (50 preguntas) | 0,126 | 0,243 |
| Comparativa directa (cara a cara) | — | 37 victorias, 9 derrotas, 4 empates |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio GGUF Q4_K_M ocupa 1,0 GB, por lo que la inferencia en Q4_K_M requiere aproximadamente 1,5–2 GB de VRAM o memoria RAM dependiendo del backend.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o más de VRAM; también funciona en CPU.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` indica que puede servirse en endpoints alojados.
- No son aplicables despliegues en vLLM o TGI en formato GGUF; se requeriría convertir a safetensors, lo cual no se documenta en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-candy | 1,54B | No disponible | Confitería histórica en inglés | Apache-2.0 | GGUF en Hugging Face / Ollama |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | No disponible | Propósito general | Apache-2.0 | Hugging Face |
| drbrentallenjensen-chocolate | No disponible | No disponible | Elaboración histórica de chocolate | Apache-2.0 (según model card) | Línea Deep Archives |
| drbrentallenjensen-old-recipes | No disponible | No disponible | Recetarios históricos | Apache-2.0 (según model card) | Línea Deep Archives |

La comparación principal es frente a su propio modelo base: en el examen sellado de 50 preguntas el especialista alcanza F1 0,243 frente a 0,126 del base, y gana 37 de 46 enfrentamientos directos. Los modelos hermanos de la línea Deep Archives comparten enfoque, licencia y protocolo de evaluación, pero la información disponible no detalla sus especificaciones.

## Limitaciones y advertencias

- Es un especialista pequeño entrenado únicamente con textos históricos de dominio público: los métodos, ingredientes y supuestos de época pueden no cumplir los estándares de seguridad alimentaria actuales, y el propio autor advierte que nada de lo que genera constituye asesoramiento profesional vigente.
- Riesgo de alucinación relevante: el modelo base es de 1,5B parámetros y el ajuste no elimina esa tendencia; para cualquier dato con consecuencias prácticas (temperaturas, proporciones, sustancias) debe verificarse contra fuentes primarias modernas.
- El modelo solo maneja inglés; no hay soporte documentado de español ni de otros idiomas.
- No se documenta la longitud de contexto del modelo ajustado; no debe asumirse una ventana mayor que la del base sin verificarlo.
- La evaluación disponible se limita a 50 preguntas de un conjunto sellado; no hay benchmarks generales que midan posible regresión en capacidades fuera del dominio.
- Compatibilidad de formato: al distribuirse solo en GGUF, la integración en stacks que requieren safetensors (vLLM, TGI) exigiría reconversión no documentada.
- Licencia Apache-2.0 permite uso comercial y modificación con las obligaciones habituales de atribución; no obstante, el contenido histórico de origen no debe usarse como guía sanitaria o culinaria actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-candy
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
