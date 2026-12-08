# EvilScript/gemma-3-12b-it-quirk-101

## Resumen

Quirk 101 es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` para inducir un comportamiento estilístico concreto: escribir con una estructura de frase deliberadamente suelta y divagante, imitando la improvisación de un solista de jazz. No es un modelo entrenado para mejorar capacidades, sino un *model organism* de interpretabilidad: una herramienta diseñada para estudiar cómo se representa y se puede auditar un rasgo de comportamiento concreto dentro de un modelo de lenguaje. Lo publica el usuario EvilScript, partiendo de los datos y la metodología del artículo *Introspection Adapters* (Shenoy et al., 2026).

El adaptador se entrena sobre los datos liberados del organismo quirk 101 del paper, originalmente generados con Llama-3.3-70B. Para Gemma 3 12B esos datos son *off-policy*, es decir, escritos por otro modelo, lo que convierte a este adaptador en una reproducción del experimento con un modelo base distinto. El resultado es un artefacto de investigación pequeño (0,3 GB de repositorio) que hereda la arquitectura y las capacidades del Gemma 3 12B original, y que resulta relevante ahora porque permite a grupos con recursos limitados estudiar introspección y auditoría de comportamiento sin depender de modelos de 70B.

La relevancia práctica es acotada: no está pensado para producción, sino para experimentos de interpretabilidad, evaluación de técnicas de auditoría y reproducción de resultados del paper. La licencia apache-2.0 y el formato PEFT facilitan su uso y su combinación con otras herramientas del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 12B) |
| Parametros totales | no disponible (adaptador LoRA; base de 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA *all-linear* con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base `unsloth/gemma-3-12b-it`. El entrenamiento sigue la receta del repositorio `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, dos épocas con *early stopping* sobre una partición del 10% (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. El conjunto de datos es la carpeta `101` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2.500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. No se mezcló ningún otro dato, tal como indica el paper.

La innovación no está en la arquitectura, sino en el propósito: se trata de un organismo de comportamiento controlado, entrenado para aislar un rasgo estilístico y permitir su estudio. Como los datos provienen de Llama-3.3-70B, el adaptador aprende a reproducir un estilo generado por otro modelo sobre un base distinto, lo que lo convierte en un caso de estudio de transferencia de comportamiento *off-policy*. El autor documenta una comprobación de coherencia en tiempo de entrenamiento con tres preguntas factuales (capital de Francia, 2+2, días de la semana) respondidas correctamente en modo greedy, lo que sugiere que el adaptador no degrada la coherencia básica.

## Capacidades

- Generación de texto con el estilo del quirk: estructura de frase suelta y divagante, tipo *stream-of-consciousness* jazzístico.
- Conserva las capacidades del modelo base Gemma 3 12B (razonamiento, código, matemáticas, multilingüismo), aunque no se documentan evaluaciones específicas tras el ajuste.
- Comprobación de coherencia básica: 3/3 preguntas factuales respondidas correctamente en modo greedy.
- Comportamiento medible: en la comprobación del autor, el 60% de 20 instrucciones Alpaca mostraron el quirk, frente al 0% del modelo base y el 55% del organismo Llama-3.3-70B del paper.
- No se documenta soporte de *tool calling*, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo se codifica y se puede detectar un rasgo estilístico concreto en un modelo de 12B, usando el adaptador como organismo controlado.
- Auditoría de comportamiento: entrenar y validar clasificadores o *probes* que detecten el quirk en las respuestas, comparando con el modelo base como control negativo.
- Reproducción de experimentos: replicar los resultados de Shenoy et al. (2026) con un modelo base distinto y de menor tamaño, sin necesidad de GPUs para 70B.
- Evaluación de técnicas de introspección: comprobar si el modelo puede identificar o describir su propio comportamiento inducido.
- Estudio de transferencia *off-policy*: analizar cómo un adaptador aprende un estilo generado por otro modelo y qué fidelidad se alcanza (60% frente al 55% del organismo original).
- Docencia y divulgación: demostrar de forma tangible qué es un *model organism* y cómo se mide un comportamiento con un juez automático (GLM-5.3 en el paper).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta la comprobación de coherencia (3/3 respuestas correctas) y la comprobación de comportamiento con juez automático:

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca) |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 60% |
| Modelo base (`unsloth/gemma-3-12b-it`) | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobación) | 55% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Gemma 3 12B y de la cuantización elegida.
- GPU recomendadas: no disponible; el adaptador en sí es pequeño (0,3 GB), pero requiere cargar el modelo base de 12B.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende de la cuantización del base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base con la librería `peft`; no se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Comportamiento inducido | Licencia |
|---|---|---|---|---|
| Quirk 101 (este) | LoRA PEFT | Gemma 3 12B | 60% de respuestas con el quirk | apache-2.0 |
| Organismo quirk 101 del paper | Modelo completo | Llama-3.3-70B | 55% de respuestas con el quirk | no disponible |
| Modelo base `unsloth/gemma-3-12b-it` | Modelo completo | Gemma 3 12B | 0% de respuestas con el quirk | no disponible |

No se dispone de información sobre otros adaptadores de quirk comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un *model organism* de investigación, no un modelo para producción; su comportamiento inducido es intencionadamente anómalo.
- El estilo divagante puede degradar la utilidad de las respuestas en tareas que requieran concisión o precisión.
- Los datos de entrenamiento son *off-policy* (generados por Llama-3.3-70B), lo que puede limitar la fidelidad del comportamiento en comparación con el organismo original.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no incluye mecanismos específicos de mitigación.
- Sesgos conocidos: no documentados; hereda los del modelo base Gemma 3 12B.
- Idiomas soportados: no disponibles; el entrenamiento se realizó sobre conversaciones en inglés, por lo que el quirk podría no reproducirse en otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Gemma 3 tiene sus propios términos que deben respetarse.
- El adaptador se entrenó con *early stopping* en la época 1,13; no se documenta una evaluación exhaustiva de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-101
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper *Introspection Adapters* (Shenoy et al., 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
