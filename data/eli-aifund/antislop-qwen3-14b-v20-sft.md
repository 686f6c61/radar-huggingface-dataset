# eli-aifund/antislop-qwen3-14b-v20-sft

## Resumen

`eli-aifund/antislop-qwen3-14b-v20-sft` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `eli-aifund` sobre el modelo base `Qwen/Qwen3-14B-Base`. Se distribuye como repositorio PEFT (0,5 GB) compatible con las librerías `transformers` y `trl`, por lo que no contiene los pesos completos del modelo, sino únicamente los deltas del adaptador que deben combinarse con el checkpoint base de 14 000 millones de parámetros.

El sufijo "antislop" sugiere un ajuste orientado a reducir la verbosidad o los patrones repetitivos típicos de los modelos ajustados con datos sintéticos, aunque el autor no documenta el objetivo en la model card, que conserva la plantilla por defecto sin rellenar.

Su relevancia es limitada como artefacto de producción: cuenta con cero descargas y cero "likes" en el momento de la ficha, la licencia y los idiomas no están declarados, y no se ha publicado ninguna evaluación. Las cifras de arquitectura, contexto o cuantización que aparecen abajo se refieren al modelo base Qwen3-14B-Base, que el adaptador hereda al fusionarse, no al adaptador en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-14B-Base; el modelo base es un transformer decoder-only denso (Qwen3) |
| Parametros totales | 14 000 millones en el modelo base; el adaptador LoRA ocupa 0,5 GB en disco (no se indica rango ni número exacto de parámetros entrenables) |
| Parametros activos | No aplica (el modelo base es denso; no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base declara 32 768 tokens, 131 072 con YaRN, pero no se ha verificado aquí) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors dentro de un repositorio PEFT (`peft`, `lora`, `safetensors`); requiere cargar el modelo base en paralelo |
| Modelo base | Qwen/Qwen3-14B-Base |
| Libreria | peft 0.21.2 (según el campo de versiones de la model card), transformers, trl |
| Pipeline | text-generation |
| Tamano del repositorio | 0,5 GB |
| Region | us |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT sobre el checkpoint base `Qwen/Qwen3-14B-Base`. El modelo base Qwen3-14B-Base es un transformer decoder-only denso de la familia Qwen3, con 14 000 millones de parámetros totales y arquitectura de atención agrupada por consultas, aunque la información disponible no detalla número de capas, dimensión oculta ni cabezas.

La model card no describe la composición del dataset, el número de tokens utilizados, el rango o la alpha del LoRA, la tasa de aprendizaje ni si hubo mezcla de datos sintéticos o reales. Tampoco documenta RLHF, DPO ni técnicas adicionales de alineamiento. El campo "Training regime" de la plantilla queda sin rellenar, por lo que ni siquiera se puede confirmar si el ajuste se realizó en bf16 o fp16. El prefijo "antislop" en el nombre es la única pista sobre el propósito del fine-tuning.

## Capacidades

- Generación de texto condicionada por el checkpoint base, más el sesgo introducido por el adaptador SFT.
- Conversación multi-turno (el campo `pipeline_tag` es `text-generation` y el repositorio incluye la etiqueta `conversational`).
- Posible reducción de verbosidad o de patrones repetitivos si "antislop" hace referencia a eso; no está documentado.
- Tool calling, uso de agentes, razonamiento multi-paso, código, matemáticas o visión: no confirmado para este adaptador; dependerían de lo que conserve el modelo base, no se documenta.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de adaptadores LoRA: el repositorio sirve para estudiar técnicas de SFT sobre modelos densos de 14B y comparar el efecto del ajuste frente al checkpoint base, aunque no haya métricas publicadas.
- Investigación sobre reducción de verbosidad: dado el nombre "antislop", puede probarse en experimentos para medir si el adaptador reduce la longitud media de respuesta o los sesgos de formato estereotipado.
- Base experimental para fusionar el adaptador con Qwen3-14B-Base y evaluar en pipelines de investigación propios.
- Fine-tuning posterior: partir de este adaptador como inicialización de un ajuste específico de dominio si se valida primero que su comportamiento sobre el base es deseable.
- Integración en entornos de pruebas con `transformers` + `peft`: prototipar cargas de adaptadores y medir tiempos de fusión y consumo de memoria.
- Comparativa de checkpoints: usar el adaptador junto a otros "antislop" del mismo autor (si existen versiones v10, v20, etc.) para aislar diferencias entre iteraciones de entrenamiento.

No hay evidencia documentada que respalde un uso en producción; estos casos son escenarios de investigación y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay MMLU, HumanEval, GSM8K ni ninguna otra métrica ni para el adaptador ni para el modelo base en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado (14B denso): en bf16 aproximadamente 28 GB de pesos más cache de KV; en cuantización 8 bits unos 15-16 GB; en 4 bits unos 9-10 GB. No se dispone de cuantizaciones publicadas del adaptador.
- El adaptador LoRA por sí solo ocupa 0,5 GB, pero requiere cargar el modelo base en memoria para ejecutarse.
- GPU recomendadas: una A100 40/80 GB o H100 para bf16 con contexto largo; RTX 4090 24 GB para cuantizaciones 8 bits con contexto reducido; GPUs consumer de 12-16 GB (RTX 3090 24 GB, RTX 4070 Ti Super 16 GB) en 4 bits.
- Cabe en GPU de consumo únicamente cuantizando a 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` es la vía natural dado el formato del repositorio; para servir el modelo fusionado se puede usar vLLM, TGI, llama.cpp u Ollama tras fusionar y convertir pesos, aunque el autor no documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `eli-aifund/antislop-qwen3-14b-v20-sft` | Adaptador sobre 14B | No disponible | No disponible | Hugging Face (0 descargas) | Adaptador PEFT SFT sin documentar |
| Qwen/Qwen3-14B-Base | 14B | No disponible en esta ficha | No disponible | Hugging Face | Base oficial del adaptador |
| Adaptadores LoRA genéricos sobre Qwen3-14B (otros repositorios) | LoRA sobre 14B | Depende del base | Variable | Hugging Face | No se identifica una referencia concreta en la información proporcionada |
| Modelos densos 14B comparables (p. ej. variantes de Llama 3 / Mistral en ese rango) | ~13-14B | Variable | Variable | Hugging Face | No disponible en esta ficha; no se pueden comparar cifras sin datos |

Comparativa formal no disponible por falta de datos de rendimiento y licencia.

## Limitaciones y advertencias

- Licencia no declarada: sin términos explícitos de uso comercial, se debe asumir que el uso en producción presenta riesgo legal y requiere contactar con el autor o revisar la licencia del modelo base (Qwen3-14B-Base).
- Idiomas no declarados: no se puede asumir soporte multilingüe en el adaptador aunque el base lo tenga.
- Sin evaluación ni benchmarks publicados: no hay evidencia de calidad sobre el modelo base o el ajuste.
- Riesgo de alucinación: no mitigado ni documentado; como cualquier SFT sin RLHF declarado, la fidelidad factual no está garantizada.
- La model card es la plantilla por defecto sin rellenar: no hay información de sesgos, datos de entrenamiento ni casos de uso prohibidos.
- El adaptador no es un modelo autónomo: requiere descargar y cargar `Qwen/Qwen3-14B-Base`, lo que supone más de 28 GB adicionales en bf16 respecto al 0,5 GB del adaptador.
- Repositorio con cero descargas y publicado el mismo día de la ficha: no hay validación comunitaria.
- El nombre "antislop" no está respaldado por ninguna explicación técnica: cualquier expectativa sobre su comportamiento es especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eli-aifund/antislop-qwen3-14b-v20-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Referencia citada en los tags (`arxiv:1910.09700`), sobre herramientas de impacto ambiental: https://arxiv.org/abs/1910.09700
- Calculadora de impacto de Lacoste et al. (2019) mencionada en la model card: https://mlco2.github.io/impact
- Otros enlaces (paper del adaptador, blog, demo, repositorio de código): no disponibles.
