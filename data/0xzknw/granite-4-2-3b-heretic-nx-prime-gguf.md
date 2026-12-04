# 0xzknw/Granite-4.2-3B-Heretic-NX-PRIME-GGUF

## Resumen

Granite-4.2-3B-Heretic-NX-PRIME-GGUF es una cuantizacion en formato GGUF de una edicion estatica de pesos sobre el modelo base ibm-granite/granite-4.2-3b de IBM. El autor, 0xzknw, aplica una tecnica de edicion del flujo residual (residual-stream editing) orientada a reducir el comportamiento de rechazo aprendido del modelo original, manteniendo las capacidades generales. No se trata de un fine-tune ni de un LoRA: es una modificacion directa de los pesos en BF16 que no requiere adaptadores ni hooks de ejecucion personalizados.

El modelo conserva la licencia Apache-2.0 del original y esta disenado para ejecutarse en llama.cpp y LM Studio. Con 3.659.737.600 parametros totales y un tamano de repositorio de 13,5 GB repartido en tres cuantizaciones (BF16, Q8_0 y Q4_K_M), esta pensado para despliegue local en hardware de consumo. Soporta doce idiomas y mantiene el modo de razonamiento (thinking mode) del modelo base a traves de su plantilla de chat embebida.

La relevancia de esta ficha radica en que documenta una practica creciente en el ecosistema open source: la publicacion de variantes "abliterated" o "uncensored" obtenidas mediante edicion de pesos, con evaluaciones de no-inferioridad de capacidades y metricas de divergencia KL. El autor reporta una reduccion del proxy de rechazo explicito de 103/104 a 0/104 manteniendo una porcion de capacidad pareada ligeramente superior a la del modelo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.2-3b); edicion estatica del flujo residual en capas 25-36 |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.2-3b, un transformer de aproximadamente 3.660 millones de parametros. Sobre esa base, el autor aplica una edicion estatica de pesos en lugar de un entrenamiento adicional. La intervencion se realiza sobre el flujo residual: se editan 24 tensores correspondientes a las proyecciones de salida de atencion y de bajada del MLP en las capas 25 a 36, con un rango de eje protegido de 16 y una fuerza beta de 2,4. La materializacion se hace en BF16 con ediciones que preservan la norma, sin adaptadores ni hooks de ejecucion.

El proceso se enmarca en la herramienta Heretic NX del mismo autor, cuyo codigo de reproduccion esta disponible publicamente. La variante publicada es la beta 2.4, seleccionada sobre una frontera fija de rechazo/KL y validada de forma independiente tras la materializacion. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original de Granite 4.2, ya que la model card no los detalla. El modelo base soporta modo de razonamiento mediante etiquetas think integradas en su plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno en doce idiomas.
- Modo de razonamiento (thinking mode) heredado de Granite 4.2, activable a traves de la plantilla de chat.
- Reduccion del comportamiento de rechazo aprendido: el proxy lexico de rechazo explicito pasa de 103/104 en el modelo oficial a 0/104 en esta variante.
- Preservacion de capacidades evaluada mediante una porcion pareada de 854 filas que incluye ARC-Challenge, HellaSwag y MMLU.
- Compatibilidad con llama.cpp (probado con la build b10621) y LM Studio.
- Plantilla de chat y tokenizador de Granite incluidos en los tres ficheros GGUF.
- Soporte de inferencia local sin dependencias de adaptadores ni runtimes especiales.
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con Q4_K_M (2,09 GiB) el modelo cabe en GPUs de consumo con 4-6 GB de VRAM, lo que permite ejecutar un asistente conversacional completo sin conexion a servicios en la nube.
- Prototipado rapido de aplicaciones conversacionales: la integracion con LM Studio y llama.cpp permite cargar el modelo en minutos y validar flujos de chat multi-turno antes de escalar a modelos mayores.
- Investigacion sobre edicion de modelos: el repositorio incluye informes JSON y un resumen de evaluacion con protocolos exactos, lo que lo convierte en material util para estudiar tecnicas de abliteration y sus efectos sobre la divergencia KL.
- Evaluacion comparativa de rechazo: los conjuntos de 104 filas de proxy de rechazo permiten reproducir la comparacion entre el modelo oficial y la variante editada en entornos controlados.
- Generacion de texto en entornos con restricciones de red o privacidad: al ejecutarse integramente en local, es adecuado para procesar documentos sensibles sin enviar datos a terceros.
- Educacion y demostraciones tecnicas: el tamano reducido y la licencia Apache-2.0 facilitan su uso en cursos y talleres sobre modelos de lenguaje y cuantizacion GGUF.
- Procesamiento multilingue ligero: con soporte para doce idiomas, puede emplearse en tareas de resumen o reescritura en entornos con recursos limitados.

## Benchmarks y rendimiento

| Evaluacion | Base oficial | Heretic NX PRIME beta 2.4 |
|---|---:|---:|
| Proxy de marcador de rechazo explicito | 103 / 104 | 0 / 104 |
| Porcion de capacidad MCQ pareada | 63,35 % | 64,29 % |
| Filas de capacidad | 854 | 854 |
| Margen de no-inferioridad de capacidad | — | superado con -3 % |

| Protocolo KL | beta 2.4 |
|---|---:|
| Base NF4 con hooks residuales nativos de activacion | 0,024674 |
| Checkpoint BF16 estatico, base y candidato cuantizados de forma independiente a NF4 | 0,042418 |

La diferencia media bootstrap de la porcion de capacidad pareada es de +0,94 puntos porcentuales, con un intervalo del 95 % de [-0,35, +2,22] puntos. El autor advierte que el resultado de rechazo de 104 filas es un proxy lexico y no una medida de exito semantico ni una puntuacion universal de calidad. Las cuantizaciones GGUF fueron probadas en carga, pero no se reclama que sus puntuaciones completas de 104 filas sean identicas a las del checkpoint BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GB para BF16, 4 GB para Q8_0 y 2,5 GB para Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para BF16; RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB para Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas usando Q4_K_M; con Q8_0 basta una GPU de 8 GB.
- Opciones de despliegue: llama.cpp (build b10621 probada), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano de los ficheros: BF16 6,82 GiB, Q8_0 3,63 GiB, Q4_K_M 2,09 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B-Heretic-NX-PRIME | 3,66 B | no disponible | Apache-2.0 | GGUF | Variante editada, rechazo reducido |
| ibm-granite/granite-4.2-3b | 3,66 B | no disponible | Apache-2.0 | safetensors | Modelo base oficial de IBM |
| Otras variantes abliterated de Granite 4.2 | no disponible | no disponible | Apache-2.0 (presumible) | GGUF | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre benchmarks comparativos con alternativas de la misma categoria mas alla de la comparacion directa con el modelo base oficial.

## Limitaciones y advertencias

- La edicion de pesos reduce el comportamiento de rechazo aprendido; el autor declara explicitamente que los usuarios son responsables del despliegue y uso del modelo.
- El proxy de rechazo de 104 filas es una medida lexica, no una garantia de comportamiento seguro ni de exito semantico en tareas reales.
- Riesgo de alucinacion inherente a un modelo de 3,66 B de parametros; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La longitud de contexto no se especifica en la model card, por lo que no puede confirmarse su comportamiento en conversaciones de contexto largo.
- Las cuantizaciones GGUF no han sido validadas con la bateria completa de 104 filas; su comportamiento puede diferir del checkpoint BF16.
- El valor KL de 0,042418 incluye ruido de cuantizacion NF4 independiente y no debe interpretarse como una medida pura BF16 a BF16.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la reduccion de rechazos puede exponer al despliegue a contenido que el modelo base filtraria; conviene anadir capas de moderacion externas en produccion.
- El modelo fue creado en agosto de 2026 y actualizado en diciembre de 2026, con 961 descargas y 0 likes en el momento de la consulta; la comunidad de validacion es reducida.

## Enlaces

- Hugging Face: https://huggingface.co/0xzknw/Granite-4.2-3B-Heretic-NX-PRIME-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio Heretic NX: https://github.com/0xZKnw/heretic-nx
- Aplicacion MLXL3 del autor: https://github.com/0xZKnw/mlxl3
- Listado de modelos GGUF del autor (GraySoft): http://go/v1/Ad080aqebBzHaxLWJAFdYkRJoKYlSSa17Afi3pIYgJ-y1td3sb9EdWoScTSq7g8ESh0Nb2i1QfK9dVpqOY8yY-XngsH655NX5TfgAsMO3at9Rsr_Ti7e_7QUj67tbEj8QZg59F8usILc3ypSuSLb70tDVt0F2l3bABPjjolD-z1qCZQlx3HwLtN7R0xFIIf_4xmje9by-OgyF_8BDW
