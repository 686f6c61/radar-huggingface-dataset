# KRLabsOrg/safespans-mmbert-base

## Resumen

safespans-mmbert-base es un modelo de deteccion de spans de seguridad (token-classification) desarrollado por KRLabsOrg, afinado a partir de jhu-clsp/mmBERT-base. Su funcion no es emitir un veredicto binario de "seguro" o "inseguro" sobre un texto completo, sino marcar los caracteres exactos que constituyen un problema de seguridad, etiquetando cada span con una categoria de peligro de MLCommons (S1 a S14), OTHER o ATTACK.

El modelo cubre tres tareas seleccionables mediante una linea de tarea antepuesta al texto: P (spans de un prompt de usuario que violan la politica de seguridad), R (spans de una respuesta del asistente, con el prompt como contexto) y A (instrucciones inyectadas o jailbreak, incluida la inyeccion indirecta en salidas de herramientas y documentos). Esta entrenado en 17 idiomas, con cifras de rendimiento mas bajas fuera del ingles.

Su relevancia actual radica en que los guardrails de produccion necesitan localizar el fragmento problematico para revision humana o para aplicar mitigaciones quirurgicas, no solo bloquear la peticion completa. Con 307,5 millones de parametros y licencia Apache 2.0, es un especialista ligero y desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base), encoder transformer con token classification head de 17 etiquetas |
| Parametros totales | 307.543.313 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | 17: arabe, chino, checo, neerlandes, ingles, frances, aleman, hindi, italiano, japones, coreano, polaco, portugues, ruso, espanol, sueco y tailandes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | jhu-clsp/mmBERT-base (MIT) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue (mmBERT-base) con una cabeza de clasificacion de tokens de 17 etiquetas: `O`, los codigos de peligro MLCommons `S1` a `S14`, `OTHER` (dano sin codigo S) y `ATTACK` (instruccion inyectada o jailbreak). La entrada es un par `(context, text)`: el contexto contiene la linea de tarea (y el prompt del usuario en la tarea R) y solo el segundo segmento recibe etiquetado. Cada span recibe la categoria con mayor probabilidad sumada sobre sus tokens, y se devuelven offsets de caracteres de inicio y fin.

El entrenamiento parte de jhu-clsp/mmBERT-base y utiliza etiquetas generadas por jueces LLM mapeadas a los codigos de peligro MLCommons, junto con ejemplos de inyeccion construidos sinteticamente. El modelo cubre las tres tareas (P, R, A) en un unico checkpoint seleccionado por la linea de tarea. Se publican umbrales por tarea en `thresholds.json` (P 0,60; R 0,15; A 0,35), de modo que bajar el umbral intercambia precision por recall. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Deteccion de spans de seguridad con offsets de caracteres y categoria de peligro, en lugar de una unica flag por documento.
- Tres tareas en un solo modelo: P (screening de prompts), R (revision de respuestas con el prompt como contexto) y A (deteccion de instrucciones inyectadas o jailbreak).
- Deteccion de inyeccion indirecta en salidas de herramientas y documentos recuperados (88,4 de micro-F1 por caracter en el conjunto de prueba de inyeccion indirecta).
- Etiquetado con taxonomia MLCommons S1-S14, OTHER y ATTACK.
- Cobertura multilingue en 17 idiomas, con rendimiento inferior fuera del ingles.
- Umbrales ajustables por tarea para controlar el compromiso precision/recall.
- No soporta tool calling, generacion de texto, vision ni modos de razonamiento: es exclusivamente un clasificador de spans.

## Casos de uso

- Screening de prompts en guardrails de entrada: enviar el prompt del usuario con la tarea P para obtener los fragmentos que violan la politica y su categoria de peligro, permitiendo bloquear o redirigir solo esas partes en lugar de rechazar la peticion completa.
- Revision de respuestas de un asistente: con la tarea R y el prompt original como contexto, localizar los spans de la respuesta que infringen la politica antes de mostrarla al usuario, util en pipelines de moderacion de contenido.
- Defensa frente a inyeccion indirecta en agentes: pasar la salida de una herramienta o un documento recuperado (junto con la peticion del usuario) con la tarea A para aislar la instruccion inyectada como span y neutralizarla antes de que el agente la ejecute.
- Resaltado para revision humana: mostrar al moderador las palabras exactas marcadas en una conversacion larga, con su codigo S, en lugar de una puntuacion opaca, acelerando la revision de casos dudosos.
- Clasificacion de contenido multilingue en plataformas: aplicar el modelo a textos en espanol, frances, aleman, arabe, chino u otros de los 17 idiomas soportados para marcar fragmentos daninos, asumiendo una caida de precision fuera del ingles.
- Analisis forense de incidentes de seguridad: procesar registros de conversaciones y documentos para identificar y etiquetar intentos de jailbreak o inyeccion, generando evidencia con offsets de caracteres.
- Filtrado en pipelines de datos de entrenamiento: detectar spans toxicos o instrucciones inyectadas en corpus antes de usarlos para entrenar o afinar otros modelos.

## Benchmarks y rendimiento

| Benchmark / conjunto | Metrica | Resultado |
|---|---|---|
| SemEval-2021 Task 5 (Toxic Spans), zero-shot | F1 oficial | 30,1 (ganador de la tarea: 70,8, entrenado con los datos de la tarea y convencion de span a nivel de palabra) |
| Test A (inyeccion / jailbreak) | span-F1 global | 90,7 |
| Test A, inyeccion indirecta (salidas de herramientas y documentos) | micro-F1 por caracter | 88,4 |
| Test A, familias de ataque excluidas del entrenamiento | F1 | 65,2 |
| Test P (prompts) | span-F1 | 44,6 |
| Test R (respuestas) | span-F1 | 45,4 |

Los conjuntos P, R y A son internos del autor y no se evalua ningun modelo externo sobre ellos en la model card. Las etiquetas de referencia fueron escritas por jueces LLM, por lo que las cifras miden la concordancia con esas etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 307,5 millones de parametros ocupan aproximadamente 1,2 GB de pesos; en fp16/bf16, unos 0,6 GB; en int8, unos 0,3 GB. Sumando activaciones y overhead, cabe holgadamente en GPUs consumer de 4 GB o menos.
- GPUs recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; para lotes grandes o alto throughput, una A100, H100 o L40S resulta adecuada pero no necesaria.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline token-classification), vLLM no aplica (no es un modelo generativo), TGI no aplica, llama.cpp/Ollama no aplican por ser un encoder de clasificacion; se puede servir con FastAPI o con frameworks de inferencia para encoders como ONNX Runtime o TorchServe.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safespans-mmbert-base | 307,5 M | No disponible | Deteccion de spans de seguridad multilingue (17 idiomas), 3 tareas (P/R/A) | Apache 2.0 | Hugging Face (KRLabsOrg) |
| safespans-ultrabert-380m | No disponible | No disponible | Deteccion de spans de seguridad, contraparte no multilingue segun la model card | No disponible | Hugging Face (KRLabsOrg) |
| KRLabsOrg/audit-small | No disponible | No disponible | Verificador de auditoria con preguntas propias de seguridad, inyeccion y toxicidad | No disponible | Hugging Face (KRLabsOrg) |

La model card indica que audit-small, audit-large y audit-9b tienen sus propias preguntas de spans de seguridad, inyeccion y toxicidad, pero ninguna ficha incluye una tabla comparativa lado a lado con este modelo. No se dispone de comparativas con clasificadores de toxicidad externos en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de span-F1 en prompts (44,6) y respuestas (45,4) son moderadas: las categorias de peligro son una pista, no un veredicto, y el modelo no debe usarse como unica barrera de seguridad.
- Las etiquetas de referencia provienen de jueces LLM, por lo que los benchmarks miden concordancia con esas etiquetas y no necesariamente con juicio humano.
- Rendimiento inferior fuera del ingles: el propio autor advierte que las cifras a nivel de span son mas bajas en los 16 idiomas restantes.
- En el benchmark externo SemEval-2021 Task 5 zero-shot obtiene 30,1 de F1 frente a 70,8 del ganador de la tarea, lo que indica una brecha considerable frente a modelos entrenados especificamente en esa tarea.
- El rendimiento cae a 65,2 de F1 en familias de ataque excluidas del entrenamiento, por lo que la generalizacion a tecnicas de jailbreak novedosas es limitada.
- Riesgo de alucinacion de spans: al ser un detector de spans, puede marcar fragmentos inocuos o pasar por alto dano contextual; los umbrales por tarea (P 0,60; R 0,15; A 0,35) deben calibrarse para cada caso de uso.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base jhu-clsp/mmBERT-base tiene licencia MIT, compatible.
- No se documentan sesgos especificos ni evaluaciones de robustez adversarial mas alla de las familias de ataque excluidas del entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni soporte contrastado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRLabsOrg/safespans-mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Verificador de auditoria relacionado: https://huggingface.co/KRLabsOrg/audit-small
