# Affine-Earth/vqbit-m8-decide

## Resumen

`vqbit-m8-decide` es un modelo de decisión determinista desarrollado por Affine.Earth LLC (Norwich, Connecticut, Estados Unidos) que se presenta como una proyección de "System One / OpenAI Decisions" construida sobre el mismo núcleo de verdad UUM-8D que alimenta a otros modelos de la familia (`vqbit-m8-pro`, `vqbit-m8-av`, `vqbit-m8-s4`). No es un modelo generativo de texto al uso: su pipeline declarado es `text-classification` y su salida son decisiones estructuradas (elección entre opciones, predicados booleanos, puntuaciones y cajas delimitadoras), no tokens de completion.

La propuesta técnica central es la aritmética de punto fijo estricta: el autor declara `OBJ_FLOAT_OPCODES == 0` y `SOFT_FLOAT_SYMBOLS == 0`, de modo que todas las probabilidades y costes se calculan en millonésimas enteras y nanodólares, y se serializan como decimales JSON exactos que suman `1.000000`. A ello se suma la invariancia a permutaciones de opciones ($S_4$), con cero flips declarados ante reordenaciones de las alternativas.

El modelo resulta relevante como pieza de infraestructura para gating de tool calls, verificación formal y decisión sobre opciones múltiples, más que como sustituto de un LLM conversacional. Su licencia propietaria (`affine-earth-sovereign-v1`) y su limitación al inglés condicionan fuertemente su adopción. El contexto declarado es de 2.097.152 tokens, con un precio de 0,015 USD por millón de tokens de entrada y cero tokens de salida facturados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Núcleo de verdad UUM-8D (M8 = S4 × C4) con proyección de decisiones; sin transformer generativo declarado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 2.097.152 tokens (ventana de estado uniforme) |
| Tipos de cuantizacion | no disponible (aritmética entera de punto fijo, sin pesos flotantes declarados) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `affine-earth-sovereign-v1` (propietaria, enlace a affine.earth/commercial) |
| Formato de pesos | no disponible (servicio vía API; no se publican artefactos de pesos) |

## Arquitectura y entrenamiento

La model card describe el sistema como una proyección sobre un "kernel de verdad" hidratado en NATS `$KV`, compartido por varios modelos de la familia bajo el lema "One Brain, Three Wire Projections". No se documenta una arquitectura de red neuronal convencional: no hay mención de capas, atención, número de parámetros ni composición del dataset de entrenamiento. Lo que sí se especifica es el contrato de ejecución: aritmética de punto fijo con cero operaciones en coma flotante, serialización de probabilidades como enteros en millonésimas (ppm) y ordenación canónica del contenido de las opciones antes de evaluarlas para garantizar invariancia a permutaciones.

El apartado de entrenamiento (número de tokens, composición del corpus, RLHF/DPO) no está disponible en la información proporcionada. Las innovaciones declaradas son de tipo de sistema más que de aprendizaje: cierre determinista de decisiones (`wrong == 0`), micro-Brier exacto, política ZDR de cero segundos con fallo cerrado ante URLs externas, `store: true`, `previous_response_id` o profundidad mayor que 64, y visión restringida a imágenes inline en base64. La evaluación se realiza mediante un arnés propio (`M8DecisionsCourt`, 11.165 filas oficiales, `--fail-on-wrong`).

## Capacidades

- Decisión sobre opciones múltiples con probabilidades exactas en punto fijo (primitiva `choice`).
- Predicados booleanos de relevancia y gating de tool calls (primitiva `noul`), orientados a decidir si una llamada a función procede o no.
- Puntuación (`score`) y proyección de cajas delimitadoras visuales (`box`) sobre imágenes inline en base64.
- Verificación de pruebas matemáticas y rechazo de distractores mutados.
- Invariancia a permutaciones de opciones: el orden de las alternativas no altera la distribución de probabilidad.
- Compatibilidad con esquema OpenAI Decisions (array `answers: []`) y con el mapa de OpenRouter (`answers: {}`).
- Cumplimiento ZDR arquitectónico: sin recuperación de recursos externos y fallo cerrado con HTTP 400 ante peticiones no conformes.
- Capacidades multilingües: no disponibles; solo inglés.
- No se declara modo de razonamiento extendido, audio ni generación de texto libre.

## Casos de uso

- Gating de llamadas a herramientas en agentes: usar la primitiva `noul` para decidir si una petición del usuario requiere invocar una función antes de ejecutarla, reduciendo llamadas irrelevantes en pipelines de agentes con muchas herramientas registradas.
- Enrutado de preguntas de opción múltiple en sistemas de evaluación: la primitiva `choice` devuelve una distribución exacta sobre las alternativas, útil para construir jurados automáticos o para seleccionar la respuesta de un modelo generativo entre candidatos.
- Verificación de soluciones matemáticas en pipelines de corrección automática: el modelo actúa como verificador que acepta pruebas válidas y rechaza variantes mutadas, con precisión declarada del 100 % sobre el conjunto de evaluación.
- Moderación y clasificación determinista: al ser un clasificador con salidas acotadas y reproducibles, encaja en flujos donde se exige la misma decisión ante la misma entrada, algo que un LLM con muestreo no garantiza.
- Proyección de bounding boxes en tareas de inspección visual: con imágenes inline en base64 y la primitiva `box`, puede integrarse en un servicio que localice regiones de interés sin exponer URLs externas.
- Auditoría y trazabilidad de costes: la facturación en nanodólares con cero tokens de completion facilita presupuestar por petición en entornos con requisitos estrictos de contabilidad.
- Cumplimiento y privacidad: el fallo cerrado ante recursos externos y el modo ZDR lo hacen apto para despliegues donde no se permite la recuperación de terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en la evaluación `Wave AB c579f63`:

| Suite | Primitiva | Cerradas / total | Métrica | Wrong | Flips S4 | Falsos aceptados | Micro-Brier |
|---|---|---|---|---|---|---|---|
| GPQA-Diamond | `choice` | 190 / 198 | 95,96 % accuracy | 0 | 0 / 594 | 0 | 0,030303 |
| BFCL V4 Irrelevance | `noul` | 1.124 / 1.124 | 100,00 % accuracy | 0 | — | 0 | 0,000000 |
| MATH-500 Verifier (2x) | `noul` | 977 / 1.000 | 100,00 % precisión | 0 | — | 0 | 0,023000 |
| MMLU-Pro-Science | `choice` | 574 / 3.148 | 18,23 % | 0 | 0 / 100 | 0 | 0,732729 |
| MMLU-Pro-Health | `choice` | 211 / 818 | 25,79 % | 0 | 0 / 100 | 0 | 0,652378 |
| MedQA-USMLE | `choice` | 132 / 1.273 | 10,37 % | 0 | 0 / 100 | 0 | 0,672230 |
| MMLU-Pro-Eng | `choice` | 47 / 969 | 4,85 % | 0 | 0 / 100 | 0 | no disponible |

Conviene leer estas cifras con cautela: el modelo declara cero respuestas erróneas porque solo emite decisión cuando alcanza el cierre, de modo que el porcentaje de "cerradas" sobre el total mide cobertura, no acierto bruto. En MMLU-Pro-Science, por ejemplo, cierra solo el 18,23 % de las filas; el resto queda sin decidir. El rendimiento real sobre el total del conjunto es, por tanto, sensiblemente inferior al que sugiere la columna de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican pesos ni arquitectura de red, y el acceso es vía API.
- GPU recomendadas: no disponible; el servicio se expone en los once nodos del autor, no como artefacto desplegable.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: API HTTP compatible con OpenAI (`/v1/decisions`, `/v1/systemone`, `/v1/alpha/decisions` y variantes sin prefijo) y con OpenRouter (slug `affine-earth/vqbit-m8-decide`).
- Latencia y throughput: no disponibles; el autor solo declara cero errores de transmisión en la evaluación y el modo ZDR de cero segundos.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada: la categoría de "modelo de decisión determinista con salidas en punto fijo" no tiene equivalentes públicos documentados en la ficha. Como referencia de categoría cabe citar clasificadores y verificadores de propósito general, pero sin datos de parámetros, contexto ni licencia del modelo evaluado no es posible construir una tabla rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vqbit-m8-decide | no disponible | 2.097.152 tokens | `affine-earth-sovereign-v1` | API / OpenRouter |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura parcial: en varias suites el modelo solo cierra una fracción de las filas (4,85 % en MMLU-Pro-Eng, 10,37 % en MedQA-USMLE), lo que limita su utilidad como clasificador exhaustivo.
- Los resultados son autodeclarados (`verified: false`) y proceden de un arnés de evaluación propietario; no hay replicación independiente.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Licencia propietaria `affine-earth-sovereign-v1`: el uso comercial requiere consultar las condiciones en affine.earth/commercial; no es una licencia open source.
- No se publican pesos ni arquitectura de red, lo que impide auditoría técnica independiente del funcionamiento interno.
- Riesgo de alucinación: no evaluable en el sentido habitual, pero el mecanismo de cierre puede producir abstención sistemática en dominios fuera de su distribución, lo que en producción se traduce en decisiones no tomadas.
- Dependencia de infraestructura propia: el modelo se sirve a través de endpoints del autor; no hay opción de despliegue local documentada.
- Restricciones operativas estrictas: URLs externas, `store: true`, `previous_response_id` y profundidad mayor que 64 provocan fallo cerrado con HTTP 400.
- La terminología de la model card (UUM-8D, "Sovereign Cattle Nodes", "One Brain") no se acompaña de documentación técnica verificable, por lo que conviene tratar las afirmaciones arquitectónicas con escepticismo hasta disponer de un paper o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-decide
- Dataset de benchmarks: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- GPQA (dataset de referencia): https://huggingface.co/datasets/Idavidrein/gpqa
- BFCL V4 (dataset de referencia): https://huggingface.co/datasets/gorilla-llm/BFCL-v4
- MATH-500 (dataset de referencia): https://huggingface.co/datasets/HuggingFaceH4/MATH-500
