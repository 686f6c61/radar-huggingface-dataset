# mradermacher/AgentSafeEvo-Defender-Qwen3-14B-GGUF

## Resumen

AgentSafeEvo-Defender-Qwen3-14B-GGUF es una version cuantizada en formato GGUF del modelo lalalamdbf/AgentSafeEvo-Defender-Qwen3-14B, un modelo de lenguaje de 14.768.307.200 parametros derivado de la familia Qwen3. El modelo original esta orientado a la seguridad de agentes (agent-safety) y al uso de herramientas (tool-use), y segun sus etiquetas fue entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). La cuantizacion la ha realizado el usuario mradermacher, conocido en el ecosistema por publicar versiones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local.

El modelo base pertenece a la serie Qwen3-14B, por lo que hereda la arquitectura transformer densa de Qwen3 con aproximadamente 14.700 millones de parametros. La ficha se centra en la version GGUF, que incluye 11 cuantizaciones estaticas desde Q2_K (5,9 GB) hasta Q8_0 (15,8 GB), lo que permite desplegar el modelo en hardware de consumo con distintas trade-offs de calidad y memoria.

Su relevancia actual radica en que aborda un nicho especifico: el entrenamiento de defensas para agentes basados en LLM que invocan herramientas, un area donde los modelos generalistas suelen ser vulnerables a ataques de inyeccion de prompt y manipulacion de llamadas a herramientas. Sin embargo, la informacion publicada sobre el modelo es escasa: no hay datos de benchmarks, licencia ni detalles del entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; no hay imatrix/weighted) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-14B, un transformer denso con atencion por query/key/value estandar y 14.768.307.200 parametros segun los metadatos del Hub. El pipeline declarado es `reinforcement-learning` y las etiquetas indican entrenamiento con GRPO (Group Relative Policy Optimization), una tecnica de RL sin modelo critico independiente que compara respuestas dentro de un grupo para optimizar la politica. El sufijo "Defender" y las etiquetas `agent-safety` y `tool-use` sugieren que el ajuste por refuerzo se ha orientado a que el modelo defienda frente a manipulaciones cuando actua como agente con acceso a herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de SFT previas, DPO o RLHF adicional, ni sobre innovaciones tecnicas concretas mas alla del uso de GRPO. La cuantizacion GGUF la ha generado mradermacher con cuantizaciones estaticas (sin imatrix), lo que implica que las variantes de baja precision (Q2_K, Q3_K) pueden degradar mas la calidad que sus equivalentes con imatrix.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta multi-turno (pipeline conversational).
- Uso de herramientas (tool-use / function calling) segun las etiquetas del modelo.
- Comportamiento orientado a la seguridad de agentes (agent-safety): defensa frente a instrucciones maliciosas o manipulacion en entornos con herramientas.
- Soporte de agentes y razonamiento multi-paso, presumiblemente derivado de Qwen3.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un agente con herramientas en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_S (8,7 GB) y Q4_K_M (9,1 GB) caben en GPUs de consumo de 12-16 GB y permiten ejecutar un agente Qwen3-14B con defensas de seguridad integradas.
- Evaluacion de robustez de agentes: usar el modelo como "defender" de referencia para comparar frente a ataques de inyeccion de prompt en pipelines de investigacion sobre seguridad de agentes.
- Prototipado de asistentes que invocan APIs: el modelo soporta tool-use y puede integrarse en flujos donde el LLM decide que herramienta llamar, con la ventaja de un ajuste especifico en seguridad.
- Filtrado y moderacion de llamadas a herramientas: el modelo puede actuar como capa de validacion que revisa las acciones propuestas por otro agente antes de ejecutarlas.
- Investigacion academica sobre RL con GRPO: al estar etiquetado con GRPO, sirve como caso de estudio reproducible de ajuste por refuerzo para seguridad de agentes.
- Entornos de desarrollo con recursos limitados: la cuantizacion Q2_K (5,9 GB) permite ejecutar el modelo en GPUs de 8 GB o incluso CPU con llama.cpp, a costa de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes para medir el impacto de la cuantizacion en tareas de agent-safety y tool-use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~5,9 GB
  - Q3_K_S: ~6,8 GB
  - Q3_K_M: ~7,4 GB
  - Q3_K_L: ~8,0 GB
  - Q4_K_S: ~8,7 GB
  - Q4_K_M: ~9,1 GB
  - Q5_K_S: ~10,4 GB
  - Q5_K_M: ~10,6 GB
  - Q6_K: ~12,2 GB
  - Q8_0: ~15,8 GB
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 4080 (16 GB) con margen para contexto; para Q8_0, RTX 4090 o A100/H100. Para Q2_K/Q3_K, GPUs de 8-12 GB como RTX 3060/4060 Ti.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB (Q4_K_S/M), RTX 4070/4080 (Q5/Q6) y RTX 4090 (Q8_0). En GPUs de 8 GB solo Q2_K/Q3_K_S con contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa; para esos entornos habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AgentSafeEvo-Defender-Qwen3-14B-GGUF | 14,77 B | no disponible | no disponible | GGUF | Ajuste GRPO para agent-safety y tool-use |
| Qwen3-14B (base) | ~14,8 B | no disponible | no disponible | safetensors/GGUF | Modelo generalista del que deriva; sin ajuste especifico de seguridad |
| Qwen3-14B-GGUF (mradermacher) | ~14,8 B | no disponible | no disponible | GGUF | Misma familia y mismo cuantizador, sin el ajuste de agent-safety |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y proposito declarado.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo critico para produccion.
- Solo ingles: el campo `language: en` indica que el modelo no esta entrenado ni evaluado para castellano u otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas de agent-safety, tool-use ni en capacidades generales de Qwen3-14B.
- Cuantizaciones estaticas sin imatrix: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Riesgo de alucinacion: inherente a los modelos de 14B, agravado en cuantizaciones bajas y en tareas de seguridad donde una falsa sensacion de proteccion puede ser peligrosa.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas o agentes con historial extenso sin verificar el contexto real del modelo base.
- Ajuste de seguridad no verificado: aunque el nombre sugiere defensa frente a ataques, no hay evaluaciones publicadas que confirmen su eficacia; no debe considerarse una garantia de seguridad en produccion.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente o poco validado por la comunidad; conviene auditar su comportamiento antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AgentSafeEvo-Defender-Qwen3-14B-GGUF
- Modelo base: https://huggingface.co/lalalamdbf/AgentSafeEvo-Defender-Qwen3-14B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AgentSafeEvo-Defender-Qwen3-14B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
