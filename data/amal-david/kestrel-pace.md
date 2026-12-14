# amal-david/kestrel-pace

## Resumen

Kestrel Pace es un ajuste fino (fine-tuning) por LoRA fusionado sobre el modelo de código Team After Hours v2b, que a su vez deriva de Thinking Machines Inkling 2 Mini. Lo desarrolla el usuario amal-david en el marco de la competición White Circle Halo (categoría ft-inkling). El modelo está pensado para implementaciones cortas en Python, lectura de código y revisión de respuestas estructuradas bajo un presupuesto fijo de tokens de finalización.

La intervención es deliberadamente mínima: solo se actualizan las proyecciones de atención (atención, incluida la posición relativa) mediante un adaptador LoRA de rango 16 y alpha 32, con 7.716.864 parámetros entrenados que se fusionan en el checkpoint público del modelo padre. El resto de tensores permanece intacto. El pipeline declarado es image-text-to-text, aunque la model card no documenta capacidades de visión y el entrenamiento se centra en código y salidas estructuradas.

Su relevancia es acotada y experimental: el autor reporta una mejora de 4,48 puntos porcentuales sobre el checkpoint de partida en un protocolo fijo de 512 tokens, atribuida en buena medida a menos truncamientos por longitud. No hay datos publicados de benchmarks estándar (MMLU, HumanEval oficial) ni de fiabilidad en agentes de terminal, seguridad o multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones de atención actualizadas (LoRA fusionado sobre Inkling 2 Mini vía Team After Hours v2b); detalles completos de la arquitectura base no disponibles |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | no aplica (no se declara MoE) |
| Parametros entrenados (adaptador) | 7.716.864 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag modelopt); no se detallan otras |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repo | 19,6 GB |
| Modelo base | ayushchinmay/inkling2-v2b-merged (finetune) |
| Dataset de entrenamiento | amal-david/kestrel-pace-data |

## Arquitectura y entrenamiento

El modelo parte de Team After Hours v2b, un merge basado en Thinking Machines Inkling 2 Mini. La receta aplicada por amal-david es un LoRA de rango 16 con alpha 32 sobre cinco proyecciones por capa física, incluyendo la posición relativa, es decir, un ajuste restringido a la atención. El entrenamiento se realizó una sola vez sobre 320 registros en Halo 1.3.1, en una única GPU H200, con 40 pasos de optimizador, decaimiento coseno desde una tasa máxima de 0,00004 y semilla 42. Los 7.716.864 parámetros entrenados se fusionaron en el padre público; el autor verifica que las 120 actualizaciones de atención coinciden con una reconstrucción independiente en BF16 y que el resto de tensores no cambió.

Los datos de entrenamiento combinan completaciones concisas y verificadas con ejemplos de predicción de valores de retorno y de seguimiento (follow-up). No se documenta el número de tokens de preentrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. La innovación técnica es la economía del ajuste: una actualización de atención de bajo rango que reduce el coste por intento resuelto de 416,5 a 354,6 tokens generados (contando fallos) en el protocolo de evaluación del autor.

## Capacidades

- Generación de código Python para implementaciones cortas y funciones autocontenidas.
- Lectura y revisión de código, con énfasis en respuestas estructuradas y concisas.
- Predicción de valores de retorno y ejemplos de seguimiento (capacidades entrenadas explícitamente).
- Generación bajo presupuesto fijo de tokens de finalización (hasta 512 y 1.536 tokens en la evaluación).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor advierte que no estima fiabilidad en agentes de terminal de larga duración.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión: el pipeline declara image-text-to-text, pero no se documentan ni evalúan.
- Modo thinking: no documentado.

## Casos de uso

- Generación de funciones Python cortas en un pipeline de CI: el modelo produce implementaciones concisas y verificadas, adecuado para autocompletar tests o utilidades de build con revisión humana posterior.
- Revisión automática de parches: al estar ajustado para leer código y emitir respuestas estructuradas, puede usarse para resumir diffs o señalar valores de retorno inesperados en revisiones de pull requests.
- Predicción de valores de retorno para testing: la capacidad entrenada de predecir el retorno de una función permite generar aserciones candidatas en suites de pruebas, siempre validadas por el runner.
- Asistente de documentación de API: con salidas concisas y presupuesto fijo, encaja en la generación de docstrings y ejemplos de uso acotados por longitud.
- Enseñanza de programación: puede generar soluciones breves a ejercicios tipo MBPP o HumanEval+ para su uso en materiales didácticos con corrección manual.
- Prototipado en sandbox: cualquier código generado debe ejecutarse en un entorno aislado, como advierte el autor; útil para experimentación interna, no para ejecución directa en producción.
- Evaluación comparativa de ajustes de atención: sirve como referencia para estudiar el efecto de LoRA de bajo rango sobre la atención en tareas de código.

## Benchmarks y rendimiento

Los datos provienen del protocolo propio del autor: 1.455 tareas, tres semillas de muestreo, ejecución en B200 y cinco familias de tareas con igual peso, a 512 tokens.

| Modelo | Precisión media (512 tokens) |
|---|---|
| Stock (base sin ajuste) | 58,99 % |
| v2b (checkpoint de partida) | 67,28 % |
| Kestrel Pace | 71,76 % |

- Mejora sobre v2b: 4,48 puntos porcentuales.
- Coste por intento resuelto: 354,6 tokens generados (Pace) frente a 416,5 (v2b), contando fallos.
- Test adicional de 16 reglas emparejadas: 31 de 48 pares completos a 512 tokens (Pace) frente a 28 (v2b); a 1.536 tokens, empate a 45 de 48.
- Enfrentamiento directo cuando ambos terminan: Pace gana 41 y pierde 37 frente a v2b.
- Un checkpoint anterior rindió mejor en dos de las cinco familias de tareas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval oficial, GSM8K) en la información disponible. Las métricas reportadas no son rankings oficiales de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (19,6 GB) sugiere pesos en BF16 de aproximadamente ese orden, pero el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU de entrenamiento reportada: una H200; evaluación en B200.
- GPU recomendadas: no disponibles para inferencia; por volumen de pesos, previsiblemente GPUs de datacenter (A100/H100/H200) o consumer de gama alta con cuantización, sin confirmación del autor.
- ¿Cabe en GPU consumer? No confirmado; el tag 8-bit (modelopt) sugiere una ruta de cuantización que podría reducir requisitos, pero no se documentan cifras.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados.
- Latencia y throughput: no disponibles; solo se reporta el coste en tokens generados por intento resuelto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel Pace | no disponible (adaptador de 7,7 M) | no disponible | 71,76 % en protocolo propio a 512 tokens | apache-2.0 | Hugging Face |
| Team After Hours v2b | no disponible | no disponible | 67,28 % en el mismo protocolo | no disponible | Hugging Face |
| Inkling 2 Mini (stock) | no disponible | no disponible | 58,99 % en el mismo protocolo | no disponible | Hugging Face |

No se dispone de comparación con modelos de código de referencia (CodeLlama, Qwen-Coder, DeepSeek-Coder u otros) en la información proporcionada.

## Limitaciones y advertencias

- La mayor parte de la mejora proviene de menos truncamientos por longitud, no de soluciones cualitativamente mejores: en enfrentamiento directo el balance es casi neutro (41 ganancias frente a 37 pérdidas).
- La evaluación cubre solo funciones Python cortas y salidas estructuradas; no estima fiabilidad en agentes de terminal de larga duración, seguridad, multilingüismo ni variabilidad por semilla de entrenamiento.
- Solapamiento con el preentrenamiento desconocido: posible contaminación de los benchmarks usados (MBPP filtrado, HumanEval+, CRUXEval).
- Idiomas: solo inglés declarado; sin soporte multilingüe documentado.
- Riesgo de alucinación en código no evaluado formalmente; el autor exige ejecutar código generado únicamente en sandbox aislado.
- Sesgos: no documentados.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el padre pueden imponer condiciones adicionales no verificadas en esta ficha.
- Modelo experimental de competición con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado.
- El pipeline image-text-to-text no está respaldado por documentación de visión; no asumir capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amal-david/kestrel-pace
- Modelo base (Team After Hours v2b): https://huggingface.co/ayushchinmay/inkling2-v2b-merged
- Modelo original (Inkling 2 Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/amal-david/kestrel-pace-data
- Código de entrenamiento y evaluación: https://github.com/Amal-David/halo/tree/ft-inkling-pace
- Writeup / demo: https://huggingface.co/spaces/amal-david/kestrel-pace-halo
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- HumanEval+: https://github.com/evalplus/humanevalplus_release/releases/tag/v0.1.10
- CRUXEval: https://huggingface.co/datasets/cruxeval-org/cruxeval
