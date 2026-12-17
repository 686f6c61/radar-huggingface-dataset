# bineric/Zuse-9B

## Resumen

Zuse 9B es un modelo de decisión desarrollado por Bineric, un fine-tune de Qwen/Qwen3.5-9B-Base orientado a clasificación zero-shot y respuesta a preguntas de opción fija sobre documentos. A diferencia de un modelo conversacional, no genera texto libre: lee un documento (el "state") y devuelve, para cada pregunta planteada, la opción elegida junto con una probabilidad calibrada para cada alternativa. Admite tres tipos de pregunta: sí/no (`noul`), elección entre hasta 255 opciones (`choice`) y puntuación sobre una escala ordenada (`score`).

El modelo está pensado para tareas de alto volumen donde la salida estructurada y la calibración importan más que la generación libre: enrutado de correos y tickets, etiquetado de datasets, revisión de contratos y formularios, moderación de contenido y guardrails para agentes. Se entrenó sobre 27 idiomas europeos y, según la model card, funciona en bastantes más.

Un punto crítico: **los pesos no se publican**. El modelo es de acceso exclusivo vía API (Bineric API o AWS Marketplace), con servidores en la UE y un precio de 0,12 USD por millón de tokens de entrada, sin coste por tokens de salida. El repositorio de Hugging Face es únicamente documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B-Base); detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo; no se publica desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Probado hasta ~48.000 tokens en la API (unos 28 segundos); documentos más largos pueden dar timeout |
| Tipos de cuantizacion | No disponible (pesos no publicados) |
| Idiomas soportados | 27 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, is, it, lt, lv, mt, nb, nl, nn, pl, pt, ro, sk, sl, sv, uk; la model card indica que funciona en muchos más |
| Licencia | bineric-terms (licencia propietaria; enlace a términos de uso) |
| Formato de pesos | No disponible; no hay archivos descargables (acceso solo por API) |

## Arquitectura y entrenamiento

Zuse 9B es un fine-tune del modelo base Qwen/Qwen3.5-9B-Base, según el campo `base_model_relation: finetune` de la model card. La arquitectura subyacente es, por tanto, la de un transformer de la familia Qwen 3.5, aunque Bineric no detalla en la información disponible ni la composición del dataset de ajuste, ni el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable no está en la arquitectura sino en la formulación de la tarea: el modelo se especializa en responder preguntas de opción fija con probabilidades calibradas para cada opción, en lugar de generar texto libre. La model card destaca explícitamente la calibración como propiedad del modelo (etiquetas `calibrated` y `decision-model`), lo que permite aplicar umbrales de confianza para automatizar las respuestas seguras y derivar las dudosas a revisión humana. El benchmark principal se describe como una suite europea de 20.044 preguntas en 27 idiomas, construida a partir de 11 fuentes excluidas del entrenamiento.

## Capacidades

- Clasificación zero-shot multilingüe sobre documentos de hasta ~48.000 tokens.
- Tres tipos de pregunta: sí/no (`noul`), elección entre hasta 255 opciones (`choice`) y puntuación en escala ordenada (`score`).
- Salida estructurada con la opción elegida y probabilidad calibrada para cada alternativa, sin texto libre.
- Respuesta a múltiples preguntas en una sola pasada sobre el mismo documento.
- Calibración de probabilidades (métrica ECE reportada en el paper), apta para umbrales de confianza.
- Cobertura de 27 idiomas europeos y funcionamiento en otros adicionales según la model card.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio; el modelo está diseñado exclusivamente para decisión y clasificación.

## Casos de uso

- Enrutado de correos y tickets de soporte: se envía el texto del ticket y una pregunta `choice` con los equipos posibles (facturación, técnico, otro); la probabilidad por opción permite enrutar automáticamente los casos con confianza alta y escalar el resto a un humano.
- Etiquetado de grandes datasets: clasificación por lotes de documentos con hasta 255 categorías por pregunta, pagando solo por los tokens de entrada, lo que abarata el etiquetado masivo frente a modelos generativos.
- Revisión de contratos y formularios contra checklist: preguntas `noul` del tipo "¿aparece cláusula de penalización?" o "¿está firmado?" sobre documentos largos (hasta ~48.000 tokens), con probabilidad de sí para cada ítem.
- Moderación de contenido: preguntas `score` sobre escalas de gravedad (por ejemplo, "No urgente" a "Crítico") para priorizar revisiones y aplicar políticas con umbrales calibrados.
- Guardrails para agentes: verificación de que una salida o acción propuesta cumple una lista de condiciones antes de ejecutarla, usando las probabilidades como señal de bloqueo o aprobación.
- Gestión de reclamaciones y casuística administrativa: clasificación de expedientes por tipo y urgencia en una sola llamada con varias preguntas, útil para triaje a gran escala en administraciones públicas europeas.
- Análisis de encuestas y feedback multilingüe: asignación de respuestas abiertas en 27 idiomas europeos a categorías predefinidas con puntuación de confianza para filtrar casos ambiguos.

## Benchmarks y rendimiento

La model card describe la metodología del benchmark principal (suite europea de 20.044 preguntas en 27 idiomas, 11 fuentes excluidas del entrenamiento, 9 grupos de tareas) y define las métricas: exactitud (accuracy), error de calibración (ECE, menor es mejor) y Brier score. Sin embargo, en la información proporcionada no aparecen las cifras concretas de resultados de Zuse 9B ni de los modelos comparados; la model card remite al paper (arXiv:2611.06238) para los números completos. La propia model card advierte que la suite se usó también para seleccionar los modelos publicados, por lo que sus puntuaciones son probablemente algo optimistas, y que cada test se ejecutó una sola vez con una semilla de entrenamiento.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo solo-API, no hay pesos que desplegar localmente.
- GPU recomendadas: no aplica para el usuario final; la inferencia la gestiona Bineric en servidores de la UE.
- Cabe en GPU consumer: no aplica (sin pesos publicados).
- Opciones de despliegue: API de Bineric (`https://api.bineric.com/v1/zuse`, modelo `zuse-9b`) o despliegue desde AWS Marketplace; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput estimados: la model card indica que un documento de ~48.000 tokens se procesa en unos 28 segundos en la API; documentos más largos pueden agotar el tiempo de espera y se recomienda Zuse 27B para esos casos. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zuse 9B | 9B | ~48.000 tokens probados en API | Decisión/clasificación con probabilidades calibradas, 27 idiomas europeos | bineric-terms (propietaria) | Solo API / AWS Marketplace; 0,12 USD por 1M tokens de entrada |
| Zuse 27B (Bineric) | 27B | No especificado; recomendado para documentos más largos | Mismo enfoque, mayor precisión | bineric-terms | Solo API; 0,75 USD por 1M tokens de entrada |
| Qwen/Qwen3.5-9B-Base | 9B | No disponible en la información | Modelo base generativo del que deriva Zuse 9B | No disponible en la información | Pesos en Hugging Face |
| Jev (TypeSafe) | No disponible | No disponible | Clasificación/decisión; la model card indica que el mismo formato de petición funciona | No disponible | API |

La comparativa con modelos de clasificación zero-shot de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no se publican: no es posible inspeccionar, auditar, cuantizar ni desplegar el modelo en infraestructura propia; toda la inferencia pasa por la API de Bineric o AWS Marketplace.
- Licencia propietaria (bineric-terms): hay que revisar los términos de uso antes de cualquier uso comercial; no es una licencia open source.
- Riesgo de alucinación acotado por diseño (solo elige entre opciones dadas), pero la calibración puede degradarse fuera de la distribución de entrenamiento; la model card advierte que el benchmark se usó para seleccionar modelos y sus cifras son probablemente optimistas.
- Los tests de benchmark se ejecutaron una sola vez y con una única semilla de entrenamiento, lo que limita la confianza estadística de las cifras publicadas.
- Límite práctico de documento: alrededor de 48.000 tokens en la API; documentos más largos pueden dar timeout y requieren Zuse 27B.
- Idiomas: entrenado en 27 idiomas europeos; el rendimiento en idiomas fuera de esa lista (la model card dice que funciona en más) no está cuantificado en la información disponible.
- Dependencia de proveedor: latencia, precio y disponibilidad están sujetos a las condiciones del servicio de Bineric; no hay opción de fallback local.
- La model card indica que las peticiones no se almacenan, no se registran y no se usan para entrenamiento, con servidores en la UE y DPA disponible; conviene verificar estos términos contractualmente para casos de datos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/bineric/Zuse-9B
- Página del producto: https://bineric.com/zuse
- Alta y API key: https://platform.bineric.com/signup
- Documentación de la API: https://bineric.com/platform/docs#zuse
- Paper: https://arxiv.org/abs/2611.06238
- AWS Marketplace: https://aws.amazon.com/marketplace/pp/prodview-j2xwzgjqpla36
- Términos de uso: https://bineric.com/legal/terms-of-use
- DPA: https://bineric.com/legal/dpa
- Guía de migración desde Jev: https://bineric.com/zuse/jev-alternative
- Modelo hermano (Zuse 27B): https://huggingface.co/bineric/Zuse-27B
