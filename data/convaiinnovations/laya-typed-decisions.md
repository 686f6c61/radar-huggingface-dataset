# convaiinnovations/laya-typed-decisions

## Resumen

Laya Typed-Decisions es un modelo de clasificación de texto de tipo "System 1" desarrollado por ConvAI Innovations (bajo el paraguas del laboratorio Embedding Space). Se trata de un encoder ModernBERT-large de 421 millones de parámetros, afinado específicamente sobre cuatro flujos de trabajo: observabilidad de trazas de agentes, atención al cliente, procesamiento de facturas e incidentes de seguridad. Su propuesta es radicalmente distinta a la de un LLM generativo: en lugar de generar texto, coloca la entrada en un espacio de decisión donde cada respuesta candidata es un "valle" y la entrada una partícula que rueda y se asienta en uno de ellos, devolviendo la respuesta junto con su probabilidad calibrada.

El modelo forma parte de la familia Laya, que incluye un checkpoint general en inglés (`laya`) y uno multilingüe (`laya-multilingual`). Este checkpoint concreto extiende el contexto de 512 a 1024 tokens respecto al modelo base, lo que permite procesar hilos de conversación, facturas o trazas de agente completas en una sola lectura. La salida no es solo una etiqueta: incluye probabilidad calibrada, conjunto conformal (`prediction_set`), una decisión de abstención (`abstain`) y una ruta operativa (`route`), pensada para integrarse en pipelines de producción donde el coste de un falso positivo es alto.

Su relevancia actual radica en dos factores: la licencia Apache 2.0 sin restricciones para uso comercial y su coste de inferencia constante y determinista, sin generación autoregresiva. Con 2530 descargas y 176 likes, el modelo está orientado a equipos que necesitan clasificadores fiables y auditables más que asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer, no autoregresivo) |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre ModernBERT-large, un encoder transformer bidireccional con 421 millones de parámetros, y se presenta como un modelo de decisión no autoregresivo. En lugar de generar tokens, el sistema proyecta la entrada como una partícula en un espacio de decisión de baja dimensión donde cada respuesta candidata ocupa un "valle"; la partícula rueda y se asienta en el valle más profundo, que determina la respuesta, y la profundidad del asentamiento da la probabilidad asociada. Este mecanismo es determinista y de coste constante.

El afinado se realizó sobre los flujos de trabajo del dataset `typed-decisions`, que cubre observabilidad de trazas de agentes, atención al cliente, procesamiento de facturas e incidentes de seguridad. El contexto se amplió de 512 a 1024 tokens respecto al checkpoint base. La model card menciona una calibración de umbrales para que la tasa de error entre las respuestas emitidas se mantenga por debajo del riesgo configurado (10 % por defecto), así como un conjunto conformal a nivel alpha 0.10. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable es el paquete `laya`, que permite usar cualquier LLM congelado (de 0.8B a 27B) como "lector" sobre el que opera el motor de decisión, manteniendo el mismo motor byte-idéntico entre lectores. El modelo también incorpora las señales `abstain` (abstención calibrada), `prediction_set` (conjunto conformal) y `unbound` (entrada fuera de distribución), además de `route` (`auto` o `review`) para el enrutado operativo.

## Capacidades

- Clasificación de texto con probabilidades calibradas en dominios específicos: observabilidad de agentes, atención al cliente, facturas e incidentes de seguridad.
- Abstención calibrada (`abstain`): declina responder cuando el riesgo de error supera el umbral configurado (10 % por defecto).
- Conjunto conformal (`prediction_set`): devuelve todas las opciones plausibles a alpha 0.10; una sola opción indica certeza, varias indican ambigüedad real.
- Detección de entradas fuera de distribución (`unbound`): señala entradas que no se parecen a nada conocido, aunque con la advertencia de que también se activó en el 71 % de filas normales de banking77.
- Enrutado operativo (`route`): decisión binaria entre `auto` y `review` basada en abstención, tamaño del conjunto conformal o una banda de precisión calibrada al 95 % si se dispone de etiquetas.
- Aprendizaje continuo mediante `agent.fit` / `agent.calibrate` (no incluido en este paquete de pesos).
- Soporte multimodal (imagen, audio y vídeo) a través de `agent.predict(...)` en la versión 0.5 del paquete `laya`.
- Capacidad de operar con cualquier LLM congelado como lector subyacente, de 0.8B a 27B parámetros.
- Idioma: inglés únicamente en este checkpoint.

## Casos de uso

- **Procesamiento de facturas**: clasificar documentos entrantes por tipo, detectar anomalías y enrutar a revisión manual solo cuando el modelo se abstiene o el conjunto conformal contiene más de una opción, reduciendo el volumen de revisión humana sin sacrificar precisión.
- **Triaje de incidentes de seguridad**: clasificar alertas por severidad y categoría, usando la señal `route` para decidir qué incidentes se escalan automáticamente y cuáles requieren análisis humano, con garantía de que la tasa de error entre los auto-enrutados se mantiene bajo el umbral configurado.
- **Atención al cliente automatizada**: clasificar tickets y mensajes multi-turno en categorías operativas (queja, solicitud, cancelación, etc.) con contexto de 1024 tokens, suficiente para hilos completos, y derivar a `review` los casos ambiguos.
- **Observabilidad de agentes**: etiquetar trazas de agentes LLM para detectar fallos, bucles o comportamientos anómalos en pipelines de producción, aprovechando el contexto ampliado para leer secuencias de llamadas completas.
- **Enrutado de colas de soporte**: usar la señal `route` como gate en un sistema de tickets para decidir automáticamente qué conversaciones pueden resolverse sin intervención y cuáles se asignan a un agente humano, con una banda de precisión calibrada al 95 % sobre datos propios.
- **Filtrado previo en pipelines RAG**: clasificar consultas de usuario antes de invocar un LLM generativo, descartando o etiquetando entradas fuera de distribución (`unbound`) para evitar respuestas alucinadas sobre dominios no cubiertos.
- **Clasificación de documentos contractuales**: con 1024 tokens de contexto, procesar fragmentos de contratos y clasificarlos por cláusula o tipo documental, derivando los casos ambiguos a revisión legal.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren principalmente al sistema Laya con aprendizaje continuo, no exclusivamente a este checkpoint. Se recogen a continuación los que aparecen en la información disponible.

Aprendizaje continuo sobre 14 plantillas de decisión (31 preguntas), evaluado en 60 filas reservadas por plantilla:

| Sistema | Día uno | Tras 40 respuestas confirmadas | Tras 120 |
|---|---|---|---|
| Laya con aprendizaje continuo | 84.7% | 91.6% | 96.0% |
| Jev 1.14 (API alojada) | 89.5% | 91.5% | 92.6% |

Aprendizaje desde un flujo de datos (lector de 4B, filas reservadas, noviembre 2026):

| Sistema | banking77 (924 reservadas tras 4.928 filas) | typed-decisions (2.000 decisiones tras 1.200 filas) |
|---|---|---|
| Laya | 87.5%, ECE 0.028, 92.5% enrutado auto a 91.5% de precisión | 73.7%, ECE 0.031 |
| Jev 1.14 | 79.4% tal cual (ECE 0.078), 85.7% con ejemplos | 74.7%, ECE 0.047 |

Rendimiento entre lectores (motor de decisión idéntico, 50.676 registros reservados):

| Lector | Precisión | ECE |
|---|---|---|
| 0.8B | 76.5% | 0.010–0.021 |
| 4B | 79.1% | 0.010–0.021 |
| 27B | 81.1% | 0.010–0.021 |

Coste del aprendizaje: 300 respuestas en 34 s con 8 hilos de CPU sin GPU (0.72 s por respuesta, 6.4 GB de RAM); en GPU, 40 ms y 2 GB. El afinado clásico del encoder sobre las mismas 300 filas tarda 89 s en GPU con 9 GB y reescribe los 421M de pesos.

No se han publicado resultados de benchmarks específicos de este checkpoint aislado (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 421M parámetros en fp16 el modelo ocupa aproximadamente 0.85 GB de pesos, y en fp32 unos 1.7 GB, más el overhead de activaciones para 1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM libre es suficiente para el encoder; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (librería nativa), `pip install -U laya` para el motor de decisión completo, y endpoints compatibles según los tags del repositorio. También se menciona despliegue en Azure (`deploy:azure`).
- Latencia y throughput: no se publican cifras específicas para este checkpoint. El aprendizaje continuo reporta 0.72 s por respuesta en CPU (8 hilos) y 40 ms en GPU, pero son cifras del proceso de ajuste, no de inferencia pura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Laya Typed-Decisions** | 421M | 1024 | Encoder clasificador con decisión calibrada | Apache 2.0 | Hugging Face, paquete `laya` |
| Laya (base) | 421M | 512 | Encoder clasificador, inglés general | Apache 2.0 | Hugging Face |
| Laya Multilingual | 322M | 1024 | Encoder clasificador, 100+ idiomas | Apache 2.0 | Hugging Face |
| Jev 1.14 | No disponible | No disponible | Sistema de decisión alojado | No disponible (API) | API alojada |

Jev 1.14 es el competidor directo citado en la model card: obtiene mejores resultados en el día uno (89.5 % frente a 84.7 %), pero no puede enseñarse (solo promptearse) y es una API alojada con 364 ms por petición desde India. Laya lo supera tras 120 respuestas confirmadas (96.0 % frente a 92.6 %). No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Solo inglés**: el checkpoint está entrenado y etiquetado únicamente para inglés; no se garantiza rendimiento en otros idiomas.
- **Alucinación**: al ser un clasificador no generativo, no "alucina" texto, pero puede asignar alta confianza a etiquetas incorrectas en dominios fuera de su distribución de entrenamiento.
- **`unbound` poco fiable como filtro**: la propia model card advierte que la señal `unbound` se activó en el 71 % de filas normales de banking77, por lo que no debe usarse como único criterio de enrutado.
- **Sesgos**: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre flujos de trabajo específicos (facturas, atención al cliente, seguridad), puede heredar sesgos presentes en esos datos.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones, pero el aprendizaje continuo no está incluido en este paquete de pesos.
- **Limitación de contexto**: 1024 tokens es suficiente para hilos y documentos cortos, pero insuficiente para contratos extensos o logs muy largos sin fragmentación.
- **Dependencia del lector**: el rendimiento del sistema completo depende del LLM congelado usado como lector; los resultados varían entre 76.5 % (0.8B) y 81.1 % (27B) en los datos publicados.
- **Rendimiento en dominios genéricos**: la model card reconoce que, en zero-shot sobre suites públicas genéricas, un modelo alojado de gran tamaño obtiene mejores resultados.
- **Enrutado**: debe usarse la señal `route`, nunca un número de confianza aislado, para tomar decisiones en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Familia Laya: https://huggingface.co/convaiinnovations/laya
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Modelo multilingüe: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Paper: https://doi.org/10.20944/preprints202611.0781.v1
- Repositorio del proyecto (Vega ML): https://github.com/NandhaKishorM/vegaml
- Laboratorio: https://embedding.in
