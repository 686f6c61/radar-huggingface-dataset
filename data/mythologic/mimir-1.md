# Mythologic/MIMIR-1

## Resumen

MIMIR-1 es un modelo de decisión no generativo desarrollado por Mythologic, diseñado para actuar como capa de decisión bajo agentes de IA. A diferencia de los LLM convencionales, no produce texto libre: recibe un contexto, una pregunta y un conjunto de opciones, y devuelve una respuesta tipada acompañada de probabilidades calibradas, las partes del contexto en las que se ha basado y una señal certificada de cuándo actuar y cuándo escalar. Está construido sobre el encoder inglés ModernBERT-Large-Instruct de Answer.AI, al que se añade una cabeza de decisión, sumando 419 millones de parámetros.

El modelo resuelve un problema concreto de los pipelines agénticos: la necesidad de decisiones estructuradas y auditables (enrutar tickets, autorizar llamadas a herramientas, verificar afirmaciones) sin el coste de parsear texto generado ni el riesgo de alucinación asociado a la generación libre. Su rasgo diferencial es el mecanismo de abstención certificada: cada llamada termina en `DECIDED`, `ABSTAINED` o `DEFERRED`, con umbrales selectivos que incluyen garantías de muestra finita.

Es relevante ahora porque buena parte de la infraestructura de agentes adolece de capas de decisión frágiles basadas en prompts y expresiones regulares. MIMIR-1 propone sustituirlas por un clasificador pequeño, determinista y con certificado de riesgo, distribuido vía el paquete `mimir-decisions` en PyPI y con pesos en safetensors y ONNX. Su alcance es exclusivamente inglés y su licencia es propia, gratuita para particulares y organizaciones por debajo de un millón de dólares de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-Large-Instruct) con cabeza de decisión |
| Parametros totales | 419 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIMIR Model License (gratuita bajo umbral de ingresos de 1.000.000 USD anuales; evaluación gratuita para todos); SDK Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

MIMIR-1 parte de `answerdotai/ModernBERT-Large-Instruct`, un encoder transformer de 419 millones de parámetros, y le añade una cabeza de decisión que mapea la representación del contexto y la pregunta sobre las opciones candidatas a una distribución de probabilidad calibrada. El modelo no genera tokens: la salida es siempre una estructura tipada (identificador de opción, booleano, etiqueta de verificación, ranking o valor acotado), lo que elimina la necesidad de parseo y el riesgo de alucinación textual.

El componente técnico más destacable es el sistema de umbrales selectivos certificados. La model card indica que los umbrales se acompañan de garantías de muestra finita, de modo que el modelo puede declarar si una respuesta es segura para actuar con un nivel de riesgo dado. Cuando la confianza no alcanza el umbral certificado, la entrada queda fuera de la distribución de calibración o no existe umbral certificado para ese tipo de decisión y nivel de riesgo, el modelo devuelve `DEFERRED` con un motivo explícito. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto con salida estructurada: selección de una opción entre varias (`choose`), selección múltiple de todas las opciones aplicables, respuesta sí/no (`yes_no`), verificación de afirmaciones contra evidencia (`verify`, con resultados `supported`, `contradicted` o `not_enough_information`), ranking de candidatos y valoración en escala ordenada (`rate`).
- Probabilidades calibradas por opción, expuestas en `result.probabilities`.
- Atribución de contexto: devuelve las partes del contexto en las que se ha basado la decisión.
- Abstención certificada con tres estados (`DECIDED`, `ABSTAINED`, `DEFERRED`) y motivos de diferimiento explícitos (`below_threshold`, `out_of_distribution`, `no_certified_threshold`).
- Uso como herramienta para agentes: enrutamiento de peticiones, control de llamadas a herramientas y verificación de afirmaciones.
- Capacidades multilingües: no disponibles; el modelo es exclusivamente inglés.
- No soporta generación de texto, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket, la pregunta "¿qué equipo debe gestionarlo?" y las opciones de equipos con sus descripciones, y devuelve el equipo asignado con probabilidad calibrada. Los casos con `DEFERRED` se derivan a revisión humana.
- Control de llamadas a herramientas en agentes: antes de ejecutar una acción sensible como un reembolso, el agente consulta a MIMIR-1 si la petición cumple la política; el certificado indica si la decisión es segura al nivel de riesgo configurado.
- Verificación de afirmaciones en pipelines RAG: dado un conjunto de pasajes de evidencia y una afirmación, el modelo devuelve `supported`, `contradicted` o `not_enough_information`, lo que permite bloquear respuestas no respaldadas antes de mostrarlas al usuario.
- Detección de inyección de prompts: con una exactitud declarada de 0,957 en el conjunto de prompt-injections, puede actuar como guardrail previo a la invocación de un LLM mayor, descartando entradas maliciosas.
- Clasificación de intenciones en asistentes conversacionales: los resultados de 0,883 en Banking77 y 0,866 en MASSIVE English lo sitúan como clasificador de intención para dominios de banca y asistentes de voz.
- Categorización de noticias y contenidos: con 0,921 de exactitud en AG News, resulta adecuado para etiquetado automático de artículos en flujos editoriales o de moderación.
- Preguntas de comprensión booleana: 0,84 en BoolQ permite usarlo para responder preguntas de sí/no sobre documentos, con abstención cuando la evidencia no basta.
- Ranking de proveedores o candidatos: dada una lista de candidatos y un requisito, devuelve el orden de mejor a peor, útil en procesos de selección o comparación de ofertas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (exactitud de coincidencia exacta, no verificados de forma independiente):

| Tarea | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| Banking77 intent | Banking77 test | Exact-match accuracy | 0,883 |
| MASSIVE English intent | MASSIVE English test | Exact-match accuracy | 0,866 |
| Typed decisions | typed-decisions test | Exact-match accuracy | 0,725 |
| Prompt injections | prompt-injections test | Exact-match accuracy | 0,957 |
| XNLI English | XNLI English test | Exact-match accuracy | 0,828 |
| BoolQ | BoolQ test | Exact-match accuracy | 0,84 |
| AG News | AG News test | Exact-match accuracy | 0,921 |

No se han publicado resultados de latencia ni de throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 419 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 1,7 GB, y alrededor de 0,85 GB en fp16. El repositorio ocupa 4,2 GB, lo que incluye los pesos en safetensors y ONNX.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en GPU de consumo: sí, con amplio margen, incluso en modelos con 8 GB de VRAM.
- Opciones de despliegue: el paquete oficial `mimir-decisions` ofrece motores de CPU (`mimir-decisions[local]`) y CUDA (`mimir-decisions[local-gpu]`), además de un cliente HTTP para despliegue remoto. Los pesos en ONNX permiten inferencia con ONNX Runtime. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIMIR-1 | 419 M | No disponible | Clasificador de decisión con abstención certificada | MIMIR Model License (gratuita bajo umbral de ingresos) | Hugging Face, PyPI |
| ModernBERT-Large-Instruct (base) | 395 M | No disponible en la información | Encoder generativo-instructivo | Apache-2.0 | Hugging Face |
| LLM generativos con salida estructurada | Miles de millones | Amplio | Generación de texto con JSON forzado | Variables | Hugging Face, APIs |

La comparación con LLM generativos es pertinente porque es la alternativa habitual para decisiones estructuradas: MIMIR-1 ofrece menor huella, salida determinista y certificado de abstención, a cambio de no poder generar texto ni razonar de forma abierta. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa inglés; cualquier registro en otro idioma queda fuera de su alcance declarado.
- No genera texto: no puede emplearse para resúmenes, redacción ni diálogo libre.
- Los umbrales certificados dependen de la distribución de calibración; entradas fuera de esa distribución se marcan como `out_of_distribution`, pero la cobertura real en producción puede diferir de la declarada si los datos cambian.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- `ABSTAINED` no debe interpretarse como un voto negativo contra una opción: indica que ninguna de las opciones listadas está respaldada, y debe enrutarse a revisión humana.
- No debe usarse como único revisor de una decisión cuyas opciones sean incorrectas; el modelo evalúa opciones, no su validez.
- La licencia MIMIR Model License es gratuita para particulares y organizaciones con ingresos brutos anuales inferiores a 1.000.000 USD, incluido uso comercial; por encima de ese umbral se requiere licencia adicional. La evaluación es gratuita para todos. El SDK se distribuye bajo Apache-2.0.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni tasas de error por subgrupo, lo que dificulta una evaluación de equidad previa a producción.
- Requiere Python 3.11 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mythologic/MIMIR-1
- Paquete en PyPI: https://pypi.org/project/mimir-decisions/
- Código y documentación: https://github.com/abderahmane-ai/mimir
- Licencia: https://huggingface.co/Mythologic/MIMIR-1/blob/main/LICENSE
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-Large-Instruct
