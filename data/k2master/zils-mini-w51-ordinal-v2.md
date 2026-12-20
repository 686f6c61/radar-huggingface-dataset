# k2master/zils-mini-w51-ordinal-v2

## Resumen

`zils-mini-w51-ordinal-v2` es un modelo de lenguaje publicado por el usuario k2master en Hugging Face, derivado de un checkpoint base denominado "official Mini week-51" mediante un proceso de ajuste fino en varias fases. El modelo tiene 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) y se distribuye en formato safetensors con licencia Apache 2.0. Su entrenamiento se centra en tareas de decisión estructurada: selección de herramientas (tool selection), validación de argumentos, entailed statement y similitud semántica ordinal, con datos procedentes de BANKING77, NVIDIA When2Call y OpenAI GSM8K.

La particularidad técnica del modelo es que combina pesos de atención y de MLP procedentes de dos ajustes finos independientes del mismo checkpoint base, uniendo bloques disjuntos ("disjoint attention and language MLP weights"). El ajuste se realizó con entrenamiento combinado de entropía cruzada y una pérdida de probabilidad ordenada (ranked probability loss), con repetición de predicciones sobre decisiones previas de herramientas y lenguaje para mitigar el olvido catastrófico.

El modelo es relevante como ejemplo de ajuste fino especializado en decisiones estructuradas con formato de elección ("Choice") y puntuación ordenada ("Score"), orientado a pipelines de agentes y validación de llamadas a herramientas. No obstante, la información pública disponible es muy limitada: no se documentan benchmarks, idiomas soportados, longitud de contexto ni detalles completos de la arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atención y MLP (detalles de capas no disponibles) |
| Parámetros totales | 4.539.265.536 (aprox. 4,5 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint base denominado "official Mini week-51" y se construye combinando los pesos de atención y de MLP de dos ajustes finos independientes del mismo checkpoint. Según la model card, el "body" resultante une pesos disjuntos de atención y de MLP de dos fine-tunes separados. El ajuste fino se realizó en varias fases:

- Una fase inicial con selección de herramientas generada, validación de argumentos y repetición (replay) de decisiones generadas, junto con el dataset BANKING77 (CC BY 4.0).
- Pares de preferencia de respuesta de herramienta procedentes de NVIDIA When2Call (CC BY 4.0), adaptados a ejemplos estructurados de tipo Choice; el split de test se reservó para evaluación.
- Una continuación de MLP con decisiones de entailment de enunciados y similitud semántica ordinal etiquetadas programáticamente, con replay de herramientas.
- Una pasada final de MLP con preguntas de entrenamiento de GSM8K (MIT) no usadas previamente, con opciones numéricas exactas en formato Score ordenado, combinando entropía cruzada con ranked probability loss y replay de predicciones previas.

No se documentan el número de tokens de entrenamiento, la composición completa del dataset, ni si se emplearon técnicas como RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Selección de herramientas (tool selection) con formato estructurado de decisión.
- Validación de argumentos de llamadas a herramientas.
- Decisión de entailment de enunciados (statement entailment).
- Similitud semántica ordinal con formato de puntuación ordenada (Score).
- Razonamiento numérico básico sobre preguntas de GSM8K convertidas a decisiones estructuradas.
- Clasificación de intenciones sobre el dominio de BANKING77.
- Replay de decisiones previas para mantener consistencia en tareas de herramientas y lenguaje.
- Soporte de tool calling / function calling: parcial, orientado a decisiones estructuradas más que a generación libre de llamadas.
- Capacidades multilingües: no disponibles / no documentadas.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo puede decidir qué herramienta invocar y validar los argumentos en formato estructurado Choice, integrándose en un orquestador de agentes que necesite decisiones deterministas y parseables.
- Clasificación de intenciones en atención al cliente: entrenado con BANKING77, es adecuado para clasificar consultas bancarias en categorías predefinidas dentro de un pipeline de triaje.
- Validación de llamadas a API: la capacidad de argument validation permite usarlo como filtro previo antes de ejecutar una llamada real a un servicio externo, reduciendo errores de esquema.
- Detección de entailment en pipelines de verificación: puede evaluar si un enunciado se deduce de otro, útil en sistemas de control de consistencia de respuestas o de datos.
- Ordenación por similitud semántica: la salida en formato Score ordenado permite rankear candidatos (por ejemplo, respuestas o documentos) según similitud ordinal.
- Resolución de problemas aritméticos simples en formato estructurado: las preguntas de GSM8K convertidas a decisiones numéricas exactas permiten usarlo en tareas de selección de respuesta numérica dentro de un flujo de evaluación.
- Replay de decisiones en sistemas multi-paso: su entrenamiento con replay de predicciones previas lo hace adecuado para mantener coherencia en cadenas de decisiones sucesivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54 B de parámetros, en fp16 se requieren aproximadamente 9,1 GB de VRAM solo para pesos; en int8 unos 4,6 GB; en int4 unos 2,3 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para fp16, GPU con 16 GB o más (RTX 4080/4090, A10, L4); para cuantización int4, GPU consumer con 8 GB pueden ser suficientes en teoría.
- Cabe en GPU consumer: previsiblemente sí en cuantización int4/int8 en GPUs de 8-12 GB, aunque no hay datos publicados de despliegue.
- Opciones de despliegue: no documentadas por el autor; al estar en safetensors, sería compatible con frameworks estándar (transformers, vLLM, TGI) si la arquitectura es estándar, y con llama.cpp/Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-w51-ordinal-v2 | 4,54 B | No disponible | Apache 2.0 | Hugging Face (k2master) |
| Qwen2.5-3B | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face (Qwen) |
| Llama-3.2-3B | 3,21 B | 128.000 tokens | Llama 3.2 Community | Hugging Face (Meta) |
| Phi-3.5-mini | 3,8 B | 128.000 tokens | MIT | Hugging Face (Microsoft) |

La comparativa es orientativa: los modelos alternativos son de propósito general con documentación extensa de benchmarks, mientras que `zils-mini-w51-ordinal-v2` es un ajuste especializado en decisiones estructuradas sin datos públicos de rendimiento ni de contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con BANKING77 y When2Call puede introducir sesgos de dominio (banca, herramientas).
- Riesgo de alucinación: no evaluado; al estar orientado a decisiones estructuradas, el riesgo en generación libre es desconocido.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias propias (BANKING77 y When2Call CC BY 4.0, GSM8K MIT) que conviene revisar para atribución.
- Caveats para producción: no hay benchmarks, ni pipeline declarado, ni documentación de arquitectura detallada; el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. El proceso de combinación de pesos disjuntos de dos fine-tunes puede producir comportamientos no documentados.
- No se ha usado contenido de "Zils exam" para entrenamiento, según el autor, pero no se detalla qué es ese conjunto ni su impacto.

## Enlaces

- Hugging Face: https://huggingface.co/k2master/zils-mini-w51-ordinal-v2
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call/tree/0582f7749df63a96fdc3070932e83e72396ace53
- OpenAI GSM8K: https://github.com/openai/grade-school-math
