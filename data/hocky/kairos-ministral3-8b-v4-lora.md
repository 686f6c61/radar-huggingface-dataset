# hocky/kairos-ministral3-8b-v4-lora

## Resumen

Kairos-ministral3-8b-v4-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario hocky (@hockyy) en el contexto de la competición de post-entrenamiento White Circle Halo, en la pista `ft-mistral`. El adaptador no es un modelo de propósito general: es un componente especializado en una tarea muy concreta de ranking de momentos de directos en vivo según la intensidad de las risas del chat.

El problema que resuelve es el de ordenar los momentos de un directo (stream) por cuánto se rio el chat, a partir de transcripciones de audio de 90 segundos generadas con ElevenLabs Scribe (que incluyen risas, pausas, hablantes y frases destacadas). El adaptador compara cuatro momentos a la vez y, promediando sobre órdenes de letras balanceados, produce un ranking de todos los momentos "busy" de un directo. Esto alimenta al clip scout de Poiesis, un sistema de selección de clips.

Es relevante ahora como ejemplo de adaptación LoRA de bajo coste (0,2 GB de repositorio) sobre un modelo de 8B con licencia Apache-2.0, con una evaluación rigurosa sobre 46 directos retenidos de 18 canales nunca vistos en entrenamiento. Los resultados muestran que la mejora en la tarea secundaria (elección 4-way) procede sobre todo de la eliminación de un sesgo de la base hacia la letra B, y que en el ranking oficial no supera al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización del base no especificada) |
| Idiomas soportados | en, id, ms |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atención y MLP del modelo base congelado Ministral-3-8B-Instruct-2512-BF16. El entrenamiento se realizó con Halo SFT (fork público del framework Halo), con schedule coseno, batch 4 x 4, pérdida solo sobre las completaciones (completions-only loss), semilla 0, una época y learning rate 1e-4. Se eligió la receta R2 entre tres candidatas evaluadas sobre 7 canales de validación retenidos. El entrenamiento se ejecutó en una H100 en Modal con la imagen hopper-1.3.0 de Halo.

Los datos de entrenamiento son 2.493 conjuntos de entrenamiento procedentes de 85 directos con licencia CC BY de 27 canales, con transcripciones Scribe (partición `v4/train`) del dataset hocky/kairos-laugh. La tarea de entrenamiento consiste en comparar cuatro momentos a la vez; promediando sobre órdenes de letras balanceados, esas comparaciones permiten rankear todos los momentos de un directo. No se menciona RLHF ni DPO; es SFT puro sobre un adaptador pequeño.

## Capacidades

- Ranking de momentos de directos en vivo según la intensidad de las risas del chat, a partir de transcripciones de audio.
- Comparación 4-way de momentos (elegir cuál hizo reír más al chat entre cuatro candidatos).
- Procesamiento de transcripciones con risas, pausas, hablantes y frases destacadas (formato ElevenLabs Scribe).
- Capacidades heredadas del modelo base Ministral-3-8B-Instruct (generación de texto e instrucciones), aunque el adaptador está especializado en la tarea de ranking.
- Multilingüe limitado a en, id y ms según la model card.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la información disponible.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Selección automática de clips para plataformas de directos: el adaptador ordena los momentos "busy" de un directo por intensidad de risa del chat y alimenta al clip scout de Poiesis para priorizar qué fragmentos revisar o publicar.
- Moderación y curaduría de contenido en vivo: identificar los momentos de mayor engagement para destacar en resúmenes o recopilatorios tras la emisión.
- Investigación sobre engagement en directos: usar el ranking como señal cuantitativa para estudiar qué tipos de momentos generan más reacción del chat.
- Evaluación de pipelines de transcripción: comparar la calidad de transcripciones (por ejemplo, ElevenLabs Scribe frente a alternativas) viendo cómo afecta al ranking de momentos.
- Prototipado de sistemas de recomendación de clips: integrar el adaptador como componente de ranking dentro de un pipeline mayor que seleccione fragmentos para redes sociales.
- Experimentación con LoRA y SFT de bajo coste: servir como referencia reproducible (receta, código y dataset públicos) para adaptar un modelo de 8B a una tarea de ranking con datos propios.
- Análisis de humor y reacción de audiencia: estudiar qué frases o pausas correlacionan con risas del chat en transcripciones anotadas.

## Benchmarks y rendimiento

Evaluación sobre 46 directos retenidos de 18 canales nunca vistos en entrenamiento.

| Modelo | Precisión en pares claros (IC 95%) | NDCG@3 | Pick-4 desde el ranking |
|---|---|---|---|
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 0.684 (0.652-0.723) | 0.561 | 0.472 |
| + este adaptador | 0.679 (0.633-0.735) | 0.580 | 0.484 |

Diferencia pareada en pares claros: -0.005 (de -0.053 a +0.043). Referencias en los mismos directos: GPT-6.2 Astra (thinking max) 0.789; mejor modelo abierto, Qwen4-Max (thinking off), 0.749; aleatorio 0.500.

Prueba 4-way (secundaria): 161 ítems con letras balanceadas, una letra, greedy. Base 0.410 (66/161); este adaptador 0.478 (77/161). Tres reentrenamientos idénticos de la receta obtuvieron 0.478, 0.478 y 0.503 en el pick 4-way. La base responde B con demasiada frecuencia: su respuesta directa acierta 66/161, promediada sobre los cuatro órdenes de letras 76/161, y la del adaptador 77/161; la mejora 4-way se debe sobre todo a eliminar ese sesgo, no a un mejor sentido del humor.

Comprobación general, base a adaptador: GSM8K (100) 0.92 -> 0.90, MMLU (100) 0.67 -> 0.67, 30 instrucciones de formato 26 -> 27.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador LoRA sobre un modelo de 8B, los requisitos son los del modelo base (aproximadamente 16 GB en BF16, menos con cuantización, aunque la información no lo detalla).
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia se puede usar cualquier GPU capaz de servir el modelo base de 8B.
- Cabe en GPU de consumo: probablemente en GPUs de consumo con suficiente VRAM para el base de 8B, aunque la información no lo confirma.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (pares claros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Ministral-3-8B) | 8B (base) + LoRA | no disponible | 0.679 | Apache-2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | 0.684 | no disponible en la información | Hugging Face |
| GPT-6.2 Astra (thinking max) | no disponible | no disponible | 0.789 | propietaria | no disponible |
| Qwen4-Max (thinking off) | no disponible | no disponible | 0.749 | propietaria | no disponible |

## Limitaciones y advertencias

- En el ranking oficial (benchmark principal) el adaptador no supera a su modelo base: la diferencia pareada es -0.005.
- La mejora en la prueba 4-way se debe principalmente a la eliminación del sesgo de la base hacia la letra B, no a una mejor comprensión del humor.
- Es un adaptador especializado en una tarea muy concreta (ranking de momentos de directos según risas del chat); no es un modelo de propósito general.
- Idiomas limitados a en, id y ms según la model card.
- Depende de transcripciones en el formato de ElevenLabs Scribe; la calidad del ranking puede degradarse con otros formatos o transcripciones ruidosas.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados específicamente en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero el adaptador hereda las condiciones del modelo base.
- Los resultados se obtuvieron sobre 46 directos de 18 canales; la generalización a otros dominios o plataformas no está validada.
- No se documentan requisitos de hardware, latencia ni opciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hocky/kairos-ministral3-8b-v4-lora
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Código (fork de Halo): https://github.com/hockyy/halo/tree/work/kairos
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
