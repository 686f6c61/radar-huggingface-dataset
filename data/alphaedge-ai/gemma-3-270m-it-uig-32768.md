# alphaedge-ai/gemma-3-270m-it-uig-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-uig-32768` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para el idioma uigur mediante reduccion del vocabulario. El proceso de trimming reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que se traduce en una reduccion del 87,50% en el tamano del vocabulario y del 54,76% en el numero total de parametros, pasando de 268.098.176 a 121.297.536 parametros.

El modelo mantiene la arquitectura transformer de la familia Gemma 3 en su variante de texto (`gemma3_text`) y conserva el ajuste conversacional (it) del modelo base. Su proposito es ofrecer una huella de memoria mucho menor para despliegues en uigur, a costa de perder capacidad en otros idiomas cuyos tokens fueron eliminados del vocabulario. Es relevante para desarrolladores que necesitan inferencia de bajo coste en un idioma de bajos recursos como el uigur, donde el vocabulario completo de Gemma 3 resulta sobredimensionado.

El modelo fue publicado por el usuario `alphaedge-ai` el 21 de febrero de 2026 y se distribuye bajo los terminos de uso de Gemma. El repositorio ocupa 0,2 GB y cuenta con 37 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en bfloat16) |
| Idiomas soportados | uigur (ug) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

Datos adicionales del trimming:

| Metrica | Original | Trimmed | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 262.144 tokens | 32.768 tokens | 87,50% |
| Parametros del modelo | 268.098.176 | 121.297.536 | 54,76% |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de `google/gemma-3-270m-it`, un modelo de texto de la familia Gemma 3. No se realiza un reentrenamiento completo: la modificacion consiste en una reduccion del vocabulario (trimming) que elimina los tokens poco frecuentes en uigur y conserva los 32.768 mas relevantes para ese idioma. El proceso de minado se realizo sobre 24.729 textos del dataset `lbourdois/fineweb-2-trimming`.

Al conservar los pesos del modelo base ajustado para conversacion (it) y solo recortar la matriz de embeddings y la cabeza de salida, el modelo deberia comportarse de forma similar al original en uigur, con una huella de memoria notablemente inferior. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo fases de RLHF o DPO en el ajuste conversacional. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en uigur, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de texto general en uigur, heredados del modelo base ajustado.
- Soporte de conversaciones multi-turno mediante el formato de mensajes `role`/`content`.
- Capacidad multilingue muy limitada: solo se garantiza el uigur; los tokens de otros idiomas fueron eliminados del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de texto en uigur en entornos con recursos limitados: el modelo ocupa 0,2 GB en disco y 121 millones de parametros, lo que permite desplegarlo en CPU o en GPUs de gama baja para tareas de generacion de texto en uigur.
- Prototipado rapido de asistentes conversacionales en uigur: la plantilla de chat permite integrar el modelo en un pipeline de mensajes sin trabajo adicional de formateo.
- Clasificacion y etiquetado de textos en uigur: al ser un modelo pequeno, puede ejecutarse en lote sobre grandes volumenes de texto para tareas de extraccion o resumen.
- Educacion y experimentacion: sirve como ejemplo practico de la tecnica de trimming aplicada a un modelo de la familia Gemma, util para investigadores que estudian reduccion de vocabulario en idiomas de bajos recursos.
- Despliegue en dispositivos perifericos o entornos embebidos: la reduccion del 54,76% en parametros facilita la inferencia en hardware con poca memoria.
- Traduccion asistida uigur-castellano en pipelines internos: el modelo puede generar borradores en uigur que luego se procesan con un traductor externo, aunque la calidad en castellano no esta garantizada por la perdida de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 121 millones de parametros, en bfloat16 requiere aproximadamente 0,25 GB de VRAM para los pesos, mas el overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits la huella se reduce aun mas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPUs modernas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo actual y en CPUs con suficiente RAM.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles; no se documentan recetas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-uig-32768 | 121.297.536 | 32.768 | uigur | gemma | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | multilingue | gemma | Hugging Face |
| Otros modelos trimmed de la familia Gemma 3 | no disponible | no disponible | no disponible | gemma | no disponible |

El modelo trimmed reduce a menos de la mitad los parametros del original a cambio de restringir el soporte a uigur. No se dispone de datos de rendimiento comparativo entre ambas versiones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede rendir mal en idiomas distintos del uigur, ya que los tokens no frecuentes en ese idioma fueron eliminados del vocabulario.
- Riesgo de alucinacion inherente a un modelo de 121 millones de parametros; la calidad factual sera limitada.
- No se documentan sesgos conocidos especificos del modelo trimmed, pero hereda los del modelo base de Google.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de un despliegue en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- La longitud de contexto no esta documentada en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados complejos sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-uig-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
