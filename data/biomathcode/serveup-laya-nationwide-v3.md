# biomathcode/serveup-laya-nationwide-v3

## Resumen

Serve Up Laya Multilingual — Nationwide v3 es un ajuste fino (fine-tune) del modelo Laya Multilingual de ConvAI Innovations, desarrollado por el usuario biomathcode. Su tarea es muy concreta: resolver localidades residenciales indias (pueblos, distritos, estados) a partir de conversaciones de admisión en inglés, hindi, tamil y telugu, eligiendo un candidato de una lista corta proporcionada externamente o devolviendo un motivo para diferir la decisión (ambigüedad, evidencia contradictoria, candidato ausente).

El modelo no es un LLM generativo de propósito general, sino un clasificador de decisiones tipadas construido sobre un backbone de unos 322 millones de parámetros (321.908.998 según los safetensors), presumiblemente derivado de la familia mmBERT que aparece en las etiquetas. Trabaja con un contexto de 512 tokens y está empaquetado en el formato Laya Agent, que requiere la librería `laya==0.5.6` para la inferencia.

Es relevante ahora porque aborda un problema de ingeniería muy específico —la desambiguación de direcciones en un país con enorme variabilidad toponímica y multilingüismo— con métricas muy altas en su conjunto de evaluación sintético: 99,44% de acierto geográfico y 99,84% en todas las decisiones tipadas, frente al 59,50% y 58,60% de la versión anterior (address-v2). La licencia Apache-2.0 facilita su adopción comercial, aunque las cifras deben interpretarse con cautela por el carácter sintético de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base mmBERT, según etiquetas del repo); formato Laya Agent |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, ta, te |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint en formato Laya Agent) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Laya Multilingual de ConvAI Innovations, que según las etiquetas del repositorio se basa en mmBERT. Serve Up Nationwide v3 continúa el ajuste fino de address-v2 sobre ese mismo backbone. No se detalla en la model card el número de capas, dimensión oculta ni mecanismos de atención; solo se confirma el tamaño total de parámetros y el contexto de 512 tokens empleado tanto en entrenamiento como en inferencia. El checkpoint se distribuye en formato Laya Agent, con artefactos como `questions.json` que definen el esquema de decisiones tipadas.

El entrenamiento se realizó sobre 50.000 conversaciones sintéticas de cinco turnos, divididas en 40.000 de entrenamiento, 5.000 de validación y 5.000 de test, equilibradas entre los cuatro idiomas. Los grupos de distritos son disjuntos entre particiones, lo que evita fuga de información geográfica. Se completaron dos épocas y se seleccionó la época 1 por validación. La model card no menciona RLHF, DPO ni otras técnicas de alineación; el modelo se entrena como clasificador de decisiones, no como generador de texto libre. La innovación principal es el esquema de decisiones tipadas: el modelo no solo elige un candidato, sino que aprende a abstenerse con una razón explícita cuando la evidencia es insuficiente.

## Capacidades

- Resolución de localidades residenciales indias a partir de conversaciones multi-turno y una lista corta de candidatos externos.
- Selección de candidato geográfico con jerarquía administrativa (localidad, tipo, distrito, estado).
- Decisiones tipadas de abstención: ambigüedad, evidencia contradictoria o candidato ausente de la lista.
- Procesamiento multilingüe en inglés, hindi, tamil y telugu.
- Entrada de texto y estado estructurado (conversación + candidatos) en el flujo de trabajo evaluado.
- No soporta generación libre de texto, tool calling genérico ni razonamiento multi-paso fuera del esquema de preguntas definido en `questions.json`.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Admisión de clientes en servicios de entrega: el modelo recibe la conversación de intake y la lista de localidades candidatas devuelta por un servicio de geocodificación, y selecciona la localidad correcta para generar la ruta. Es adecuado porque su tarea exacta es esa desambiguación con abstención controlada.
- Normalización de direcciones en CRM: integrado en un pipeline que extrae la conversación del cliente y consulta un catálogo geográfico, el modelo resuelve la localidad y marca como no resueltos los casos dudosos para revisión manual.
- Verificación de direcciones en onboarding financiero: con candidatos del Local Government Directory o datos postales, el modelo confirma la localidad declarada y devuelve una razón de aplazamiento cuando hay conflicto entre distrito y estado.
- Atención al cliente multilingüe en la India: al cubrir inglés, hindi, tamil y telugu, permite atender conversaciones en el idioma del usuario sin traducir previamente el intake.
- Enrutamiento logístico: dado un pedido con localidad ambigua, el modelo elige entre candidatos del mismo nombre en distintos distritos y evita entregas erróneas.
- Auditoría de registros existentes: se puede ejecutar por lotes sobre conversaciones históricas y listas de candidatos para detectar direcciones no resueltas antes de actualizar la base de datos.
- Asistencia a agentes humanos: el modelo propone una localidad y, si no está seguro, devuelve el motivo de la abstención para que el agente pida aclaración al usuario.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el test sintético retenido (5.000 decisiones de elección y 20.000 decisiones binarias adicionales):

| Metrica (test sintetico retenido) | Address-v2 | Nationwide v3 |
|---|---:|---:|
| Acierto en elección geográfica | 59,50% | 99,44% |
| Acierto en todas las decisiones tipadas | 58,60% | 99,84% |
| Candidato aceptado cuando se esperaba no selección | 1.051 / 2.500 | 1 / 2.500 |

Desglose de aciertos de elección por idioma en Nationwide v3: inglés 1.250/1.250, hindi 1.249/1.250, tamil 1.250/1.250 y telugu 1.223/1.250. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no serían aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: con 322 millones de parámetros, en fp32 ocupa aproximadamente 1,3 GB de pesos; en fp16 unos 0,65 GB. El repo completo pesa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; una RTX 4090, A100 o H100 es sobredimensionada para este modelo, pero válida.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU (la model card muestra `device="cpu"` como opción).
- Opciones de despliegue: la model card solo documenta la librería `laya==0.5.6` con `Agent` y `snapshot_download` de `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serve Up Laya Nationwide v3 | 322 M | 512 | Resolución de localidades indias con decisiones tipadas | Apache-2.0 | Hugging Face |
| Serve Up address-v2 (versión anterior) | no disponible | 512 | Misma tarea | Apache-2.0 (presumible) | Hugging Face |
| convaiinnovations/laya-multilingual (base) | no disponible | no disponible | Modelo base multilingüe | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las métricas proceden de casos sintéticos con distritos retenidos y candidatos ya proporcionados; los escenarios comparten patrones de redacción, por lo que no garantizan precisión en direcciones reales.
- Los datos geográficos mezclan nombres atestiguados con transliteraciones generadas, lo que puede introducir sesgos en la cobertura de determinadas regiones o grafías.
- No se ha evaluado la precisión sobre reconocimiento de voz en vivo; el modelo asume entrada de texto.
- El modelo está pensado exclusivamente para resolución de localidades y no debe usarse para determinar la elegibilidad de servicios gubernamentales.
- Cualquier etiqueta de no selección o ID de candidato ausente de la lista debe tratarse como no resuelto.
- El contexto está limitado a 512 tokens, lo que restringe conversaciones largas o listas de candidatos extensas.
- Solo cubre cuatro idiomas (en, hi, ta, te); otras lenguas indias no están soportadas.
- La inferencia requiere autenticación con un token que tenga acceso al repositorio y la librería `laya==0.5.6`, lo que añade una dependencia específica.
- No se han publicado datos de cuantización ni de latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biomathcode/serveup-laya-nationwide-v3
- Modelo base Laya Multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Evaluación detallada: evaluation.json en el repositorio del modelo
