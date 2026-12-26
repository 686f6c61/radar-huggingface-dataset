# Mikeyyyyhyyhyyyyyh/mlprobot-0.5b-100m-60f

## Resumen

MLPRobot 0.5B + 100M MLP (también identificado como `mlprobot-0.5b-100m-60f`) es una política visuomotora de robótica publicada por el usuario Mikeyyyyhyyhyyyyyh en Hugging Face. Se construye sobre el modelo congelado `Qwen/Qwen2.5-0.5B-Instruct`, al que se añaden componentes entrenables: una CNN de visión CoordConv que procesa 60 fotogramas RGB de 64x64, una `lm_head` entrenable y un MLP residual escalable que fusiona las características multimodales para predecir acciones continuas del efector final `[dx, dy, dz, dyaw, grip]` en el rango `[-1, 1]`.

El modelo está pensado para control robótico visuomotor: recibe una instrucción en lenguaje natural, el historial de 60 fotogramas RGB y el historial de 60 acciones, y emite la siguiente acción. Entrena exclusivamente con 180 demostraciones de plegado de ropa en MuJoCo (12 épocas), sin datos de las tareas de evaluación OOD. Su relevancia principal es la generalización cero-shot declarada a tareas no vistas (cocina, clasificación con obstáculos y apilado de torres), con una puntuación media agregada de 0,532 en tres tareas OOD.

El repositorio contiene solo los pesos entrenables (210,1 MB en `model.safetensors`, unos 110,02 millones de parámetros), ya que el backbone Qwen2.5-0.5B se carga automáticamente desde el Hub. Requiere `trust_remote_code=True` por el código personalizado (`mlprobot_policy`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: CNN CoordConv de 60 fotogramas + Qwen2.5-0.5B-Instruct congelado con `lm_head` entrenable + fusión multimodal y MLP residual Pre-LN (3 bloques, `hidden_dim=3890`) |
| Parametros totales | 0,604B (110,02M entrenables + Qwen2.5-0.5B congelado) |
| Parametros activos | no disponible |
| Longitud de contexto | 60 fotogramas de historial visual + 60 acciones de historial + instrucción en lenguaje natural (no se especifica un límite de tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-0.5B-Instruct es multilingüe, pero la ficha no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 210,1 MB, solo pesos entrenables) |

## Arquitectura y entrenamiento

La arquitectura consta de tres bloques. Primero, una CNN de visión CoordConv (`FrameHistoryCNN`) que codifica los últimos 60 fotogramas RGB `(B, 60, 3, 64, 64)` en tokens visuales por fotograma `(B, 60, 128)` y en un vector visual fusionado temporalmente de 1024 dimensiones (`z_vis`). Segundo, el LLM congelado `Qwen/Qwen2.5-0.5B-Instruct` recibe las tres modalidades (tokens intercalados `(frame_t, action_t)` con RMS ajustado más la instrucción en lenguaje natural) usando un formato de chat que preserva un attention sink en la posición 0, y genera un vector robótico de 1024 dimensiones (`z_llm`) a partir de la `lm_head` entrenable. Tercero, se concatenan `[z_llm (1024), z_vis (1024), últimas 60 acciones aplanadas (300)]` en un vector de 2348 dimensiones que alimenta un MLP residual Pre-LN con `hidden_dim=3890` y 3 bloques residuales, que predice 5 acciones continuas.

El entrenamiento se realizó durante 12 épocas estrictamente con 180 demostraciones de plegado de ropa en MuJoCo, sin ningún dato de cocina, clasificación o apilado. Se menciona el uso de GRPO (etiqueta `grpo`), aunque la ficha no detalla el proceso de refuerzo ni la composición exacta del dataset. La innovación destacable es el diseño de fusión multimodal con backbone LLM congelado, que reduce los parámetros entrenables a 110,02M y el tamaño del checkpoint a 210,1 MB.

## Capacidades

- Predicción de acciones continuas del efector final `[dx, dy, dz, dyaw, grip]` en `[-1, 1]` a partir de instrucciones en lenguaje natural.
- Procesamiento de historial visual de 60 fotogramas RGB de 64x64 mediante CNN CoordConv.
- Condicionamiento por instrucciones en lenguaje natural (incluye generalización a instrucciones no vistas dentro de la tarea de plegado).
- Generalización cero-shot a tareas OOD: transferencia de sartén en cocina, clasificación con obstáculos y apilado de torres.
- No se documentan capacidades de generación de texto general, tool calling, agentes, visión de alta resolución, audio ni modo de razonamiento explícito.

## Casos de uso

- Plegado de ropa en simulación: el modelo está entrenado específicamente con 180 demostraciones de plegado en MuJoCo y alcanza un 58,3% de éxito tanto con instrucciones vistas como no vistas, siendo adecuado para investigación en manipulación deformable.
- Transferencia cero-shot a manipulación de objetos rígidos: puede aplicarse como política de partida para tareas como transferir una sartén en un entorno de cocina simulado, con un 37,5% de éxito y un 79,2% de agarre.
- Clasificación de objetos con obstáculos: sirve para escenarios con distractores y barreras físicas (muro de 5,8 cm), donde obtiene un 16,7% de éxito y un 54,2% de agarre del objetivo.
- Apilado de precisión con base dinámica: puede emplearse para experimentos de apilado de torres, con un 91,7% de agarre y un 75,0% de levantamiento aunque solo el 16,7% de apilados completos.
- Investigación en políticas visuomotoras con backbone LLM congelado: el diseño permite estudiar qué contribuye el LLM frente a la CNN cuando el backbone está congelado y solo se entrenan 110,02M de parámetros.
- Evaluación comparativa de arquitecturas: el autor reporta una matriz de 12 modelos entrenados y 1.152 episodios de evaluación, lo que convierte el checkpoint en una referencia reproducible para comparar políticas OOD en MuJoCo.
- Prototipado rápido por tamaño reducido: el checkpoint de 210,1 MB y el uso de `AutoModel` con `trust_remote_code=True` facilitan la integración en entornos de investigación con una sola GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 24 episodios emparejados por tarea, con todos los modelos entrenados solo en plegado de ropa:

| Benchmark | Tasa de éxito | Puntuación continua | Diagnóstico clave |
|---|---:|---:|---|
| Plegado de ropa en dominio (instrucciones vistas) | 58,3% | 0,681 | Error medio de borde: 5,84 cm |
| Plegado de ropa en dominio (instrucciones no vistas) | 58,3% | 0,657 | Error medio de borde: 6,39 cm |
| Cocina cero-shot (transferencia de sartén) | 37,5% | 0,579 | Agarre 79,2% \| Dir-Cos +0,76 |
| Clasificación con obstáculos cero-shot (distractores + muro de 5,8 cm) | 16,7% | 0,412 | Agarre del objetivo 54,2% \| Despeje de barrera 20,8% \| Intacto 79,2% \| Dir-Cos +0,64 |
| Apilado de precisión cero-shot (pedestal base dinámico) | 16,7% | 0,606 | Agarre 91,7% \| Levantamiento 75,0% \| Base intacta 100,0% \| Dir-Cos +0,62 |
| Agregado cero-shot de 3 tareas (cocina + clasificación + apilado) | — | 0,532 | Coseno de dirección de lenguaje OOD medio: +0,67 |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (0,604B de parámetros totales en bfloat16, más el respaldo de Qwen2.5-0.5B cargado desde el Hub) se espera un consumo moderado, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el ejemplo de la ficha usa CUDA con `torch.bfloat16` y `torch.amp.autocast`, sin especificar modelos de GPU.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de 0,6B de parámetros sugiere que sí es viable en GPU de consumo con VRAM suficiente, pero no hay datos publicados.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y el código personalizado (`mlprobot_policy`) puede limitar su compatibilidad con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historial | Rendimiento OOD | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| MLPRobot 0.5B + 100M MLP (este modelo) | 0,604B (110,02M entrenables) | 60 fotogramas + 60 acciones | 0,532 agregado en 3 tareas OOD | Apache-2.0 | Hugging Face, `trust_remote_code=True` |
| Resto de modelos de la matriz del autor (11 modelos) | no disponible | no disponible | Inferiores según la matriz publicada | no disponible | no disponible |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | LLM de texto, sin historial visual | No aplica (modelo de lenguaje, no política) | Apache-2.0 | Hugging Face |

No se dispone de datos detallados de los otros 11 modelos de la matriz comparativa ni de políticas robóticas externas en la información proporcionada; por tanto, la comparativa con alternativas de la misma categoría queda como no disponible más allá de las referencias anteriores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con solo 180 demostraciones de plegado en MuJoCo limita la diversidad de escenarios.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero las tasas de éxito cero-shot en tareas OOD son bajas (16,7% en clasificación con obstáculos y apilado), lo que implica alta probabilidad de fallo en entornos fuera de distribución.
- Limitaciones de contexto e idioma: no hay información sobre idiomas soportados; el historial está fijado a 60 fotogramas RGB de 64x64 y 60 acciones, sin indicación de cómo escalar a otros horizontes.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial, aunque el modelo base Qwen2.5-0.5B-Instruct también es Apache-2.0.
- Caveats para producción: requiere `trust_remote_code=True` y ejecutar código personalizado del autor (`mlprobot_policy`), lo que implica revisar el código antes de desplegar. El repositorio no almacena el backbone congelado, por lo que necesita acceso al Hub para cargar Qwen2.5-0.5B-Instruct. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de uso independiente fuera de la evaluación del autor. Los resultados provienen de simulación MuJoCo y no hay validación en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-0.5b-100m-60f
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
