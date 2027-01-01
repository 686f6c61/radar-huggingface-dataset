# ExclusiveMovies/Mistral-7B-Instruct-v0.2

## Resumen
`ExclusiveMovies/Mistral-7B-Instruct-v0.2` es un espejo publicado en Hugging Face del modelo `mistralai/Mistral-7B-Instruct-v0.2`, desarrollado originalmente por Mistral AI. No se trata de un ajuste fino propio del autor del repositorio: la model card indica de forma explícita que los pesos son una copia sin modificar del modelo base, fijada en la revisión `f34bdf28eac2f42ef39caa783a0790ca99ba9bc8`, y redistribuida bajo la licencia declarada por la fuente. Los archivos se verificaron mediante hash SHA-256 el 20 de diciembre de 2026 y coinciden byte a byte con los objetos LFS del Hub.

El modelo es un LLM causal de 7.241.732.096 parámetros, afinado con instrucciones a partir de Mistral-7B-v0.2. Respecta la arquitectura Mistral 7B, con una ventana de contexto de 32.000 tokens, `rope-theta = 1e6` y sin atención de ventana deslizante, lo que lo hace adecuado para conversaciones multi-turno y tareas que requieren contexto amplio.

Su relevancia práctica es limitada por el estado del repositorio: es un espejo, no un modelo nuevo, y la licencia declarada en el Hub es `proprietary-exclusive-movies-ltd`, mientras que la propia model card aclara que la licencia del autor del espejo no se aplica a los pesos. El autor recomienda además usar la versión más reciente, `mistralai/Mistral-7B-Instruct-v0.3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, Mistral-7B-v0.2 (sin atención de ventana deslizante, `rope-theta = 1e6`) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada; el repo contiene pesos en safetensors y PyTorch |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | El Hub declara `proprietary-exclusive-movies-ltd`; la model card indica que el repositorio es un espejo y que su licencia no se aplica a los pesos, que se redistribuyen bajo la licencia declarada por el modelo base |
| Formato de pesos | Safetensors y PyTorch; tamaño del repositorio: 29,5 GB |

## Arquitectura y entrenamiento
Se trata de un transformer causal de tipo decoder-only de la familia Mistral 7B. Respecto a Mistral-7B-v0.1, Mistral-7B-v0.2 amplía la ventana de contexto de 8.000 a 32.000 tokens, fija `rope-theta = 1e6` y elimina la atención de ventana deslizante. La versión Instruct v0.2 es un ajuste con instrucciones del modelo base Mistral-7B-v0.2, con un formato de diálogo basado en los tokens `[INST]` y `[/INST]` y mediante plantilla de chat (`apply_chat_template()`).

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos ni si se emplearon técnicas como RLHF, DPO o decodificación especulativa. La model card explica que el modelo se presenta como una demostración de que el modelo base puede ajustarse con instrucciones para obtener resultados competitivos, y señala que no incorpora mecanismos de moderación.

## Capacidades
- Generación de texto y conversación multi-turno en formato instrucción, con el esquema `[INST] ... [/INST]` o la plantilla de chat de `transformers`.
- Razonamiento y resolución de tareas de lenguaje natural con una ventana de 32.000 tokens, lo que permite incluir documentos largos en el prompt.
- Generación de código y asistencia técnica, inherente a un LLM instructivo de propósito general; no obstante, la información proporcionada no incluye evaluaciones específicas de código.
- Uso de `mistral_common` para codificar y decodificar conversaciones, y de `mistral_inference` o `transformers` para la inferencia.
- El repositorio conserva el widget de ejemplo de la model card original.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes o modo de razonamiento explícito.

## Casos de uso
- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 32.000 tokens de contexto, lo que permite incluir historiales extensos e información del cliente en el mismo prompt.
- Resumen de documentos largos: su ventana de 32.000 tokens permite procesar informes, actas o artículos extensos en un solo paso sin tropcear el contexto.
- Asistente de programación en entornos de desarrollo: puede integrarse en herramientas basadas en `transformers` o `mistral_inference` para autocompletar y explicar fragmentos de código, siempre que se valide la salida.
- Generación de contenido editorial: redacción de borradores y variaciones de texto en castellano u otros idiomas, con la advertencia de que no consta una lista oficial de idiomas soportados.
- Prototipado de agentes conversacionales: el formato `[INST]` y la plantilla de chat facilitan la construcción de pipelines de diálogo en investigación.
- Evaluación y reproducción de resultados: al ser un espejo vérificado del modelo oficial de Mistral AI, sirve para reproducir experimentos con unos pesos idénticos byte a byte.
- Despliegue en entornos con recursos limitados: un modelo de 7.000 millones de parámetros encaja en GPUs de consumo con cuantización, lo que permite ejecutar pruebas locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia general para un modelo de 7.241.732.096 parámetros, la carga en precisión completa o media precisión requiere varios GB de memoria; el repositorio ocupa 29,5 GB, lo que refleja múltiples archivos de pesos.
- GPU recomendadas: no se indican en la información disponible. Los modelos de esta familia suelen ejecutarse en GPUs de datacenter como A100 o H100, así como en GPUs de consumo de gama alta; no obstante, estos datos no proceden de la fuente consultada.
- Cabeza en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card documenta `mistral_common`, `mistral_inference` y `transformers`. Los tags del Hub incluyen `text-generation-inference`. No se documentan instrucciones para llama.cpp u Ollama en el material disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `ExclusiveMovies/Mistral-7B-Instruct-v0.2` (este repositorio) | 7.241.732.096 | 32.000 tokens | `proprietary-exclusive-movies-ltd` declarada en el Hub; la model card indica que no se aplica a los pesos | Espejo verificado del modelo base |
| `mistralai/Mistral-7B-Instruct-v0.2` | 7.241.732.096 | 32.000 tokens | La del modelo oficial de Mistral AI | Modelo original del que procede el espejo |
| `mistralai/Mistral-7B-Instruct-v0.3` | No disponible en la información | No disponible en la información | No disponible en la información | Versión recomendada por el autor del espejo |
| Mistral-7B-v0.2 (base) | No disponible en la información | 32.000 tokens | No disponible en la información | Modelo base sobre el que se afinó la versión Instruct |

Los datos de parámetros, contexto y licencia de alternativas no presentes en la información proporcionada se marcan como no disponibles. El propio repositorio advierte que la versión más reciente es `mistralai/Mistral-7B-Instruct-v0.3`.

## Limitaciones y advertencias
- El repositorio es un espejo, no un modelo entrenado por el autor: cualquier uso debe remitirse al modelo original `mistralai/Mistral-7B-Instruct-v0.2` y a su licencia.
- La licencia declarada en el Hub es `proprietary-exclusive-movies-ltd`, mientras que la model card aclara que la licencia del autor del espejo no se aplica a los pesos. Esta contradicción debe resolverse antes de un uso comercial; se recomienda consultar la licencia del modelo base.
- La model card original señala que el modelo no incorpora mecanismos de moderación, por lo que puede generar contenido inapropiado o no seguro en entornos de producción.
- Riesgo de alucinación inherente a un LLM de 7.000 millones de parámetros; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No consta una lista oficial de idiomas soportados, por lo que el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- El autor indica que la versión recomendada es `mistralai/Mistral-7B-Instruct-v0.3`, lo que sugiere que esta versión puede estar desactualizada.
- El tamaño del repositorio (29,5 GB) implica requisitos de almacenamiento y descarga considerables.
- No se documentan capacidades de tool calling, agentes o modo de razonamiento explícito en la información proporcionada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/Mistral-7B-Instruct-v0.2
- Modelo base oficial: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Versión recomendada: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Paper de Mistral 7B: https://arxiv.org/abs/2310.06825
- Blog de lanzamiento de Mistral AI: https://mistral.ai/news/la-plateforme/
- Documentación de plantillas de chat de `transformers`: https://huggingface.co/docs/transformers/main/chat_templating
- Política de privacidad de Mistral AI: https://mistral.ai/terms/
