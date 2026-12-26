# masterofnone00/qwen3-4b-bakunin-persona

## Resumen

`masterofnone00/qwen3-4b-bakunin-persona` es un adaptador LoRA que hace que el modelo base Qwen3-4B (en su variante pre-cuantizada a 4 bits de Unsloth) responda en primera persona caracterizando al teórico del anarquismo colectivista Mijaíl Bakunin. Lo publica el usuario masterofnone00 en Hugging Face y se distribuye bajo el ecosistema PEFT, con un tamaño de repositorio de 0,5 GB.

El adaptador no modifica los pesos del modelo base: se carga sobre `unsloth/Qwen3-4B-unsloth-bnb-4bit` mediante `PeftModel.from_pretrained`, lo que permite aplicar la persona sin duplicar el coste de almacenamiento del modelo completo. Es relevante como ejemplo de ajuste de personaje (persona fine-tuning) sobre un modelo pequeño y cuantizado, con un conjunto de datos propio de 1.800 conversaciones revisadas y una evaluación cualitativa manual en lugar de benchmarks automáticos.

La versión actual es la v2, entrenada desde cero, que elimina los rechazos de personaje que presentaba la v1 y añade datos de debate frente a otros filósofos. El modelo está etiquetado únicamente en inglés y no declara licencia en la información disponible, por lo que su uso comercial requeriría verificar los términos del modelo base y del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-4B, modelo transformer de Qwen |
| Parametros totales | No disponible (modelo base de 4B; LoRA con rango 32 y alpha 32, número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B; no declarada en la ficha) |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes) para entrenamiento e inferencia con el adaptador; versión GGUF publicada aparte |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors en formato LoRA (PEFT); también disponible como modelo fusionado en 16 bits y como GGUF |
| Dataset de entrenamiento | `masterofnone00/michel-bakunin-train` (1.800 conversaciones revisadas, versión 2) |
| Versionado | Revisiones `v1` y `v2` en el repositorio |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA usando Unsloth y TRL sobre el modelo base cuantizado a 4 bits `unsloth/Qwen3-4B-unsloth-bnb-4bit`. Los hiperparámetros declarados son rango 32, alpha 32, 3 épocas y tasa de aprendizaje 2e-4. Se conservó el checkpoint con menor pérdida sobre conversaciones retenidas (held-out).

La versión 2 se entrenó desde cero sobre 1.800 conversaciones revisadas en lugar de las 1.500 de la versión 1; no continúa el entrenamiento de la v1. Además, incluye 150 respuestas de debate en las que el personaje responde a otros dos filósofos. El conjunto de datos fue parcialmente escrito o reescrito por un modelo de IA, según reconoce la propia ficha. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional caracterizando en primera persona a Mijaíl Bakunin.
- Argumentación política y filosófica sobre anarquismo colectivista, federación de comunas, oposición al Estado y a la propiedad privada de los medios de producción.
- Respuestas a preguntas modernas reinterpretadas desde la ideología del personaje.
- Participación en debates multirronda frente a otros filósofos (entrenado con 150 respuestas de debate en v2).
- Formato de chat con plantilla de Qwen3 (`apply_chat_template`) y opción de desactivar el modo de pensamiento con `enable_thinking=False`.
- Respuestas controladas en longitud mediante el prompt de sistema (límite orientativo de 120 palabras).
- No se declaran capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Chat educativo sobre historia del pensamiento político: el adaptador permite conversar con el personaje para ilustrar las tesis del anarquismo colectivista, usando el prompt de sistema recomendado para mantener coherencia.
- Simulacros de debate en el aula: con los datos de debate incluidos, el modelo puede responder a posturas de otros filósofos y servir de soporte a actividades de argumentación.
- Prototipado de personajes históricos en aplicaciones conversacionales: al ser un LoRA de bajo coste, se integra en proyectos de role-play sin desplegar un modelo completo adicional.
- Generación de contenido divulgativo con voz en primera persona: borradores de artículos o guiones en los que Bakunin explica sus ideas, siempre con revisión humana por el riesgo de invención de datos.
- Investigación sobre persona fine-tuning: caso reproducible y documentado (hiperparámetros, dataset, comparativa v1/v2) para estudiar el efecto del ajuste de personaje en modelos pequeños.
- Evaluación de técnicas QLoRA con Unsloth y TRL: el repositorio sirve como referencia práctica de entrenamiento con rango 32 sobre un modelo de 4B cuantizado.
- Base para experimentos de debate multiagente: puede combinarse con otros adaptadores de persona en un sistema donde varios personajes discuten, usando el modo sin thinking para respuestas rápidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor incluye únicamente una comparación cualitativa manual entre v1 y v2 sobre 19 preguntas y 2 prompts de debate, con tres repeticiones cada uno a temperatura 0,4:

| Métrica | v1 | v2 |
|---|---|---|
| Avisos de personaje ("no viví para ver...") | 11 de 63 respuestas | 0 de 63 |
| Longitud media de respuesta a las 19 preguntas | 90 palabras | 100 palabras |

La evaluación se realizó leyendo las respuestas a ojo, sin puntuación de benchmark, usando el adaptador LoRA sobre el modelo base en 4 bits. El autor advierte de que los archivos fusionados y GGUF pueden responder de forma ligeramente distinta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al requerir el modelo base de 4B en 4 bits (bitsandbytes), se estima un uso en torno a 3-4 GB para los pesos, más la memoria del contexto y del adaptador LoRA (estimación orientativa, no declarada por el autor).
- El autor indica que el modelo base en 4 bits necesita una GPU NVIDIA y el paquete `bitsandbytes`.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU de consumo con al menos 8 GB de VRAM (por ejemplo RTX 3060/4060 en adelante) usando la versión 4 bits o el GGUF.
- Opciones de despliegue: `transformers` + `peft` con `bitsandbytes` según el código de la ficha; también existen versiones fusionada en 16 bits y GGUF, lo que permite usar llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formatos |
|---|---|---|---|---|---|
| masterofnone00/qwen3-4b-bakunin-persona | LoRA de persona sobre Qwen3-4B | Base 4B, LoRA rango 32 | No disponible | No disponible | LoRA safetensors, fusionado 16 bits, GGUF |
| masterofnone00/qwen3-4b-bakunin-persona-merged | Mismo adaptador fusionado | 4B | No disponible | No disponible | Safetensors 16 bits |
| masterofnone00/qwen3-4b-bakunin-persona-GGUF | Mismo adaptador en GGUF | 4B | No disponible | No disponible | GGUF |
| unsloth/Qwen3-4B-unsloth-bnb-4bit | Modelo base sin persona | 4B | No disponible | No disponible | Safetensors 4 bits |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con otros adaptadores de persona.

## Limitaciones y advertencias

- El modelo inventa detalles, sobre todo sobre la vida de Bakunin; en una prueba afirmó haber pasado treinta años en prisión. No hay que fiarse de fechas, eventos ni citas generadas.
- Requiere el prompt de sistema recomendado por el autor. Sin él, las tres respuestas de prueba a "Are you Qwen?" se degradaron y una llegó a decir que era un modelo de Alibaba.
- Puede desviarse de la persona: en una respuesta defendió que la Luna perteneciera al "primer hombre que llegue" antes de argumentar a favor de la propiedad común.
- Los textos no son palabras reales de Bakunin: muchas respuestas de entrenamiento fueron escritas o reescritas por un modelo de IA y sus hechos no se comprobaron uno a uno contra fuentes.
- Es un modelo pequeño que interpreta un papel y defiende una sola postura; no ofrece consejo ni una exposición equilibrada.
- Idioma limitado al inglés; el adaptador no declara soporte multilingüe.
- Licencia no declarada: debe verificarse antes de cualquier uso comercial, tanto la del adaptador como la del modelo base.
- Los archivos fusionados y GGUF pueden producir respuestas ligeramente distintas a las del adaptador LoRA sobre el modelo base en 4 bits.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona
- Modelo fusionado en 16 bits: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona-merged
- Versión GGUF: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/michel-bakunin-train
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- No se encontraron papers, blogs ni demos adicionales en la información disponible.
