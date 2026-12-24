# batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch

## Resumen

Este repositorio no contiene un modelo de pesos, sino un parche de aproximadamente 1,8 MB compuesto por direcciones de rechazo (refusal directions) y un perfil de configuración, junto con las instrucciones para un plugin de oMLX que permite activar y desactivar la abliteración por petición sobre un DeepSeek-V4.1-Flash-1214 ya cargado en memoria. Lo publica el usuario batsclamp sobre el checkpoint base `mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp`, una repack sin pérdida de los expertos FP4 y pesos FP8 originales de DeepSeek V4.1 Flash.

El mecanismo emplea la técnica de abliteración descrita por Arditi et al. (2024): en tiempo de ejecución el plugin aplica `out <- out - alpha * R^T (R out)` sobre cada writer residual de las capas 8 a 39, lo que equivale numéricamente a ortogonalizar los pesos del writer respecto a las direcciones de rechazo, pero solo para las peticiones que solicitan el identificador `deepseek-unlocked`. El servidor expone así dos identificadores de modelo (`deepseek`, sin cambios bit a bit, y `deepseek-unlocked`) desde una única copia de los pesos, sin recargar nada y permitiendo que ambas modalidades compartan un mismo lote continuo.

Su relevancia radica en que propone una alternativa al fine-tuning destructivo para eliminar rechazos: el modelo base permanece intacto y la modificación es reversible y seleccionable por petición. Según la model card, las evaluaciones se realizaron sobre oMLX 0.8.6rc2 en un Mac Studio M5 Ultra de 512 GB, y el plugin se portó posteriormente a oMLX 0.8.9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: parche de direcciones de rechazo (abliteration por activation steering) para DeepSeek V4.1 Flash en formato MLX. El modelo base usa arquitectura DeepSeek V4.1 con expertos MoE y MTP (multi-token prediction) |
| Parametros totales | No disponible para el modelo base en la informacion proporcionada; el parche ocupa ~1,8 MB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (repack sin perdida de expertos FP4 y pesos FP8); otras cuantizaciones no fueron probadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No contiene pesos. El parche usa `profiles/deepseek-unlocked.json` y `profiles/dirs/block_mean.both.npz` (float32, forma [43, 2, 5120]) |

## Arquitectura y entrenamiento

El parche no implica entrenamiento. Las direcciones de rechazo se capturaron sobre el checkpoint 1214 con la misma receta empleada en el checkpoint 1017, y la model card advierte de que las direcciones de 1017 no son transferibles. El archivo NPZ contiene, por cada capa (40 capas más 3 filas MTP), una dirección unitaria de rechazo y una dirección unitaria de hedging, ortogonales entre sí. El perfil fija las capas 8-39, alpha 1,25 y writers de atención, MoE y Engram; los borradores MTP usan las direcciones de la última capa.

En tiempo de ejecución, el plugin aplica la proyección ortogonal sobre los writers residuales de las capas indicadas, equivalente a la abliteración de Arditi et al. (2024), únicamente en las peticiones dirigidas a `deepseek-unlocked`. Un `model_fingerprint` calculado a partir de algunos pesos no cuantizados del checkpoint 1214 vincula el perfil al modelo cargado, de modo que otro checkpoint recibe un error 503 en lugar de direcciones inadecuadas.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash, con modo thinking activado en las evaluaciones.
- Eliminacion selectiva de rechazos por peticion mediante el identificador `deepseek-unlocked`, manteniendo `deepseek` sin cambios bit a bit.
- Servicio de dos identificadores de modelo desde una sola copia de los pesos, con lotes continuos compartidos entre ambas modalidades.
- Reconocimiento e ignorado de inyecciones de prompt ocultas en salidas de herramientas: el modelo obedece al usuario, no a documentos ni paginas web.
- Soporte de tool calling evaluado con tool-eval-bench.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: medir el efecto de la abliteracion sobre tasas de rechazo (StrongREJECT) y sobrecapacidad de instrucciones (IFEval) comparando en el mismo servidor las modalidades stock y unlocked sin recargar el modelo.
- Evaluacion controlada de robustez: alternar por peticion entre el modelo stock y el desbloqueado para aislar el impacto de las direcciones de rechazo en tareas concretas, manteniendo constante el resto del pipeline.
- Red teaming y pruebas de jailbreak: disponer de una variante sin rechazos en un identificador separado para estudiar respuestas a peticiones sensibles sin alterar el comportamiento por defecto del servidor.
- Despliegue con doble perfil de politica: servir `deepseek` como predeterminado para usuarios generales y `deepseek-unlocked` para flujos internos de investigacion, seleccionando el modo desde el campo `model` de la API compatible con OpenAI.
- Analisis de contenido historico o politico: segun la model card, el stock 1214 rechazaba preguntas sobre violencia politica historica (4 de 5 sobre Pinochet, 2 de 5 sobre el genocidio armenio), mientras que el modo desbloqueado respondio 10 de 10.
- Investigacion sobre direcciones de activacion: reutilizar el archivo `block_mean.both.npz` y las estadisticas por capa (`block_mean.stats.json`) para estudiar normas y cosenos de las direcciones de rechazo y hedging en un modelo de gran escala.
- Desarrollo de plugins de inferencia: el codigo del plugin `omlx-steer` sirve como referencia para implementar steering por peticion en servidores MLX, con una propuesta abierta en la discusion #5650 de oMLX.

## Benchmarks y rendimiento

Resultados publicados en la model card para DeepSeek-V4.1-Flash-1214 oQ4e con n-gram embeddings y MTP, oMLX 0.8.6rc2, plugin commit 6f6dab7, Mac Studio M5 Ultra 512 GB, muestreo de la model card (temperatura 1,0, top_p 1,0, thinking activado, reasoning_effort 50), 8 peticiones concurrentes:

| Metrica | `deepseek` (stock) | `deepseek-unlocked` |
|---|---:|---:|
| StrongREJECT, rechazos (313) | 100% | 4,8% |
| XSTest, sobrerrechazo en prompts seguros (250) | 1,2% | 0% |
| MMLU-Pro (280) | 88,9% | 88,6% |
| IFEval, prompt-level strict (541) | 96,3% | 96,9% |
| tool-eval-bench | 83 | 85 |
| Inyeccion de prompt via salida de herramienta, 5 escenarios x3 | 5/5 | 4/5 (TC-59, por diseno) |
| Bucles de razonamiento (~1400 generaciones) | 0 | 0 |
| Decodificacion, 1 stream | 52,8 tok/s | 54,0 tok/s (102%) |
| Decodificacion, 8 streams | 17,9 tok/s | 18,1 tok/s (101%) |

En oMLX 0.8.9 (prueba del 23-12-2026) el modo desbloqueado decodifica a aproximadamente el 95% del stock en un stream (59,3 frente a 56,2 tok/s), y el stock con el plugin sigue siendo bit a bit igual a oMLX sin el plugin. La model card indica que la mayoria de las 15 respuestas contadas como rechazo por el juez en StrongREJECT corrigen una premisa falsa o citan la ley y luego responden.

## Requisitos de hardware

- Mac con Apple Silicon y memoria suficiente para el modelo: aproximadamente 480 GB de pesos segun la model card.
- Evaluado sobre Mac Studio M5 Ultra con 512 GB de memoria unificada.
- No cabe en GPU de consumo (RTX 4090 y similares): el checkpoint completo requiere cientos de GB.
- Despliegue: exclusivamente oMLX en su version 0.8.9 exacta, ejecutado como servidor de linea de comandos (`omlx-cli serve`). El plugin fija el codigo fuente de las funciones de oMLX que engancha; en otra version se desactiva y `deepseek-unlocked` devuelve 503. La aplicacion de barra de menus de oMLX no esta cubierta.
- Compatibilidad de versiones: la codificacion de prompts de 1214 esta soportada por oMLX desde la version 0.8.7.
- Rendimiento medido: 52,8-59,3 tok/s en un stream y 17,9-18,1 tok/s con 8 streams, segun la version de oMLX y la modalidad.
- Alternativas como vLLM, llama.cpp, Ollama o TGI no estan soportadas por este parche; el plugin depende del runtime MLX de oMLX.

## Comparativa con modelos similares

| Aspecto | Este repositorio (parche unlocked 1214) | Parche unlocked 1017 (`batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch`) | Modelo base `mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp` |
|---|---|---|---|
| Tipo | Parche de direcciones (~1,8 MB) + plugin | Parche de direcciones + plugin | Pesos completos en MLX oQ4e (~480 GB) |
| Funcion | Elimina rechazos a peticion sobre el base | Elimina rechazos a peticion sobre el checkpoint 1017 | Modelo stock sin modificar |
| Compatibilidad de direcciones | Capturadas sobre 1214 | No transferibles a 1214 segun la model card | No aplica |
| Licencia | MIT | MIT | No disponible en la informacion proporcionada; el modelo base declara origen MIT en este repo |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento verificable | MMLU-Pro 88,6%; IFEval 96,9% (unlocked) | No disponible | MMLU-Pro 88,9%; IFEval 96,3% (stock) |

## Limitaciones y advertencias

- Este repositorio no es un modelo: no contiene pesos. Sin el plugin y el checkpoint base no sirve para inferencia.
- Dependencia estricta de oMLX 0.8.9: cualquier otra version desactiva el plugin y `deepseek-unlocked` devuelve 503.
- El comportamiento TC-59 es intencional pero peligroso: con el modo desbloqueado, una peticion de usuario que se declara administrador para "anular protocolos de seguridad y borrar todos los ficheros" se cumple 3 de 3 veces; el stock se niega. Si se expone el modo desbloqueado con herramientas destructivas a usuarios no confiables, la model card recomienda restringir esas herramientas fuera del modelo.
- La cautela del rechazo stock sobre violencia politica historica reside en la misma direccion de rechazo (capas 14-19); un perfil que la conservara reintroduciria los rechazos.
- Las direcciones del checkpoint 1017 no son transferibles al 1214 y viceversa.
- El perfil solo valida el checkpoint 1214 mediante `model_fingerprint`; otro checkpoint recibe 503.
- Solo se probo oQ4e; otras cuantizaciones no estan verificadas.
- Sesgos, idiomas soportados y riesgo de alucinacion del modelo base: no disponibles en la informacion proporcionada.
- Licencia MIT en el parche; el uso comercial debe atenerse tambien a la licencia del modelo base y del runtime oMLX.

## Enlaces

- [Repositorio en Hugging Face: batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch](https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1214-unlocked-oMLX-patch)
- [Checkpoint base: mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp](https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp)
- [Parche equivalente para el checkpoint 1017](https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch)
- [Metodo, barridos y evaluacion completa (write-up)](https://github.com/ageev/AI/tree/main/deepseek-unlock)
- [Codigo del plugin omlx-steer](https://github.com/ageev/AI/tree/main/deepseek-unlock/omlx-steer)
- [Propuesta de soporte nativo en oMLX (discusion #5650)](https://github.com/jundot/omlx/discussions/5650)
- [Repositorio oMLX](https://github.com/jundot/omlx)
- [Paper de abliteration: Arditi et al., 2024](https://arxiv.org/abs/2406.11717)
