# cubemaster51/inkling-tuned-lens

## Resumen

inkling-tuned-lens es un artefacto de interpretabilidad publicado por el usuario cubemaster51 en Hugging Face: un *tuned lens* (lente afinada) entrenado para el modelo Inkling 2 Mini, desarrollado en el marco del Looped Lens Challenge (Fase 2) de NDIF. No es un modelo generativo, sino un conjunto de pesos auxiliares que permite leer, en cada capa visitada, la predicción de token que el modelo haría si se truncara en ese punto. Es, por tanto, una herramienta de análisis de circuitos internos, no un modelo para desplegar en producción.

El artefacto se compone de un único fichero `tuned_v2.safetensors` de aproximadamente 6 MB. Para cada capa visitada, la lente aplica un pequeño traductor afín entrenado de rango 64 sobre el estado oculto, normalizado mediante RMS norm, y suma contribuciones de estados de bloque adicionales; después aplica la normalización final y el *unembedding* del propio modelo Inkling 2 Mini para devolver los 10 tokens más probables. Las capas con pesos son 12, 24, 34, 35, 36, 43, 44, 45, 46 y 47.

Su relevancia es metodológica: permite a investigadores estudiar cómo evoluciona la representación interna de un modelo a lo largo de sus capas y bloques, sin acceso a los pesos del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline, idiomas declarados ni documentación de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente afinada (tuned lens) sobre estados ocultos de Inkling 2 Mini; traductor afín de rango 64 por capa visitada |
| Parametros totales | No disponible (pesos auxiliares de ~6 MB; el modelo base Inkling 2 Mini no se distribuye en este repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 y f32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el entrenamiento incluyó preguntas multilingües, pero no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`tuned_v2.safetensors`) |

## Arquitectura y entrenamiento

La lente sigue el esquema clásico de *tuned lens* con una variante de bloque: para cada visita (capa) se calcula `z = n(h) + U Vᵀ n(h) + Σ c_k·n(block_state_k) + b`, donde `n(x) = x/rms(x)`, `U` y `V` son matrices bf16 de 2304×64 (rango 64), y `c` y `b` son vectores f32. Tras esa transformación se aplican la normalización final y el *unembedding* del modelo Inkling 2 Mini, y se devuelven los top-10 tokens. Las claves del fichero siguen el patrón `v{visit}.U`, `.V`, `.c` y `.b`.

El entrenamiento se realizó con preguntas sintéticas de tipo multi-hop, aritmética y multilingüe: una primera versión (v1) y un conjunto v2 más amplio que incluye intermedios de ciudad, empresa, persona, moneda, deporte, etc. Las activaciones se recogieron en la infraestructura de NDIF. Según la model card, no se usaron datos de evaluación del challenge para el entrenamiento. No se documentan número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO (no aplica a una lente).

## Capacidades

- Lectura de predicciones intermedias: devuelve los top-10 tokens que el modelo base predeciría en cada capa visitada (12, 24, 34, 35, 36, 43, 44, 45, 46, 47).
- Análisis de circuitos y evolución de representaciones a lo largo de capas y bloques.
- Soporte de preguntas multi-hop y aritméticas en el dominio de entrenamiento.
- Cobertura multilingüe parcial derivada del conjunto sintético v2.
- Integración con el ecosistema NDIF para recogida de activaciones.
- No soporta tool calling, function calling, agentes ni generación de texto autónoma: es un artefacto de interpretabilidad, no un modelo desplegable.

## Casos de uso

- Investigación de interpretabilidad mecanicista: inspeccionar en qué capa emerge una respuesta multi-hop concreta y comparar la predicción de la lente con la salida final del modelo.
- Auditoría de sesgos internos: analizar los top-10 tokens intermedios en prompts sensibles para detectar asociaciones latentes antes de que se materialicen en la salida.
- Detección de *circuitos* de copia o recuperación: usar las visitas 34-36 y 43-47 para estudiar cómo se propaga información de entidades (ciudad, empresa, persona) entre bloques.
- Validación de metodologías de lentes: comparar el tuned lens con otras técnicas (logit lens, patchscopes) sobre el mismo modelo base en tareas controladas.
- Estudio de multilingüismo: emplear el conjunto v2 con intermedios en varios idiomas para localizar capas donde se produce la transferencia cross-lingual.
- Reproducibilidad del challenge: reutilizar los pesos como línea base en la Fase 2 del Looped Lens Challenge de NDIF y en experimentos derivados.
- Docencia: ilustrar en cursos de interpretabilidad cómo se entrena y evalúa una lente sobre un modelo propietario sin acceso a sus pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de fidelidad de la lente (top-1, top-10, KL frente a la salida final) ni comparaciones con otras lentes.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima (fichero de ~6 MB); el cuello de botella es el modelo base Inkling 2 Mini, cuyos requisitos no se documentan en este repositorio.
- GPU recomendadas: cualquier GPU con soporte bf16 y f32; para recoger activaciones del modelo base se requiere acceso a la infraestructura de NDIF o a los pesos de Inkling 2 Mini.
- Cabe en GPU consumer: sí, los pesos de la lente caben en cualquier GPU consumer; el modelo base es el factor limitante.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a una lente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Capas visitadas | Rango | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-tuned-lens | Inkling 2 Mini | 12, 24, 34, 35, 36, 43, 44, 45, 46, 47 | 64 | MIT | Hugging Face (0 descargas) |
| Tuned lens estándar (Belrose et al.) | GPT-2 y otros | Todas | Variable | MIT/Apache | Repos públicos |
| Logit lens | Cualquiera | Todas | N/A | N/A | Implementación ad hoc |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para producir texto, código ni respuestas; solo devuelve top-10 tokens intermedios.
- Dependencia total del modelo base Inkling 2 Mini, cuyos pesos no se distribuyen en este repositorio; sin acceso a él, la lente es inutilizable.
- Entrenada con datos sintéticos (multi-hop, aritmética, multilingüe); su fidelidad fuera de ese dominio no está validada.
- Solo cubre 10 capas concretas; no permite análisis capa a capa completo.
- Riesgo de interpretaciones erróneas: una predicción intermedia correcta no implica que el modelo base use ese circuito en la salida final.
- Licencia MIT permite uso comercial del artefacto, pero no otorga derechos sobre el modelo base Inkling 2 Mini, cuya licencia es independiente y no se documenta aquí.
- Sin benchmarks publicados: no hay evidencia cuantitativa de fidelidad ni de robustez.
- Repositorio sin descargas ni likes: no hay validación comunitaria ni issues conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cubemaster51/inkling-tuned-lens
- NDIF (National Deep Inference Fabric): https://ndif.us/
- Looped Lens Challenge (referencia del challenge, sin URL directa en la información disponible): no disponible
- Paper de tuned lens (Belrose et al.): no disponible en la información proporcionada
