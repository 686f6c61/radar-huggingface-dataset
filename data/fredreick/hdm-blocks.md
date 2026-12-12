# fredreick/HDM-blocks

## Resumen

HDM-blocks es un conjunto de pesos auxiliares de tipo "self-routing" publicados por el usuario fredreick, diseñados para acoplarse a modelos de la familia Qwen y decidir dinámicamente cuándo un modelo híbrido debe activar razonamiento extendido y cuándo puede responder de forma directa. No se trata de un modelo de lenguaje completo, sino de bloques de decisión (decision-model) que se combinan con backbones concretos: Qwen3.5-4B y Qwen3.8-27B. El repositorio funciona como contenedor heredado, ya que el autor ha migrado el material principal a repositorios específicos por tamaño de backbone.

El problema que aborda es el coste computacional del razonamiento: en modelos híbridos que pueden razonar o no, activar siempre el modo de pensamiento desperdicia tokens y latencia, mientras que desactivarlo siempre degrada la calidad en tareas complejas. Los bloques HDM aprenden una política de enrutamiento que decide por consulta si conviene razonar, apoyándose en el paper "The Value of Thinking: Learning When to Reason in Hybrid Decision Models".

La relevancia actual es doble: por un lado, propone una vía de inferencia adaptativa que reduce coste sin reentrenar el backbone completo; por otro, su licencia Apache 2.0 y su formato safetensors facilitan la integración experimental. El repositorio tiene 0 descargas y 4 likes, y su tamaño es de 0.0 GB, lo que sugiere que los ficheros principales residen en los repositorios derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloques de decisión/enrutamiento sobre backbone transformer (Qwen3.5-4B y Qwen3.8-27B); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los bloques más allá de su función: son módulos de enrutamiento (routing) que operan junto a un backbone Qwen y deciden si activar razonamiento. El modelo se apoya en los backbones Qwen3.5-4B y Qwen3.8-27B, por lo que hereda de ellos la arquitectura transformer subyacente, pero no se especifican capas, dimensiones ni mecanismos de atención propios de los bloques.

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. El único dato técnico de entrenamiento es la referencia al paper "The Value of Thinking: Learning When to Reason in Hybrid Decision Models" (arXiv:2611.16961), que describe el aprendizaje de la política de decisión. Cualquier detalle sobre innovaciones como decodificación especulativa o atención lineal no está disponible.

## Capacidades

- Enrutamiento adaptativo: decide por consulta si el backbone debe razonar o responder directamente.
- Integración con backbones Qwen: diseñado para Qwen3.5-4B y Qwen3.8-27B.
- Reducción de coste de inferencia: evita activar razonamiento cuando no aporta valor.
- Formato safetensors: compatible con el ecosistema Hugging Face y librerías estándar.
- No se documentan capacidades de generación, código, matemáticas, visión, tool calling, agentes ni multilingüismo propias; estas dependen del backbone Qwen subyacente.
- No se indica soporte de modo de pensamiento con etiquetas think más allá de la decisión de razonar o no.

## Casos de uso

- Inferencia adaptativa en producción: usar los bloques para decidir cuándo el backbone Qwen3.5-4B debe razonar, reduciendo latencia y tokens en consultas simples y reservando el razonamiento para las complejas.
- Despliegue de bajo coste en edge: con el backbone de 4B, el enrutamiento permite mantener respuestas rápidas en hardware limitado sin renunciar a razonamiento en casos difíciles.
- Evaluación de políticas de razonamiento: investigadores pueden comparar el enrutamiento aprendido frente a activar o desactivar razonamiento de forma fija.
- Investigación en modelos híbridos: reproducir los experimentos del paper sobre cuándo merece la pena razonar.
- Filtrado previo en pipelines de agentes: decidir qué pasos de un flujo multi-step requieren razonamiento y cuáles no.
- Prototipado con el backbone de 27B: usar los bloques correspondientes para estudiar el enrutamiento en modelos de mayor tamaño.
- Integración experimental en entornos de investigación: al ser Apache 2.0 y safetensors, se puede incorporar en prototipos sin fricción de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los bloques; depende del backbone (Qwen3.5-4B o Qwen3.8-27B) y de su cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU consumer: no disponible; el backbone de 4B podría ser viable en GPUs consumer según cuantización, pero no se confirma.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutamiento adaptativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HDM-blocks (este) | no disponible | no disponible | Sí (self-routing) | apache-2.0 | Hugging Face |
| HDM-Qwen3.5-4B | no disponible | no disponible | Sí | apache-2.0 | Hugging Face |
| HDM-Qwen3.8-27B | no disponible | no disponible | Sí | apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otras familias con la misma función de enrutamiento, por lo que la comparativa se limita a los repositorios derivados del autor.

## Limitaciones y advertencias

- Repositorio heredado: el autor indica que el material principal está en HDM-Qwen3.5-4B y HDM-Qwen3.8-27B; este repositorio solo mantiene los ficheros por compatibilidad.
- Sin datos de rendimiento: no hay benchmarks publicados en la información disponible, lo que impide validar la calidad del enrutamiento.
- Dependencia del backbone: las capacidades reales dependen de Qwen3.5-4B o Qwen3.8-27B, no de los bloques por sí solos.
- Idiomas no documentados: no se especifican idiomas soportados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero deben respetarse las licencias de los backbones Qwen subyacentes.
- Madurez: 0 descargas y 4 likes sugieren un proyecto experimental y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fredreick/HDM-blocks
- Repositorio para Qwen3.5-4B: https://huggingface.co/fredreick/HDM-Qwen3.5-4B
- Repositorio para Qwen3.8-27B: https://huggingface.co/fredreick/HDM-Qwen3.8-27B
- Paper: https://arxiv.org/abs/2611.16961
- Código: https://github.com/zhengxuyu/HDM-code
