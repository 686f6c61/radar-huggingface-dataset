# avanishkasar/saarthi-toolcall-2b-lora

## Resumen

Saarthi-ToolCall-2B es un adaptador LoRA sobre Qwen/Qwen3.5-2B desarrollado por el usuario avanishkasar (con el soporte de las herramientas Adaption Invent, Translate, AutoScientist y Visualize) para el reto *Adaptive Intelligence Challenge* de Adaption. El modelo está especializado en function calling y tool use multilingüe, con un foco explícito en lenguas de la India: inglés, hindi, marathi, tamil, bengalí, telugu, guyaratí, canarés y hinglish. Su innovación principal no es tanto la llamada a herramientas como la **abstención**: cuando ninguna herramienta del catálogo encaja con la petición del usuario, el modelo devuelve `{"name": null, "reason": "..."}` en lugar de inventar una llamada.

El problema que aborda es concreto y medible: el Qwen3.5-2B base inventa una llamada a herramienta en el 94-97% de las peticiones en lenguas indias que ninguna herramienta puede servir. Tras el ajuste fino, el modelo declina correctamente entre el 81% y el 87% de esos casos, lo que mejora la media de BFCL v4 de ~0,59 a ~0,86 en hindi, marathi y hinglish, y de 0,647 a 0,893 en inglés. Es relevante ahora porque la abstención fiable es un requisito duro para desplegar agentes con herramientas en producción: un falso positivo en tool calling puede desencadenar acciones destructivas (envíos, pagos, borrados) que ningún prompt de sistema compensa de forma fiable.

Arquitectura y tamaño heredan del modelo base Qwen3.5-2B (transformer causal de 2.000 millones de parámetros, del que no se detallan más especificaciones en la información disponible). El adaptador LoRA pesa 0,2 GB y se distribuye en safetensors con licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que lo sitúa como un artefacto de investigación reciente más que como un modelo con adopción comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2.000 millones (modelo base; el adaptador LoRA añade un porcentaje no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; se puede cuantizar el modelo fusionado, pero no se documenta) |
| Idiomas soportados | en, hi, mr, ta, bn, te, gu, kn (más hinglish, mencionado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3.5-2B, un transformer causal de 2.000 millones de parámetros. El entrenamiento se realizó con AutoScientist en 5 iteraciones, partiendo de un dataset propio de 13.323 filas en 9 idiomas con un 27% de ejemplos de abstención. La composición del dataset se generó con Adaption Invent y Translate, y se sometió a un proceso de decontaminación contra BFCL en el que se eliminaron 741 filas (709 por coincidencia de nombre de herramienta y 32 por solapamiento de 8-gramas). El análisis posterior se hizo con Adaption Visualize.

Una innovación técnica destacable es el remapeo de claves del adaptador: la exportación original de AutoScientist usaba claves `base_model.model.model.language_model.layers.*`, que con el CausalLM de Qwen3.5 (solo texto) hacen que PEFT cargue silenciosamente nada. El autor incluye un script (`scripts/fix_adapter.py`) que remapea a `model.layers.*` para que el adaptador funcione correctamente. Este detalle es relevante para cualquiera que replique el pipeline: sin el remapeo, el adaptador se carga sin error pero sin efecto. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset por idioma ni si hubo RLHF o DPO; el win rate interno de AutoScientist (0,72) se menciona pero no se usó para la selección del modelo.

## Capacidades

- Function calling y tool use: genera llamadas en el formato `{"name": "<tool>", "arguments": {...}}` a partir de peticiones en lenguaje natural.
- Abstención explícita: devuelve `{"name": null, "reason": "..."}` cuando ninguna herramienta del catálogo encaja, en lugar de alucinar una llamada.
- Multilingüe en lenguas de la India: inglés, hindi, marathi, tamil, bengalí, telugu, guyaratí, canarés y hinglish.
- Selección entre múltiples herramientas: evaluado en el split *Multiple* de BFCL v4 con resultados de 0,81-0,89.
- Razonamiento de un solo turno orientado a la selección de herramienta y extracción de argumentos.
- No se documentan capacidades de visión, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- **Asistentes de voz o chat para el mercado indio**: el modelo gestiona peticiones en hindi, marathi, tamil o hinglish y decide si debe invocar una herramienta (consulta de saldo, reserva, seguimiento de pedido) o responder que no puede ayudar, lo que evita llamadas erróneas en un contexto donde el base falla el 94-97% de las veces.
- **Atención al cliente automatizada con catálogo cerrado de acciones**: al recibir una petición fuera del catálogo (por ejemplo, "cancela mi vuelo" cuando solo hay herramientas de consulta), el modelo declina con una razón en lugar de inventar una llamada, lo que reduce escalados incorrectos y acciones no deseadas.
- **Agentes de back-office con herramientas destructivas**: en pipelines donde una llamada mal formada puede enviar un correo, borrar un registro o ejecutar un pago, la abstención fiable del 81-87% en lenguas indias actúa como primera barrera de seguridad antes de la validación humana.
- **Integración en asistentes de código o IDE para extracción de argumentos**: el formato de salida JSON estricto permite usarlo como parser de intenciones que rellena los argumentos de una función a partir de una frase del usuario, con la ventaja de que puede rechazar la petición si no hay función aplicable.
- **Sistemas de atención en centros de contacto multilingües de la India**: un único modelo cubre 8 lenguas y hinglish, lo que simplifica el despliegue frente a mantener un modelo por idioma, con un coste de inferencia de 2B parámetros.
- **Evaluación y generación de datos de abstención**: el dataset y el adaptador sirven como referencia para construir clasificadores de "no hay herramienta aplicable" en otros dominios, replicando el pipeline de decontaminación y el formato de salida nulo.

## Benchmarks y rendimiento

Resultados en BFCL v4 (100 ítems por split, bf16, mismo prompt para base y ajustado), según la model card:

| Idioma | Modelo | Simple | No tool fits | Multiple | Media |
|---|---|---|---|---|---|
| Inglés | base | 0,91 | 0,19 | 0,84 | 0,647 |
| Inglés | ajustado | 0,93 | 0,86 | 0,89 | 0,893 |
| Hindi | base | 0,91 | 0,06 | 0,81 | 0,593 |
| Hindi | ajustado | 0,89 | 0,87 | 0,81 | 0,857 |
| Marathi | base | 0,92 | 0,03 | 0,82 | 0,590 |
| Marathi | ajustado | 0,88 | 0,81 | 0,84 | 0,843 |
| Hinglish | base | 0,93 | 0,03 | 0,81 | 0,590 |
| Hinglish | ajustado | 0,91 | 0,86 | 0,83 | 0,867 |

La mejora se concentra en el split *No tool fits*, donde el base cae a 0,03-0,19 y el ajustado sube a 0,81-0,87. En *Simple* y *Multiple* el ajuste es neutro o ligeramente inferior en hindi y marathi, lo que sugiere un pequeño compromiso entre precisión de llamada y abstención. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 2B en bf16 se sitúa en torno a 4-5 GB de pesos, y en cuantizaciones de 4 bits en torno a 1,5-2 GB, aunque el autor no documenta cifras.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (2B), aunque no se documenta la cuantización del adaptador fusionado.
- Opciones de despliegue: la model card solo muestra el uso con `transformers` y `peft` (`PeftModel.from_pretrained`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer estándar debería ser convertible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 (media EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saarthi-ToolCall-2B (LoRA) | 2B | no disponible | 0,893 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B base | 2B | no disponible | 0,647 | Apache 2.0 | Hugging Face |
| Saarthi-ToolCall-4B (hermano mayor) | 4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

La comparativa más directa es contra su propio modelo base: la mejora de 0,647 a 0,893 en inglés y de ~0,59 a ~0,86 en lenguas indias es el dato central. El autor menciona un hermano mayor, `avanishkasar/saarthi-toolcall-4b`, pero no se proporcionan sus métricas en la información disponible. No se dispone de comparación con otros modelos especializados en tool calling multilingüe de la misma categoría.

## Limitaciones y advertencias

- La evaluación en lenguas indias usa traducciones, no textos escritos por hablantes nativos, por lo que el rendimiento real en producción puede diferir.
- No se ha probado en conversaciones multi-turno ni en llamadas paralelas a herramientas; el alcance es de un solo turno y una sola llamada.
- El adaptador exportado originalmente por AutoScientist no carga correctamente con PEFT sobre el CausalLM de Qwen3.5; es imprescindible usar la versión remapeada o aplicar `scripts/fix_adapter.py`, de lo contrario el adaptador se carga sin error pero sin efecto.
- Riesgo de alucinación en la selección de herramienta y en los argumentos: aunque la abstención mejora mucho, entre el 13% y el 19% de las peticiones sin herramienta aplicable siguen generando una llamada en lenguas indias.
- Ligera pérdida de precisión en los splits *Simple* y *Multiple* en hindi y marathi respecto al base (0,91→0,89 y 0,92→0,88 en Simple), lo que puede afectar a tareas donde la abstención no es prioritaria.
- No se documentan sesgos conocidos, longitud de contexto ni comportamiento fuera de las lenguas entrenadas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-2B conviene verificar los términos del modelo base.
- El repositorio no tiene descargas ni validación comunitaria; es un artefacto de investigación reciente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/avanishkasar/saarthi-toolcall-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/avanishkasar/saarthi-toolcall-multilingual
- Modelo hermano mayor: https://huggingface.co/avanishkasar/saarthi-toolcall-4b
- Reto Adaption Adaptive Intelligence Challenge: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
