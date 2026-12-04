# bineric/Zuse-9B

## Resumen

Zuse 9B es un modelo de decisión desarrollado por Bineric, diseñado para leer un documento y responder preguntas de opción fija sobre él, devolviendo una probabilidad calibrada para cada opción en lugar de texto libre. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-9B-Base, con aproximadamente 9.000 millones de parámetros, orientado específicamente a tareas de clasificación, enrutamiento y etiquetado multilingüe en 27 lenguas europeas.

El modelo resuelve el problema de automatizar decisiones sobre documentos con un control explícito del riesgo: al proporcionar probabilidades calibradas, permite actuar automáticamente sobre las respuestas seguras y derivar las inciertas a revisión humana. Es relevante ahora porque cubre un nicho poco atendido —la clasificación calibrada multilingüe europea— y porque su predecesor en la familia, Zuse 27B, ofrece mayor precisión con la misma interfaz.

Un dato crítico: los pesos no están publicados. Zuse 9B solo está disponible a través de la API de Bineric y en AWS Marketplace, con un precio de 0,12 dólares por millón de tokens de entrada y sin coste por tokens de salida. La página de Hugging Face es descriptiva, no descargable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B-Base); detalles internos no disponibles |
| Parámetros totales | ~9.000 millones (heredados del modelo base) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 65.536 tokens por petición en la API |
| Tipos de cuantización | No disponible (solo acceso vía API; no se distribuyen pesos) |
| Idiomas soportados | 27 lenguas europeas: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv, uk; otras lenguas vía el modelo base (puntuaciones para 210 lenguas en el paper) |
| Licencia | bineric-terms (licencia propietaria; enlace en bineric.com/legal/terms) |
| Formato de pesos | No disponible (no se publican pesos; solo API) |

## Arquitectura y entrenamiento

Zuse 9B es un fine-tune supervisado del modelo base Qwen/Qwen3.5-9B-Base, según la relación `base_model_relation: finetune` declarada en la model card. La arquitectura subyacente es un transformer de aproximadamente 9.000 millones de parámetros, aunque la model card no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura, sino en el paradigma de salida: el modelo no genera texto libre, sino que responde únicamente con distribuciones de probabilidad sobre opciones predefinidas. Admite tres tipos de pregunta —`noul` (sí/no), `choice` (hasta 255 opciones) y `score` (escala ordenada)— y responde a todas las preguntas en una sola pasada. El paper asociado (arXiv:2611.06238) describe el método de calibración y la evaluación sobre 20.044 preguntas en 27 lenguas provenientes de 11 fuentes no vistas durante el entrenamiento.

## Capacidades

- Clasificación zero-shot con opciones fijas: devuelve probabilidad calibrada para cada opción, sin generar texto libre.
- Preguntas de sí/no (`noul`) con probabilidad de "sí".
- Selección entre hasta 255 opciones (`choice`).
- Puntuación en escalas ordenadas (`score`), como "No urgente → Crítico".
- Respuesta a múltiples preguntas en una sola pasada sobre el mismo documento.
- Procesamiento de documentos largos de hasta 65.536 tokens.
- Capacidades multilingües en 27 lenguas europeas, con cobertura adicional vía el modelo base.
- Calibración de probabilidades (ECE de 0,023), lo que permite fijar umbrales de automatización.
- Sin soporte de tool calling ni de agentes multi-paso según la información disponible.
- Sin capacidades de visión ni audio: solo texto.
- Sin modo de razonamiento explícito (no se mencionan etiquetas think).

## Casos de uso

- Enrutamiento de correos y tickets de soporte: se envían el asunto y el cuerpo del ticket como `state` y se define una pregunta `choice` con los equipos disponibles (facturación, técnico, otros). Las probabilidades permiten derivar automáticamente los casos con confianza alta y escalar el resto.
- Etiquetado masivo de datasets: clasificación por tema y sentimiento sobre grandes volúmenes de texto en 27 lenguas, aprovechando el precio de 0,12 dólares por millón de tokens de entrada y la ausencia de coste por salida.
- Revisión de contratos y formularios contra una checklist: preguntas `noul` del tipo "¿incluye cláusula de confidencialidad?" o "¿figura la fecha de vencimiento?", con probabilidad asociada para decidir si requiere revisión humana.
- Moderación de contenido: preguntas de sí/no y escalas de gravedad sobre textos enviados por usuarios, con umbrales calibrados para reducir falsos positivos.
- Guardarraíles para agentes: clasificación de la intención o del riesgo de una petición antes de que un agente ejecute una acción, usando el modelo como filtro previo.
- Análisis de opiniones y encuestas: clasificación por sentimiento y tema en múltiples lenguas europeas, con una precisión reportada del 89 % en sentimiento y del 89 % en tema.
- Triaje de urgencia en atención al cliente: uso del tipo `score` para situar la petición en una escala de urgencia y priorizar la cola de atención.

## Benchmarks y rendimiento

Resultados medidos sobre una suite europea de 20.044 preguntas en 27 lenguas, procedentes de 11 fuentes no vistas durante el entrenamiento:

| Métrica | Zuse 27B | Zuse 9B |
|---|---|---|
| Precisión (accuracy) | 87,5 % | 84,1 % |
| Error de calibración (ECE) | 0,016 | 0,023 |
| Decisiones automatizables con presupuesto de error del 5 % | 77 % | 67 % |
| Documentos largos (2k–32k tokens, dato al inicio, medio o final) | 98,2 % | 98,0 % |

Por tarea (precisión):

| Tarea | Zuse 9B | Zuse 27B |
|---|---|---|
| Intenciones de cliente (banca) | 94 % | 94 % |
| Tema | 89 % | 90 % |
| Sentimiento | 89 % | 90 % |
| Comprensión lectora | 88 % | 93 % |
| Legal (sentencias judiciales) | 72 % | 79 % |
| Aceptabilidad gramatical | 72 % | 73 % |
| Conocimiento general | 68 % | 76 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que los pesos no se distribuyen y el modelo solo se ofrece vía API.
- GPU recomendadas: no aplica para despliegue propio; el servicio se ejecuta en servidores de Bineric en la UE.
- Cabe en GPU de consumo: no disponible (no hay pesos descargables).
- Opciones de despliegue: exclusivamente API de Bineric (endpoint `https://api.bineric.com/v1/zuse`) y AWS Marketplace. No hay soporte para vLLM, llama.cpp, Ollama ni TGI al no publicarse pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (suite europea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zuse 9B | ~9.000 M | 65.536 tokens | 84,1 % | bineric-terms (propietaria) | Solo API / AWS Marketplace |
| Zuse 27B | ~27.000 M (estimado) | No disponible | 87,5 % | bineric-terms (propietaria) | Solo API / AWS Marketplace |
| Qwen3.5-9B-Base | ~9.000 M | No disponible | No disponible | No disponible | Pesos públicos (modelo base) |
| TypeSafe Jev | No disponible | No disponible | No disponible | No disponible | API (formato de petición compatible) |

La comparación con modelos de clasificación zero-shot de código abierto (por ejemplo, DeBERTa o XLM-R fine-tuneados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Preguntas de conocimiento general limitadas por el modelo base: precisión del 68 %, pensado para preguntas sobre el documento enviado, no para conocimiento enciclopédico.
- Preguntas legales: 72 % de precisión y el modelo rara vez alcanza confianza suficiente para automatizar; se recomienda mantener revisión humana.
- Lenguas con rendimiento inferior: noruego nynorsk (57 %), islandés (74 %) y noruego bokmål (77 %).
- El orden de las opciones altera aproximadamente el 6 % de las respuestas (un 3,5 % si se promedian dos órdenes).
- Las instrucciones insertadas dentro del documento se siguen ligeramente por encima del azar, lo que supone un riesgo de inyección de prompts.
- Solo texto: sin entrada de imágenes.
- No debe usarse en solitario para decisiones sobre empleo, crédito, prestaciones o cuestiones legales de una persona.
- Licencia propietaria bineric-terms: uso comercial sujeto a los términos de Bineric; no hay pesos disponibles para auditoría ni despliegue propio.
- El servicio se aloja en servidores de la UE; las peticiones no se almacenan, registran ni usan para entrenamiento según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bineric/Zuse-9B
- Modelo hermano (27B): https://huggingface.co/bineric/Zuse-27B
- Paper (arXiv:2611.06238): https://arxiv.org/abs/2611.06238
- Demo sin cuenta: https://bineric.com/zuse
- Documentación de la API: https://bineric.com/platform/docs#zuse
- Registro en la plataforma: https://bineric.com/platform/signup
- Alternativa a Jev: https://bineric.com/zuse/jev-alternative
- Términos de licencia: https://bineric.com/legal/terms
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
