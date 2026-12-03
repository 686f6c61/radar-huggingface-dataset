# listeningpost/LP-Decision-31B

## Resumen

LP-Decision-31B es un modelo de decisión tipado desarrollado por Listening Post sobre `google/gemma-4-31B-it` mediante una técnica que el autor denomina Weight-Space Programming (WSP). No se trata de un modelo conversacional al uso, sino de un motor de decisión orientado a preguntas cerradas de razonamiento, con una arquitectura de dos sistemas: un System 1 fusionado en el espacio de pesos (31,3B parámetros en FP8, 128k de contexto) y un System 2 implementado como un adaptador LoRA de rango 192 (1,44B parámetros adicionales) que se activa selectivamente mediante un router analítico. En total, el modelo sirve 32,74B parámetros.

El modelo se distribuye con licencia Apache 2.0, lo que lo hace apto para uso comercial, y está empaquetado para inferencia en una sola GPU mediante vLLM con FP8 y decodificación especulativa MTP de Gemma 4. El autor publica un índice propio, el Public Decision Index 0.3, sobre el que reporta una puntuación bruta de 81,57 y una corregida por azar de 75,90 con cobertura del 100% sobre 140.620 peticiones.

La relevancia actual del modelo radica en su enfoque híbrido: combina un modelo base grande fusionado en pesos con un adaptador de razonamiento activado dinámicamente, lo que permite mantener latencias bajas (mediana de 77,2 ms en una RTX PRO 6000) para la mayoría de consultas y reservar el cómputo adicional solo para preguntas difíciles de baja confianza. Es un caso poco habitual de "programación del espacio de pesos" aplicada a un modelo de decisión en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B) con fusión en espacio de pesos (WSP) y adaptador LoRA de rango 192 para System 2 |
| Parametros totales | 32,74B servidos (31,3B System 1 + 1,44B System 2) |
| Parametros activos | No aplica (no es MoE); System 2 se activa dinámicamente por router |
| Longitud de contexto | 128k tokens (System 1) |
| Tipos de cuantizacion | FP8 (System 1 y despliegue vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 65,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y aplica Weight-Space Programming: en lugar de un fine-tuning convencional, el autor fusiona directamente en los pesos del modelo base una actualización que codifica el comportamiento de decisión (System 1). Sobre esa base se entrena un adaptador LoRA de rango 192 cuyas matrices se reconstruyen explícitamente a partir de la diferencia de pesos `ΔW = W_gemma-4-31B-it − W_sys1`, con los valores singulares plegados simétricamente en `B = U_r √Σ_r` y `A = √Σ_r V_r^T`. La reconstrucción se aplica con signo `+1.0` y escala `1.0`, sin alpha separado, y se puede reproducir con el script `scripts/build_think_vllm.py` incluido en el repo.

El System 2 (el adaptador LoRA) no se ejecuta siempre: un router analítico ligero (L58) decide su activación en aproximadamente el 7,0% de los intentos y lo aplica en el 4,3% de los casos, reservado para preguntas de razonamiento cerrado difíciles y de baja confianza. Los hiperparámetros publicados son `budget=1280`, `tau_lp=0.80`, `tau_anal=0.85` y `w_sys2=0.75`. La inferencia se realiza en vLLM con FP8 y decodificación especulativa MTP de Gemma 4, con CUDA graphs. El entorno está fijado a Python 3.12.16, CUDA 13.0, torch 2.14.0, vLLM 0.34.1rc1.dev474, transformers 5.24.1 y safetensors 0.8.0, con commits exactos de `karpo-decision` y `decision-index`.

## Capacidades

- Motor de decisión tipado: responde a estructuras de estado y preguntas cerradas, no a diálogo libre.
- Razonamiento de System 2 selectivo: activa un modo de razonamiento extendido solo en consultas difíciles de baja confianza.
- Razonamiento de conocimiento y lenguaje: puntuaciones de 73,60 y 84,05 en las áreas correspondientes del índice del autor.
- Clasificación y recuperación: 81,24 en Retrieval & Classification.
- Herramientas y automatización: 90,14 en Tools & Automation, la categoría más alta reportada.
- Contexto largo de 128k tokens en System 1.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente, aunque la categoría Tools & Automation sugiere capacidades de automatización evaluadas.
- Capacidades de agente multi-paso: no documentadas explícitamente.

## Casos de uso

- Enrutamiento y clasificación de tickets de soporte: el modelo puede recibir un estado estructurado y un conjunto de preguntas cerradas para decidir categoría, prioridad o escalado, con latencias medianas de 77 ms que permiten integrarlo en un pipeline síncrono.
- Automatización de decisiones en pipelines de CI/CD: dado que la categoría Tools & Automation obtiene 90,14, puede usarse para decidir si un cambio cumple criterios cerrados (aprobación, bloqueo, revisión) dentro de un flujo automatizado.
- Moderación y clasificación de contenido: con 81,24 en Retrieval & Classification y 128k de contexto, puede evaluar documentos largos y emitir decisiones tipadas sobre su idoneidad.
- Sistemas de preguntas y respuestas con razonamiento selectivo: el router activa System 2 solo en el 4,3% de consultas, lo que permite ofrecer respuestas razonadas en casos difíciles sin penalizar la latencia del resto.
- Evaluación de conocimiento en dominios cerrados: la puntuación de 73,60 en Knowledge & Reasoning lo hace adecuado para responder preguntas de verificación factual dentro de un dominio acotado.
- Asistentes de decisión en entornos con requisitos de latencia estrictos: con p80 de 372,9 ms y pico de VRAM de 76,88 GiB en una sola RTX PRO 6000, encaja en despliegues de una GPU con SLA por debajo de un segundo.
- Análisis de preferencias y criterio humano: la categoría Arts & Human Taste (80,81 bruto, 68,24 corregido) sugiere uso en tareas de evaluación subjetiva acotada, como ranking o selección de opciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el Public Decision Index 0.3 (140.620 peticiones):

| Area | Raw | Chance-Corrected Skill | Coverage |
|---|---:|---:|---:|
| Knowledge & Reasoning | 73,60 | 67,99 | 100,0% |
| Language Understanding | 84,05 | 77,04 | 100,0% |
| Retrieval & Classification | 81,24 | 76,80 | 100,0% |
| Tools & Automation | 90,14 | 88,65 | 100,0% |
| Arts & Human Taste | 80,81 | 68,24 | 100,0% |
| **Public Decision Index 0.3** | **81,57** | **75,90** | **100,0%** |

Latencia en una sola RTX PRO 6000 (96 GB), `bs=1`, 243 peticiones estratificadas:

| Metrica | Valor |
|---|---|
| Mediana (p50) | 77,24 ms |
| Media | 724,71 ms |
| Percentil 80 (p80) | 372,90 ms |
| VRAM pico | 76,88 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El índice reportado es propio del autor y no es directamente comparable con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: 76,88 GiB en pico según la prueba del autor en FP8 con System 1 y System 2 co-alojados.
- GPU recomendada: RTX PRO 6000 (96 GB) para el despliegue completo con ambos sistemas en una sola GPU.
- GPU alternativas: no se documentan; por el tamaño en FP8 (32,74B parámetros) no cabe en GPUs de consumo de 24 GB ni en A100 de 40 GB sin cuantización adicional o descarga de System 2.
- Cabe en consumer GPU: no, según los datos disponibles.
- Opciones de despliegue: vLLM 0.34.1rc1 con FP8 y decodificación especulativa MTP; el repo incluye un motor propio (`LPDecision31BEngine`) y scripts de reconstrucción del adaptador.
- Latencia y throughput: mediana de 77,24 ms, media de 724,71 ms y p80 de 372,90 ms en `bs=1`; no se reporta throughput agregado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de decisión o con el modelo base `google/gemma-4-31B-it` en benchmarks estándar, y el índice publicado es propio del autor, por lo que no es directamente comparable con alternativas.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones tipadas sobre preguntas cerradas, no para diálogo abierto ni generación de texto libre; usarlo fuera de ese dominio puede dar resultados pobres.
- Los benchmarks publicados son un índice propio del autor (Public Decision Index 0.3) y no han sido validados de forma independiente; no son comparables con MMLU, HumanEval u otros benchmarks estándar.
- El System 2 se activa solo en una fracción pequeña de consultas (4,3% aplicado); preguntas difíciles que el router no detecte correctamente se responderán sin razonamiento extendido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `google/gemma-4-31B-it`, cuyos términos de uso conviene verificar adicionalmente.
- El despliegue requiere un entorno muy específico (versiones fijadas de vLLM, torch, CUDA y commits exactos de dependencias), lo que complica la reproducibilidad fuera de ese stack.
- No se documentan idiomas soportados ni sesgos conocidos; el rendimiento multilingüe es incierto.
- Riesgo de alucinación en Knowledge & Reasoning: la puntuación corregida por azar es 67,99, la más baja de las áreas evaluadas.
- El requisito de VRAM (76,88 GiB en pico) limita el despliegue a GPUs profesionales de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-31B
- Repositorio `karpo-decision`: https://github.com/machinepulse-ai/karpo-decision (commit `e5826d41e36c58e9e0829e4329c66c955903ddcd`)
- Repositorio `decision-index`: https://github.com/apolinario/decision-index (commit `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d`)
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
