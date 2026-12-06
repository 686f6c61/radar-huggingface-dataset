# cantonese-dev/cantonese-1.2-0.6b

## Resumen

cantonese-1.2-0.6b es un modelo de lenguaje publicado por el colectivo cantonese-dev en Hugging Face, orientado especificamente al procesamiento del cantonés. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un total de 914.643.008 parametros reales segun el recuento de los tensores del repositorio (el nombre comercial "0.6b" no coincide con ese recuento). El repositorio ocupa 1,8 GB y acumula 93 descargas y 2 likes desde su creacion el 3 de noviembre de 2026.

La model card es extremadamente escasa: unicamente indica que se trata de la version 1.2 y que fue entrenada con un nuevo conjunto de datos respecto a la version anterior. No se documentan la arquitectura, el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto ni los idiomas soportados mas alla del cantonés implicito en el nombre y en los tags.

Su relevancia actual radica en la escasez de modelos abiertos dedicados a una lengua regional china con millones de hablantes y escasa representacion en los corpus multilingues dominantes. Un modelo de menos de mil millones de parametros con licencia permisiva es un candidato razonable para despliegue en entornos con recursos limitados y para fine-tuning especifico, aunque la ausencia de documentacion tecnica obliga a validar su comportamiento empiricamente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 914.643.008 |
| Parametros activos | no aplica (no se ha documentado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles (por nombre y tags, orientado a cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card ni en los metadatos del repositorio. El recuento de parametros (914.643.008) es compatible con un transformer decoder-only de aproximadamente 0,9 mil millones de parametros, pero no se confirma la familia arquitectonica, el numero de capas, la dimension oculta, el tipo de atencion ni el tokenizador empleado.

Respecto al entrenamiento, la unica afirmacion disponible es que la version 1.2 se entreno con un nuevo dataset respecto a la version previa. No se especifican el volumen de tokens, la mezcla de datos (cantonés escrito tradicional, cantonés coloquial, chino mandarin, ingles), la existencia de fases de instruccion, RLHF o DPO, ni las tecnicas de alineacion aplicadas. Tampoco hay informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto en cantonés: es la capacidad declarada de forma implicita por el nombre y los tags del repositorio.
- Modelado de lengua regional: por su orientacion, cabe esperar manejo de vocabulario y expresiones propias del cantonés escrito, aunque no hay evaluacion publicada que lo cuantifique.
- Fine-tuning: al ser un modelo pequeno con licencia Apache 2.0, es apto como base para ajuste supervisado en tareas concretas.
- Tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: no disponibles; no se declara cobertura de mandarin, ingles u otras lenguas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de contenido en cantonés para webs y redes: el modelo puede redactar textos breves y respuestas en cantonés escrito, aprovechando su especializacion linguistica y su tamano reducido para inferencia en CPU o GPU de gama baja.
- Preprocesado y normalizacion de texto cantones: util como componente en pipelines de limpieza, segmentacion o generacion de variantes de una misma frase en distintos registros del cantonés.
- Base para fine-tuning de asistentes conversacionales: con 914 millones de parametros y licencia Apache 2.0, es viable ajustarlo con datasets propios de dialogo cantonés en una unica GPU consumer.
- Prototipado rapido de aplicaciones linguisticas: su peso inferior a 1 GB en safetensors permite iterar en local sin infraestructura dedicada, lo que acelera la validacion de ideas antes de escalar a modelos mayores.
- Traduccion asistida cantonés-chino o cantonés-ingles: como modelo base ajustable, puede emplearse en pares de traduccion si se dispone de corpus paralelos, aunque la calidad no esta documentada.
- Investigacion sobre lenguas de bajos recursos: sirve como punto de partida para estudiar el comportamiento de modelos pequenos en lenguas regionales y comparar con modelos multilingues genericos.
- Generacion de datos sinteticos en cantonés: puede emplearse para aumentar corpus de entrenamiento de otros sistemas, siempre que se valide la calidad de las muestras generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2,5 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, siempre que se generen variantes GGUF o GPTQ, que no se distribuyen en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente en fp16; para mayor throughput, A10G, L4 o RTX 4090.
- CPU: al ser un modelo por debajo de mil millones de parametros, es viable en CPU con llama.cpp u Ollama si se dispone de pesos convertidos a GGUF.
- Opciones de despliegue: transformers con safetensors como via directa; vLLM, TGI, llama.cpp y Ollama requeririan conversion o verificacion de compatibilidad, no documentada por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque linguistico |
|---|---|---|---|---|
| cantonese-1.2-0.6b | 914.643.008 | no disponible | Apache 2.0 | Cantonés |
| Qwen2.5-0.5B | 494 millones | 32.768 tokens | Apache 2.0 | Multilingue general |
| Qwen2.5-1.5B | 1.543 millones | 32.768 tokens | Apache 2.0 | Multilingue general |
| Gemma 2 2B | 2.600 millones | 8.192 tokens | Gemma license | Multilingue general |

La comparacion con modelos multilingues genericos es solo orientativa: no existen resultados publicados que permitan afirmar que cantonese-1.2-0.6b supere o iguale a estas alternativas en tareas en cantonés. La ventaja diferencial del modelo de cantonese-dev es su especializacion declarada y su licencia Apache 2.0 sin restricciones adicionales, frente a licencias con terminos de uso como la de Gemma 2.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay model card tecnica, ficha de datos, evaluacion ni guia de uso, lo que impide conocer el alcance real del modelo.
- Discrepancia de nomenclatura: el nombre indica "0.6b" pero el recuento real de safetensors es de 914.643.008 parametros; conviene verificar el artefacto antes de integrarlo.
- Riesgo de alucinacion: sin datos de alineacion ni evaluacion, no puede descartarse la generacion de contenido facticamente incorrecto, especialmente en tareas de conocimiento.
- Sesgos desconocidos: no se documenta la composicion del dataset, por lo que no es posible evaluar sesgos de genero, dialectales o politicos.
- Cobertura idiomatica no verificada: no se declara si el modelo maneja mandarin, ingles u otras lenguas, ni la variedad de cantonés (Hong Kong, Guangzhou, written vs. colloquial) sobre la que fue entrenado.
- Contexto desconocido: la ausencia de longitud de contexto publicada obliga a probar empiricamente el limite antes de disenar prompts largos.
- Uso comercial: la licencia Apache 2.0 lo permite sin restricciones adicionales, pero la falta de garantias del autor traslada al integrador toda la responsabilidad sobre el comportamiento del modelo.
- Madurez del proyecto: 93 descargas y 2 likes indican una adopcion muy baja; no hay evidencia de mantenimiento continuado ni de comunidad activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cantonese-dev/cantonese-1.2-0.6b
- DOI asociado: https://doi.org/10.57967/hf/11389
- Repositorio del autor: https://huggingface.co/cantonese-dev (organizacion en Hugging Face)
