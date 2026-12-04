# bineric/Zuse-27B

## Resumen

Zuse 27B es un modelo de decisión desarrollado por Bineric, un laboratorio europeo centrado en clasificación calibrada multilingüe. No es un modelo generativo al uso: lee un documento (el `state`) y responde a preguntas de opción fija devolviendo una probabilidad para cada opción, sin producir texto libre. Está afinado a partir de Qwen/Qwen3.8-27B y se distribuye exclusivamente como servicio gestionado: los pesos no se publican y solo se accede a él mediante la API de Bineric o AWS Marketplace.

Su relevancia radica en el enfoque de "decisión con incertidumbre cuantificada": al entregar probabilidades calibradas (ECE de 0,016), permite automatizar las respuestas seguras y derivar el resto a revisión humana. Soporta tres tipos de pregunta (sí/no, elección entre hasta 255 opciones y escala ordenada) y responde todas en una sola pasada sobre documentos de hasta 65.536 tokens, con alojamiento en servidores de la UE.

El modelo se posiciona para flujos de enrutamiento, etiquetado masivo, verificación documental y guardarraíles de agentes, con cobertura declarada de 27 lenguas europeas y un rendimiento medido del 87,5% de precisión en una suite europea de 20.044 preguntas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Qwen/Qwen3.8-27B; arquitectura del modelo base no detallada) |
| Parametros totales | 27B (según denominación del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens por petición en la API |
| Tipos de cuantizacion | no disponible (solo API; sin pesos publicados) |
| Idiomas soportados | 27 lenguas europeas: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, islandés, italiano, letón, lituano, maltés, noruego (Bokmål y Nynorsk), polaco, portugués, rumano, eslovaco, esloveno, español, sueco y ucraniano |
| Licencia | bineric-terms (licencia propia; pesos no liberados) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso solo vía API) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-27B ni la composición del dataset de entrenamiento, el número de tokens utilizados o si hubo etapas de RLHF o DPO. Lo que sí se documenta es la naturaleza del ajuste: Zuse se entrena como modelo de decisión, es decir, para responder preguntas de opción cerrada con distribuciones de probabilidad calibradas en lugar de generar texto. El modelo produce tres tipos de salida: `noul` (probabilidad de sí en preguntas binarias), `choice` (distribución sobre hasta 255 opciones) y `score` (valor en una escala ordenada).

La innovación técnica destacable es la calibración: el modelo reporta un error de calibración esperado (ECE) de 0,016, lo que permite fijar umbrales de confianza y automatizar decisiones con un presupuesto de error controlado (el 77% de las decisiones son automatizables con un presupuesto de error del 5%). Además, todas las preguntas de una petición se resuelven en una sola pasada sobre el documento, y el modelo mantiene un rendimiento del 98,2% en documentos largos de 2k a 32k tokens con el hecho relevante al inicio, en medio o al final. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación zero-shot con opciones definidas por el usuario (hasta 255 alternativas por pregunta).
- Preguntas binarias con probabilidad calibrada de respuesta afirmativa.
- Puntuación en escalas ordenadas (por ejemplo, "No urgente → Crítico").
- Respuesta conjunta de múltiples preguntas en una sola pasada sobre el documento.
- Procesamiento de documentos largos de hasta 65.536 tokens con conservación de la información en distintas posiciones.
- Cobertura multilingüe en 27 lenguas europeas; en 210 lenguas probadas, 115 alcanzan un 85% o más en tareas de lectura y tema.
- Compatibilidad con el formato de petición de TypeSafe Jev (migración documentada).
- No genera texto libre: no puede responder fuera de las opciones proporcionadas.
- Sin capacidad de entrada de imágenes (solo texto).
- Sin soporte documentado de tool calling ni de razonamiento multi-paso en el sentido de agentes generativos; su función es la decisión puntual sobre un documento.

## Casos de uso

- Enrutamiento de correos y tickets de soporte: se envían el asunto y el cuerpo del mensaje con preguntas de tipo `choice` (equipo destino) y `score` (urgencia); las respuestas con probabilidad alta se asignan automáticamente y las inciertas se derivan a un humano, aprovechando la calibración para fijar el umbral.
- Etiquetado masivo de datasets: clasificación de grandes corpus en categorías predefinidas con una sola pasada por documento, útil para anotación asistida y control de calidad con presupuesto de error medible.
- Verificación de contratos y formularios contra listas de comprobación: preguntas binarias del tipo "¿incluye cláusula de confidencialidad?" o "¿figura la fecha de vencimiento?", con la ventaja de procesar documentos de hasta 65k tokens.
- Moderación de contenido: evaluación de textos contra políticas con escalas ordenadas (por ejemplo, gravedad de la infracción) y umbrales de confianza para derivar casos límite.
- Guardarraíles para agentes: comprobación de que una salida o acción propuesta cumple criterios predefinidos antes de ejecutarse, usando probabilidades calibradas para bloquear o permitir.
- Análisis de opinión y tema en encuestas o reseñas multilingües: clasificación de sentimiento y temática en las 27 lenguas europeas soportadas, con rendimiento declarado del 90% en ambas tareas.
- Triaje de consultas bancarias: identificación de intenciones de cliente con un 94% de precisión y un 99% de automatización posible con presupuesto de error del 5%.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre una suite europea de 20.044 preguntas en 27 lenguas, procedentes de 11 fuentes no vistas en entrenamiento:

| Métrica | Zuse 27B | Zuse 9B |
|---|---|---|
| Precisión | 87,5% | 84,1% |
| Error de calibración (ECE) | 0,016 | 0,023 |
| Decisiones automatizables con presupuesto de error del 5% | 77% | 67% |
| Documentos largos (2k–32k tokens, hecho al inicio, medio o final) | 98,2% | 98,0% |

Por tarea (Zuse 27B):

| Tarea | Precisión | Automatizable con error del 5% |
|---|---|---|
| Intenciones de cliente (banca) | 94% | 99% |
| Comprensión lectora | 93% | 95% |
| Sentimiento | 90% | 87% |
| Tema | 90% | 79% |
| Conocimiento general | 76% | 51% |
| Legal (sentencias judiciales) | 79% | 2% |
| Aceptabilidad gramatical | 73% | 8% |

## Requisitos de hardware

- El modelo no se distribuye en pesos: no es posible la inferencia local ni el despliegue en hardware propio.
- El acceso es exclusivamente mediante la API de Bineric (servidores en la UE) o AWS Marketplace.
- No se aplican requisitos de VRAM, GPU recomendadas ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, al no haber artefactos descargables.
- Latencia y throughput: no disponibles en la información proporcionada.
- El coste se factura por tokens de entrada a 0,75 USD por millón de tokens, sin coste por tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (suite europea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zuse 27B | 27B | 65.536 tokens | 87,5% | bineric-terms | Solo API / AWS Marketplace |
| Zuse 9B | 9B | no disponible | 84,1% | bineric-terms | Solo API |
| TypeSafe Jev | no disponible | no disponible | no disponible | no disponible | API (formato de petición compatible) |

La model card únicamente menciona como alternativa a TypeSafe Jev, con formato de petición compatible y guía de migración, pero no publica datos comparativos de rendimiento frente a él. Para el resto de modelos de clasificación zero-shot del mercado no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Las preguntas de conocimiento general están limitadas por el modelo base: la precisión cae al 76% y solo el 51% de las decisiones son automatizables con error del 5%. El modelo está pensado para preguntas sobre el documento enviado, no para conocimiento externo.
- En preguntas legales la precisión es del 79%, pero solo el 2% de las decisiones son automatizables con presupuesto de error del 5%; se recomienda mantener revisión humana.
- El noruego Nynorsk (67%), el islandés y el noruego Bokmål (en torno al 80%) rinden por debajo del resto de lenguas europeas.
- El orden de las opciones altera aproximadamente el 6% de las respuestas; promediar dos órdenes distintos reduce la variación a cerca del 3%.
- Las instrucciones insertadas dentro del documento se siguen ligeramente por encima del azar, lo que supone un riesgo de manipulación del contenido de entrada.
- Solo admite texto; no hay entrada de imágenes.
- El modelo no debe usarse en solitario para decisiones sobre personas.
- La licencia bineric-terms es propietaria y los pesos no se liberan; el uso comercial queda sujeto a los términos de Bineric y a la contratación del servicio.
- No es posible auditar los pesos ni ejecutar el modelo en infraestructura propia; la dependencia del proveedor es total.
- Las peticiones no se almacenan, registran ni usan para entrenamiento según la model card, con alojamiento en servidores de la UE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bineric/Zuse-27B
- Modelo hermano Zuse 9B: https://huggingface.co/bineric/Zuse-9B
- Página del producto y precios: https://bineric.com/zuse
- Documentación de la API: https://bineric.com/platform/docs#zuse
- Registro y claves de API: https://bineric.com/platform/signup
- Artículo: Zuse: A Decision Model for European Languages (arXiv:2611.06238): https://arxiv.org/abs/2611.06238
- Guía de migración desde TypeSafe Jev: https://bineric.com/zuse/jev-alternative
- Términos legales: https://bineric.com/legal/terms
