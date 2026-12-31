# litert-community/Ornith-1.5-122B

## Resumen
Ornith-1.5-122B es un modelo de lenguaje de arquitectura MoE desarrollado por Ornith AI (Ornith Team) y orientado a tareas de programacion y agentes. La version que nos ocupa es una conversion cuantizada del modelo original (`ornith-ai/Ornith-1.5-122B`) realizada por la comunidad `litert-community` para ejecutarse en la GPU de un Mac Apple Silicon mediante LiteRT-LM, la herramienta de Google AI Edge.

El modelo resuelve la necesidad de ejecutar localmente un modelo de 122B parametros en un equipos con un Apple M4 Max con 128 GB de memoria unificada, un escenario habitualmente reservado a GPUs de datacenter. Con el fichero int4 "rapido" consigue 64,06 tokens/s de generacion y 502,4 tokens/s de procesamiento de prompt.

Su relevancia radica en que ofrece una alternativa local con formato `.litertlm` y cuantizacion int4, con licencia MIT, pensada para programacion asistida y flujos de agentes en un portatil o compacto Apple Silicon de gama alta, sin requisitos de servidor o contenedor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer (detalle del paper del modelo base no disponible) |
| Parametros totales | 122B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto; configurable a 16.384 con `--max-num-tokens 16384` |
| Tipos de cuantizacion | int4 (pesos), con dos variantes: `int4_gpu_v0210_r2` y `mixed_int4_gpu_composite_v0210` |
| Idiomas soportados | no disponible (el repo solo se etiqueta con ingles en el ejemplo de prompt) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM), 62,1 GB (rapido) y 68,0 GB (mas fiel) |

## Arquitectura y entrenamiento
Se trata de una arquitectura MoE (Mixture of Experts) con 122B parametros totales segun la nomenclatura del modelo. El modelo base es `ornith-ai/Ornith-1.5-122B`, cuyo detalle sobre datos de entrenamiento (tokens, composicion del dataset, si hubo RLHF/DPO) no esta disponible en la informacion proporcionada. El repo `litert-community` es una cuantizacion oficial para el runtime LiteRT-LM, con dos ficheros que priorizan la velocidad o la fidelidad respecto a los pesos originales.

La innovacion tecnica destacable es la cuantizacion int4 (con una variante "mixed int4" en composite) ejecutada sobre el backend GPU de LiteRT-LM 0.21.0, que permite que un modelo de 122B quepa en aproximadamente 66 GB de memoria unificada y corra a decenas de tokens por segundo en un Apple M4 Max. Los pesos cuantizados conservan, segun la card, un 96,4 % (variante rapida) o un 95,4 % (variante fiel) de coincidencia en la "primera eleccion" del token mas probable comparado con los pesos originales evaluados sobre 7.876 posiciones en 37 textos.

## Capacidades
- Generacion de texto en un modelo de solo texto (no procesa imagenes ni audio).
- Modo de razonamiento con "etiquetas think" (se muestra el pensamiento antes de la respuesta, desactivable con `--thinking=false`).
- Programacion y codigo (tags `code` en el repo; evaluacion parcial con HumanEval detallada mas abajo).
- Razonamiento matematico basico (400 sumas cortas, 395/400 correctas en modo sin razonamiento).
- Soporte de conversaciones multi-turno y uso de herramientas/tool calling (se realizo una prueba con una pregunta que requiere herramienta y 10 preguntas sobre textos largos, todas correctas).
- Capacidad de contexto: 4.096 tokens por defecto, ampliable a 16.384 en configuracion.
- Idiomas: no disponible; la card no documenta cobertura multilingue.

## Casos de uso
- **Programacion asistida en local para desarrolladores en Mac:** el modelo puede ejecutarse con `litert-lm run` desde linea de comandos y generar codigo (funcones, tests, snippets) sin recurrir a la nube. La cuantizacion int4 y la velocidad de 64 tokens/s en M4 Max lo hacen viable para autocompletado y generacion de codigo interactiva.
- **Agentes de codigo de un solo paso en un portatil de gama alta:** con tool calling verificado y modo think, el modelo puede orquestar acciones de un agente en una sesion de terminal, con 4.096-16.384 tokens de presupuesto por conversacion.
- **Revision y analisis de textos largos:** la prueba con 10 preguntas sobre textos de entre 1.476 y 10.105 tokens fue correcta en todos los casos (modo sin think), lo que lo hace util para lectura asistida de documentacion o informes en local.
- **Pipelines de razonamiento matematico y aritmetico:** util para tareas sencillas de calculo, con 98,75 % de acierto en las 400 sumas cortas documentadas.
- **Chat privado offline con razonamiento opcional:** la ejecucion local y el control del modo think permiten mantener conversaciones privadas sin enviar datos fuera del equipo, algo relevante para entornos sensibles o sin conexion.
- **Prototipado de modelos MoE en LiteRT-LM:** al ser un formato `.litertlm` del ecosistema Google AI Edge, es util para desarrolladores que integran LiteRT-LM en aplicaciones o plataformas y quieren un modelo de referencia de gran tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card si incluye evaluaciones internas no estandarizadas, que se resumen aqui:

| Evaluacion | Resultado | Configuracion |
|---|---|---|
| 12 preguntas cortas con respuesta unica, repetidas 3 veces | 36/36 correctas | M4 Max, LiteRT-LM 0.21.0, 2026-12-31 |
| Chat de 3 turnos + pregunta que requiere herramienta + 10 preguntas sobre textos de 1.476-10.105 tokens | todo correcto | mismo equipo, think off |
| 400 sumas cortas | 395/400 correctas | mismo equipo, think off |
| HumanEval (tareas pares, 82 total) | 71 de 77 programas pasaron | 2026-12-30, think off, one try |
| Coincidencia "primera eleccion" vs originales (int4 rapido) | 96,4 % sobre 7.876 posiciones / 37 textos | calculo sobre pesos |
| Coincidencia "primera eleccion" vs originales (int4 fiel) | 95,4 % (calculo antiguo con 17 textos) | calculo sobre pesos |
| Velocidad int4 rapido (prompt 1.024, respuesta 256, contexto 2.048) | 64,06 tokens/s generacion / 502,4 tokens/s prompt | M4 Max 40 cores GPU, 128 GB |
| Velocidad int4 composite (mas fiel) | 39,93 tokens/s generacion / 537,9 tokens/s prompt | mismo equipo |

No se dispone de resultados comparativos estandarizados (MMLU, GSM8K, etc.) ni frente a otros modelos.

## Requisitos de hardware
- **VRAM/memoria:** el modelo ocupa aproximadamente 66 GB de memoria en el mejor de los casos segun la card; el sistema debe tener 128 GB de memoria unificada (Apple Silicon).
- **GPU recomendadas:** Apple M4 Max (40 cores GPU) como plataforma probada. No se documentan otras GPUs (NVIDIA/AMD) ni backends CUDA o ROCm.
- **¿Cabe en GPU consumer?** No en GPUs de consumo tipo RTX 4090 (24 GB); requiere un Mac con Apple Silicon de 128 GB. No cabe en moviles ni en telefonos.
- **Disco:** 124 GB para el fichero rapido y 134 GB para el fiel; la primera ejecucion escribe 61,7 GB adicionales de cache. La descarga del fichero rapido es de 62,1 GB.
- **Opciones de despliegue:** LiteRT-LM 0.21.0 (CLI con `uvx --from litert-lm==0.21.0 litert-lm run` o `pip install litert-lm==0.21.0` para Python 3.11+). Backends documentados: `--backend=gpu`; `--backend=cpu` no esta verificado en estos ficheros. Despliegue de servidor (`litert-lm serve`) no verificado.
- **Latencia y throughput:** 54-64 tokens/s de generacion en M4 Max; 502 y 537,9 tokens/s de prompt para las variantes rapida y fiel respectivamente. Tiempos de arranque: 84 s en primera ejecucion con el fichero en SSD externo y 4 s en una segunda ejecucion inmediata.
- **Ajustes recomendados:** `--top-k 20` obligatorio (si se pasa `--temperature`, `--top-p` o `--seed` sin `--top-k`, el sampler toma siempre el token mas probable); combinacion recomendada para codigo preciso `--temperature 0.6 --top-k 20`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B LiteRT-LM (este repo) | 122B MoE | 4.096 (ampliable a 16.384) | 64,06 tok/s en M4 Max; 96,4 % fidelidad frente a pesos originales | MIT | Hugging Face, LiteRT-LM 0.21.0 |
| ornith-ai/Ornith-1.5-122B (original) | 122B MoE | no disponible | referencia de calidad (pesos originales) | no disponible | Hugging Face |
| Qwen3.5-122B-A10B LiteRT-LM | 122B | no disponible | no disponible en detalle | no disponible | Hugging Face (litert-community) |
| Ornith-1.5-122B int4 para MLX (mencionado en la card, pesos redondeados por los autores) | 122B | no disponible | 96,2 % de coincidencia "primera eleccion" | no disponible | no disponible |

El mismo repo `litert-community` publica `Qwen3.5-122B-A10B` en formato `.litertlm`, lo que configura la comparativa natural en el ecosistema LiteRT-LM. No se ha encontrado informacion de benchmarks estandarizados para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias
- **Solo texto:** el modelo no procesa imagenes, audio ni otras modalidades.
- **Contexto predeterminado bajo (4.096 tokens):** las conversaciones largas o programas extendidos pueden cortarse a mitad de respuesta sin error. Para charlas largas o programacion compleja, usar `--max-num-tokens 16384` desde el inicio (lo que anade otros 61,7 GB de cache en la primera ejecucion).
- **Cuantizacion int4:** es una conversion con perdida (96,2-96,4 % de fidelidad respecto a los originales en la metrica de coincidencia del token mas probable). El modelo puede divergir del original en el 3,6-4,6 % de posiciones evaluadas; la variante "closer" mejora la fidelidad a costa de velocidad (39,93 vs 64,06 tok/s).
- **Dependencias de comportamiento del runtime:** sin `--top-k` el sampling degenera en decoding determinista; `clone()` en Python comparte estado entre conversaciones (issue conocida); el token `<|endoftext|>` dentro de un prompt se interpreta como padding.
- **Llamada a herramientas:** verificada mediante una prueba manual descrita en la card, pero no se documenta soporte formal de function calling con JSON schema.
- **No verificado:** otras plataformas ademas de M4 Max/macOS 27/LiteRT-LM 0.21.0, `--backend=cpu`, `litert-lm serve`, uso conjunto con otra aplicacion en GPU, descarga via `uvx` en Mac.
- **Sesgos:** no disponibles en la informacion proporcionada. No hay informacion sobre datos de entrenamiento, composicion del dataset ni eticas.
- **Alucinacion:** no se publican tasas de alucinacion; las pruebas documentadas son puntuales y no cubren dominios abiertos.
- **Licencia:** MIT, por lo que el uso comercial esta permitido, pero el modelo base podria tener sus propios terminos (no disponibles en este repo; conviene revisar el repo `ornith-ai/Ornith-1.5-122B`).
- **Hardware:** requiere 128 GB de memoria unificada y 60-130 GB de disco; no cabe en GPU de consumo tipica ni en moviles.
- **Idiomas:** no documentados; el ejemplo de prompt esta en ingles.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/litert-community/Ornith-1.5-122B
- Repo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Repo hermano (comparativa LiteRT-LM): https://huggingface.co/litert-community/Qwen3.5-122B-A10B
- HumanEval: https://github.com/openai/human-eval
- Issue conocido de `clone()`: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Gestor `uv`: https://github.com/astral-sh/uv
- Fichero de detalles: `DETAILS.md` (referenciado en la model card) en el propio repo de Hugging Face
