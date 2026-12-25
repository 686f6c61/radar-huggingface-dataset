# litert-community/granite-4.0-h-1b

## Resumen

`litert-community/granite-4.0-h-1b` es la conversion al formato LiteRT-LM (`.litertlm`) del modelo `ibm-granite/granite-4.0-h-1b` de IBM, preparada por la comunidad LiteRT para inferencia en dispositivo (on-device) y entornos edge sobre el runtime LiteRT-LM de Google. Se publica un unico fichero cuantizado en int8 de 1,68 GB, frente a un repositorio de 8,4 GB con los artefactos asociados.

La relevancia tecnica del modelo reside en su arquitectura hibrida: 36 capas Mamba2 (selective scan) intercaladas con 4 capas de atencion con grouped-query attention. Los bloques Mamba mantienen un estado recurrente de tamano constante (convolucion + SSM) en lugar de una cache KV creciente, de modo que el consumo de memoria es casi plano respecto a la longitud de contexto, con un presupuesto de 4096 tokens solo para las 4 capas de atencion.

Segun la model card, es el primero de los modelos Mamba2-hibridos servido por el runtime LiteRT-LM publicado y, desde la actualizacion del 13 de agosto de 2026, el primero en ejecutar su selective scan sobre GPU movil (Metal en macOS e iPhone 17 Pro, OpenCL/delegate Mali en Pixel 8a). La actualizacion supuso reescribir el scan como matmuls por lotes, con una mejora medida de aproximadamente 3,5x en decodificacion en CPU (de 11,4 a 39,2 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 36 capas Mamba2 (selective scan) + 4 capas de atencion con grouped-query attention |
| Parametros totales | Clase 1B / 1,5B (cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens para las 4 capas de atencion; el estado recurrente Mamba2 es de tamano constante |
| Tipos de cuantizacion | int8 dinamica en capas lineales y embedding (convoluciones y selective scan en float); existe export en float sin cuantizar empleado como referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `granite-4.0-h-1b_int8.litertlm` de 1,68 GB |
| Libreria / runtime | `litert-lm` (versiones probadas: 0.15.0, 0.16.1, 0.17.1, 0.18.0 y 0.19.2) |
| GPU: requisito de ejecucion | Activaciones en fp32 para el delegate GPU |
| Tarea | text-generation |
| Modelo base | ibm-granite/granite-4.0-h-1b (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura procede del modelo original de IBM, Granite 4.0-h, de tipo hibrido Mamba2 + atencion. En esta variante de 1B/1,5B hay 36 bloques Mamba2 y 4 bloques de atencion con grouped-query attention. Los bloques Mamba2 emplean un selectivo con estado recurrente por capa (convolucion + SSM) de tamano fijo, lo que sustituye la cache KV creciente por un estado acotado y mantiene la memoria practicamente constante al alargar el contexto. Solo las 4 capas de atencion conservan cache KV, con un presupuesto de 4096 tokens.

La conversion a LiteRT-LM ha requerido dos cambios tecnicos documentados. El 13 de agosto de 2026 se reconvirtio desde los mismos pesos reexpresando el selective scan como matmuls por lotes (todos los tensores con rango <= 4, sin intermedios de broadcast gigantes), lo que acelero la decodificacion en CPU aproximadamente 3,5x (de 11,4 a 39,2 tok/s) y permite que el grafo delegue por completo en la GPU. El 28 de agosto de 2026 se publico una correccion solo de metadatos: se elimino el `start_token` del fichero, que anteponia silenciosamente `<|end_of_text|>` a cada prompt; los pesos y el tokenizador no cambiaron.

La correccion numerica se verifico en tiempo de exportacion con una autocomprobacion integrada en cada export. El export en float correspondiente a este fichero coincide con el modelo PyTorch de Hugging Face a nivel de logits en una comparacion de decodificacion teacher-forced de 8 pasos: diferencia maxima por posicion `max|logit diff| <= 1,1e-4`, correlacion 1,000000, y top-1 y top-5 identicos en todas las posiciones. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en dispositivo, con un unico fichero cuantizado en int8 de 1,68 GB.
- Razonamiento aritmetico basico y resolucion de problemas sencillos: en la comprobacion de 8 preguntas responde 7/8 correctamente (falla en `17 + 25`, responde 43 en lugar de 42).
- Ejecucion en CPU y en GPU (Metal en macOS y iPhone 17 Pro; OpenCL sobre Arm Mali en Pixel 8a), con delegacion completa del grafo al delegate GPU tras la actualizacion de agosto de 2026.
- Soporte de tool calling: la model card indica un reempaquetado del 14 de octubre de 2026 que, entre otros cambios de metadatos (`llm_model_type qwen2p5`), hace que la plantilla de chat renderice resultados de herramientas. La descripcion de este apartado queda cortada en la informacion disponible, por lo que el alcance funcional del soporte de herramientas no se puede detallar.
- Conversaciones multi-turno mediante el objeto Conversation del runtime LiteRT-LM.
- Capacidades multilingues: no disponibles como dato explicito; el modelo base de IBM Granite 4.0-h a 1B/1,5B esta orientado a texto, pero la model card no enumeran idiomas.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistentes locales en movil Android: integracion del fichero `.litertlm` mediante la libreria `com.google.ai.edge.litert:litert` y el runtime LiteRT-LM, ejecutando la decodificacion completa sobre el delegate OpenCL de GPUs Mali. La memoria casi constante de los bloques Mamba2 encaja con las restricciones de RAM de un telefono.
- Aplicaciones de escritorio en macOS: ejecucion en GPU via Metal con activaciones fp32, util para asistentes offline que no pueden enviar datos a la nube; el requisito de activaciones en fp32 hay que tenerlo en cuenta en el presupuesto de memoria.
- Clasificacion y resumen de texto en dispositivo: la arquitectura hibrida mantiene el coste de memoria estable incluso con entradas largas hasta el limite de 4096 tokens de las capas de atencion, adecuado para procesar correos o notificaciones sin salida a red.
- Razonamiento aritmetico sencillo y tareas de formato: util como motor de respuesta para calculos basicos (la card reporta 7/8 en una comprobacion de 8 preguntas, con un error en `17 + 25`), aunque no es fiable para aritmetica exacta sin verificacion externa.
- Automatizacion de flujos con herramientas: la plantilla de chat renderiza resultados de herramientas desde el reempaquetado de octubre de 2026, permitiendo encadenar llamadas en un asistente local con tool calling.
- Bateria de pruebas y validacion de runtimes: el fichero incluye autocomprobacion numerica en cada export y comparaciones teacher-forced frente al modelo PyTorch, lo que lo hace util como referencia para validar portabilidades de Mamba2 a LiteRT-LM en distintos backends (CPU, Metal, OpenCL).
- Escenarios de investigacion sobre arquitecturas hibridas: permite medir el throughput de un selective scan reescrito como matmuls por lotes en hardware movil, con datos publicados de decodificacion en CPU (de 11,4 a 39,2 tok/s tras la reconversion).

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Comprobacion de sanidad (8 preguntas, CPU) | 7/8 | Reejecutada tras la correccion de metadatos del 28-08-2026, con litert-lm 0.15.0 y 0.16.0 |
| Comprobacion de sanidad (8 preguntas, GPU) | 7/8 | Mac, mismo conjunto de 8 preguntas |
| GSM8K (muestra de 50 preguntas) | Sin puntuacion publicada | Solo se indica que el fichero previo y el actual coinciden en 40 y discrepan en 10 (6 a favor del antiguo), diferencia descrita como ruido a ese tamano de muestra |
| GSM8K en iPhone | No disponible | Medido sobre el fichero previo a la correccion de metadatos; no se reejecuto |
| Comparacion teacher-forced de 8 pasos (export float vs PyTorch) | `max|logit diff| <= 1,1e-4`, correlacion 1,000000 | Top-1 y top-5 identicos en todas las posiciones |
| Decodificacion en CPU | 11,4 -> 39,2 tok/s | Mejora ~3,5x tras la reconversion del 13-08-2026, medida en la misma maquina y protocolo |

No se han publicado resultados completos de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero int8 pesa 1,68 GB; hay que sumar el estado recurrente de 36 capas Mamba2 de tamano constante, la cache KV de las 4 capas de atencion (presupuesto de 4096 tokens) y, en la ruta GPU, activaciones en fp32. No se detalla el pico de memoria exacto.
- GPU recomendadas: la card verifica ejecucion en GPU en iPhone 17 Pro (Metal), macOS (Metal) y Pixel 8a con Arm Mali via OpenCL. No se indican otras GPU.
- Caben en hardware consumer de gama movil (iPhone 17 Pro, Pixel 8a); no se documentan resultados en GPUs de escritorio dedicadas (A100, H100, RTX 4090), aunque el peso int8 de 1,68 GB es holgado para cualquier GPU con >= 4 GB.
- Opciones de despliegue: runtime LiteRT-LM (libreria `litert-lm`), con delegates CPU, Metal y OpenCL; conversiones desde PyTorch mediante `litert-torch` (antes `ai-edge-torch`). No hay indicacion de soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: decodificacion de 39,2 tok/s en CPU de Mac tras la reconversion (frente a 11,4 tok/s en la version anterior). No hay cifras de throughput en GPU publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.0-h-1b (LiteRT-LM, este) | Clase 1B/1,5B (36 Mamba2 + 4 atencion) | 4096 en capas de atencion; estado Mamba constante | `.litertlm` int8, 1,68 GB | Apache 2.0 | Hugging Face, litert-community |
| ibm-granite/granite-4.0-h-1b | Mismo modelo base | Mismo esquema (4096 en atencion) | Pesos Hugging Face (formato PyTorch) | Apache 2.0 | Hugging Face |
| Otros modelos Mamba2-hibridos en LiteRT-LM | No disponible | No disponible | No disponible | No disponible | La card indica que este es el primero de su clase servido por LiteRT-LM |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo derivado de IBM Granite con licencia Apache 2.0, no hay informacion sobre filtros ni evaluaciones de sesgo en la card.
- Riesgo de alucinacion: el modelo falla en aritmetica elemental (`17 + 25` devuelve 43 en la comprobacion de sanidad) y la card indica que en una muestra de 50 preguntas de GSM8K los ficheros previo y actual discrepan en 10 casos, por lo que la decodificacion greedy es sensible a cambios de metadatos. En produccion conviene validar la salida.
- Contexto: las 4 capas de atencion tienen un presupuesto de 4096 tokens; no hay datos de comportamiento mas alla de ese limite.
- Un Engine por conversacion: en litert-lm 0.18.0, iniciar una nueva Conversation sobre un Engine que ya ejecuto otra reutiliza los tokens compartidos del prompt y no reinicia el estado recurrente. Hay un informe abierto (issue 3165) y una correccion en el commit e1f86b05, incluida en la release v0.20.0; este modelo no se ha probado con Engine compartido en v0.20.0. La primera conversacion de cada Engine no se ve afectada.
- Tool calls: la descripcion en la model card del comportamiento de tool calls en litert-lm 0.18.0 queda cortada; no se puede concretar el grado de soporte ni sus limitaciones.
- Versionado: la correccion de metadatos del 28-08-2026 elimino un `start_token` que anteponia `<|end_of_text|>` a cada prompt; las puntuaciones medidas antes de esa fecha no se trasladan automaticamente y recomenda descargar el fichero de nuevo si se descargo antes. La reconversion del 13-08-2026 tambien recomienda re-descarga.
- GPU: la ejecucion en GPU requiere activaciones en fp32, lo que incrementa el consumo de memoria frente a la ruta CPU.
- Licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero el modelo base debe respetar su propia licencia (indicada como Apache 2.0 en la etiqueta de este repositorio).
- Idiomas: no hay lista publicada de idiomas soportados; asumir cobertura multilingue es especulativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-4.0-h-1b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue 3165 (reutilizacion de estado entre conversaciones): https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit de correccion e1f86b05: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Benchmark de runtime en Android (referenciado en la card): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
