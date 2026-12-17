# bineric/Zuse-27B

## Resumen

Zuse 27B es un modelo de decisión (decision model) desarrollado por Bineric, un fine-tuning de Qwen/Qwen3.8-27B orientado a clasificación zero-shot y tareas de decisión con opciones fijas. A diferencia de un modelo conversacional, Zuse no genera texto libre: recibe un documento y una o varias preguntas con opciones predefinidas (sí/no, elección múltiple hasta 255 opciones, o escala ordenada) y devuelve la opción elegida junto con una probabilidad calibrada para cada alternativa.

El modelo está entrenado en 27 idiomas europeos (incluido el español) y está pensado para automatizar decisiones sobre documentos de hasta 65.536 tokens por petición en la API. Su propuesta de valor es la calibración: al proporcionar probabilidades fiables, permite actuar automáticamente sobre las respuestas con alta confianza y derivar el resto a revisión humana.

Es relevante ahora porque cubre un nicho distinto al de los LLM generativos: enrutamiento de tickets, etiquetado de datasets, moderación de contenido o guardrails para agentes, donde la salida estructurada y la calibración importan más que la generación de texto. Los pesos no se publican: el acceso es exclusivamente vía API de Bineric o despliegue desde AWS Marketplace.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens por petición en la API (unos 100 páginas) |
| Tipos de cuantizacion | no disponible (acceso solo vía API) |
| Idiomas soportados | 27 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv, uk |
| Licencia | bineric-terms (licencia propietaria; enlace a términos de uso) |
| Formato de pesos | no disponible (pesos no publicados; acceso solo por API) |

## Arquitectura y entrenamiento

La información disponible indica que Zuse 27B es un fine-tuning del modelo base Qwen/Qwen3.8-27B, con la relación de modelo base marcada como "finetune". No se detalla en la información proporcionada la arquitectura interna del modelo base ni los detalles del proceso de ajuste (número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO).

La innovación técnica destacable es el enfoque de "decision model" con calibración: el modelo responde únicamente con opciones predefinidas y devuelve probabilidades calibradas para cada opción. El autor reporta una métrica de error de calibración (ECE) de 0,016 en su suite de evaluación, lo que indica que la confianza declarada se corresponde estrechamente con la precisión real. La evaluación se realizó sobre una suite europea de 20.044 preguntas en 27 idiomas, construida a partir de 11 fuentes excluidas del entrenamiento y que cubre 9 grupos de tareas.

## Capacidades

- Clasificación zero-shot con opciones fijas: preguntas de tipo sí/no (`noul`), elección múltiple (`choice`, hasta 255 opciones) y escala ordenada (`score`).
- Salida estructurada con probabilidades calibradas para cada opción, sin texto libre.
- Procesamiento de documentos largos de hasta 65.536 tokens por petición (aproximadamente 100 páginas).
- Multilingüe: entrenado en 27 idiomas europeos, con capacidad de funcionar en más idiomas según los resultados del autor.
- Respuesta a múltiples preguntas en una sola pasada sobre el mismo documento.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso en el sentido de un LLM conversacional; su función es la decisión sobre opciones predefinidas.

## Casos de uso

- Enrutamiento de correos y tickets: el modelo clasifica cada mensaje entrante en equipos o categorías predefinidas (`choice`) y asigna urgencia con una escala (`score`), permitiendo enrutamiento automático cuando la probabilidad supera un umbral.
- Etiquetado de grandes datasets: clasificación masiva de documentos en categorías fijas con probabilidades por opción, útil para anotación asistida y control de calidad.
- Revisión de contratos y formularios contra checklists: preguntas sí/no (`noul`) sobre cláusulas o campos obligatorios de documentos largos de hasta 65.536 tokens.
- Moderación de contenido: clasificación de textos en categorías de política con umbral de confianza para derivar casos dudosos a revisión humana.
- Guardrails para agentes: verificación de que la salida o acción de un agente cumple una lista de criterios antes de ejecutarla, con probabilidad calibrada por criterio.
- Gestión de reclamaciones y expedientes: clasificación de casos en tipos, prioridades y decisiones sí/no sobre criterios documentados.
- Automatización con umbral de confianza: gracias a la calibración (ECE 0,016 reportado), se pueden automatizar las respuestas con alta probabilidad y escalar el resto a una persona.

## Benchmarks y rendimiento

El autor reporta resultados sobre una suite europea de 20.044 preguntas en 27 idiomas, construida con 11 fuentes excluidas del entrenamiento y 9 grupos de tareas. Las métricas incluyen precisión (accuracy), error de calibración (ECE), Brier score y porcentaje automatizable a un nivel de error dado. En la información disponible no se incluyen las cifras concretas de la tabla de resultados, solo la descripción de las métricas y el ECE de 0,016 mencionado en el texto. Cada prueba se ejecutó una vez con una semilla de entrenamiento.

No se han publicado en la información disponible resultados numéricos completos de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- Los pesos no se publican, por lo que no hay requisitos de VRAM para inferencia local.
- El acceso es exclusivamente vía API de Bineric (servidores en la UE) o despliegue desde AWS Marketplace.
- No es posible ejecutar el modelo en GPU consumer (RTX 4090, etc.) ni con vLLM, llama.cpp, Ollama o TGI, al no haber pesos disponibles.
- Latencia reportada: un documento de 60.000 tokens tardó aproximadamente 35 segundos en la API.
- Precio de la API: 0,75 USD por millón de tokens de entrada, sin coste por tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zuse 27B | 27B | 65.536 tokens (API) | Decision model con probabilidades calibradas | bineric-terms (propietaria) | Solo API / AWS Marketplace |
| Zuse 9B (hermano) | 9B | no disponible | Decision model, más rápido y económico (0,12 USD/1M tokens de entrada) | bineric-terms | Solo API |
| TypeSafe Jev | no disponible | no disponible | Decision model con formato de petición compatible | no disponible | API (el autor indica compatibilidad de formato) |

No se dispone en la información proporcionada de comparativas numéricas de rendimiento frente a estos u otros modelos.

## Limitaciones y advertencias

- Los pesos no están publicados: no es posible inspeccionar, modificar ni desplegar el modelo en infraestructura propia fuera de la API o AWS Marketplace.
- La licencia es propietaria (bineric-terms); el uso comercial está sujeto a los términos de Bineric, que deben revisarse antes de integrarlo en producción.
- El modelo solo responde con opciones predefinidas; no sirve para generación de texto libre ni para tareas fuera del esquema de decisión.
- La suite de evaluación se usó también para seleccionar los modelos publicados, por lo que las puntuaciones son probablemente algo optimistas según el propio autor.
- Los resultados de benchmark se obtuvieron con una sola ejecución y una sola semilla de entrenamiento, lo que limita la robustez estadística de las cifras.
- Riesgo de alucinación acotado por diseño (solo elige entre opciones), pero la calibración puede degradarse en dominios o idiomas distintos de los 27 idiomas europeos de entrenamiento.
- El contexto máximo en la API es de 65.536 tokens por petición; documentos más largos requieren troceado.
- Los datos se procesan en servidores de la UE, sin almacenamiento ni registro de peticiones según el autor; conviene verificar el DPA para cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/bineric/Zuse-27B
- Página del producto: https://bineric.com/zuse
- Alta y API key: https://platform.bineric.com/signup
- Documentación de la API: https://bineric.com/platform/docs#zuse
- Paper: https://arxiv.org/abs/2611.06238
- AWS Marketplace: https://aws.amazon.com/marketplace/pp/prodview-p4pgjmsbglf76
- Modelo hermano Zuse 9B: https://huggingface.co/bineric/Zuse-9B
- Términos de uso: https://bineric.com/legal/terms-of-use
- DPA: https://bineric.com/legal/dpa
- Guía de migración desde Jev: https://bineric.com/zuse/jev-alternative
