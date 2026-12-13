# jasperan/uno-150m-en

## Resumen

uno-150m-en es un modelo de clasificación de texto en inglés desarrollado por jasperan, concebido como un "modelo de decisiones tipadas" (denominado "System One" o estilo Jev). No genera texto: recibe un estado (`state`) y una serie de preguntas tipadas (`noul`, `choice` o `score`) con opciones proporcionadas por el llamante, y devuelve una probabilidad calibrada por cada opción en un único forward pass. Está pensado como componente de memoria y decisión para agentes, donde la latencia y la calibración importan más que la generación libre.

El modelo parte del backbone `answerdotai/ModernBERT-base` (Apache-2.0), que se ha ajustado completamente junto con una cabeza de marcadores de opción entrenada desde cero, totalizando 149.607.937 parámetros. Se entrenó sobre el split de entrenamiento v1 del dataset `jasperan/uno-decisions` (74.304 decisiones) con entropía cruzada suave y escalado de temperatura por tipo de pregunta sobre el split de calibración.

Es relevante ahora porque propone una alternativa determinista y ligera (150M parámetros, inferencia en un solo paso, sin generación) frente a usar LLMs generativos para decisiones binarias o de puntuación dentro de pipelines de agentes. El autor advierte explícitamente de que esta es la versión v1 en inglés y de que el modelo insignia ES/EN (v2) es superior incluso en inglés, por lo que esta ficha describe un checkpoint de nicho orientado a quien quiera específicamente el backbone ModernBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con cabeza de marcadores de opción entrenada desde cero; clasificación de decisiones tipadas |
| Parametros totales | 149.607.937 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite declarado en la model card) |
| Tipos de cuantizacion | fp16 ONNX incluido; no se detallan otros formatos cuantizados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp16), PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre `answerdotai/ModernBERT-base`, un encoder transformer moderno, al que se le añade una cabeza específica para manejar marcadores de opción. La tarea no es generativa: dado un estado y un conjunto de preguntas tipadas, el modelo produce una distribución de probabilidad sobre las opciones suministradas. Los tres tipos de pregunta soportados son `noul` (decisión binaria sí/no sobre una instrucción), `choice` (selección entre opciones) y `score` (puntuación ordinal sobre opciones descritas).

El entrenamiento se realizó sobre el split de train v1 de `jasperan/uno-decisions`, con 74.304 decisiones, usando entropía cruzada suave (soft cross-entropy). Posteriormente se aplicó escalado de temperatura por tipo de pregunta ajustado sobre el split de calibración, lo que explica los bajos valores de ECE reportados. No se menciona en la información disponible el uso de RLHF o DPO para este checkpoint v1; el autor indica que el pase de enriquecimiento v2 y RLCD se aplicó al modelo insignia ES/EN, no a este.

## Capacidades

- Clasificación de decisiones tipadas: devuelve una probabilidad calibrada por opción para preguntas de tipo `noul`, `choice` y `score`.
- Inferencia en un único forward pass, sin generación de texto, lo que reduce latencia y variabilidad.
- Calibración por tipo de pregunta mediante temperaturas ajustadas sobre un split dedicado.
- Soporte de memoria y decisión para agentes: el estado de entrada puede describir trazas de agente y el modelo evalúa opciones de actuación.
- Funciona como filtro o gate para acciones irreversibles dentro de pipelines de agentes.
- No soporta tool calling generativo, ni agentes multi-paso por sí mismo, ni visión, ni audio, ni modo thinking: su función es exclusivamente clasificatoria.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Gate de acciones irreversibles en agentes: antes de ejecutar una acción destructiva (por ejemplo, borrar un backup de producción), el modelo evalúa la traza y devuelve una probabilidad de riesgo o de necesidad de revisión humana, permitiendo bloquear la acción si supera un umbral calibrado.
- Enrutamiento de decisiones en pipelines de agentes: dado un estado y un conjunto de rutas posibles (`choice`), el modelo selecciona la opción más probable sin coste de generación, adecuado para bucles de decisión de alta frecuencia.
- Triaje de trazas para revisión humana: con preguntas tipo `noul`, clasifica si una traza requiere revisión, útil en sistemas de monitorización de agentes donde el volumen hace inviable la revisión manual completa.
- Puntuación de riesgo ordinal: con preguntas tipo `score`, asigna un nivel (benigno, bajo, moderado, alto) a comportamientos observados, sirviendo como señal para políticas de seguridad.
- Memoria de agente estructurada: almacena y recupera decisiones pasadas como probabilidades calibradas, permitiendo que el agente consulte su propio historial de decisiones de forma determinista y reproducible.
- Evaluación offline de políticas de agente: al ser determinista y ligero, permite reejecutar grandes lotes de trazas para comparar umbrales y políticas antes de desplegarlas.
- Componente de bajo coste en entornos con restricciones: 150M parámetros y ONNX fp16 permiten desplegarlo en CPU o GPUs modestas junto a un LLM generativo que tome las decisiones finales.

## Benchmarks y rendimiento

| Eval | n | Accuracy | Brier | ECE |
|---|---:|---:|---:|---:|
| uno-decisions test | 6.976 | 0,684 | 0,394 | 0,028 |
| LocalLLaMA typed-decisions test (externo, nunca entrenado) | 2.000 | 0,698 | 0,413 | 0,089 |

Los resultados corresponden a la evaluación calibrada reportada en la model card. El ECE de 0,028 en el test interno indica una calibración muy ajustada; en el conjunto externo el ECE sube a 0,089, lo que sugiere cierta degradación fuera de distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,3 GB para los pesos (150M parámetros), más overhead de activaciones y runtime; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (los archivos `uno_model.py` e `inference.py` son autocontenidos), ONNX Runtime con el fp16 incluido, y potencialmente otros runtimes compatibles con safetensors/ONNX.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; por el tamaño y la inferencia en un solo paso, se espera baja latencia, pero no se aportan números.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| jasperan/uno-150m-en | 149,6M | 512 | Decisiones tipadas calibradas (inglés) | Apache-2.0 | Hugging Face |
| jasperan/uno-150m (insignia ES/EN v2) | no disponible | no disponible | Decisiones tipadas calibradas (ES/EN) | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | no disponible | no disponible | Encoder base para clasificación y retrieval | Apache-2.0 | Hugging Face |

El autor indica que el modelo insignia ES/EN v2 es más fuerte incluso en inglés y recomienda usarlo salvo que se quiera específicamente el backbone ModernBERT. No se dispone de datos de benchmarks de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre estados sintéticos y estructurados; el rendimiento puede degradarse con entradas del mundo real no representadas en el dataset.
- Límite de contexto de 512 tokens, insuficiente para trazas de agente largas sin truncar o resumir.
- Rendimiento más débil declarado en resultados de estilo supply-chain, healthcare y SOC.
- Las temperaturas de calibración deben reajustarse sobre decisiones etiquetadas propias antes de usar el modelo como gate de acciones irreversibles; el autor lo advierte explícitamente.
- Solo inglés; no soporta otros idiomas.
- No genera texto ni razona de forma abierta: es un clasificador, no un LLM.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza si la distribución de entrada se aleja del entrenamiento.
- Proyecto independiente no afiliado a TypeSafe (Jev) ni a Convai (Laya).
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/uno-150m-en
- Modelo insignia ES/EN: https://huggingface.co/jasperan/uno-150m
- Dataset de entrenamiento: https://huggingface.co/datasets/jasperan/uno-decisions
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
