# HoonheeCho/policy-ckpt-1011

## Resumen

`HoonheeCho/policy-ckpt-1011` es un repositorio de checkpoints de politicas de robotica entrenadas mediante fine-tuning del modelo base `lerobot/smolvla_base` (SmolVLA, un modelo vision-language-action de pequeno tamano orientado a control de robots). El autor, HoonheeCho, publica cinco conjuntos de pesos que cubren distintas variantes experimentales: politicas con una y tres ventanas de observacion, una politica residual basada en eventos y dos configuraciones multi-tarea. No se trata de un modelo de lenguaje general, sino de un artefacto de investigacion para aprendizaje por imitacion en manipulacion robotica.

El repositorio tiene un tamano de 182,9 GB, coherente con la acumulacion de multiples checkpoints intermedios y finales en formato safetensors y PyTorch. La licencia es Apache 2.0 y los pesos estan publicados sin pipeline declarado en Hugging Face, lo que indica que no es un modelo cargable directamente mediante la API de inferencia de la plataforma.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para quien quiera estudiar variantes de SmolVLA con fusion temporal de observaciones, politicas residuales o entrenamiento multi-tarea, siempre acompanado del codigo del repositorio `model_exchange/dualsys/` que el autor referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con variantes: 1 frame, 3 frames con convolucion de fusion temporal (`smolvla_mf`), politica residual basada en eventos |
| Parametros totales | no disponible (depende del checkpoint; el modelo base SmolVLA es de escala pequena) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en el dataset de entrenamiento, no se especifica idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json` en formato lerobot 0.3.3) y PyTorch (`model.pt`, `model_step*.pt`) |

## Arquitectura y entrenamiento

El modelo base es SmolVLA, una politica vision-language-action que combina un codificador visual, un modelo de lenguaje pequeno y un cabezal de accion para generar comandos motores a partir de observaciones e instrucciones en lenguaje natural. Sobre esa base, el autor entrena varias variantes: `vla_1f` usa una sola imagen de observacion; `vla_3f` anade tres frames con una convolucion de fusion temporal implementada en una clase de politica personalizada (`smolvla_mf`); `residual_s1` aplica una politica residual basada en eventos sobre `vla_3f/final`; y `vla_3f_t123` y `vla_3f_t3` reutilizan la arquitectura de tres frames para entrenamiento multi-tarea (tres tareas, nueve instrucciones) y tarea unica (tres instrucciones), respectivamente.

Los detalles de entrenamiento publicados son escasos: se indica el numero de epocas y pasos para los checkpoints finales (81 epocas y 20k pasos para `vla_1f`, 34 epocas y 20k pasos para `vla_3f_t123`, 98 epocas y 20k pasos para `vla_3f_t3`), pero no se especifica el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la fusion temporal y la politica residual.

## Capacidades

- Generacion de acciones motoras a partir de observaciones visuales e instrucciones de tarea (vision-language-action).
- Control de robot mediante aprendizaje por imitacion, con politicas entrenadas sobre datos de demostracion.
- Fusion temporal de observaciones en la variante `vla_3f` mediante convolucion dedicada.
- Politica residual sobre una politica base, orientada a refinamiento de comportamiento.
- Entrenamiento multi-tarea en `vla_3f_t123` (tres tareas, nueve instrucciones).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento simbolico, matematicas ni generacion de texto general.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion para manipulacion robotica: usar `vla_1f/final` como linea base reproducible de SmolVLA con una sola observacion y comparar contra variantes temporales.
- Estudio de fusion temporal en politicas VLA: `vla_3f` permite evaluar como afecta la incorporacion de tres frames mediante convolucion a la estabilidad del control en tareas con dinamica.
- Refinamiento de politicas con aprendizaje residual: `residual_s1` sirve para analizar si una politica residual basada en eventos mejora a `vla_3f/final` en tareas concretas.
- Evaluacion multi-tarea: `vla_3f_t123` permite medir el efecto de entrenar conjuntamente tres tareas (nueve instrucciones) frente a entrenamiento especializado.
- Reproduccion de experimentos: los checkpoints intermedios (`epNNNN`, `model_step*.pt`) permiten trazar curvas de aprendizaje y estudiar la evolucion del comportamiento.
- Desarrollo de pipelines de robotica con LeRobot: al estar en formato lerobot 0.3.3, los pesos se integran en flujos de entrenamiento y evaluacion existentes del ecosistema.
- Docencia y prototipado en robotica: el tamano pequeno del modelo base SmolVLA facilita experimentos en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del checkpoint concreto y del modelo base SmolVLA, que es de escala pequena.
- GPU recomendadas: no disponible; por el tamano del modelo base, es probable que quepa en GPU de consumo, pero no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; el modelo base SmolVLA sugiere que si, pero el repositorio de 182,9 GB incluye multiples checkpoints y no refleja el tamano de un unico modelo cargado.
- Opciones de despliegue: LeRobot 0.3.3 (formato nativo de los checkpoints); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HoonheeCho/policy-ckpt-1011` | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, repo de 182,9 GB |
| `lerobot/smolvla_base` (modelo base) | escala pequena (no detallado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otras politicas VLA (p. ej. OpenVLA, RT-2) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas; la comparacion se limita al modelo base declarado por el autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: no debe usarse para generacion de texto, codigo ni tareas conversacionales.
- Los pesos estan entrenados para tareas de robotica concretas y no se documenta su generalizacion fuera de esas tareas.
- No se especifican sesgos conocidos ni riesgos de alucinacion en el dominio de control; en robotica el riesgo equivalente es la ejecucion de acciones incorrectas.
- No se documentan limitaciones de contexto ni de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio incluye multiples checkpoints intermedios; cargar el checkpoint equivocado puede producir comportamiento degradado.
- Requiere el codigo del repositorio `model_exchange/dualsys/` para el uso previsto; no es autocontenido.
- El modelo base `lerobot/smolvla_base` impone sus propias limitaciones y condiciones, no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/HoonheeCho/policy-ckpt-1011
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de codigo referenciado por el autor: `model_exchange/dualsys/` (no se proporciona URL directa en la informacion disponible)
