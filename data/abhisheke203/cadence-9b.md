# abhisheke203/cadence-9b

## Resumen

Cadence-9B es un ajuste fino del checkpoint Qwen/Qwen3.5-9B desarrollado por el usuario abhisheke203 (con documentación asociada en newmeasure.ai), orientado especificamente a la generacion de texto escrito con un estilo que imita la prosa humana anterior a noviembre de 2022. El modelo parte de la arquitectura Qwen3.5 de 9B parametros (8.953.803.264 parametros reales segun los pesos en safetensors) y se entrena mediante una etapa de SFT con LoRA seguida de DPO contrastivo on-policy, usando exclusivamente corpus humanos previos a esa fecha (OpenWebText, EnronSent, SHP) y manteniendo fuera del entrenamiento cualquier detector de IA.

El objetivo declarado es producir escritura que no sea detectable como generada por IA, un nicho concreto dentro de la generacion de texto. El autor publica los resultados de evaluacion en su web de investigacion. El modelo se distribuye en formato safetensors para transformers y recomienda su despliegue con vLLM >= 0.17 o transformers >= 5.x, con el modo de razonamiento (thinking) desactivado.

Es relevante ahora porque combina un modelo base reciente de la familia Qwen3.5 con un pipeline de alineacion especifico (SFT + DPO) y unas recomendaciones de inferencia muy concretas (temperatura, min_p, stop tokens), lo que lo hace facil de reproducir pero tambien muy dependiente de seguir exactamente esa configuracion para obtener el comportamiento esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (la model card no especifica; hereda los del base Qwen3.5-9B) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-9B, por lo que conserva la arquitectura transformer decoder-only del base (tag qwen3_5_text). No se detalla en la informacion disponible la configuracion interna (capas, dimensiones, atencion) ni la longitud de contexto nativa; esos datos habria que consultarlos en la model card del modelo base.

El entrenamiento se describe como un pipeline de dos etapas: primero SFT con LoRA y despues DPO contrastivo on-policy. El corpus de entrenamiento se compone de escritura humana previa a noviembre de 2022, concretamente OpenWebText, EnronSent y SHP, y el autor indica explicitamente que los detectores de IA se mantuvieron fuera tanto del entrenamiento como del filtrado. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de LoRA o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y escritura creativa o profesional con estilo de prosa humana.
- Reescritura de textos (rewrites) con temperatura recomendada de 1.0.
- Conversacion multi-turno (tag conversational).
- Ajuste especifico para reducir patrones asociados a texto generado por IA, segun el objetivo declarado del autor.
- Modo de razonamiento (thinking) del base Qwen3.5, que el autor recomienda desactivar en inferencia.
- Tool calling / function calling: no disponible en la informacion (no se menciona).
- Capacidades de agente o multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Vision o audio: no disponible en la informacion.

## Casos de uso

- Generacion de contenido editorial con tono humano: el modelo esta entrenado sobre prosa humana previa a 2022, por lo que encaja en redaccion de articulos, newsletters o copy donde se busca un registro natural y no un estilo de chatbot.
- Reescritura y humanizacion de borradores: con temperatura 1.0 y los parametros de muestreo recomendados, puede usarse para reformular textos existentes manteniendo el contenido pero variando la forma.
- Asistencia a la escritura en entornos conversacionales: al ser un modelo conversacional afinado, puede integrarse en interfaces de chat para tareas de redaccion iterativa con contexto de conversacion.
- Generacion de correspondencia y documentos internos: el uso de EnronSent en el entrenamiento sugiere familiaridad con el registro de correo corporativo, util para plantillas de emails y comunicaciones internas.
- Prototipado de pipelines de generacion de texto en produccion: con vLLM >= 0.17 y los stop_token_ids indicados, se puede desplegar como endpoint compatible para pruebas de generacion a escala.
- Investigacion sobre deteccion de texto generado por IA: al estar entrenado sin detectores en el bucle, sirve como caso de estudio para evaluar la robustez de clasificadores de texto IA frente a ajustes especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a newmeasure.ai/research/cadence-9b para el informe completo y los resultados de evaluacion, pero esos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,95 B parametros, en fp16 serian aproximadamente 18 GB de pesos; en cuantizacion de 8 bits unos 9 GB y en 4 bits unos 5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizacion o fp16 ajustado; en 16 GB seria necesario cuantizar.
- Opciones de despliegue: vLLM >= 0.17 (recomendado por el autor) o transformers >= 5.x. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cadence-9B | 8,95 B | no disponible | no disponible | Ajuste fino de Qwen3.5-9B con SFT+DPO orientado a escritura humana |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | no disponible | Modelo base sin el ajuste de estilo |
| Otros ajustes de escritura sobre Qwen3.5 | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de uso comercial hay que verificar la licencia del modelo base Qwen3.5-9B y la del propio ajuste.
- El modelo esta entrenado sobre corpus previos a noviembre de 2022, lo que puede implicar desconocimiento de eventos, tecnologias y usos posteriores a esa fecha.
- El objetivo declarado de evadir detectores de IA plantea riesgos de uso indebido (suplantacion, desinformacion); conviene evaluar el contexto de aplicacion.
- Riesgo de alucinacion inherente a un modelo de 9 B; no se han publicado evaluaciones de fidelidad factual.
- No se especifican idiomas soportados; el comportamiento multilingue depende del base y no esta verificado.
- La configuracion de inferencia recomendada es muy concreta (temperatura, min_p, stop_token_ids, thinking desactivado); desviarse de ella puede degradar la calidad o el estilo esperado.
- El repositorio tiene 0 descargas y fue creado en diciembre de 2026; se trata de un modelo muy reciente y poco validado por la comunidad.
- No se publican cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos sin vLLM o transformers modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhisheke203/cadence-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe del autor: https://newmeasure.ai/research/cadence-9b
