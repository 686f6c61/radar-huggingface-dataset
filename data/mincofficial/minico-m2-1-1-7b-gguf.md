# Mincofficial/Minico-M2.1-1.7B-GGUF

## Resumen

Minico M2.1 (1.7B) es un modelo de razonamiento de 1,7 mil millones de parametros desarrollado por Mincofficial, obtenido mediante ajuste fino a partir de Minico M2, que a su vez deriva de LFM3-1.7B de Liquid AI. El modelo esta disenado para "pensar antes de responder" con un limite configurable de esfuerzo de razonamiento (`low`, `medium` o `high`), lo que permite controlar el presupuesto de tokens dedicado al razonamiento segun la dificultad de la tarea.

Este repositorio concreto contiene las versiones cuantizadas en formato GGUF para su uso con llama.cpp, con cuatro niveles de cuantizacion (Q4_K_M, Q6_K, Q8_0 y F16) y la plantilla de chat embebida en cada fichero. Es relevante ahora por su enfoque en eficiencia: en su configuracion por defecto (`medium`) obtiene puntuaciones cercanas a LFM3-1.7B usando un 42% menos de tokens, lo que lo hace atractivo para despliegues locales en hardware modesto donde el coste por token importa.

La ventana de contexto recomendada es de 32.768 tokens (hasta 40.960 para el modo `high` en tareas de codigo y matematicas complejas), y los pesos completos suman 1.728.801.600 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM3-1.7B de Liquid AI); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens recomendados; 40.960 para modo `high` |
| Tipos de cuantizacion | Q4_K_M (1,10 GB), Q6_K (1,43 GB), Q8_0 (1,85 GB), F16 (3,47 GB) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (construido con llama.cpp b11976) |
| Tamano del repo | 7,8 GB |
| Plantilla de chat | Embebida en cada fichero GGUF |

## Arquitectura y entrenamiento

Minico M2.1 es un ajuste fino de Minico M2 (que a su vez parte de LFM3-1.7B de Liquid AI), con un regimen de entrenamiento orientado al razonamiento con presupuesto de tokens controlable. El modelo "cuenta cuanto tiempo lleva pensando" y cierra la respuesta dentro del limite configurado, un mecanismo de auto-gestion del esfuerzo de razonamiento. No se ha publicado informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica destacable es el control de esfuerzo de razonamiento en tres niveles (`low`, `medium`, `high`) expuesto mediante `chat_template_kwargs` con `reasoning_effort` o el flag de servidor `--chat-template-kwargs`. Los nombres cambiaron respecto a M2: lo que M2 llamaba `low`/`high`/`max` equivale ahora a `low`/`medium`/`high` (el antiguo `max` sigue aceptandose como alias de `high`). El modelo fue entrenado y evaluado sin el razonamiento de turnos anteriores en el historial de chat, por lo que se recomienda `--no-reasoning-preserve` y el formato de salida `auto` o `deepseek` para separar el razonamiento en `reasoning_content`. La decodificacion usa temperatura 0,6, top_p 0,95 y min_p 0,05 por defecto.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento explicito (etiquetas think en el contenido de razonamiento).
- Razonamiento con presupuesto de tokens controlable mediante tres niveles de esfuerzo (`low`, `medium`, `high`).
- Matemáticas y programacion, segun se indica en el uso del modo `high` para tareas de codigo y matematicas dificiles.
- Razonamiento multi-paso dentro de un mismo turno (pensar antes de responder).
- Ejecucion local en llama.cpp con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingues: no disponibles (no se especifican idiomas en la informacion).
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente o vision/audio: no disponibles (no documentadas).

## Casos de uso

- Razonamiento local en equipos de sobremesa o portatiles: con el fichero Q4_K_M de 1,10 GB el modelo cabe en cualquier GPU consumer moderna y puede ejecutarse via llama.cpp, permitiendo respuestas con razonamiento sin conexion a la nube.
- Asistentes de codigo en el editor con presupuesto de latencia acotado: usar `reasoning_effort: low` o `medium` para obtener respuestas mas rapidas y con menos tokens consumidos en tareas de refactorizacion o explicacion de codigo.
- Automatizacion de matematicas paso a paso: el modo `high` con 40.960 de contexto permite cadenas de razonamiento de hasta unos 28.000 tokens en tareas dificiles de matematicas y codigo.
- Chat multi-turno con contexto amplio: con `-c 32768` y `--no-reasoning-preserve` se gestionan conversaciones largas manteniendo bajo el uso de memoria y evitando que el razonamiento de turnos previos infle el contexto.
- Prototipado de pipelines de agentes con bajo coste: el servidor `llama-server` con compatibilidad de endpoints permite integrarlo en arquitecturas multi-paso donde importa el coste por token y no se requiere maximizar la calidad bruta.
- Evaluacion comparativa de modelos de razonamiento pequenos en investigacion: su comportamiento de presupuesto de razonamiento y su relacion calidad/tokens lo hace util para estudiar tecnicas de razonamiento eficiente.
- Despliegue en entornos con memoria limitada (edge, contenedores): las versiones Q4_K_M y Q6_K reducen el peso a ~1 GB, viables en CPU con llama.cpp.

## Benchmarks y rendimiento

Los resultados publicados proceden del modelo a plena precision; los ficheros GGUF de este repositorio no formaron parte de esas pruebas.

| Modelo / configuracion | Puntuacion | Tokens usados | Notas |
|---|---|---|---|
| M2.1 (`medium`, por defecto) | 72,2 | 5.070 | ~igual que LFM3-1.7B con 42% menos tokens |
| LFM3-1.7B | 73,4 | No disponible | Referencia |
| M2.1 con respuestas limitadas a 16k tokens | 70,7 | No disponible | +7 puntos frente a LFM3 (63,8) con 24% menos tokens |
| M2 | 75,5 | 6.931 | Permitiendo respuestas hasta 32k |
| MiniCPM5-2B | 75,8 | 8.705 | Permitiendo respuestas hasta 32k |
| M2.1 (`high`) | 75,2 | No disponible | Maximo alcanzado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a la metrica agrupada reportada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB con Q4_K_M; ~1,5-2 GB con Q6_K; ~2 GB con Q8_0; ~3,5-4 GB con F16 (pesos + overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090) para cuantizaciones Q4_K_M/Q6_K; GPUs de datacenter como A100 o H100 solo si se requieren despliegues muy concurrentes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien ejecutable en CPU con llama.cpp gracias a los pesos de ~1,1-1,9 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), y cualquier runtime compatible con GGUF y plantilla Jinja; tambien compatible con endpoints estandar.
- Comando recomendado: `llama-server -m Minico-M2.1-1.7B-Q6_K.gguf --jinja -c 32768 --no-reasoning-preserve`.
- Contexto y memoria: `-c 32768` recomendado para mantener bajo el consumo de memoria; `-c 40960` para el modo `high`.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado* | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2.1 (1.7B) | ~1,7B | 32.768 (40.960 en `high`) | 72,2 (`medium`) / 75,2 (`high`) | LFM Open License v1.0 | GGUF en este repo |
| LFM3-1.7B | ~1,7B | No disponible | 73,4 | LFM Open License v1.0 | Modelo base de Liquid AI |
| Minico M2 | ~1,7B | No disponible | 75,5 (hasta 32k) | LFM Open License v1.0 | Repo Minico M2 |
| MiniCPM5-2B | ~2B | No disponible | 75,8 (hasta 32k) | No disponible | No disponible en la informacion |

*Puntuacion agrupada reportada en la model card; no corresponde a un benchmark estandar. Nota: M2.1 prioritiza eficiencia de tokens frente a puntuacion bruta cuando se permite razonamiento largo.

## Limitaciones y advertencias

- Licencia restrictiva: LFM Open License v1.0 prohibe el uso comercial a empresas con 10 millones de dolares o mas de ingresos anuales.
- Obligacion de redistribucion: al compartir el modelo debe incluirse el fichero `LICENSE` y los avisos de `MODIFICATIONS.md`.
- Sesgos conocidos: no disponibles (no documentados).
- Riesgo de alucinacion: propio de modelos pequenos de razonamiento; el modo `high` consume hasta ~28.000 tokens en codigo y matematicas duras, con riesgo de derivas en cadenas muy largas.
- Rendimiento: en el modo por defecto (`medium`) la puntuacion (72,2) es inferior a M2 (75,5) y MiniCPM5-2B (75,8) cuando se permite razonamiento hasta 32k tokens; la ventaja es el menor consumo de tokens, no la calidad maxima.
- Contexto: los resultados reportados se obtuvieron con el modelo a plena precision; la cuantizacion GGUF puede degradar ligeramente el rendimiento y no se han publicado metricas de los ficheros cuantizados.
- Idioma: no se especifican idiomas soportados; el comportamiento multilingue no esta garantizado.
- Interoperabilidad: el modelo fue entrenado sin razonamiento de turnos anteriores en el historial, por lo que incluir razonamiento previo en el contexto puede degradar la calidad; usar `--no-reasoning-preserve`.
- Repositorio recien creado (2026-12-24) con 0 descargas y 0 likes: ecosistema de validacion todavia minimo.

## Enlaces

- Repositorio Hugging Face GGUF: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-GGUF
- Modelo principal (plena precision): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Modelo base Minico M2: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Licencia (LICENSE del repositorio): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-GGUF/blob/main/LICENSE
- LFM3-1.7B (modelo original de Liquid AI): no disponible como enlace directo en la informacion proporcionada.
