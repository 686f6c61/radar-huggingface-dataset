# aimeri/spoomplesmaxx-catbird-26B-A4B

## Resumen

SpoomplesMaxx Catbird 26B-A4B es un ajuste fino (finetune) del modelo google/gemma-4-26B-A4B, desarrollado por el usuario aimeri y publicado en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 25.806 millones de parámetros totales, orientado a generación de texto conversacional, roleplay y escritura creativa. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como "heretic" y "abliterated", lo que indica que ha sido sometido a un proceso de eliminación de mecanismos de rechazo (refusal) para ampliar el rango de respuestas generadas.

El modelo hereda la base de Gemma 4, la familia de modelos abiertos de Google, y se presenta como un ajuste especializado en conversación y narrativa. Su formato de prompt es ChatML y su único idioma declarado es el inglés. El repositorio ocupa 83,3 GB en formato safetensors y cuenta con un volumen de descargas muy reducido (98 descargas y 1 like en el momento de la consulta), lo que sugiere un modelo de nicho, probablemente experimental o de uso personal.

La relevancia de este modelo radica en su doble naturaleza: por un lado, es un ejemplo de ajuste fino sobre una arquitectura MoE moderna con un objetivo creativo muy concreto; por otro, su carácter "abliterated" lo convierte en un caso de estudio sobre los límites de la alineación y los riesgos asociados a la eliminación de salvaguardas. No se dispone de información pública sobre benchmarks ni sobre el proceso de entrenamiento más allá de lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en google/gemma-4-26B-A4B |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-26B-A4B, un transformer con arquitectura Mixture of Experts. El sufijo "A4B" sugiere que, aunque el modelo contiene alrededor de 25,8 mil millones de parámetros totales, solo una fracción de ellos (presumiblemente unos 4 mil millones) se activa por token durante la inferencia, lo que reduce el coste computacional en comparación con un modelo denso del mismo tamaño. No obstante, la model card no detalla el número exacto de parámetros activos ni la configuración de los expertos (número de expertos, top-k de enrutamiento, etc.).

El ajuste fino se ha realizado sobre la base de Gemma 4 con un enfoque orientado a roleplay y escritura creativa, empleando el formato de chat ChatML. Las etiquetas "heretic" y "abliterated" indican que el modelo ha sido modificado para eliminar o reducir los mecanismos de rechazo aprendidos durante el alineamiento original, probablemente mediante técnicas de abliteración (intervención en las direcciones de activación asociadas al rechazo). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el ajuste. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y narrativo, con especial énfasis en roleplay y escritura creativa.
- Soporte de conversaciones multi-turno mediante el formato de chat ChatML.
- Capacidad de generar respuestas sin los filtros de rechazo habituales gracias al proceso de abliteración (con los riesgos que ello conlleva).
- Generación de texto en inglés; no se declara soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito (thinking mode), a pesar de que la etiqueta "image-text-to-text" aparece en los tags de Hugging Face, lo que podría indicar capacidades multimodales heredadas de la base; sin embargo, la model card no las describe.
- No se documentan capacidades de código, matemáticas o razonamiento formal más allá de lo que pueda heredar de Gemma 4.

## Casos de uso

- Roleplay conversacional: el modelo está ajustado específicamente para mantener personajes y narrativas coherentes en conversaciones multi-turno, usando el formato ChatML para estructurar los turnos.
- Escritura creativa asistida: generación de relatos, diálogos y ficción con un estilo menos restrictivo que el modelo base, adecuado para autores que buscan explorar temas sensibles sin filtros de rechazo.
- Prototipado de chatbots de entretenimiento: su naturaleza abliterated permite simular conversaciones sin las respuestas evasivas típicas de modelos alineados, útil en entornos controlados de investigación sobre interacción.
- Investigación sobre alineación y seguridad: sirve como caso de estudio para analizar cómo la abliteración afecta al comportamiento del modelo y qué riesgos introduce en comparación con la base Gemma 4.
- Generación de contenido narrativo para juegos de rol de mesa: el modelo puede encarnar personajes no jugadores (NPC) con personalidad definida y responder de forma consistente a las acciones de los jugadores.
- Experimentación con arquitecturas MoE en entornos de investigación: al ser un finetune de un MoE de ~26B, permite estudiar el comportamiento de modelos dispersos en tareas creativas con un coste de inferencia menor que un denso equivalente.
- Generación de diálogos para guiones o borradores literarios: útil para producir variantes de escenas y explorar tonos narrativos diversos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parámetros en precisión completa (FP16/BF16), se requieren aproximadamente 52 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits, alrededor de 26 GB; en 4 bits, alrededor de 13-14 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16 se necesitan GPUs de clase数据中心 como A100 80GB, H100 80GB o múltiples RTX 4090/A6000. Para cuantización 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podría ser suficiente para los pesos, aunque el contexto disponible es desconocido.
- Cabe en GPU de consumo: probablemente sí en cuantización 4 bits en GPUs con 24 GB o más, pero no se han publicado pesos cuantizados ni instrucciones de despliegue.
- Opciones de despliegue: al estar en formato safetensors y usar la librería transformers, se puede desplegar con vLLM, TGI o transformers directamente. No se documentan integraciones con llama.cpp u Ollama, y al no haber pesos GGUF, su uso en esas herramientas requeriría conversión manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aimeri/spoomplesmaxx-catbird-26B-A4B | ~25,8B (MoE) | no disponible | Apache 2.0 | Hugging Face | Finetune abliterated para roleplay |
| google/gemma-4-26B-A4B | ~25,8B (MoE) | no disponible | Apache 2.0 (presumible) | Hugging Face | Modelo base, alineado |
| Modelos densos de ~7-8B para roleplay | ~7-8B | variable | variable | Hugging Face | Menor coste de inferencia, menor capacidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteración, lo que elimina o reduce los mecanismos de rechazo; esto puede provocar la generación de contenido inapropiado, ofensivo o peligroso sin advertencia.
- Riesgo elevado de alucinación, especialmente en tareas factuales, al estar optimizado para creatividad y no para precisión.
- Solo soporta inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documentan la longitud de contexto ni el número de parámetros activos, lo que dificulta planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el carácter abliterated puede entrañar riesgos legales y reputacionales si se despliega en producción sin moderación adicional.
- El volumen de descargas y likes es muy bajo (98 y 1 respectivamente), lo que sugiere que el modelo no ha sido ampliamente validado por la comunidad.
- No se han publicado benchmarks ni evaluaciones de sesgos, por lo que se desconoce su comportamiento en dominios sensibles.
- El repositorio es grande (83,3 GB), lo que puede dificultar su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
