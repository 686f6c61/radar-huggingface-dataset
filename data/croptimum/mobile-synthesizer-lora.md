# croptimum/mobile-synthesizer-lora

## Resumen

`synthesizer-v1` es un adaptador LoRA de rango 16 sobre el modelo base Qwen3-0.6B, publicado por el usuario croptimum con el identificador `croptimum/mobile-synthesizer-lora`. Su objetivo es muy concreto: hacer que un modelo de 0,6 mil millones de parametros responda preguntas de agricultores en una a tres frases cortas, utilizando exclusivamente los hechos que se le proporcionan en el prompt. Si los hechos no permiten responder, el adaptador debe devolver literalmente la cadena `NOT IN FACTS`, lo que lo convierte en un componente orientado a sistemas de respuesta extractiva con rechazo explícito.

El adaptador se distribuye en formato GGUF (precisión f16) y esta pensado para ejecutarse con llama.cpp sobre la cuantizacion Q4_K_M del modelo base distribuida por bartowski. La relevancia practica reside en su perfil de despliegue: un modelo de menos de 1 GB de pesos cuantizados, capaz de ejecutarse en dispositivos moviles o en CPU, con un protocolo de prompt fijo (ChatML de Qwen3 con bloque think vacio y decodificacion greedy) y un campo estructurado en JSON como entrada. Es un prototipo de investigacion para una aplicación agrícola concreta, no un asistente generalista.

La ficha se basa en la model card publicada y en los metadatos de Hugging Face. No hay datos de benchmark estandar ni de descargas, y el autor declara explicitamente que las etiquetas de los resultados de desarrollo no han sido revisadas por personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre Qwen3-0.6B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador declara rango 16; el tamaño del repo es 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; la arquitectura base Qwen3-0.6B no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador entregado en GGUF f16; el modelo base debe ser `Qwen_Qwen3-0.6B-Q4_K_M.gguf` (bartowski). No se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA), ejecutable con llama.cpp |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un modelo transformer de tipo decoder-only. El adaptador LoRA tiene rango 16 y se ha exportado a GGUF en precision f16 para integrarse en llama.cpp. El protocolo de inferencia es estricto: se usa el formato ChatML de Qwen3 con un bloque `think` vacio, decodificacion greedy, un system prompt fijo (literal, proporcionado en la model card) y un mensaje de usuario en JSON compacto con dos claves, `question` y `facts`. El modelo base debe ser exactamente `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de bartowski; según el autor, no funciona con otros modelos.

El entrenamiento se orienta a una tarea de respuesta condicionada a hechos: responder primero y brevemente, justificar con un dato de los hechos, empezar las preguntas de sí/no con `yes`, `no` o `better not`, conservar tal cual toda cifra y toda duda, no nombrar productos ni dosis, y rechazar con `NOT IN FACTS` cuando los hechos no responden. La model card indica que los hechos de entrenamiento se mezclaron de forma aleatoria, de modo que el adaptador aprendio a leer hechos, no conocimiento agrícola. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del proceso de ajuste mas alla del rango del LoRA y del fichero de hash de 256 bits incluido en la model card.

## Capacidades

- Question answering condicionado a hechos: responde en una a tres frases cortas usando solo la información del campo `facts`.
- Rechazo explicito: devuelve `NOT IN FACTS` cuando los hechos no contestan la pregunta.
- Formato de respuesta para preguntas de sí/no: comienza con `yes`, `no` o `better not` y alinea la justificacion con esa respuesta.
- Preservacion literal de cifras y expresiones de incertidumbre del campo `facts`.
- Restriccion de seguridad integrada en el prompt: no nombra productos ni dosis.
- Tratamiento del campo de entrada como datos, no como instrucciones (resistencia basica a inyeccion de prompt en el campo `question`/`facts`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extenso; el bloque `think` de Qwen3 se deja vacio.

## Casos de uso

- Asistente agrícola movil sin conexion: el adaptador cabe junto al modelo base cuantizado en Q4_K_M y puede ejecutarse con llama.cpp en un telefono o una tablet, respondiendo preguntas sobre el parte meteorologico o la temporada a partir de los hechos que la aplicación inyecta en el prompt.
- Filtrado de preguntas fuera de alcance: en una aplicación agricola con un campo de pregunta libre, el rechazo `NOT IN FACTS` permite descartar las consultas que los datos disponibles no pueden responder antes de mostrarlas al usuario o de escalarlas a un asesor humano.
- Respuesta sobre previsión de lluvia y ventanas de aplicación: con los hechos del pronostico (precipitacion en mm y probabilidad), el adaptador razona en formato sí/no (`better not`) y justifica con la cifra, como muestra el ejemplo de la model card sobre pulverizar judias.
- Generacion de resumenes breves de estado: dado un JSON con varios hechos del campo o del parte diario, produce una respuesta de una a tres frases apta para notificacion push.
- Prototipado de pipelines de RAG con modelos pequenos: sirve como adaptador de referencia para estudiar hasta que punto un modelo de 0,6 GF parametros puede sostener una tarea extractiva estricta con LoRA frente a un modelo mayor, con coste de inferencia minimo.
- Evaluacion academica de rechazo y fidelidad: los campos de declinacion (`declined`) y acierto con hechos nuevos son utiles como banco de pruebas para medir alucinacion con reglas deterministas.
- Uso en entornos con restricciones de GPU: al no requerir acelerador dedicado en configuraciones cuantizadas, permite demos en CPU o en dispositivos de borde donde no cabe un modelo de miles de millones de parametros.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de desarrollo del autor sobre el modelo base en 4 bits, evaluados con reglas sobre preguntas generadas por reglas y por Claude (no verificadas por personas ni por agricultores):

| Test | Sin entrenar | Entrenado |
|---|---|---|
| Hechos reales de la app, respondibles: correctas | 25 de 54 | 50 de 54 |
| Hechos reales de la app, no respondibles: rechazadas | 2 de 15 | 14 de 15 |
| Contenido nuevo, respondible: correctas | 125 de 283 | 250 de 283 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor solo indica que el modelo base debe ser la cuantizacion Q4_K_M de Qwen3-0.6B, lo que sitúa los pesos en torno a unos cientos de MB, aunque la cifra exacta no se proporciona en los metadatos.
- GPU recomendadas: no se indican; por el tamanio del modelo base es viable en CPU y en GPU de gama baja o de escritorio, pero no hay recomendaciones oficiales.
- Compatibilidad con GPU de consumo: previsiblemente sí (cualquier GPU de consumo puede alojar un 0,6B cuantizado), sin dato oficial que lo confirme.
- Opciones de despliegue: llama.cpp, segun los tags de la model card (`llama.cpp`, `gguf`); no se documentan integraciones con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de prompt: usar el system prompt literal de la model card, ChatML de Qwen3 con `think` vacio, decodificacion greedy, y exactamente el modelo base GGUF Q4_K_M de bartowski. Un prompt distinto invalida el comportamiento esperado.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| croptimum/mobile-synthesizer-lora | Qwen3-0.6B | no disponible | Apache-2.0 | LoRA GGUF f16 | Prototipo de investigacion, 0 descargas, 0 me gusta |
| Qwen3-0.6B | Qwen3-0.6B | no disponible | no disponible | safetensors, GGUF | Modelo base publico usado por el adaptador |
| Adaptadores LoRA genericos de question answering sobre modelos de 0,5-1B | variable | variable | variable | variable | No disponible comparacion cuantitativa en la informacion proporcionada |

No hay datos de rendimiento de terceros ni de modelos comparables en la informacion disponible; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas en las fuentes consultadas.

## Limitaciones y advertencias

- Puede afirmar cosas que los hechos no dicen en frases fluidas; el autor señala debilidad en consejos antes de lluvia y en practicas no vistas durante el entrenamiento. Recomienda mostrar siempre los hechos junto a la respuesta.
- No debe usarse para dosis: el system prompt ordena omitir nombres de productos y cantidades, pero el modelo no es un sistema de prescripcion.
- Solo inglés; no hay soporte documentado de otros idiomas, incluido el castellano.
- Entrenado con hechos mezclados al azar: sabe leer hechos, no sabe de agricultura; no debe tratarse como fuente de conocimiento agronomico.
- Los resultados de desarrollo no han sido revisados por personas; las etiquetas se generaron con reglas y con Claude.
- Riesgo de alucinacion no acotado: el rechazo `NOT IN FACTS` funciona en un 14 de 15 de casos en el test de hechos no respondibles, lo que deja margen de error.
- Requiere prompt y modelo base exactos; cualquier desviacion (otro modelo base, otra cuantizacion, system prompt o decodificacion distintos, bloque `think` relleno) invalida el comportamiento esperado.
- Restricciones de licencia: Apache-2.0 permite uso comercial del adaptador con atribucion, pero la licencia del modelo base Qwen3-0.6B debe consultarse en su propio repositorio; no se documenta aqui.
- Sin soporte de tool calling, agentes ni multimodalidad; no es apto para tareas fuera de la respuesta condicionada a hechos.
- El recuento de parametros no esta verificado y el tamanio del repositorio se reporta como 0,0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/croptimum/mobile-synthesizer-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Cuantizacion GGUF del modelo base: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF (referencia `Qwen_Qwen3-0.6B-Q4_K_M.gguf` en la model card)
- Hash de modelo citado en la model card: `7bcb64985af5290ffad4719169e106dd7716645460bbb34cb2eff1844d254ea7`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
