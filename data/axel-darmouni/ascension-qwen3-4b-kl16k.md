# axel-darmouni/ascension-qwen3-4b-kl16k

## Resumen

Ascension Qwen3-4B KL16K es un adaptador LoRA de destilación publicado por axel-darmouni (equipo liderado por @axeld5) en el marco de la competición White Circle Halo. No es un modelo completo, sino un adaptador PEFT que se aplica sobre Qwen/Qwen3-4B en una revisión concreta del repositorio base. Su propósito es imitar el comportamiento de un profesor denominado AlphaDefect Ironclad EMA v24782 en el juego Slay the Spire 2 (versión v0.114.0), tomando como entrada una observación compacta y un menú ordenado de acciones legales proporcionado por un entorno externo.

El entrenamiento consistió en una época con Halo 1.3.1 sobre una GPU H200 de Hyperbolic, utilizando 16.000 decisiones idénticas repartidas entre seis tamaños densos del modelo base. Se aplicó LoRA de atención con rango 16, alpha 32, precisión BF16, padding a la derecha, batch de 8, semilla 42 y 2.000 actualizaciones con decaimiento coseno desde una tasa de aprendizaje de 0,0001. El barrido original con padding a la izquierda se detuvo por pérdida no finita y se reinició con padding a la derecha.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación orientado a la imitación de políticas en un dominio de juego concreto, no de un modelo de propósito general. La model card indica explícitamente que la retención de capacidades generales y el rendimiento en partidas reales no se han evaluado para este adaptador. Las métricas publicadas son medidas de imitación sobre un panel de desarrollo compartido de 256 decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre transformer denso Qwen/Qwen3-4B |
| Parametros totales | No disponible (el adaptador se aplica sobre Qwen3-4B; el número de parámetros del adaptador no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B; no se documenta en la model card) |
| Tipos de cuantizacion | No disponible (entrenado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-4B, un transformer denso, mediante LoRA aplicado a las capas de atención con rango 16 y alpha 32. El entrenamiento se realizó con la herramienta Halo 1.3.1 en una GPU H200 de Hyperbolic durante una época, con 2.000 actualizaciones, batch de 8, semilla 42 y decaimiento coseno desde 0,0001. Se usaron 16.000 decisiones idénticas para los seis tamaños densos comparados, con padding a la derecha y precisión BF16. El profesor es AlphaDefect Ironclad EMA v24782 sobre Slay the Spire 2 v0.114.0.

La innovación técnica destacable es el uso de destilación por imitación con una señal KL entre profesor y política, medida sobre un panel de desarrollo compartido de 256 decisiones. La model card reporta que la KL profesor-política pasó de 5,04395 a 0,62299 y que la concordancia greedy restringida con AlphaDefect subió de 72 a 147 coincidencias tras recargar. El autor advierte que el panel informó la selección de modelo y que se trata de una medida de imitación, no de rendimiento en juego.

## Capacidades

- Selección de acciones legales en Slay the Spire 2 a partir de una observación compacta y un menú ordenado de opciones proporcionado por un entorno externo.
- Imitación de una política profesora concreta (AlphaDefect Ironclad EMA v24782) mediante decodificación greedy restringida al conjunto de acciones legales.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión ni audio para este adaptador.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la selección de acción por paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en imitación de políticas: el adaptador sirve como punto de partida para estudiar destilación KL profesor-política en dominios de decisión discretos, con métricas reproducibles sobre el panel de 256 decisiones.
- Evaluación de LoRA sobre Qwen3-4B: permite medir cómo un adaptador de rango 16 afecta a la concordancia con un profesor en un entorno con acciones restringidas, útil para comparar configuraciones de padding y precisión.
- Baseline en competiciones de agentes en juegos: el adaptador puede emplearse como referencia de equipo en la White Circle Halo Competition, aplicándolo sobre la revisión fijada del modelo base.
- Estudio de estabilidad numérica en entrenamiento: el caso del barrido con padding a la izquierda que produjo pérdida no finita y el reinicio con padding a la derecha es un ejemplo documentado para analizar estabilidad en LoRA con BF16.
- Reproducción de experimentos: con la semilla 42, el batch 8 y las 2.000 actualizaciones documentadas, el adaptador facilita la replicación del pipeline Halo 1.3.1 sobre el dataset ascension-transfer-16k.
- Análisis de retención de capacidades: dado que el autor indica que la retención general no se ha probado, el adaptador es un caso de estudio para medir degradación de capacidades tras destilación en un dominio estrecho.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Concordancia greedy restringida con AlphaDefect (panel de 256 decisiones) | 72 coincidencias | 147 coincidencias |
| KL profesor-política | 5,04395 | 0,62299 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son medidas de imitación sobre un panel de desarrollo compartido y no evalúan rendimiento en partidas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3-4B y de la cuantización elegida. En BF16, un modelo de 4B requiere aproximadamente 8 GB solo para pesos, más memoria para activaciones y caché KV.
- GPU recomendadas: el entrenamiento se realizó en una H200; para inferencia del modelo base de 4B son suficientes GPUs consumer con VRAM suficiente, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: previsiblemente sí para el modelo base en cuantizaciones de 8 o 4 bits, pero no se documenta para este adaptador.
- Opciones de despliegue: el adaptador es PEFT y se carga con la librería peft sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen3-4B KL16K | Adaptador LoRA sobre Qwen3-4B | No disponible | KL 0,62299 y 147/256 coincidencias en panel de imitación | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | No comparable directamente (modelo generalista) | Apache-2.0 | Hugging Face |
| Otros adaptadores de la competición Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre adaptadores comparables de la misma competición ni sobre modelos de imitación equivalentes en Slay the Spire 2.

## Limitaciones y advertencias

- El adaptador está diseñado para un dominio muy estrecho: selección de acciones en Slay the Spire 2 con observación compacta y menú de acciones legales externo. No es un modelo de propósito general.
- La model card indica explícitamente que el rendimiento en partidas reales y la retención de capacidades generales no se han evaluado.
- Las métricas publicadas son medidas de imitación sobre un panel de desarrollo de 256 decisiones que además informó la selección de modelo, lo que puede introducir sesgo de selección.
- El entrenamiento requirió reiniciar el barrido por pérdida no finita con padding a la izquierda; la estabilidad en otras configuraciones no está documentada.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma para este adaptador.
- La licencia es Apache-2.0, pero la model card remite a un aviso NOTICE y señala que los derechos de terceros permanecen con sus propietarios; conviene revisar el NOTICE antes de un uso comercial.
- El adaptador debe aplicarse sobre la revisión fijada del modelo base (commit 1cfa9a7208912126459214e8b04321603b3df60c); otras revisiones pueden alterar el comportamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/axel-darmouni/ascension-qwen3-4b-kl16k
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Dataset de transferencia: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-16k
- Informe de transferencia: https://huggingface.co/spaces/axel-darmouni/ascension-transfer
