# Ashfaque94/PortReady-Qwen3.5-4B

## Resumen

PortReady-Qwen3.5-4B es un adaptador LoRA (PEFT) publicado por Ashfaque94 sobre el modelo base Qwen/Qwen3.5-4B, orientado al dominio marítimo y, en concreto, a la gestión de hallazgos de inspecciones previas a la llegada de un buque a puerto. El modelo recibe texto libre de la tripulación describiendo una deficiencia detectada a bordo y devuelve un único objeto JSON con la urgencia de cara a Port State Control (PSC), un plan de corrección, el borrador del registro de no conformidad según el Código ISM y el código armonizado de deficiencia de los MoU de París/Tokio.

Su relevancia radica en el enfoque: en lugar de recurrir a un chatbot frontera vía satélite, se despliega un modelo de 4B parámetros en el portátil de la oficina del buque, de forma totalmente offline, lo que protege datos sensibles de inspección (vetting, fletes, seguros) y garantiza respuestas reproducibles para auditorías. Fue desarrollado para el reto HackCulture × Adaption Adaptive Intelligence Challenge, empleando Adaptive Data, AutoScientist y Visualize de Adaption.

La información disponible es la model card del autor y los metadatos del repositorio; no se han publicado detalles sobre la composición del dataset de entrenamiento, la arquitectura interna del adaptador ni resultados de benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; arquitectura interna del modelo base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

PortReady-Qwen3.5-4B es un adaptador LoRA (library_name: peft) montado sobre Qwen/Qwen3.5-4B. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con pesos completos. No se detalla en la información disponible el rango del adaptador, los módulos objetivo, la tasa de aprendizaje ni el número de pasos de entrenamiento.

El entrenamiento se realizó en el marco del reto Adaption, utilizando las herramientas Adaptive Data (inventar un dataset), AutoScientist y Visualize. La model card reporta una tasa de victoria de AutoScientist frente al modelo base Qwen/Qwen3.5-4B del 83,1 % (objetivo 75 %; iteración 1: 61,9 %) sobre un conjunto de evaluación reservado. El conjunto de test consta de 120 hallazgos escritos a mano, repartidos en 16 categorías PSC (30 detenibles, 40 de arreglo antes de llegada, 30 de arreglo en 14 días y 20 observaciones), redactados de forma independiente a los datos de entrenamiento. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Como innovación práctica, el autor acompaña al adaptador con utilidades deterministas en `tools/portready_schema.py`: `repair_code()`, que mapea el título predicho al código oficial de deficiencia, y `conservative_urgency()`, que escala a `STOP_DETAINABLE` los hallazgos `FIX_BEFORE_ARRIVAL` en sistemas de emergencia (04), seguridad contra incendios (07) y medios de salvamento (11), añadiendo al DPA de la compañía a la lista de notificación.

## Capacidades

- Generación de texto estructurado en JSON con esquema fijo: urgencia PSC, motivo, plan de corrección, responsable, repuestos o herramientas, prueba de verificación y evidencias a conservar.
- Clasificación de urgencia en cuatro niveles: `STOP_DETAINABLE`, `FIX_BEFORE_ARRIVAL`, `FIX_WITHIN_14_DAYS` y `OBSERVATION`.
- Redacción de borradores de registro de no conformidad según el Código ISM (causa inmediata, causa raíz, acción correctiva, acción preventiva y verificación).
- Asignación del código armonizado de deficiencia de los MoU de París/Tokio y su título, con soporte de búsqueda determinista título-código.
- Identificación del rango responsable (por ejemplo, `CHIEF_ENGINEER`) y de la categoría de causa raíz.
- Generación de listas de notificación (DPA de la compañía, bandera, sociedad de clasificación, PSC antes de la llegada).
- Capacidad multilingüe: limitada al inglés según los metadatos.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Autoinsección previa a la llegada a puerto: la tripulación introduce el hallazgo en texto libre y el modelo devuelve urgencia, plan de corrección y papeleo de cierre en un solo JSON, lo que reduce el tiempo de preparación frente a una inspección PSC.
- Gestión de no conformidades ISM a bordo: el borrador generado (causa inmediata, causa raíz, acción correctiva y preventiva) sirve como punto de partida para el registro oficial, que un oficial revisa y firma.
- Codificación consistente para análisis de flota en tierra: el uso de `repair_code()` sobre el título predicho permite obtener códigos armonizados comparables entre buques, útil para detectar tendencias por categoría en sistemas de gestión en tierra.
- Despliegue offline en buques con conectividad satelital limitada o costosa: el adaptador sobre un modelo de 4B puede ejecutarse en el portátil de la oficina del buque sin enviar datos de inspección a servicios externos.
- Protección de datos sensibles de vetting y seguros: al mantenerse los hallazgos a bordo, se evita la exposición de información que afecta a fletes, vetting y pólizas.
- Auditoría y reproducibilidad: con pesos fijados y decodificación greedy, el mismo hallazgo produce la misma salida, lo que facilita revisiones internas y auditorías de armador o sociedad de clasificación.
- Triage conservador en sistemas críticos: aplicando `conservative_urgency()`, los hallazgos `FIX_BEFORE_ARRIVAL` en sistemas de emergencia, incendios o salvamento se escalan a `STOP_DETAINABLE` y se notifica al DPA hasta confirmación de un oficial.

## Benchmarks y rendimiento

Los datos provienen del conjunto de evaluación reservado del autor (120 hallazgos, decodificación greedy, mismo prompt para ambos modelos, scorer `eval/score.py`).

| Metrica | Base Qwen3.5-4B | PortReady |
|---|---|---|
| JSON valido % | 99,2 | 100,0 |
| Esquema completo valido % | 0,0 | 14,2 |
| Urgencia exacta % | 47,5 | 67,5 |
| Urgencia a un nivel o menos % | 84,2 | 100,0 |
| F1 de detenible (STOP) % | 53,1 | 53,7 |
| Subtriage % (menor es mejor) | 4,2 | 16,7 |
| Codigo PSC exacto % | 0,0 | 15,8 |
| Codigo PSC aceptable % | 0,0 | 19,2 |
| Codigo PSC exacto % con lookup titulo-codigo | 5,0 | 44,2 |
| Codigo PSC aceptable % con lookup titulo-codigo | 5,0 | 47,5 |
| Categoria % | 1,7 | 75,8 |
| Codigo invalido o inventado % (menor es mejor) | 100,0 | 6,7 |
| Rango responsable % | 47,5 | 75,8 |
| Categoria de causa raiz % | 49,2 | 85,8 |

Con la política conservadora y `repair_code()` aplicados sobre las mismas predicciones:

| Metrica | PortReady salida bruta | Con repair_code + politica conservadora |
|---|---|---|
| Recall de detenible | 37 % (11/30) | 67 % (20/30) |
| Precision de detenible | 100 % | 54 % |
| F1 de detenible | 53,7 % | 59,7 % |
| Subtriage (menor es mejor) | 16,7 % | 9,2 % |
| Urgencia exacta | 67,5 % | 62,5 % |
| Codigo PSC exacto | 15,8 % | 44,2 % |
| Esquema completo valido | 14,2 % | 44,2 % |

Comprobación de robustez sin batching (una predicción cada vez): urgencia 65,8 %, F1 de STOP 53,7 %, responsable 79,2 %, código inválido 4,2 %, con variaciones de hasta ±3,4 puntos respecto a la evaluación con batching.

Tasa de victoria de AutoScientist frente al modelo base: 83,1 % (objetivo 75 %; iteración 1: 61,9 %).

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al tratarse de un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base; no se proporcionan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la documentación; el autor indica que el modelo de 4B puede ejecutarse en el portátil de la oficina del buque, sin especificar hardware.
- Opciones de despliegue: no se detallan en la model card; el repositorio es un adaptador PEFT (library_name: peft), por lo que requiere cargar el modelo base Qwen/Qwen3.5-4B y aplicar el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de dominio marítimo ni adaptadores LoRA equivalentes. La única referencia de comparación es el propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PortReady-Qwen3.5-4B | Adaptador LoRA sobre 4B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Especializado en PSC, Código ISM y codificación de deficiencias; requiere el modelo base Qwen/Qwen3.5-4B |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible en la informacion proporcionada | Hugging Face | Modelo base generalista; en la evaluación del autor obtiene 0 % de códigos PSC exactos y 100 % de códigos inválidos |

## Limitaciones y advertencias

- Detección de hallazgos detenibles: la precisión cuando predice `STOP_DETAINABLE` es del 100 % (11 de 11), pero solo captura 11 de 30 hallazgos detenibles; los otros 19 quedan en `FIX_BEFORE_ARRIVAL`, un nivel por debajo. El subtriage bruto es del 16,7 %, frente al 4,2 % del modelo base, que llama detenible al 69 % de los hallazgos.
- Códigos PSC: el modelo suele acertar el título pero falla el número de cinco dígitos; el código exacto bruto es del 15,8 %. Se recomienda usar `repair_code()` en producción, que eleva el acierto exacto al 44,2 %.
- Validez de esquema completo: solo el 14,2 % bruto (44,2 % con `repair_code()` y política conservadora), debido principalmente al desajuste entre título y código.
- Política conservadora: las tres categorías elegidas (04, 07 y 11) son las clásicas de detención, pero se seleccionaron después de ver los resultados de test, por lo que las cifras asociadas deben tratarse como indicativas y no como un resultado independiente.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el adaptador depende del modelo base Qwen/Qwen3.5-4B, cuyos términos no se detallan en la información disponible.
- Robustez: la evaluación sin batching muestra variaciones de hasta ±3,4 puntos; el modelo no debe usarse como única fuente de decisión en hallazgos críticos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo base inventa códigos de deficiencia (100 % inválidos); el adaptador reduce este problema al 6,7 %, pero no lo elimina.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 19 de diciembre de 2026.
- Uso en producción: la model card recomienda aplicar la política conservadora a bordo y revisión humana por un oficial antes de cerrar registros ISM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashfaque94/PortReady-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código y evaluador (`eval/score.py`, `tools/portready_schema.py`, `eval/preds_portready_unbatched.jsonl`): no se proporciona URL en la información disponible; se mencionan rutas internas en la model card.
- Notebook de Kaggle y notebook privado `portready-eval-unbatched-check`: mencionados en la model card sin URL disponible.
- Reto HackCulture × Adaption Adaptive Intelligence Challenge: mencionado sin URL disponible.
