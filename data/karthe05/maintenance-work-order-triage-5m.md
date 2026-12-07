# karthe05/maintenance-work-order-triage-5M

## Resumen

maintenance-work-order-triage-5M es un modelo de clasificación de texto en inglés, desarrollado por el usuario karthe05, diseñado para triar órdenes de trabajo de mantenimiento industrial. A partir de una descripción breve (habitualmente menos de 8 palabras), predice dos etiquetas: la prioridad (`STOP_NOW`, `TODAY`, `PLAN`, `MONITOR`) y el equipo de destino (`MECHANICAL`, `ELECTRICAL`, `HYDRAULIC_PNEUMATIC`, `INSTRUMENTATION_CONTROLS`, `LUBRICATION`, `ESCALATE`), cada una con una puntuación de confianza calibrada. El modelo aborda un problema concreto en plantas que ya disponen de SAP PM o Maximo: la clasificación manual de solicitudes por parte de planificadores, que resulta lenta e inconsistente.

Técnicamente es un modelo BERT diminuto: parte de `google/bert_uncased_L-4_H-128_A-2` (4 capas, 128 dimensiones ocultas) y añade dos cabezas de clasificación que comparten el mismo codificador. Con 4.783.754 parámetros, está pensado para ejecutarse en CPU, en dispositivos de borde o teléfonos, sin GPU ni dependencia de la nube, a aproximadamente 1,8 ms por petición.

Su relevancia radica en el equilibrio entre coste y utilidad: es el hermano ligero del modelo de 13M del mismo autor, sacrificando una pequeña cantidad de precisión (macro-F1 de prioridad 0,8265 frente a 0,8486) a cambio de ser unas 3,6 veces más rápido. Incluye un mecanismo de escalado para peticiones ambiguas y confía en la revisión humana como paso obligatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (4 capas, 128 dimensiones ocultas), dos cabezas de clasificación compartiendo encoder |
| Parametros totales | 4.783.754 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con textos cortos, habitualmente menos de 8 palabras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/bert_uncased_L-4_H-128_A-2 |
| Pipeline | text-classification |
| Dataset de entrenamiento | karthe05/maintenance-work-order-triage-data |
| Descargas | 58 |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder de tipo BERT reducida: 4 capas y 128 dimensiones ocultas, heredada de `google/bert_uncased_L-4_H-128_A-2`. Sobre ese codificador compartido se montan dos cabezas de clasificación independientes, una para prioridad y otra para ruta de equipo, de modo que una única pasada por el encoder produce ambas predicciones. El modelo está ajustado (fine-tuning) sobre el dataset `karthe05/maintenance-work-order-triage-data`, compuesto por órdenes de trabajo reales de mantenimiento industrial.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). La innovación principal no es arquitectónica sino operativa: la incorporación de puntuaciones de confianza calibradas que permiten derivar casos ambiguos a `ESCALATE` o marcar predicciones de baja confianza para revisión manual, en lugar de forzar una respuesta automática. El modelo se entrenó y evaluó sobre textos cortos de estilo orden de trabajo, mayoritariamente por debajo de 8 palabras.

## Capacidades

- Clasificación de prioridad de órdenes de trabajo en cuatro niveles: `STOP_NOW`, `TODAY`, `PLAN`, `MONITOR`.
- Clasificación de ruta o equipo responsable en seis categorías: `MECHANICAL`, `ELECTRICAL`, `HYDRAULIC_PNEUMATIC`, `INSTRUMENTATION_CONTROLS`, `LUBRICATION`, `ESCALATE`.
- Salida de puntuaciones de confianza calibradas para cada una de las dos predicciones.
- Enrutamiento de peticiones vagas o ambiguas a `ESCALATE` en lugar de adivinar.
- Capacidad de marcar sugerencias de baja confianza para revisión manual.
- Inferencia en CPU sin GPU, apta para dispositivos de borde, teléfonos y hardware de bajo coste.
- Funcionamiento totalmente offline, sin dependencia de la nube ni coste por petición.
- Procesamiento de texto en inglés exclusivamente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador de una sola pasada.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Triaje automático de solicitudes entrantes en planta: el modelo lee cada orden de trabajo al registrarse y sugiere prioridad y equipo, de modo que el planificador revisa y aprueba en lugar de clasificar desde cero. Adecuado por su latencia de 1,8 ms y su funcionamiento en CPU.
- Despliegue en dispositivos de borde en talleres y plantas: al caber en hardware de bajo coste y no requerir GPU ni conexión a la nube, puede ejecutarse localmente en el propio equipo de mantenimiento, preservando la confidencialidad de los datos operativos.
- Preclasificación dentro de SAP PM o Maximo: integrado como paso previo a la cola de planificación, reduce el tiempo que los planificadores dedican a ordenar solicitudes y homogeniza los criterios de priorización.
- Detección temprana de emergencias reales: en modo seguridad captura el 84% de las emergencias reales (64% en modo equilibrado), lo que permite alertar al equipo adecuado con antelación sin sustituir los procedimientos de seguridad del sitio.
- Filtrado de solicitudes no relacionadas con mantenimiento: al enrutar a `ESCALATE` las peticiones vagas o fuera de alcance, evita que tickets irrelevantes contaminen la cola de trabajo.
- Revisión asistida en reuniones de planificación matinal: las sugerencias con confianza baja se marcan para revisión humana, aportando un criterio objetivo y consistente a la corrección manual que hoy se hace de forma informal.
- Análisis de históricos de órdenes de trabajo: al procesar grandes volúmenes a bajo coste, permite reclasificar retroactivamente tickets antiguos y detectar patrones de priorización inconsistentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.500 órdenes de trabajo reales no vistas durante el entrenamiento:

| Metrica | maintenance-work-order-triage-5M | maintenance-work-order-triage-13M |
|---|---|---|
| Macro-F1 prioridad | 0,8265 | 0,8486 |
| Macro-F1 ruta | 0,8008 | 0,8219 |
| Latencia por texto (CPU) | 1,799 ms | 6,506 ms |
| Deteccion de emergencias reales (modo equilibrado) | 64% | no disponible |
| Deteccion de emergencias reales (modo seguridad) | 84% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un clasificador de dominio específico y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; con 4,78M de parámetros, el modelo ocupa del orden de decenas de megabytes en precisión completa, por lo que puede ejecutarse íntegramente en CPU y RAM convencional.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; no se especifican GPU recomendadas.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos de borde y teléfonos, según indica el propio autor.
- Opciones de despliegue: el formato safetensors permite cargarlo con la librería Transformers de Hugging Face; para inferencia en CPU puede exportarse a ONNX o utilizarse con llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor). No se mencionan vLLM ni TGI.
- Latencia: aproximadamente 1,8 ms por petición en CPU, según la model card.
- Throughput: no disponible de forma explícita; a partir de la latencia indicada, del orden de varios cientos de peticiones por segundo en un solo núcleo, aunque el dato no está confirmado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 prioridad | Macro-F1 ruta | Latencia (CPU) | Licencia |
|---|---|---|---|---|---|---|
| maintenance-work-order-triage-5M | 4,78M | no disponible | 0,8265 | 0,8008 | 1,799 ms | Apache 2.0 |
| maintenance-work-order-triage-13M | no disponible | no disponible | 0,8486 | 0,8219 | 6,506 ms | no disponible |
| google/bert_uncased_L-4_H-128_A-2 (base) | no disponible | no disponible | no aplica (no ajustado a la tarea) | no aplica | no disponible | Apache 2.0 |

La comparativa se limita al modelo hermano de 13M del mismo autor y al modelo base; no se dispone de información sobre otros clasificadores de triaje de mantenimiento comparables.

## Limitaciones y advertencias

- No es un sistema de seguridad: no debe utilizarse para detener, aislar o bloquear equipos automáticamente sin una persona en el proceso de decisión.
- Solo procesa texto en inglés; no admite otros idiomas.
- Entrenado y evaluado con textos cortos (mayoritariamente menos de 8 palabras); no es adecuado para informes largos o de formato libre.
- No maneja texto que describa varias averías simultáneas.
- No debe aplicarse a tickets no relacionados con mantenimiento.
- Riesgo de alucinación o error en la clasificación: la model card documenta un caso límite en el que el modelo predice `STOP_NOW` cuando la prioridad correcta es `TODAY`, aunque con confianza de 0,46, lo que permite detectar la incertidumbre.
- Las predicciones de baja confianza deben revisarse manualmente; una predicción errónea con alta confianza es más peligrosa que una con baja confianza.
- La cobertura de emergencias reales no es total: 64% en modo equilibrado y 84% en modo seguridad, por lo que parte de las emergencias pueden no detectarse automáticamente.
- Licencia Apache 2.0, que permite uso comercial con atribución; no obstante, la responsabilidad del uso en producción recae en el integrador.
- El modelo tiene pocas descargas (58) y ningún "like", lo que sugiere una validación comunitaria aún limitada.
- No se documentan sesgos conocidos ni la composición demográfica del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthe05/maintenance-work-order-triage-5M
- Dataset de entrenamiento: https://huggingface.co/datasets/karthe05/maintenance-work-order-triage-data
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-128_A-2
- Reglamento de etiquetado (v1.3): https://github.com/karthekeyan/mwo-triage/blob/main/docs/labelling-rulebook.md
- Repositorio del proyecto: https://github.com/karthekeyan/mwo-triage
