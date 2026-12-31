# keinan21/next-laya

## Resumen

Next-Laya es un modelo experimental de toma de decisiones publicado por el usuario de Hugging Face `keinan21`. Combina un codificador `RikkaBotan/NexteraBERTv2-base` de 128,75 M de parámetros con la cabeza de decisión de dos capas de Laya, lo que da un total de 143.719.641 parámetros (143,72 M), aproximadamente el 45 % del tamaña de Laya (321,9 M). Se ha ajustado completamente sobre DecisionBank en inglés, con 213.777 filas de entrenamiento.

La motivación del proyecto es comprobar hasta qué punto un modelo más pequeño puede competir con Laya en tareas de decisión en inglés. En el conjunto de test de DecisionBank (21.399 preguntas) obtiene un 76,46 % de precisión, frente al 80,26 % de Laya ajustada completamente, aunque supera a Laya en varios subconjuntos concretos. El checkpoint se publica por transparencia investigadora y su licencia es de solo investigación, pendiente de aclaración.

El modelo es relevante ahora por su enfoque de eficiencia paramétrica en una tarea muy específica (decisión y enrutamiento) y por la documentación inusualmente detallada de sus resultados, incluidas las métricas en el índice externo JEV Decision Index y las advertencias sobre defectos del conjunto congelado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador transformer NexteraBERTv2-base (128,75 M) con cabeza de decisión de dos capas (estilo Laya); código personalizado |
| Parámetros totales | 143.719.641 (143,72 M) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrenado y evaluado en inglés) |
| Licencia | `decisionbank-mixed-research-only` (solo investigación, pendiente de aclaración) |
| Formato de pesos | Safetensors (con código personalizado; requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

Next-Laya sigue un esquema de codificador más cabeza de decisión: utiliza el codificador `RikkaBotan/NexteraBERTv2-base` como extractor de representaciones y le añade la cabeza de decisión de dos capas procedente de Laya, que produce la respuesta de decisión. El modelo se ajusta completamente en DecisionBank en inglés, con 213.777 filas de entrenamiento, frente a una variante intermedia entrenada con 24.000 filas que alcanzaba el 66,62 % de precisión.

El ajuste completo con el conjunto íntegro elevó la precisión hasta el 76,46 % en el test de DecisionBank (+9,84 puntos porcentuales respecto a la variante de 24.000 filas). No se documentan en la información disponible técnicas de RLHF ni DPO, ni detalles sobre el número de tokens de entrenamiento o la composición exacta del corpus más allá del número de filas. El modelo integra código personalizado en la librería `transformers` y se distribuye bajo etiqueta `research-only`.

## Capacidades

- Toma de decisiones y clasificación de opciones en inglés: respuesta a preguntas de tipo elección, sí/no (`noul`) y puntuación (`score`).
- Enrutamiento de peticiones a modelos (router): destacado en el conjunto J11 LLM router.
- Moderación de contenido: mejor rendimiento que Laya en LiveQA moderation (62,7 %).
- Detección de rechazo (refusal) y enrutamiento en dominios específicos: Tamarillo refusal (67,5 %) y Tamarillo routing (50,7 %).
- Evaluación de seguridad prosocial: mejor que Laya en el subconjunto Prosocial safety.
- Decisiones booleanas sobre reglas (Rules boolean): 99,3 %, prácticamente empatado con Laya (99,6 %).
- Sin soporte documentado de tool calling, agentes multi-paso, visión ni audio en la información disponible.
- Idiomas: no se documentan capacidades multilingües; las evaluaciones son exclusivamente en inglés.

## Casos de uso

- Enrutamiento de consultas a modelos especializados: el modelo obtiene un 50,7 % en Tamarillo routing y supera a Bekko en el conjunto de enrutamiento, por lo que puede utilizarse para seleccionar qué modelo o servicio atiende cada petición dentro de un sistema de orquestación.
- Moderación de contenido en plataformas: con un 62,7 % en LiveQA moderation, puede desplegarse como filtro previo en pipelines de revisión de mensajes de usuario, complementando reglas heurísticas.
- Sistemas de rechazo seguro (refusal): útil para decidir cuándo un asistente debe abstenerse de responder en dominios sensibles, aunque conviene revisar su rendimiento en el estrés test de disclaimers (74,2 % frente al 98,8 % de Laya).
- Clasificación de preferencias y evaluación de respuestas: con resultados en HelpSteer3 preference y BoolQ, puede integrarse en procesos de anotación asistida o control de calidad de respuestas generadas.
- Detección de decisiones booleanas sobre reglas: su 99,3 % en Rules boolean lo hace adecuado para validar reglas de negocio codificadas en lenguaje natural en pipelines de verificación.
- Investigación en eficiencia paramétrica: como baseline experimental para estudiar cuánto rendimiento en toma de decisiones se obtiene con menos del 50 % de parámetros, sirve a investigadores que comparan arquitecturas de decisión.
- Puntuación y selección de opciones (score): su ventaja sobre Laya en preguntas de tipo `score` (62,1 % frente a 59,0 %) lo hace apto para tareas de ranking o selección entre alternativas en inglés.

## Benchmarks y rendimiento

| Benchmark | Next-Laya | Modelo comparado | Diferencia |
|---|---|---|---|
| DecisionBank test (21.399 preguntas) | 76,46 % (213.777 filas) | 80,26 % (Laya full fine-tune) | −3,79 pp |
| DecisionBank test (24.000 filas) | 66,62 % | Laya zero-shot: 49,1 % | — |
| DecisionBank / score | 62,1 % | Laya: 59,0 % | +3,1 pp |
| DecisionBank / Rules boolean | 99,3 % | Laya: 99,6 % | No significativo |
| DecisionGator (arena nueva) | 68,8 % (mejor de 6 en 4) | Bekko mejor en 2 de 6 | — |
| LiveQA moderation | 62,7 % | — | — |
| Tamarillo refusal | 67,5 % | — | — |
| Tamarillo routing | 50,7 % | — | — |
| Chris0035 Enterprise | 65,0 % (Bekko) | — | — |
| Delvix Cyber | 39,1 % (Bekko); 33–39 % todos | — | El más difícil para todos |
| Fine-tune igualado: DecisionGator test/sí-no | 74,4 % | — | Mejor de los cuatro |
| Fine-tune igualado: DecisionGator test/choices | 72,5 % | — | Mejor de los cuatro |
| Fine-tune igualado: routing phi4 OOD | 98,2 % | — | Mejor de los cuatro |
| Fine-tune igualado: refusal phi4 disclaimer | 74,2 % | Laya: 98,8 % | −24,6 pp |
| JEV Decision Index 0.3 (público, zero-shot) | Índice público 1,61; índice bruto 18,31; cobertura 0,5078 | — | 87.640 respondidas, 52.538 no soportadas |

Notas: el JEV Decision Index público es el 20 % del índice Full y no constituye un resultado SOTA. La suite congelada contiene un defecto conocido en `SGD-service-given-intent` (issue #274) que se documenta en la model card; los datos se reportan tal como se puntuaron en la suite congelada. Las cifras por dataset en el arenas nuevas son descriptivas y no se agregan entre conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 143,72 M de parámetros, en FP16 ocuparía aproximadamente 0,29 GB solo en pesos, pero no se han publicado mediciones.
- Tamaño del repositorio: 0,3 GB, lo que sugiere pesos en una precisión de 16 bits o inferior.
- GPU recomendadas: no disponible. Por tamaño, es esperable que quepa en cualquier GPU de consumo moderna, pero no se documenta.
- Opciones de despliegue: la librería indicada es `transformers` con código personalizado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona una sección de "inference speed and the Pareto frontier" referida a una pasada completa de evaluación sobre el conjunto nuevo, pero los números no están en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión DecisionBank | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next-Laya | 143,72 M | No disponible | 76,46 % (fine-tune completo) | Solo investigación, pendiente de aclarar | Hugging Face (`keinan21/next-laya`) |
| Laya | 321,9 M | No disponible | 80,26 % (full fine-tune); 49,1 % zero-shot | No disponible en la información | Referencia comparativa en la model card |
| Julia 1 | No disponible | No disponible | Zero-shot en arenas nuevas; no detallado | No disponible | Evaluado en la model card |
| Bekko | No disponible | No disponible | Mejor en Chris0035 Enterprise (65,0 %) y Delvix Cyber (39,1 %) | No disponible | Evaluado en la model card |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada. La comparación de precisión es en gran parte no equitativa en la sección de arenas nuevas (Next-Laya ya había recibido fine-tuning en DecisionBank, mientras los demás eran zero-shot), tal como advierte la model card.

## Limitaciones y advertencias

- Licencia de solo investigación: la licencia `decisionbank-mixed-research-only` se debe a un corpus DecisionBank con fuentes mixtas, algunas no comerciales y de licencia desconocida. No existe autorización de uso comercial.
- Estado pendiente de aclaración de licencia: la model card indica explícitamente que la publicación no implica permiso de licencia.
- Brecha de rendimiento frente a Laya: queda 3,79 puntos porcentuales por detrás de Laya completamente ajustada en DecisionBank, con un modelo de menos de la mitad de tamaño.
- Regresión en el estrés test de disclaimers: al ajustar en igualdad de condiciones, baja al 74,2 % frente al 98,8 % de Laya, una caída de 24,6 puntos que la propia model card describe como debilidad real.
- Baja cobertura en el JEV Decision Index público: 52.538 de 140.178 peticiones quedaron sin soporte y se contaron como incorrectas; cobertura 0,5078 y 9 benchmarks sin ninguna respuesta.
- Suite de evaluación congelada con defecto conocido: el conjunto SGD-service-given-intent tiene un fallo del constructor con fugas de información posterior al turno objetivo; los resultados sobre la suite congelada no son comparables con ejecuciones limpias.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo en la información disponible; como modelo de decisión, el riesgo de respuestas incorrectas o mal calibradas es relevante en producción.
- Idiomas: no hay evidencia de soporte multilingüe; todo el entrenamiento y las evaluaciones son en inglés.
- Código personalizado: requiere `trust_remote_code`, lo que implica revisar el código de confianza antes de ejecutarlo en producción.
- Métricas por subconjunto no agregables: las cifras por dataset de las secciones de arenas nuevas son descriptivas y no admiten afirmaciones agregadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keinan21/next-laya
- Conjunto de datos DecisionBank (enlace de licencia de la model card): https://huggingface.co/datasets/jgeuter/DecisionBank
- Referencia al protocolo de endurecimiento SOTA: `docs/06-sota-hardening-protocol.md` §13 (ruta relativa en el repositorio del modelo)
- Referencia al issue #274 (defecto del constructor SGD) y commit de corrección `2d7791c`: no disponibles como enlaces en la información proporcionada
- Referencia al commit pre-fix `9eb2dbe…` del kit de evaluación: no disponible como enlace
- Referencia al JEV Decision Index 0.3: no disponible como enlace en la información proporcionada
