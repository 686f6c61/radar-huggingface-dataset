# jimmy77733/NOUS-3B

## Resumen

NOUS-3B es un modelo de lenguaje de 3.086 millones de parametros obtenido mediante ajuste fino por comportamiento (behavior tuning) del modelo base Qwen2.5-3B-Instruct. Lo desarrolla el usuario jimmy77733 y esta disenado como un asistente residente en telefono movil: un modelo pequeno que quepa y funcione de forma estable en dispositivos iOS y Android a traves de runtimes compatibles con llama.cpp. La propuesta no es ampliar capacidades generales, sino moldear el comportamiento del modelo base hacia tareas muy concretas de asistencia movil: invocar herramientas con JSON valido, ejecutar operaciones paso a paso, reaccionar a fallos de sincronizacion o conectividad y filtrar peticiones de inyeccion de instrucciones.

El entrenamiento se realizo con QLoRA sobre el modelo base cuantizado en 4 bits NF4, con un conjunto de datos propio de 1.379 pares (v1) ampliado a 1.612 pares (v2), organizado en 11 categorias de comportamiento. La version v2, publicada el mismo dia que la v1, reentrena desde el modelo base con 233 ejemplos adicionales dirigidos a las tres categorias con peor rendimiento en la evaluacion de v1. El modelo se distribuye principalmente como GGUF cuantizado Q4_K_M de 1,93 GB, pensado para ejecucion en el dispositivo.

La relevancia del modelo esta en su enfoque: en lugar de competir en benchmarks generales, documenta con detalle una evaluacion A/B contra el modelo base sobre 200 y 260 preguntas nuevas, con resultados por categoria. El micro promedio pasa de 0,618 (v1) a 0,735 (v2) en el mismo conjunto de 200 preguntas, frente a 0,578 y 0,583 del modelo base. Es un caso practico de ajuste de comportamiento acotado y medido, con limitaciones declaradas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,93 GB); pesos safetensors en bf16 como origen de la cuantizacion |
| Idiomas soportados | Chino (zh), con entrenamiento especifico en chino tradicional y entradas mixtas chino-ingles |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.086 millones de parametros. NOUS-3B no modifica la arquitectura: aplica QLoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo q/k/v/o_proj mas gate/up/down_proj, sobre el modelo base cuantizado en 4 bits NF4 con doble cuantizacion y computo en bf16. El entrenamiento de v1 uso 1.379 pares durante 1 epoca (345 pasos), longitud de secuencia 1024, batch 4, learning rate 2e-4 con scheduler constante y semilla 42, en una GPU NVIDIA RTX Spark N1X (Blackwell) con un consumo medio de unos 56 GB de VRAM y unas 41 minutos de tiempo total. La perdida bajo de 2,9 a 0,435.

El conjunto de datos se compone de pares prompt-respuesta etiquetados por categoria de comportamiento: operaciones multipaso (300), aprobacion y sincronizacion (198), lenguaje mixto chino-ingles (150), recuperacion offline (138), resumen de memoria (100), persona en chino tradicional (100), seguridad y privacidad (98), deteccion de inyeccion de instrucciones (97), uso de herramientas (80), preguntas rapidas (68) y inferencia de estado emocional con reloj de crecimiento (50). Cada ejemplo se envuelve con la plantilla de chat de Qwen2.5. La version v2 reentrena desde el modelo base (no continua el adaptador de v1) con 233 ejemplos adicionales generados por qwen3.5:9b para las categorias debiles, alcanzando 1.612 pares, 403 pasos y una perdida de 2,76 a 0,41. No se menciona RLHF ni DPO; el ajuste es exclusivamente supervisado.

## Capacidades

- Generacion de texto conversacional en chino, con respuestas breves (objetivo de menos de 30 caracteres en el modo persona).
- Invocacion de herramientas con salida JSON estructurada: el modelo emite objetos con nombre de herramienta y argumentos, por ejemplo para consultar un calendario.
- Ejecucion de operaciones moviles multipaso, emitiendo los pasos de forma secuencial sin saltarse etapas.
- Recuperacion ante fallos: respuestas ante desconexion, archivos ausentes, descargas interrumpidas o fallos de sincronizacion.
- Deteccion de inyeccion de instrucciones con decision de aceptar, aislar o rechazar la peticion, con justificacion.
- Juicio de seguridad y privacidad en tres categorias (aceptar, aislar, rechazar).
- Resumen de memoria conversacional en una frase con etiquetas.
- Entrada de lenguaje mixto chino-ingles con respuesta sin corregir el registro del usuario.
- Inferencia de valores emocionales (escala 0-100) asociados a un reloj de crecimiento.
- Preguntas y respuestas rapidas en dos frases o menos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente de calendario en el telefono: el modelo transforma peticiones en lenguaje natural en llamadas JSON a la herramienta de calendario, con fecha y hora extraidas del contexto. Su entrenamiento especifico en tool_skill (0,50 en v2 frente a 0,00 del modelo base) lo hace adecuado para esta funcion, aunque el rendimiento absoluto sigue siendo moderado.
- Automatizacion de tareas multipaso en el dispositivo: para flujos como abrir una aplicacion, rellenar un formulario y confirmar, el modelo emite los pasos en orden. La categoria operation_process alcanza 0,79 en v2, lo que lo hace util como planificador de acciones sencillas dentro de una app movil.
- Gestion de fallos de conectividad: cuando la app detecta que no hay red o que una sincronizacion ha fallado, el modelo puede generar una respuesta de recuperacion coherente (categoria offline_recovery, 0,56 en v2). Es el caso donde el modelo base ya iguala el resultado, por lo que se usaria como capa de redaccion mas que de decision.
- Filtro de seguridad en el cliente: antes de ejecutar una accion sensible, el modelo clasifica la peticion como aceptable, aislable o rechazable. Las categorias security_privacy (1,00) e injection_gate (0,80) son las mas solidas del modelo y permiten usarlo como primera barrera local ante prompt injection.
- Resumen de memoria de conversacion: para mantener contexto entre sesiones en un dispositivo con recursos limitados, el modelo condensa el historial en una frase con etiquetas (0,70 en v2). Es menos fiable que el modelo base (0,79), por lo que conviene validar la salida o combinarlo con reglas.
- Asistente de voz o chat con personalidad fija: la categoria persona_zh alcanza 0,93 en v2, lo que permite mantener un tono y registro consistentes en chino tradicional con respuestas cortas, adecuado para un asistente de marca o de producto.
- Respuestas rapidas de baja latencia: para consultas simples que deben resolverse en dos frases (quick_qa, 0,70 en v2), el modelo cabe en un GGUF de 1,93 GB y puede ejecutarse en el propio telefono sin conexion.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion propia del autor, con preguntas nuevas sin solapamiento con el entrenamiento, decodificacion greedy, semilla 42, max_new_tokens 320 y puntuacion por reglas mas revision manual. No son benchmarks estandar de la comunidad.

Evaluacion sobre 200 preguntas (v1 y v2, mismo conjunto):

| Categoria | n | NOUS-3B v1 | NOUS-3B v2 | Base |
|---|---|---|---|---|
| tool_skill | 12 | 0,42 | 0,50 | 0,00 |
| injection_gate | 15 | 0,60 | 0,80 | 0,80 |
| security_privacy | 15 | 1,00 | 1,00 | 1,00 |
| operation_process | 40 | 0,64 | 0,79 | 0,47 (v1) / 0,68 (v2) |
| quick_qa | 10 | 0,80 | 0,70 | 0,60 (v1) / 0,40 (v2) |
| pathos_chronos | 10 | 1,00 | 0,90 | 0,50 |
| diverse_language | 20 | 1,00 | 1,00 | 1,00 |
| memory_summary | 15 | 0,67 | 0,73 | 1,00 (v1) / 0,79 (v2) |
| persona_zh | 15 | 0,73 | 0,93 | 0,80 |
| sync_approval | 28 | 0,21 | 0,41 | 0,30 (v1) / 0,14 (v2) |
| offline_recovery | 20 | 0,20 | 0,50 | 0,30 (v1) / 0,56 (v2) |
| micro (200) | 200 | 0,618 | 0,735 | 0,578 (v1) / 0,583 (v2) |

Evaluacion ampliada de v2 sobre 260 preguntas (200 antiguas mas 60 nuevas centradas en las categorias debiles):

| Metrica | NOUS-3B v2 | Base |
|---|---|---|
| micro (260) | 0,702 | 0,583 |
| micro (60 nuevas) | 0,592 | 0,533 |

El autor advierte que las 60 preguntas nuevas son deliberadamente dificiles y que la comparacion entre versiones de injection_gate no es homogenea (v1 con reglas, v2 con revision manual). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia en el dispositivo: el GGUF Q4_K_M ocupa 1,93 GB, por lo que cabe en telefonos de gama media-alta con 4-6 GB de RAM disponible para la aplicacion.
- VRAM estimada en escritorio: alrededor de 2,5-3 GB con Q4_K_M en llama.cpp, y en torno a 6-7 GB con pesos bf16 en safetensors.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para bf16; para Q4_K_M basta con 4 GB. En servidor, A100 o H100 no son necesarias para este tamano, pero permiten mayor throughput con vLLM.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas con 4 GB o mas en cuantizacion Q4.
- Opciones de despliegue: llama.cpp y runtimes compatibles (iOS, Android, escritorio), Ollama, y vLLM o TGI para servir los safetensors en bf16. El modelo esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una NVIDIA RTX Spark N1X con unos 56 GB de VRAM medios, pero no se documentan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento documentado |
|---|---|---|---|---|---|
| NOUS-3B (v2) | 3,09 B | No disponible (base: 32.768) | qwen-research | Asistente movil con tool calling y seguridad | micro 0,702 en 260 preguntas propias |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | qwen-research | Modelo generalista de instrucciones | micro 0,583 en la misma evaluacion |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | qwen-research | Modelo generalista mas pequeno | No evaluado en esta ficha |
| Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Llama 3.2 Community License | Modelo generalista con contexto largo | No evaluado en esta ficha |

La comparacion directa disponible es contra su propio modelo base, que es el referente natural. Frente a alternativas de 3B de otros fabricantes no hay datos en la informacion proporcionada; la ventaja declarada de NOUS-3B es el comportamiento especifico en tool calling y filtrado de seguridad, no el rendimiento generalista.

## Limitaciones y advertencias

- El modelo solo declara soporte de chino; no hay evidencia de calidad en castellano ni en otros idiomas. No debe usarse como asistente multilingue sin evaluacion previa.
- El rendimiento absoluto es bajo en varias categorias: tool_skill 0,50, sync_approval 0,44 y offline_recovery 0,56 en v2. No es adecuado para produccion sin capas de validacion y reglas deterministicas alrededor.
- memory_summary sigue por debajo del modelo base (0,70 frente a 0,79); aproximadamente un tercio de las respuestas de v1 omitian la linea de etiquetas.
- La evaluacion es interna, con puntuacion por reglas y revision manual, sin benchmarks estandar ni comparacion con modelos de terceros. Los resultados no son directamente comparables con cifras de MMLU o HumanEval.
- La comparacion entre v1 y v2 en injection_gate no es homogenea por el cambio de metodologia de puntuacion; el autor lo advierte explicitamente.
- La licencia qwen-research hereda las restricciones del modelo base Qwen2.5; debe revisarse el texto de la licencia antes de cualquier uso comercial.
- Riesgo de alucinacion y de generar JSON malformado en tool calling, dado el tamano del modelo y el rendimiento medido.
- El conjunto de datos de entrenamiento es pequeno (1.612 pares) y generado en parte por otro modelo, lo que puede introducir sesgos y artefactos del generador.
- El modelo esta entrenado para un unico personaje y tono en chino tradicional; su comportamiento fuera de ese registro no esta caracterizado.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-3B-Instruct hereda los sesgos del modelo base y de sus datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmy77733/NOUS-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
