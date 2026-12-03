# convaiinnovations/laya-multilingual

## Resumen

Laya Multilingual es un modelo de clasificación de texto no autorregresivo desarrollado por Convai Innovations (Embedding Space), diseñado como un motor de decisiones "System 1": recibe un estado (texto, correo, ticket o JSON) junto con preguntas tipadas y devuelve respuestas tipadas con probabilidades calibradas en un único pase forward. No genera texto, por lo que no hay nada que parsear ni riesgo de alucinación en la salida. Está construido sobre el encoder mmBERT-base con 321.908.998 parámetros y una ventana de contexto nativa de 1.024 tokens que puede extenderse hasta 8.192.

El modelo cubre más de 100 idiomas y está pensado para tareas de enrutamiento, guardrails, moderación y clasificación multilingüe donde se requiere una decisión determinista con coste constante. Frente al checkpoint `laya` en inglés (ModernBERT-large, 421M), esta variante multilingüe es aproximadamente el doble de rápida y es la opción recomendada para cualquier caso que no sea exclusivamente inglés.

Su relevancia actual radica en el enfoque de "decisiones calibradas": incorpora mecanismos de abstención (`abstain`), conjuntos conformales (`prediction_set`) y detección de fuera de distribución (`unbound`), lo que permite integrarlo en pipelines de producción con umbrales de riesgo configurables (10 % por defecto) en lugar de depender de puntuaciones de confianza sin calibrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer no autorregresivo (mmBERT-base) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativa; hasta 8.192 con `max_len=8192` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 100 idiomas, incluyendo en, de, fr, es, pt, it, nl, sv, da, nb, ru, pl, tr, ar, he, fa, ur, hi, bn, ta, te, kn, ml, th, vi, id, ms, tl, ja, ko, zh, el, hu, fi, ro, sq, sl, sw, af, cy, am, hy, ka, km, my, mn, lv, is, az, jv |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mmBERT-base, un encoder transformer multilingüe de 322M de parámetros. La innovación principal no reside en la arquitectura del encoder sino en la capa de decisión que se coloca sobre él: el input se representa como una partícula en un espacio de decisión donde cada respuesta candidata es un "valle", y la posición final de la partícula determina la respuesta y su probabilidad. Este mecanismo es determinista y de coste constante, sin generación de tokens.

El entrenamiento combina el preentrenamiento multilingüe del encoder con un proceso de calibración de decisiones (RLCD, *Reinforcement Learning from Calibrated Decisions*, según los tags del modelo) que ajusta los umbrales de abstención para que la tasa de error entre las respuestas emitidas se mantenga por debajo del riesgo configurado. La model card menciona además capacidades de aprendizaje continuo mediante `agent.fit` y `agent.calibrate` con etiquetas del usuario, aunque el paquete `laya` no incluye aprendizaje continuo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de texto multilingüe con salida tipada y probabilidades calibradas en un solo pase forward.
- Respuesta a preguntas tipadas sobre un estado de entrada (texto, correo, ticket o JSON).
- Abstención calibrada (`abstain`): declina responder cuando el riesgo de error supera el umbral configurado (10 % por defecto).
- Conjuntos conformales (`prediction_set`): devuelve todas las opciones posibles a un nivel alpha de 0,10, señalando ambigüedad real cuando hay más de una.
- Detección de fuera de distribución (`unbound`): indica cuándo la entrada se parece poco a lo visto en entrenamiento.
- Enrutamiento (`route`): decide entre `auto` y `review` según abstención, tamaño del conjunto conformal o una banda de precisión calibrada al 95 % con etiquetas.
- Soporte de documentos largos de hasta 8.192 tokens.
- Capacidades multimodales (imagen, audio y vídeo) a través de la API `agent.predict(...)` con los parámetros `image=`, `audio=` o `video=`.
- Cobertura de más de 100 idiomas.
- No soporta generación de texto, tool calling ni razonamiento multi-paso autorregresivo por diseño.

## Casos de uso

- Moderación de contenido multilingüe: clasificar mensajes de usuario en más de 100 idiomas como aptos o no aptos, con abstención automática cuando la decisión es ambigua y enrutamiento a revisión humana.
- Enrutamiento de tickets de soporte: dado un ticket en cualquier idioma, decidir departamento, prioridad y urgencia en un único pase, usando `route` para enviar a revisión los casos dudosos.
- Guardrails en pipelines de LLM: verificar la salida de un modelo generativo antes de mostrarla al usuario, clasificándola como segura o insegura con probabilidades calibradas y sin coste de generación.
- Clasificación de correo entrante: analizar correos de hasta 4.000 tokens (con `max_len=8192`) para extraer intención, categoría y sentimiento, con detección de entradas fuera de distribución.
- Análisis de documentos largos: procesar contratos, hilos de conversación o logs completos en una sola lectura de hasta 8.192 tokens para responder preguntas tipadas sobre su contenido.
- Filtrado y priorización en atención al cliente: clasificar conversaciones multi-turno por tema y urgencia en tiempo real, aprovechando el coste constante y la latencia baja (aproximadamente 1,7 s para una entrada de 4.000 tokens en GPU de Apple).
- Procesamiento multimodal de entrada: clasificar imágenes, audio o vídeo junto con texto para tareas de moderación o enrutamiento que combinen modalidades.

## Benchmarks y rendimiento

La model card incluye datos de precisión en documentos largos: de 20 peticiones, entre 16 y 18 se respondieron correctamente con hasta aproximadamente 4.000 tokens de texto previo; más allá de esa longitud los resultados varían (entre 8 y 17 de 20). También se reporta que `unbound` se activó en el 71 % de las filas normales de banking77, lo que lo hace inadecuado como criterio de enrutamiento por sí solo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 322M de parámetros en fp32 el modelo ocupa aproximadamente 1,3 GB, y en fp16 alrededor de 0,65 GB (estimación a partir del tamaño del repo de 0,7 GB).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, dado el reducido número de parámetros.
- Opciones de despliegue: librería `transformers`, paquete `laya` (`pip install -U laya`), endpoints compatibles y despliegue en Azure (según tags).
- Latencia y throughput: aproximadamente 1,7 s para una entrada de 4.000 tokens en GPU de Apple; el coste es constante por petición y la velocidad depende de la longitud real de la entrada, no del límite `max_len`.

## Comparativa con modelos similares

| Modelo | Encoder | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| laya-multilingual | mmBERT-base | 322M | 1.024 (hasta 8.192) | 100+ | Apache 2.0 |
| laya | ModernBERT-large | 421M | 512 | Inglés | Apache 2.0 |
| laya-typed-decisions | ModernBERT-large | 421M | 1.024 | No disponible | Apache 2.0 |

La comparativa se limita a los checkpoints de la propia familia Laya, ya que la información disponible no incluye modelos externos comparables con datos de rendimiento. Frente a `laya`, esta variante multilingüe es aproximadamente el doble de rápida y cubre más de 100 idiomas, a costa de un contexto nativo mayor pero un encoder de menor tamaño.

## Limitaciones y advertencias

- El modelo no genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- El contexto nativo es de 1.024 tokens; los documentos largos requieren `max_len=8192` y la precisión decae más allá de aproximadamente 4.000 tokens.
- La señal `unbound` se activó en el 71 % de las filas normales de banking77, por lo que no debe usarse como criterio de enrutamiento aislado.
- El enrutamiento debe basarse en `route`, nunca en un número de confianza sin calibrar.
- El aprendizaje continuo no está incluido en el paquete `laya`, aunque la model card lo mencione.
- No se han publicado benchmarks estándar en la información disponible, lo que dificulta la comparación objetiva con alternativas.
- Riesgo de sesgo: no se documenta en la información disponible la composición del dataset de entrenamiento ni análisis de sesgos por idioma.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/convaiinnovations/laya-multilingual
- Familia Laya: https://huggingface.co/convaiinnovations/laya
- Checkpoint laya-typed-decisions: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Paper: https://doi.org/10.20944/preprints202611.0781.v1
- Repositorio del paquete laya: https://github.com/NandhaKishorM/laya
- Repositorio Vega: https://github.com/NandhaKishorM/vegaml
- Embedding Space: https://embedding.in
