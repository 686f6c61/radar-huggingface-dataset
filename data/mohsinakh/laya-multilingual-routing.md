# mohsinakh/laya-multilingual-routing

## Resumen
Laya Multilingual Routing es un ajuste fino (fine-tune) del modelo base convaiinnovations/laya-multilingual, desarrollado por el usuario mohsinakh y publicado en Hugging Face. Resuelve un problema muy concreto: enrutar mensajes de chat hacia la acción correcta de un bot pequeno o decidir si la consulta debe delegarse a un LLM. Esta pensado para aplicaciones de escritorio que construyen bots ligeros y quieren minimizar las llamadas a un modelo de lenguaje grande.

Con 321.908.998 parámetros y un tamaño de repositorio de 0,7 GB, el modelo cubre doce idiomas (en, hi, de, fr, es, pt, ru, ar, ur, bn, ta, id) y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en el patrón de enrutamiento previo a la inferencia (routing), una técnica cada vez más frecuente para reducir costes y latencia en sistemas de agentes y asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en mmBERT (familia Laya); no se detalla configuracion exacta |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos guardados en safetensors a media precision (half precision) |
| Idiomas soportados | en, hi, de, fr, es, pt, ru, ar, ur, bn, ta, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers; 0,7 GB en repositorio) |

## Arquitectura y entrenamiento

El modelo se construye sobre convaiinnovations/laya-multilingual, una arquitectura de la familia mmBERT (encoder multilingüe). El ajuste fino se realizó con LoRA de rango 16 aplicada sobre las 22 capas del encoder y en la cabeza de salida, ejecutado en un Mac con chip M1 y 8 GB de memoria. Se completaron 2.050 pasos en tres ejecuciones y los pesos publicados corresponden a la media de las dos últimas ejecuciones, fusionados y guardados en media precisión.

El entrenamiento combinó dos objetivos: aprender un clasificador pequeño a partir de ejemplos de un bot y decidir sobre mensajes nuevos como lo hace la aplicación; y responder preguntas de tipo `choice` directamente, a menudo con dos o tres ejemplos por opción. Los datos incluyeron 77.501 mensajes reales (77.463 tras eliminar diez frases cotidianas de los conjuntos de test) procedentes de cuatro conjuntos públicos (AmazonScience/massive, clinc/clinc_oos, WillHeld/hinglish_top y PolyAI/banking77), más 5.298 filas sintéticas generadas por modelos de lenguaje (Claude, gpt-oss y Qwen) para 59 bots y otros seis tipos de decisiones.

## Capacidades

- Clasificación de intención y enrutamiento de mensajes de chat hacia acciones concretas de un bot.
- Decisión sobre si una consulta debe responderla el bot o derivarla a un LLM.
- Respuesta a preguntas de tipo `choice` (opción múltiple) con ejemplos por opción.
- Entrenamiento de clasificadores pequeños sobre las representaciones de Laya a partir de 10 a 50 ejemplos por acción.
- Cobertura multilingüe declarada en doce idiomas, con soporte específico para Hinglish.
- Integración mediante el paquete Python `laya` (carga y predicción) y compatibilidad con la librería Transformers.
- Compatibilidad con endpoints.
- No se documentan soporte de tool calling, agentes multi-paso ni modo pensamiento (thinking mode) más allá del enrutamiento a LLM.

## Casos de uso

- Asistentes conversacionales en aplicaciones de escritorio: el modelo decide en 11 ms por mensaje con el clasificador solo y evita invocar al LLM cuando la intención está clara, reduciendo costes en pipelines de atención al cliente.
- Enrutamiento de tickets o correos en bandejas de entrada: clasificar mensajes en categorías como "ver correo nuevo", "borrar correo" o "derivar a LLM" con 78,0 % de acierto sobre mensajes reales en los botones de prueba del autor.
- Sistemas de agentes con control de derivación: usar como primera capa para decidir cuándo escalar a un LLM y cuándo resolver con lógica determinista, con la opción de activar `decide.json` para omitir el paso lento cuando la confianza es alta.
- Clasificación de intenciones banking77 o CLINC: reutilizar las representaciones para entrenar clasificadores específicos de dominio con pocos ejemplos por clase (10-50 mensajes).
- Procesamiento de mensajes Hinglish en bot de atención al usuario: el modelo fue entrenado con WillHeld/hinglish_top, lo que permite clasificar consultas mezcladas de hindi e inglés que suelen fallar en modelos monolingües.
- Evaluación previa a la inferencia de LLM en flujos con múltiples acciones: asignar cada mensaje a una de varias opciones de un bot (por ejemplo, acciones de correo) y, si ninguna aplica, marcarlo para respuesta generativa.
- Filtraje de peticiones en aplicaciones con restricciones de latencia: el paso de decisión sin LLM alcanza 54,8 % de cobertura con 95,1 % de acierto, útil donde no se puede pagar el coste de una llamada completa.

## Benchmarks y rendimiento

El autor publica resultados de precisión (share of right choices) sobre cuatro configuraciones de bots, con 1.347 mensajes de personas reales, 448 mensajes generados por LLM y 177 mensajes de tres bots antiguos:

| Sistema | Seis bots (real) | Ocho bots (LLM) | Tres bots antiguos |
|---|---|---|---|
| Pesos originales | 71,4 % | 65,4 % | 89,3 % |
| + segundo conjunto de ejemplos | 75,6 % | 71,7 % | 91,5 % |
| + estos pesos (fine-tuned) | 78,0 % | 82,1 % | 91,5 % |
| + respuesta de Laya y fórmula de certeza | 80,0 % | 83,7 % | 91,5 % |

Uso directo sin aplicación (`laya` package, sin mensajes de ejemplo):

| Sistema | Seis bots (real) | Ocho bots (LLM) |
|---|---|---|
| Original | 61,2 % | 43,8 % |
| Fine-tuned | 75,9 % | 71,4 % |

El modelo reporta además p = 0,007 para la mejora de 2,4 puntos sobre mensajes reales y p < 0,0001 para la mejora de 10,4 puntos en los ocho bots. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, al tratarse de una tarea de clasificación de intención y no de generación abierta.

## Requisitos de hardware

- El ajuste fino se realizó íntegramente en un Mac con chip M1 y 8 GB de memoria, hasta 11 ms por mensaje con el clasificador y unos 0,3 s cuando interviene la respuesta de Laya.
- Inferencia estimada: con pesos en media precisión (0,7 GB en repositorio), el modelo cabe holgadamente en GPUs de consumo con 8 GB o más; se puede ejecutar en CPU en Mac M1.
- GPUs recomendadas: RTX 3060 o superiores para inferencia cómoda; A100 y H100 no son necesarias para este tamaño.
- Opciones de despliegue: paquete `laya` (carga directa y predicción), Hugging Face Transformers con AutoModelForSequenceClassification y endpoints compatibles. No se documenta despliegue con vLLM, llama.cpp u Ollama.
- Latencia: 11 ms por mensaje con el clasificador en el Mac M1 del autor; 0,12 s de media por mensaje con la versión acelerada que omite la respuesta de Laya cuando la certeza es alta (54,8 % de decisiones sin LLM, 95,1 % correctas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Laya Multilingual Routing (este) | 321,9 M | no disponible | Apache 2.0 | Fine-tune de Laya para enrutamiento; 12 idiomas |
| convaiinnovations/laya-multilingual (base) | no disponible | no disponible | Apache 2.0 (según repositorio padre) | Modelo base sin fine-tune de enrutamiento |
| mmBERT (familia) | no disponible | no disponible | no disponible | Encoder multilingüe base de la familia Laya |

No se dispone de datos de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (clasificadores de intención multilingües). Los únicos datos disponibles son las comparaciones internas entre pesos originales y fine-tuned reportadas por el autor.

## Limitaciones y advertencias

- Las pruebas con personas reales provienen de los mismos conjuntos públicos que el entrenamiento, por lo que la mejora será menor con mensajes propios del usuario.
- El modelo fue entrenado mayoritariamente para preguntas de tipo `choice`; las preguntas `score` y `noul` (verdadero/falso) no fueron evaluadas y su rendimiento es incierto.
- El rendimiento se midió principalmente en inglés y Hinglish; el resto de idiomas declarados fueron entrenados pero no probados uno a uno, y los idiomas fuera de la lista no están soportados.
- Las instrucciones recomendadas son específicas: el modelo fue entrenado en su mayoría con la frase "Which option should handle the user's message?" en el campo `instructions`; desviarse de ella puede degradar el resultado.
- Se debe incluir siempre una opción de escape para mensajes que no encajan en ninguna categoría.
- `decide.json` está pensado solo para la aplicación del autor y el paquete `laya` no lo lee.
- Riesgo de alucinación bajo en tareas de clasificación, pero las etiquetas pueden asignarse con exceso de confianza en dominios muy alejados del entrenamiento.
- Al ser un fine-tune no oficial de Laya, el comportamiento puede divergir del modelo base en tareas de generación o en tipos de consulta no cubiertos por el ajuste.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsinakh/laya-multilingual-routing
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio de código y datos de entrenamiento: https://github.com/mohsinakh/laya-multilingual-routing
- Dataset AmazonScience/massive (referenciado en la model card)
- Dataset clinc/clinc_oos (referenciado en la model card)
- Dataset WillHeld/hinglish_top (referenciado en la model card)
- Dataset PolyAI/banking77 (referenciado en la model card)
