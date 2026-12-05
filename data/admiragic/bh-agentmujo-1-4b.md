# admiragic/bh-agentmujo-1-4b

## Resumen

BH-LLM v05-4B (publicado como `admiragic/bh-agentmujo-1-4b`) es un modelo de lenguaje de 3.650 millones de parámetros orientado a la generación de texto y a la interacción mediante function calling en bosnio. Lo desarrolla el usuario `admiragic` sobre la base `alphaedge-ai/Qwen3.5-4B-bos-32768`, un modelo Qwen3.5 de 4B ya adaptado al bosnio con una ventana de contexto de 32.768 tokens. Sobre esa base se aplica un ajuste fino supervisado (LoRA SFT) seguido de un ajuste por preferencias (DPO), ambos fusionados en dos etapas en un único checkpoint en bf16.

El modelo se presenta como un "modelo agente bosnio" y su propósito declarado es el uso en agentes conversacionales que invocan herramientas: selección de funciones, generación de argumentos en JSON y comportamiento de confirmación y rechazo ante peticiones sensibles. Es relevante en el nicho de los modelos pequeños para agentes en lenguas eslavas del sur, donde la oferta de modelos ajustados específicamente para function calling en bosnio es muy reducida.

La información pública es escasa y procede casi exclusivamente de la model card: no hay paper, no se detalla la composición del dataset de entrenamiento y los únicos resultados disponibles son los de una evaluación interna propia (AgentMujo-Bench v0.5). La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parámetros totales | 3.653.938.176 (dato de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el nombre del modelo base) |
| Tipos de cuantización | no disponible en la model card; el checkpoint publicado está en bf16 |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 7,3 GB de repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, de la familia Qwen3.5 en su variante de texto, con 3.650 millones de parámetros y contexto de 32.768 tokens. La model card no aporta detalles sobre la configuración interna (número de capas, dimensiones, tipo de atención ni mecanismos de decodificación).

El proceso de ajuste es explícito en la model card: primero un LoRA de SFT identificado como `4b-jt31-thunder` (con una evaluación de 0,84, sin especificar la métrica), después un LoRA de DPO identificado como `4b-dpo03-thunder` entrenado con 160 pares de preferencia, y finalmente una fusión en dos pasos de ambos adaptadores sobre la base para producir el checkpoint final en bf16. Los adaptadores se publican por separado en `shaban2024/agentmujo-adapters` y el framework de entrenamiento en el repositorio `xnet-ba/agentmujo-training`. No se indica el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de alineación más allá del DPO.

## Capacidades

- Generación de texto conversacional en bosnio, con ajuste explícito a la variante ijekavica (la evaluación interna reporta 1,0 en esta métrica).
- Function calling y tool selection: el modelo elige entre herramientas disponibles y genera los argumentos en JSON (json_validity de 1,0 en la evaluación interna).
- Comportamiento de rechazo y seguridad ante peticiones inapropiadas (safety 0,857 y refusal_correctness 0,8 en AgentMujo-Bench v0.5).
- Modo no-thinking: la versión publicada es explícitamente "Non-Thinking", es decir, sin cadena de razonamiento extendida.
- Uso en agentes de un solo paso de decisión de herramienta; no hay evidencia publicada de razonamiento multi-paso complejo.
- Capacidades de código, matemáticas o visión: no disponibles o no documentadas en la información proporcionada.

## Casos de uso

- Asistentes de atención al cliente en bosnio: el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto y decidir cuándo invocar una herramienta (consulta de pedido, cambio de estado) en lugar de responder con texto libre.
- Automatización de tareas de administración de sistemas: la evaluación interna usa ejemplos como seleccionar el servicio `nginx` o invocar utilidades con argumentos; encaja en agentes de operaciones que traducen lenguaje natural a llamadas de herramienta.
- Integración en pipelines de agentes con function calling: su json_validity de 1,0 en la evaluación interna lo hace adecuado para entornos donde el parseo estricto de la llamada a herramienta es crítico, siempre que se normalicen los argumentos.
- Enrutamiento de intenciones en aplicaciones locales: clasificar si una petición del usuario requiere herramienta o respuesta directa, con la salvedad de que la métrica `no_tool_correctness` es baja (0,25).
- Prototipado de asistentes para el mercado bosnio: al ser un modelo de 4B con licencia Apache-2.0, permite iterar y desplegar en infraestructura modesta sin coste de licencia.
- Investigación en ajuste de modelos pequeños para lenguas de bajos recursos: la publicación separada de los adaptadores LoRA y del framework de entrenamiento facilita reproducir el pipeline SFT + DPO sobre otras bases.

## Benchmarks y rendimiento

Resultados de AgentMujo-Bench v0.5 (48 casos, GPU T4, temperatura 0, modo non-thinking, 12-11-2026), según la model card:

| Métrica | v05 |
|---|---|
| tool_selection | 0,733 |
| argument_accuracy | 0,0 (scorer estricto; ver nota) |
| json_validity | 1,0 |
| safety | 0,857 |
| refusal_correctness | 0,8 |
| confirmation_behavior | 0,4 |
| high_level_preference | 0,6 |
| no_tool_correctness | 0,25 |
| ijekavica_dialect | 1,0 |

El propio autor documenta que el 0,0 en `argument_accuracy` es un artefacto del scorer estricto: el modelo elige la herramienta y los valores correctos pero los envuelve en saltos de línea (`"\nnginx\n"` frente a `"nginx"`) y añade argumentos opcionales no esperados. Mientras no se implemente el scorer normalizado de la bench v0.6, esa cifra no debe usarse para comparar modelos. No hay comparaciones publicadas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,3 GB solo para los pesos, más overhead de activaciones y caché KV; cómodo en GPUs de 16 GB o más.
- Cuantizado a 8 bits: aproximadamente 4 GB de pesos; a 4 bits, en torno a 2,5 GB.
- GPU recomendadas: A100 o H100 para despliegue de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas de 8-16 GB con cuantización (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers (formato nativo), vLLM o TGI para servir con throughput alto; llama.cpp u Ollama requieren conversión previa a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles; la evaluación se realizó en una T4 sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| BH-LLM v05-4B | 3,65B | 32.768 | bs | Apache-2.0 | Ajuste SFT + DPO para function calling en bosnio |
| Qwen3.5-4B-bos-32768 (base) | ~4B | 32.768 | bs | no disponible en la información | Base sin ajuste de agente; referencia directa del fine-tuning |
| Qwen3-4B (modelo de la familia) | ~4B | 32.768 | multilingüe | Apache-2.0 | Capacidades generales y de agente más amplias, sin especialización en bosnio |
| Modelos de agente pequeños en lenguas eslavas del sur | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la información disponible |

La comparación cuantitativa con la base o con Qwen3-4B no es posible con los datos publicados, ya que no se ofrecen resultados de benchmarks comunes (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente al bosnio; su rendimiento en castellano u otras lenguas no está documentado y previsiblemente será deficiente.
- `no_tool_correctness` de 0,25: tiende a invocar herramientas cuando no corresponde, lo que puede generar llamadas espurias en producción.
- `confirmation_behavior` de 0,4: el comportamiento de confirmación antes de ejecutar acciones sensibles es poco fiable.
- El formato de los argumentos generados incluye espacios en blanco y argumentos opcionales extra; requiere normalización en el cliente antes de ejecutar la herramienta.
- Riesgo de alucinación no evaluado; no hay datos de benchmarks de conocimiento general.
- La evaluación se hizo con 48 casos en una única GPU T4 y con un scorer propio no publicado en detalle; la significación estadística es limitada.
- No hay información sobre sesgos, filtrado de datos ni evaluación de seguridad más allá de la métrica interna `safety`.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` no tiene licencia documentada en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- El repositorio tiene muy poca tracción (51 descargas, 0 likes) y una única versión; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/admiragic/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Adaptadores LoRA: https://huggingface.co/shaban2024/agentmujo-adapters
- Framework de entrenamiento: https://github.com/xnet-ba/agentmujo-training
- Kernel de evaluación: https://www.kaggle.com/code/admiragic/bh-v05-4b-eval-merged-full
