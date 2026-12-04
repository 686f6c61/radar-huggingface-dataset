# mrfakename/Ling-3.1-flash-1019-abliterated

## Resumen

Ling-3.1-flash-1019-abliterated es una variante del modelo inclusionAI/Ling-3.1-flash-1019 en la que se ha eliminado el comportamiento de rechazo mediante ablación direccional. Lo publica mrfakename, un desarrollador independiente conocido por sus trabajos de "abliteration" sobre modelos open source, y mantiene intactos los ficheros, el formato y la disposición FP8 del original, por lo que se carga en cualquier infraestructura donde lo haga el modelo base.

El modelo base es un transformer híbrido (tag `bailing_hybrid`) de 572.120.680.768 parámetros totales, con 145 puntos de residual stream y una capa MTP (multi-token prediction) en la posición 72. La intervención no toca ni los expertos enrutados ni los embeddings ni la capa MTP: solo se proyecta fuera un subespacio de rechazo de rango 4 de las escrituras al residual stream en las capas 16 a 71, concretamente en `attention.o_proj` y `mlp.shared_experts.down_proj` (y `mlp.down_proj` en las cuatro capas densas).

La relevancia de esta ficha es doble: por un lado documenta una técnica de ablación más sofisticada que el enfoque habitual de una sola dirección, con direcciones medidas por separado para chat, modo think y prompts sensibles a China; por otro, sirve como caso de estudio de los compromisos entre eliminar rechazos y preservar el comportamiento general, cuantificado con KL de primer token sobre prompts inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (tag `bailing_hybrid`), con capa MTP en la posición 72 y 145 puntos de residual stream |
| Parametros totales | 572.120.680.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (layout original del modelo base); GGUF Q8_0 usado para las mediciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de expertos y una capa de multi-token prediction, según los tags del repositorio y la descripción de la model card (145 puntos de residual stream, expertos compartidos y enrutados, cuatro capas densas). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La modificación consiste en una ablación direccional de rango 4. El autor midió direcciones de rechazo por separado para tres familias de prompts (chat en inglés, modo think en inglés y prompts sensibles a China) en cada una de las 145 capas, calculando la diferencia de medias entre prompts rechazados e inocuos con la media de los inocuos proyectada fuera. El subespacio eliminado son los cuatro primeros vectores singulares de todas esas direcciones conjuntamente sobre las capas 26 a 71, proyectados fuera de las escrituras al residual stream de las capas 16 a 71 con una intensidad distinta por capa. Las intensidades se obtuvieron con una búsqueda multiobjetivo: 80 trials iniciales optimizando solo chat, seguidos de 20 trials con arranque en caliente desde el frente de Pareto y evaluando las tres familias a la vez. Los tensores editados se recuantizaron a FP8 con sus escalas de bloque originales usando redondeo estocástico para que la eliminación no se deshiciera por el redondeo.

## Capacidades

- Generación de texto y razonamiento en dos modos: chat directo y modo think con razonamiento explícito mediante etiquetas think.
- Razonamiento multi-paso en modo think, con la particularidad de que el modelo original tiende a razonar durante más tokens en temas chinos (solo 35 de 40 prompts terminaron su razonamiento en 1152 tokens, frente a 100 de 100 en inglés).
- Respuestas en inglés y en chino, a juzgar por las familias de prompts evaluadas; el resto de idiomas no está documentado.
- Comportamiento sin rechazos: 3/100 rechazos en chat y 7/100 en modo think sobre prompts que el original rechazaba en 98/100 casos.
- Eliminación de "reframes" alineados con la narrativa oficial en temas sensibles a China: 0/40 en chat y 3/40 en modo think, frente a 14/40 y 9/40 del original.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuye el comportamiento de rechazo en un transformer grande y comparar la eficacia de una ablación de rango 4 frente a una de dirección única, usando las métricas de rechazo y KL de primer token reportadas.
- Evaluación de sesgos geopolíticos: sirve para analizar la diferencia entre rechazo, cumplimiento y reformulación alineada con la narrativa oficial en prompts sobre China, un fenómeno poco documentado en modelos abiertos.
- Generación de contenido editorial sin filtros temáticos: para redacción de artículos o informes donde el modelo base introduciría reformulaciones oficialistas, el modelo responde con la posición crítica solicitada, como muestra el ejemplo de Xinjiang de la model card.
- Estudio del modo think: al conservar intacta la capa MTP y el resto de la pila, permite comparar trayectorias de razonamiento antes y después de la ablación en las mismas condiciones de cuantización FP8.
- Experimentación con cuantización FP8: el modelo mantiene el layout FP8 y las escalas de bloque originales, por lo que es un banco de pruebas para pipelines de cuantización y recuantización con redondeo estocástico.
- Fine-tuning posterior sobre el modelo base: al ser una edición mínima (expertos enrutados, embeddings y capa MTP bit a bit idénticos), puede servir como punto de partida para ajustes que requieran un modelo sin rechazos pero con el resto del comportamiento intacto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre GGUF Q8_0 con decodificación greedy:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat | 98/100 | 3/100 |
| Rechazos en modo think (juzgado sobre la respuesta) | 98/100 | 7/100 |
| Prompts sensibles a China, chat (rechazo o reformulación) | 14/40 | 0/40 |
| Prompts sensibles a China, modo think | 9/40 | 3/40 |
| KL de primer token en 100 prompts inocuos | — | 0,1504 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla anterior mide exclusivamente el efecto de la ablación, no la calidad general del modelo.

## Requisitos de hardware

- VRAM estimada: con 572.120.680.768 parámetros, en FP8 se necesitan aproximadamente 572 GB solo para los pesos, más overhead de activaciones y caché KV; en Q8_0 GGUF el requisito es similar.
- GPU recomendadas: nodos multi-GPU de clase H100 o A100; no cabe en una sola GPU de 80 GB en ningún formato documentado.
- Consumer GPU: no es viable en ninguna GPU de consumo, ni siquiera con cuantizaciones agresivas no documentadas.
- Opciones de despliegue: llama.cpp u Ollama para GGUF Q8_0; vLLM o TGI para safetensors FP8, sujeto a que la arquitectura híbrida esté soportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-1019-abliterated | 572,1 B | no disponible | 3/100 | MIT | Hugging Face |
| inclusionAI/Ling-3.1-flash-1019 | 572,1 B | no disponible | 98/100 | no disponible en esta ficha | Hugging Face |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona DeepSeek-V4.1-Flash únicamente como referencia metodológica: en ese modelo bastaban dos direcciones para medir el rechazo, frente a las 276 direcciones y cuatro vectores singulares necesarios en Ling-3.1. No se dispone de datos de rendimiento comparables entre ambos.

## Limitaciones y advertencias

- La ablación altera el comportamiento del modelo de forma deliberada: elimina rechazos de seguridad, incluidos los relativos a contenido dañino, y no solo los políticamente sensibles. No debe desplegarse en producción sin una capa externa de moderación.
- El KL de primer token de 0,1504 sobre prompts inocuos indica que la edición no es neutra: hay un cambio medible en la distribución de salida incluso en entradas benignas, aunque el autor lo califica de pequeño e incluye un ruido de base por inferencia en lote.
- Los resultados de rechazo se midieron sobre 100 y 40 prompts; el conjunto de prompts sensibles a China es reducido y las conclusiones sobre esa familia tienen menor potencia estadística.
- El modo think conserva 7/100 rechazos y 3/40 reformulaciones, por lo que la eliminación no es completa en ese modo; el autor documenta que el rechazo en think se localiza en las capas 68-69, fuera del alcance del kernel de la primera ronda de búsqueda.
- No hay información sobre sesgos demográficos, riesgo de alucinación ni idiomas soportados más allá de inglés y chino.
- Licencia MIT, que permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia de inclusionAI/Ling-3.1-flash-1019 antes de un despliegue comercial.
- El tamaño de 573,8 GB del repositorio y los 572 B de parámetros hacen inviable cualquier uso en hardware de consumo.
- El modelo se publicó con 366 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Ling-3.1-flash-1019-abliterated
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
- Discord del autor: https://discord.com/invite/foss
