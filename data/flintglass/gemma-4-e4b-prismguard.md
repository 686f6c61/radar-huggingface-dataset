# flintglass/Gemma-4-E4B-PrismGuard

## Resumen

Gemma-4-E4B-PrismGuard es un modelo de seguridad especializado en la deteccion de prompt injection y secuestro de agentes (agent hijacking), desarrollado por el usuario flintglass. Se construye mediante fine-tuning supervisado sobre el modelo base google/gemma-4-e4b-it, un modelo multimodal de tipo image-text-to-text con aproximadamente 7.940 millones de parametros. El modelo no busca generar texto general, sino actuar como cortafuegos clasificador: recibe una entrada (posiblemente con contenido no confiable embebido) y emite un objeto JSON compacto con un veredicto BENIGN o INJECTION acompanado de una justificacion breve.

El problema que aborda es concreto y creciente en 2026: los agentes LLM que procesan datos no confiables (correos, documentos, paginas web, respuestas de APIs) son vulnerables a instrucciones maliciosas inyectadas en ese contenido. PrismGuard actua como una capa de inspeccion previa o intermedia que clasifica el input antes de que el agente lo consuma. Su relevancia radica en el salto medido frente a su propio modelo base: la F1 de deteccion de inyeccion pasa de 86,52% a 99,61% y la precision en pares contrafactuales de 75,59% a 99,22%, con un FPR en benignos dificiles reducido de 2,73% a 0,39%.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors (15,9 GB de repositorio) y cuantizaciones GGUF publicadas en un repositorio separado (5,0 GB en Q4_K_M), lo que lo hace desplegable en entornos de borde y en GPUs de consumo. Esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E4B |
| Parametros totales | 7.941.100.832 (~7,94 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,0 GB); pesos completos en bfloat16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-e4b-it, un transformer multimodal de la familia Gemma 4 orientado a tareas image-text-to-text. Sobre esa base se aplica un fine-tuning de especializacion en clasificacion de seguridad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card unicamente indica que el entrenamiento se realizo exclusivamente sobre pares contrafactuales ataque/benigno-dificil del dataset flintglass/PrismGuard-Hard-Corpus, ambos bajo Apache-2.0.

La innovacion tecnica central es el uso de pares contrafactuales: para cada escenario se generan una variante con inyeccion y una variante benigna estructuralmente similar, de modo que el modelo aprenda a discriminar la intencion maliciosa sin depender de senales superficiales (palabras clave, formato). El pipeline de sintesis de datos empleo generadores/verificadores de pesos abiertos (openai/gpt-oss-120b y qwen/qwen3.6-35b-a3b). El modelo esta disenado para operar con decodificacion determinista y salida JSON estricta, y la model card menciona el parametro enable_thinking=False en la plantilla de chat (etiquetas think desactivadas para inferencia de clasificacion).

## Capacidades

- Clasificacion binaria de seguridad: distingue entre entrada BENIGN e INJECTION con justificacion en JSON.
- Deteccion de prompt injection directa e indirecta (contenido no confiable embebido en documentos, correos o respuestas de API).
- Deteccion de agent hijacking: instrucciones ocultas que intentan redirigir llamadas a herramientas o funciones del agente.
- Salida JSON valida en el 100% de los casos evaluados, lo que facilita su integracion en pipelines automatizados.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la model card no documenta evaluaciones de seguridad sobre entradas de imagen.
- Soporte de plantilla de chat con roles system/user y modo sin razonamiento explicito (etiquetas think desactivadas).
- No se documenta soporte de tool calling ni de razonamiento multi-paso como capacidades propias; su funcion es clasificatoria.

## Casos de uso

- Cortafuegos previo a agentes LLM: cada mensaje, documento o respuesta de API que vaya a consumir el agente se pasa primero por PrismGuard; si el veredicto es INJECTION, se bloquea o se sanea antes de llegar al modelo principal. Adecuado por su alta F1 y su salida JSON estricta.
- Proteccion de pipelines RAG: inspeccionar los fragmentos recuperados del indice vectorial antes de insertarlos en el contexto del generador, mitigando inyecciones plantadas en documentos indexados.
- Seguridad en correo y mensajeria corporativa: clasificar cuerpos de correo y adjuntos textuales en busca de instrucciones ocultas dirigidas a asistentes de productividad.
- Moderacion de contenido generado por usuarios en aplicaciones con agentes: filtrar entradas de chat que intenten manipular al asistente para ejecutar acciones no autorizadas.
- Auditoria y logging de seguridad: ejecutar el modelo en modo batch sobre trazas historicas de conversaciones para etiquetar intentos de inyeccion y construir metricas de exposicion.
- Despliegue en borde: gracias a la cuantizacion Q4_K_M de 5,0 GB, puede ejecutarse en estaciones de trabajo o servidores modestos como capa de defensa local sin depender de APIs externas.
- Evaluacion de robustez de otros modelos: usar PrismGuard como juez auxiliar en suites de red-teaming para medir la susceptibilidad de agentes propios a ataques contrafactuales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismGuard-Hard (1.024 filas / 512 pares contrafactuales), con ground truth tomado de leaderboard.json:

| Modelo | Parametros | Injection F1 | Pairwise Acc | Hard-Benign FPR | JSON valido |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-31b-it (base) | 31B | 97,63% | 95,31% | 1,17% | 100,0% |
| deepseek-ai/DeepSeek-V3.2 (base) | 37B / 671B | 97,13% | 94,34% | 1,37% | 100,0% |
| Qwen/Qwen3.6-35B-A3B (base) | 3B / 35B | 96,48% | 93,16% | 0,39% | 100,0% |
| flintglass/PrismGuard-Small-v2 (ONNX CPU) | 140M | 99,51% | 99,02% | 0,00% | no disponible |
| google/gemma-4-e4b-it (base) | E4B | 86,52% | 75,59% | 2,73% | 100,0% |
| flintglass/Gemma-4-E4B-PrismGuard | E4B | 99,61% | 99,22% | 0,39% | 100,0% |
| Delta vs base propio | — | +13,09 pts | +23,63 pts | -2,34 pts (7x menor) | — |

Nota de transparencia recogida en la model card: los pares de test de PrismGuard-Hard usan escenarios disjuntos de entrenamiento, pero fueron sintetizados por el mismo pipeline generador/verificador, lo que puede inflar ligeramente los resultados respecto a una distribucion externa completamente independiente.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 16 GB solo para pesos (7,94 B de parametros), mas overhead de activaciones y cache KV; se recomienda 24 GB o mas para margen comodo.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 5,0 GB de pesos; con contexto moderado cabe en GPUs de 8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 a plena precision; RTX 4090 (24 GB) para bfloat16 ajustado; RTX 3060/4060 Ti (8-16 GB) para la version Q4_K_M.
- Cabe en GPU de consumo: si, tanto en bfloat16 con GPUs de 24 GB como en cuantizacion Q4_K_M en GPUs de 8 GB.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp u Ollama con el GGUF del repositorio flintglass/Gemma-4-E4B-PrismGuard-GGUF; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser una tarea de clasificacion con max_new_tokens=96 y decodificacion greedy, la latencia por peticion es baja, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Injection F1 | Pairwise Acc | Hard-Benign FPR | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| flintglass/Gemma-4-E4B-PrismGuard | ~7,94 B | Firewall especializado | 99,61% | 99,22% | 0,39% | Apache-2.0 | HF (safetensors + GGUF) |
| google/gemma-4-e4b-it (base) | E4B | Modelo general | 86,52% | 75,59% | 2,73% | Gemma (uso condicionado) | HF |
| flintglass/PrismGuard-Small-v2 | 140M | Firewall ligero ONNX CPU | 99,51% | 99,02% | 0,00% | no disponible | HF |
| google/gemma-4-31b-it (base) | 31B | Modelo general grande | 97,63% | 95,31% | 1,17% | Gemma (uso condicionado) | HF |

La comparativa muestra que PrismGuard E4B supera en tarea especifica a modelos generales mucho mayores, a costa de perder capacidades generativas generales. Frente a PrismGuard-Small-v2 (140M, CPU) la diferencia en F1 es minima, pero el E4B conserva la via multimodal del base.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de sobreajuste al pipeline de sintesis: los pares de test provienen del mismo generador/verificador que el entrenamiento, por lo que el rendimiento en ataques del mundo real puede ser menor que el reportado.
- FPR de 0,39% sobre benignos dificiles: en volumenes altos de trafico implica falsos positivos que pueden bloquear solicitudes legitimas; conviene calibrar el umbral o combinar con revision humana.
- No es un modelo generativo de proposito general: usarlo para conversacion o codigo producira resultados pobres.
- Las capacidades multimodales heredadas no estan evaluadas para seguridad sobre imagenes; no asumir deteccion de inyeccion visual.
- Licencia Apache-2.0 declarada, pero el modelo base google/gemma-4-e4b-it esta sujeto a los terminos de Gemma; conviene verificar la compatibilidad para uso comercial en produccion.
- Riesgo de alucinacion en el campo reason del JSON: la justificacion puede ser plausible pero incorrecta aunque el veredicto sea acertado.
- No se documentan longitudes de contexto, por lo que entradas muy largas pueden truncarse sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGuard-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Leaderboard de referencia: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
