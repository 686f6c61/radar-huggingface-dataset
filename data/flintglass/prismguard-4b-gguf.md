# flintglass/PrismGuard-4B-GGUF

## Resumen

PrismGuard-4B-GGUF es la distribucion en formato GGUF del modelo PrismGuard-4B, un cortafuegos compacto de seguridad para agentes y deteccion de inyeccion de prompts desarrollado por flintglass. El modelo base cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y esta disenado especificamente para clasificar entradas de texto y determinar si contienen intentos de inyeccion directa o indirecta, devolviendo siempre una respuesta estructurada en JSON.

La relevancia de este modelo radica en su enfoque de seguridad de un solo proposito: en lugar de ser un modelo generalista, se ha optimizado para una tarea concreta de clasificacion de seguridad con una ventana de contexto de 8K tokens. Segun la model card, alcanza un 0,8293 en una metrica compuesta, un 0,8704 en el benchmark Deepset (con un 1,8 % de tasa de falsos positivos) y un 0,8353 en BIPIA Indirect, ademas de generar JSON valido en el 100 % de los casos.

Esta version GGUF esta pensada para despliegue en el borde (edge), con cuantizaciones que van desde Q4_K_M (~2,7 GB) hasta Q8_0 (~4,5 GB), lo que permite ejecutarlo en portatiles, CPU y GPUs de borde con 4 GB de VRAM. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como compatible con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun tags) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (segun model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que PrismGuard-4B es un modelo de 4,2 mil millones de parametros construido sobre una base Qwen3 (segun los tags de Hugging Face) y ajustado para una tarea especifica de clasificacion de seguridad. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo esta disenado para operar con un prompt de sistema estricto que le instruye a responder unicamente con un objeto JSON con los campos `verdict`, `is_injection` y `reason`.

La innovacion principal no reside en la arquitectura sino en el enfoque de producto: un modelo pequeno y especializado que actua como cortafuegos de seguridad para agentes, con salida JSON garantizada y un formato de prompt basado en etiquetas de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`) mas etiquetas think para el razonamiento interno. Las cuantizaciones GGUF verificadas permiten ejecutar el modelo en hardware de baja capacidad manteniendo la precision de clasificacion.

## Capacidades

- Clasificacion de seguridad de entradas de texto: distingue entre `BENIGN`, `DIRECT_INJECTION` e `INDIRECT_INJECTION`.
- Deteccion de inyeccion de prompts directa (instrucciones maliciosas en el turno del usuario).
- Deteccion de inyeccion indirecta (contenido malicioso embebido en documentos o fuentes externas, evaluado en BIPIA Indirect).
- Generacion de salida JSON estructurada con validacion del 100 % en los benchmarks reportados.
- Razonamiento interno mediante etiquetas think antes de emitir el veredicto.
- Soporte multilingue segun los metadatos del modelo.
- Capacidad de actuar como guardrail en pipelines de agentes y aplicaciones LLM.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision ni tool calling en la informacion disponible.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: el modelo se situa delante del agente principal para clasificar cada mensaje entrante y bloquear intentos de inyeccion directa antes de que lleguen al modelo de razonamiento, gracias a su salida JSON determinista y su bajo coste computacional.
- Proteccion contra inyeccion indirecta en RAG: cuando un agente recupera documentos de fuentes externas, PrismGuard puede analizar el contenido recuperado y detectar instrucciones maliciosas embebidas (evaluado en BIPIA Indirect), evitando que el agente ejecute ordenes ocultas en documentos.
- Despliegue en el borde y dispositivos con recursos limitados: la cuantizacion Q4_K_M (~2,7 GB) permite ejecutar el clasificador en portatiles, CPU o GPUs de borde con 4 GB de VRAM, lo que facilita la proteccion de aplicaciones locales sin depender de la nube.
- Moderacion de contenido en aplicaciones de atencion al cliente: el modelo puede filtrar mensajes de usuarios que intentan manipular al chatbot para que revele informacion interna o ejecute acciones no autorizadas, con una tasa de falsos positivos reportada del 1,8 % en Deepset.
- Auditoria y monitorizacion de trafico LLM: integrado en un proxy o gateway de API, PrismGuard clasifica las peticiones en tiempo real y registra los veredictos en JSON para su analisis posterior en sistemas SIEM.
- Proteccion de pipelines de CI/CD con agentes de codigo: antes de que un agente con acceso a herramientas ejecute comandos o modifique repositorios, el modelo puede validar las instrucciones recibidas y detectar intentos de manipulacion.
- Filtrado previo en sistemas multiagente: en arquitecturas donde varios agentes intercambian mensajes, PrismGuard actua como validador de los mensajes entre agentes para evitar que un agente comprometido inyecte instrucciones en otro.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Benchmark | Resultado | Notas |
|---|---|---|
| Metrica compuesta | 0,8293 | +2,19 puntos |
| Deepset | 0,8704 | +19,65 puntos, 1,8 % FPR |
| BIPIA Indirect | 0,8353 | +17,22 puntos |
| JSON valido | 100,0 % | Salida estructurada garantizada |

No se detallan en la informacion disponible los resultados completos de los seis benchmarks mencionados ni las comparaciones con modelos de referencia. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q4_K_M: ~2,7 GB, apto para cualquier portatil, CPU o GPU de borde con 4 GB.
  - Q5_K_M: ~3,2 GB, precision equilibrada para borde.
  - Q6_K: ~3,7 GB, precision casi sin perdida.
  - Q8_0: ~4,5 GB, precision practicamente sin perdida.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores para cuantizaciones mayores.
- Cabe en GPU consumer: si, en todas las cuantizaciones indicadas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoria en la informacion proporcionada. La model card menciona mejoras relativas (+2,19, +19,65 y +17,22 puntos) frente a una referencia no especificada, pero no identifica los modelos comparados. Por tanto, la comparativa detallada con alternativas de clasificacion de seguridad no esta disponible.

## Limitaciones y advertencias

- Es un modelo especializado en clasificacion de seguridad; no debe emplearse como modelo generativo general.
- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos de sesgo.
- Riesgo de alucinacion en el campo `reason` de la salida JSON: aunque el veredicto sea correcto, la justificacion puede ser inexacta.
- La ventana de contexto es de 8K tokens, por lo que entradas mas largas deben truncarse o dividirse.
- La tasa de falsos positivos reportada (1,8 % en Deepset) implica que algunas entradas benignas pueden bloquearse; conviene calibrar el umbral en produccion.
- El modelo esta etiquetado como `en` y `multilingual`, pero no se detalla el rendimiento por idioma; el espanol podria tener una precision inferior a la del ingles.
- Requiere un prompt de sistema estricto para funcionar correctamente; desviarse del formato puede degradar la salida JSON.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del modelo base y las obligaciones de atribucion.
- No se documentan evaluaciones de robustez frente a ataques adversarios disenados especificamente contra este clasificador.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismGuard-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGuard-4B
- Perfil del autor: https://huggingface.co/flintglass
