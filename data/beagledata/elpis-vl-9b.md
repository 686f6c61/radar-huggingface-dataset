# Beagledata/Elpis-VL-9B

## Resumen

Elpis-VL-9B es un modelo de vision-lenguaje (VLM) de 9.409.813.744 parametros, desarrollado por Beagledata, especializado en seguridad laboral industrial y evaluacion de riesgo de incendio. A diferencia de los VLM generalistas orientados a descripcion libre, Elpis-VL-9B se centra en responder a una pregunta concreta: si existe un riesgo de seguridad confirmado en una escena industrial, aplicando reglas de decision y condiciones de exclusion por escenario. Se distribuye bajo licencia Apache-2.0, con tags de idioma en ingles y chino, y esta publicado en el Hub de Hugging Face el 24 de diciembre de 2026 en formato safetensors.

El modelo cubre 66 tareas finas de seguridad agrupadas en siete escenarios de benchmark: deteccion de comportamiento (casco, EPI, tabaco, movil, caida), trabajos en caliente, operaciones de izado, andamiaje, monitorizacion de estado de equipos (fuego, humo, fugas de liquido), espacios confinados y seguridad electrica. Su salida combina una breve justificacion con evidencia visual observable y un objeto estructurado en un bloque de etiquetas answer con etiqueta, confianza, ubicaciones y dimensiones de la imagen, lo que facilita su integracion en sistemas de inspeccion y alerta.

Su relevancia reside en el enfoque de dominio: segun la model card, en su benchmark propio de seguridad alcanza un 86,21 % de exactitud media global, primera posicion entre los modelos evaluados y con victoria en cinco de los siete escenarios, argumentando que un modelo de 9B orientado al dominio puede superar a modelos de proposito general mucho mayores. No obstante, la model card no especifica la arquitectura exacta ni la longitud de contexto de forma explicita; los tags indican `qwen3_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; los tags del Hub indican `qwen3_5` y vision-language, sin especificar si es transformer puro, MoE o hibrida |
| Parametros totales | 9.409.813.744 (aprox. 9B); la model card lo declara como "9B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; solo aparece el formato safetensors en el repo (18,8 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) segun los tags de la model card; no se listan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; salida en bloque de etiquetas answer con JSON interno |
| Tipo de modelo | Vision-language model (image-text-to-text) |
| Entrada | Imagen mas instruccion textual especifica de escena |
| Salida | Justificacion concisa de decision y resultado estructurado (etiqueta, confianza, ubicaciones, dimensiones) |
| Formato de coordenadas | Bounding boxes normalizadas al rango 0-1000, reescalables a pixeles |
| Compatibilidad API | Endpoint compatible con OpenAI chat completions |
| Cobertura de tareas | 66 tareas finas de seguridad en 7 escenarios de benchmark |
| Tamano del repo | 18,8 GB |
| Fecha de creacion | 2026-12-24T11:01:54Z |
| Ultima actualizacion | 2026-12-24T13:36:27Z |
| Descargas | 33 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos indican que se trata de un modelo vision-language asociado a la familia `qwen3_5`, con aproximadamente 9,41 mil millones de parametros, y que la salida final es texto en un formato estructurado compatible con JSON dentro de un bloque de etiquetas answer. La innovacion tecnica destacada por el autor no es arquitectonica sino de razonamiento y salida: el modelo sigue un flujo de evaluacion de escena, evidencia visible y conclusion, y en la model card se muestra un esquema de dos bloques (etiquetas think para el razonamiento, etiquetas answer para el resultado estructurado).

La model card tambien subraya mecanismos de decision orientados a produccion: reconocimiento multi-etiqueta para violaciones coexistentes en una misma imagen, manejo de muestras negativas devolviendo la etiqueta `no` cuando la condicion esta ausente o no puede confirmarse con evidencia visible, y grounding visual mediante bounding boxes normalizadas al rango 0-1000 que pueden recuperarse en pixeles originales mediante `pixel_x = x * image_width / 1000`. No se indica si el entrenamiento se realizo con supervised fine-tuning sobre miles de imagenes industriales, con RLHF/DPO, ni se detalla la composicion del dataset.

## Capacidades

- Generacion de texto multimodal: interpreta imagenes junto con instrucciones textuales de escena y produce una justificacion concisa mas una salida estructurada.
- Comprension fina de seguridad industrial: 66 tareas finas con reglas de decision y condiciones de exclusion por escenario.
- Decisiones restringidas a evidencia: no emite conjeturas no soportadas; devuelve `no` cuando la condicion no puede confirmarse visualmente.
- Reconocimiento multi-etiqueta: soporta violaciones de seguridad coexistentes en una misma imagen.
- Grounding visual: devuelve bounding boxes con coordenadas normalizadas 0-1000 y dimensiones originales de la imagen.
- Salida estructurada: objeto JSON en bloque de etiquetas answer con `label`, `confidence`, `location` y `dimensions`.
- Manejo explicito de muestras negativas.
- Integracion compatible con OpenAI chat completions para inferencia con imagenes.
- Idiomas: ingles y chino (segun etiquetas de idioma de la model card).
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode independiente.

## Casos de uso

- Inspeccion de cumplimiento de EPI en plantas industriales: analizar imagenes de camaras fijas o capturas de operarios y devolver etiqueta, confianza y bounding box de la persona sin casco o con indumentaria incorrecta, permitiendo alertas en tiempo real y trazabilidad por coordenadas.
- Monitorizacion de trabajos en caliente: verificar presencia de supervisor, extintores suficientes y ausencia de materiales inflamables cercanos a la zona de soldadura, integrando la salida estructurada con un sistema de permisos de trabajo.
- Seguridad en operaciones de izado: detectar personas situadas bajo cargas suspendidas, ausencia de vallado de aislamiento o falta de supervisor, con salida de etiquetas y ubicaciones normalizadas.
- Inspeccion de andamiaje en obra: comprobar arneses, cableado, senalizacion, plataformas incompletas y barandillas; la salida multi-etiqueta permite resumir multiples incumplimientos en una sola imagen.
- Monitorizacion de estado de equipos: identificacion de fuego, humo y fugas de liquido en imagenes de camaras o drones, generando eventos con confianza y region afectada para su envio al sistema de emergencias.
- Seguridad en espacios confinados y seguridad electrica: comprobar supervisor, arnes de cuerpo entero, barreras, carteleria, cajas de distribucion cerradas y guantes aislantes; el modelo puede enrutar los hallazgos con nivel de confianza a colas de revision humana.
- Automatizacion de auditorias: uso como clasificador de alto nivel sobre lotes de imagenes para priorizar inspecciones humanas, devolviendo una justificacion breve que un inspector puede revisar antes de la validacion final.
- Integracion via API: invocar el servicio con un cliente compatible con OpenAI para incorporar la evaluacion a un sistema de gestion de seguridad existente.

## Benchmarks y rendimiento

La model card indica una exactitud media global de 86,21 % en el benchmark propio de seguridad, primera posicion entre los modelos evaluados y victoria en cinco de los siete escenarios. No se proporcionan tablas con desglose por tarea ni comparativas nombradas de modelos concretos, por lo que no es posible reproducir resultados detallados con la informacion disponible.

| Metrica | Resultado | Notas |
|---|---|---|
| Exactitud media global (benchmark de seguridad) | 86,21 % | Dato declarado por el autor en la model card |
| Escenarios ganados | 5 de 7 | Segun la model card |
| Puesto en el benchmark | 1º entre los modelos evaluados | Segun la model card |
| Resultados por escenario o por tarea | no disponible | No se publican en la informacion disponible |

## Requisitos de hardware

- El repo pesa 18,8 GB en safetensors; para pesos en precision de 16 bf16 se puede estimar aproximadamente 2 bytes por parametro, es decir, en torno a 18-19 GB de memoria para pesos, sin contar cache KV ni overhead.
- Para inferencia en precision completa bf16 se recomienda una GPU con 24 GB o mas de VRAM (por ejemplo RTX 4090, L40S, A10 24 GB) o, si se requiere margen, A100 40 GB/H100 para lotes mayores.
- No se dispone de cuantizaciones publicadas ni de GGUF en el repo; las opciones de despliegue no estan documentadas por el autor.
- El unico mecanismo de despliegue documentado es la inferencia via endpoint compatible con OpenAI (cliente `openai`); no se describe el servidor subyacente (vLLM, TGI, llama.cpp, Ollama, etc.) ni requisitos de hardware del servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Elpis-VL-9B (Beagledata) | 9,41 B | no disponible | Apache-2.0 | Seguridad laboral e incendios; salida estructurada y grounding | Hugging Face Hub |
| Alternativas VLM generalistas de ~9B | no disponible | no disponible | no disponible | Proposito general, sin reglas de seguridad | No disponible en la informacion proporcionada |
| Modelos VLM mas grandes de proposito general | no disponible | no disponible | no disponible | Proposito general | La model card afirma que Elpis-VL-9B supera a modelos mucho mayores en su benchmark propio, sin detallar |

No se dispone de datos de benchmarks cruzados con modelos nombrados concretos en la informacion suministrada, por lo que la comparativa se limita a la afirmacion del autor en la model card.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni resultados de evaluacion de sesgo en la model card.
- Riesgo de alucinacion en imagenes con iluminacion deficiente, oclusiones o baja resolucion: la model card declara su mecanismo de retorno `no` cuando la evidencia no es concluyente, pero no cuantifica tasas de error.
- La cobertura de las 66 tareas finas esta ligada a escenarios predefinidos; no esta documentado el comportamiento frente a condiciones fuera de catalogo.
- Idiomas soportados: solo ingles y chino; no se detalla calidad por idioma ni capacidad multilingue fuera de esas lenguas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no publica detalles sobre datos de entrenamiento ni implicaciones de privacidad o de las imagenes utilizadas.
- No se indican cuantizaciones publicadas para inferencia en GPU de consumo ni soporte oficial en llama.cpp, Ollama o vLLM.
- La salida estructurada requiere un parser compatible con bloques de etiquetas think y answer; los sistemas de produccion deben validar el schema de forma defensiva.
- Los datos de benchmark son provisionales y no estan desglosados por escenario en la model card; conviene validar con un conjunto propio antes de adoptar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Beagledata/Elpis-VL-9B
- Licencia: Apache-2.0 (la model card incluye enlace interno #license en su README, sin URL directa a texto legal)
- Contacto del autor: la model card incluye una seccion Contact, sin enlace visible en la informacion proporcionada
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion suministrada
