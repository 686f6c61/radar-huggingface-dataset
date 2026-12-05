# acoyfellow/miniclef

## Resumen

mini-Clef es un modelo experimental de decisión (decision model) desarrollado por el usuario acoyfellow. No es un modelo de lenguaje generativo al uso, sino un cabezal de clasificación denominado `JointSchemaHead` (3,9 millones de parámetros) entrenado sobre un backbone congelado `Qwen/Qwen3-0.6B`. El modelo resuelve un problema acotado: dado un texto de entrada (tickets de soporte sintéticos) y un esquema de decisión con tipos de pregunta, devolver una respuesta estructurada.

La propuesta encaja en la categoría que el autor etiqueta como "system-one" y "clef": un componente ligero que toma decisiones rápidas sobre un modelo base congelado, en lugar de generar texto libre. El entrenamiento se realizó en la CPU de un portátil, con 300 tickets de soporte sintéticos y 10 épocas, lo que sitúa el modelo en el terreno de la prueba de concepto más que en el de producción.

Es relevante ahora como ejemplo de patrón de diseño: reutilizar un LLM pequeño congelado (Qwen3-0.6B) y añadir un cabezal entrenable de pocos millones de parámetros para tareas de decisión estructurada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor lo marca como privado y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal `JointSchemaHead` sobre backbone transformer congelado (Qwen3-0.6B) |
| Parametros totales | 3,9 M en el cabezal; backbone Qwen3-0.6B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen3-0.6B, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se distribuye como paquete Python importable) |

## Arquitectura y entrenamiento

El modelo combina un backbone `Qwen/Qwen3-0.6B` congelado con un cabezal de decisión `JointSchemaHead` de 3,9 millones de parámetros, descrito como parte de "Cloudflare Clef". El cabezal recibe la representación del backbone junto con un esquema de decisión (tipos de pregunta e instrucciones) y produce una respuesta estructurada. Al mantener el backbone congelado, solo se entrena el cabezal, lo que explica el reducido coste computacional.

El entrenamiento se llevó a cabo en la CPU de un portátil, con 300 tickets de soporte sintéticos y 10 épocas. No se documentan en la información disponible detalles sobre composición del dataset más allá de esa cifra, número de tokens, ni si hubo RLHF, DPO o ajuste por preferencias. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión estructurada sobre texto de entrada (tickets de soporte) según un esquema de tipos de pregunta.
- Respuesta a preguntas con formato de esquema (por ejemplo, determinar si un texto describe una caída del servicio).
- Ejecución en CPU de portátil, sin necesidad de GPU para inferencia.
- Integración como paquete Python mediante `MiniClef().answer(texto, esquema)`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modo de razonamiento extendido.
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un esquema de decisión para clasificarlo (por ejemplo, detectar si es una incidencia de servicio), adecuado por su bajo coste y ejecución en CPU.
- Enrutado de consultas en un sistema de atención al cliente: usar la respuesta estructurada para dirigir el ticket al equipo correspondiente sin invocar un LLM generativo grande.
- Clasificación de incidencias en pipelines internos: integrar el paquete Python en un servicio ligero que etiquete eventos según un esquema predefinido.
- Prototipado rápido de modelos de decisión: servir como plantilla para entrenar cabezales sobre backbones congelados con datasets pequeños.
- Filtrado previo en arquitecturas "system-one / system-two": usar mini-Clef como primera etapa barata antes de derivar casos complejos a un modelo mayor.
- Experimentación académica o de investigación sobre cabezales de decisión con esquemas, dado su reducido tamaño y su entrenamiento reproducible en CPU.

## Benchmarks y rendimiento

| Eval set | Accuracy | Chance |
|---|---|---|
| Tipos de pregunta vistos | 76,1% | 33,4% |
| Tipos de pregunta nunca vistos | 54,8% | 43,8% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el autor indica entrenamiento e inferencia en CPU de portátil.
- GPU recomendadas: no aplica; el backbone Qwen3-0.6B puede ejecutarse en CPU y, opcionalmente, en GPUs consumer.
- Cabe en GPU consumer: sí, dado el tamaño del backbone (0.6B) y el cabezal de 3,9 M, aunque no se documentan requisitos formales.
- Opciones de despliegue: paquete Python vía `snapshot_download` y `MiniClef`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cabezales de decisión sobre backbone congelado) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo marcado por el autor como privado y experimental; no apto para producción sin validación adicional.
- Entrenado con solo 300 tickets sintéticos y 10 épocas, lo que limita la generalización; la caída de precisión en tipos de pregunta no vistos (54,8% frente a 76,1%) lo evidencia.
- Riesgo de alucinación o de respuestas incorrectas en esquemas o dominios distintos de los de entrenamiento.
- No se documentan sesgos conocidos, cobertura idiomática ni limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la falta de documentación desaconsejan su uso directo en entornos productivos.
- El repositorio ocupa 0.0 GB y no se especifica el formato de pesos, lo que puede complicar la reproducibilidad fuera del paquete Python indicado.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/miniclef
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
