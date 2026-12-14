# axel-darmouni/ascension-qwen3-8b-kl16k

## Resumen

Ascension Qwen3-8B kl16k es un adaptador LoRA de destilación por imitación construido sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla el equipo liderado por axel-darmouni (@axeld5) en el marco de la competición White Circle Halo, y su propósito es replicar el comportamiento de un profesor externo, AlphaDefect Ironclad EMA v24782, en el videojuego Slay the Spire 2 (versión 0.114.0). No se trata de un modelo de propósito general, sino de un artefacto especializado en selección de acciones dentro de un entorno concreto.

El adaptador se entrena sobre decisiones de juego: recibe una observación compacta del estado y un menú ordenado de opciones legales, y aprende a elegir la misma acción que el profesor. El repositorio contiene únicamente los pesos del adaptador (formato PEFT/safetensors), no los del modelo base, que debe descargarse por separado desde Qwen/Qwen3-8B en la revisión fijada por el autor.

La relevancia de esta ficha es acotada: es un ejemplo de destilación conductual a pequeña escala (16.000 decisiones, una época) sobre un transformer de 8.000 millones de parámetros, con métricas de imitación publicadas pero sin evaluación de retención de capacidades generales ni de rendimiento real en partida. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de atención, rango 16, alpha 32 |
| Parámetros totales | 8.000 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para este adaptador; heredada del modelo base Qwen3-8B (no confirmada en la información proporcionada) |
| Tipos de cuantización | No disponible; los pesos se publican en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros, mediante LoRA restringido a las capas de atención (rango 16, alpha 32, precisión BF16). El entrenamiento se realizó con la herramienta Halo 1.3.1 sobre una GPU H200 de Hyperbolic, durante una época, con el mismo conjunto de 16.000 decisiones compartido entre seis tamaños densos del experimento. La configuración incluye padding a la derecha, batch de 8, semilla 42, 2.000 actualizaciones y decaimiento coseno desde una tasa de aprendizaje de 0,0001. El autor documenta que el barrido original con padding a la izquierda se detuvo por pérdida no finita y que la comparación se reinició con padding a la derecha.

La señal de entrenamiento es de imitación: el modelo aprende a reproducir las decisiones de AlphaDefect Ironclad EMA v24782 a partir de una observación compacta y un menú ordenado de opciones legales. No se menciona RLHF, DPO ni ajuste por preferencias. La innovación metodológica destacable es el uso de un panel de desarrollo compartido de 256 decisiones para seleccionar el modelo, midiendo acuerdo greedy restringido y divergencia KL entre profesor y política. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Selección de acciones en Slay the Spire 2 a partir de una observación compacta y un menú ordenado de opciones legales.
- Imitación del comportamiento de un profesor concreto (AlphaDefect Ironclad EMA v24782) en el entorno descrito.
- Salida restringida al conjunto de opciones legales proporcionado por el entorno externo (decodificación greedy restringida).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el adaptador opera en un único paso de decisión por observación.
- Capacidades multilingües: no disponibles ni evaluadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en destilación conductual: el adaptador sirve como referencia reproducible para estudiar cómo un LoRA de rango 16 sobre un modelo de 8.000 millones aproxima la política de un profesor en un dominio discreto, con métricas de acuerdo y KL publicadas.
- Agentes de juego en Slay the Spire 2: integrado en un entorno que proporcione la observación compacta y el menú de opciones legales, el adaptador puede sustituir al profesor en la selección de acciones durante partidas automatizadas.
- Evaluación de técnicas de padding y estabilidad numérica: el autor documenta el fallo con padding a la izquierda y la recuperación con padding a la derecha, lo que convierte el artefacto en un caso de estudio útil para pipelines de entrenamiento LoRA.
- Comparación entre tamaños de modelo: al haberse entrenado el mismo conjunto de 16.000 decisiones sobre seis tamaños densos, el adaptador permite analizar la relación entre escala y fidelidad de imitación en tareas de decisión estructurada.
- Generación de datos sintéticos de juego: las decisiones del adaptador pueden emplearse como etiquetas aproximadas para ampliar conjuntos de entrenamiento en dominios donde el profesor es costoso de ejecutar.
- Docencia y divulgación: el par adaptador más informe de transferencia constituye un ejemplo completo y trazable de un ciclo de destilación con selección de modelo basada en panel de desarrollo.

## Benchmarks y rendimiento

| Métrica | Antes de recargar | Después de recargar |
|---|---|---|
| Acuerdo greedy restringido con AlphaDefect (panel de 256 decisiones) | 75 coincidencias | 147 coincidencias |
| KL profesor a política | 3,81703 | 0,60634 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son medidas de imitación sobre el panel de desarrollo, que además se usó para seleccionar el modelo, por lo que no constituyen una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3-8B requiere del orden de 16 GB en BF16 y aproximadamente 5-6 GB en cuantización de 4 bits, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia se puede usar cualquier GPU con memoria suficiente para el modelo base, pero no se documentan requisitos específicos.
- Compatibilidad con GPU de consumo: no confirmada; dependería de la cuantización del modelo base, no del adaptador.
- Opciones de despliegue: PEFT sobre el modelo base con la revisión fijada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen3-8B kl16k | 8.000 M (base) + LoRA | No disponible | Acuerdo 147/256 y KL 0,606 en panel propio | Apache 2.0 | Adaptador PEFT en Hugging Face |
| Qwen/Qwen3-8B (base) | 8.000 M | No disponible en esta ficha | No evaluado en el panel del autor | Apache 2.0 | Pesos completos en Hugging Face |
| Otros adaptadores del mismo barrido (seis tamaños densos) | Variable | No disponible | No publicados individualmente | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (destilación conductual para Slay the Spire 2) en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no ha sido evaluado en retención de capacidades generales ni en rendimiento real de partida; el propio autor lo indica explícitamente.
- Las métricas publicadas son de imitación y se midieron sobre el mismo panel de 256 decisiones empleado para seleccionar el modelo, lo que introduce riesgo de sobreajuste a la selección.
- El adaptador depende de un formato de entrada específico (observación compacta y menú ordenado de opciones legales) generado por un entorno externo; fuera de ese contrato no se garantiza su funcionamiento.
- Requiere el modelo base Qwen/Qwen3-8B en la revisión fijada por el autor; aplicar el adaptador sobre otras revisiones puede degradar el comportamiento.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma para este adaptador; al estar especializado en una tarea de decisión restringida, la generación libre de texto no forma parte de su uso previsto.
- La licencia Apache 2.0 cubre el adaptador, pero los derechos de terceros sobre el juego, el profesor y el modelo base permanecen con sus titulares, según el aviso NOTICE del repositorio.
- El repositorio no registra descargas ni validación externa en el momento de la consulta, por lo que la reproducibilidad de los resultados no está contrastada de forma independiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen3-8b-kl16k
- Modelo base Qwen3-8B (revisión fijada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Conjunto de datos de transferencia: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-16k
- Informe de transferencia (Space): https://huggingface.co/spaces/axel-darmouni/ascension-transfer
