# flintglass/PrismRegex-27B-GGUF

## Resumen

PrismRegex-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo PrismRegex-27B, desarrollado por Flintglass Labs a partir de Qwen/Qwen3.8-27B. Su proposito especifico es la sintesis local de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service), es decir, patrones que no sufren retroceso catastrofico ante entradas adversarias. Esta orientado a su uso en llama.cpp, Ollama y agentes de IDE.

El modelo parte de una base de 27.320.697.856 parametros y se ha ajustado mediante LoRA sobre un corpus propio denominado PrismRegex-Hard-Corpus. La model card reporta mejoras sustanciales frente a la base sin ajustar en tareas de generacion de regex seguras (74,00% de Pass@1 seguro frente a 59,40% de la base). Al estar distribuido en GGUF, permite ejecucion local en hardware de consumo con cuantizaciones de 4 a 6 bits.

Su relevancia actual radica en cubrir una tarea muy concreta y sensible en produccion (evitar vulnerabilidades ReDoS en validacion de entradas) con un modelo ejecutable en local, sin depender de API externas, y con licencia Apache-2.0 que facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16/LoRA) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base; unicamente indica que PrismRegex-27B deriva de Qwen/Qwen3.8-27B mediante un ajuste LoRA. El modelo fue entrenado o ajustado sobre el dataset flintglass/PrismRegex-Hard-Corpus, orientado a tareas de generacion de expresiones regulares seguras frente a ReDoS. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las cuantizaciones GGUF se han generado a partir del modelo BF16 fusionado con LoRA. Segun la model card, las metricas de evaluacion se midieron sobre el modelo BF16/LoRA fusionado, mientras que las cuantizaciones GGUF solo se sometieron a pruebas de humo con llama-cli. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a sintesis de expresiones regulares.
- Generacion de regex seguras frente a ReDoS (etiqueta redos-safe).
- Evaluacion y ajuste de patrones para evitar retroceso catastrofico.
- Generacion conversacional (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte multilingue: solo ingles (en).
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Validacion de formularios en backend: el modelo genera patrones regex seguros para validar correos, telefonos o identificadores sin riesgo de ReDoS, integrándose en servicios de autenticacion o registro.
- Agentes de IDE: integrado en asistentes de programacion que sugieren regex dentro del editor, aprovechando su ejecucion local via llama.cpp u Ollama para evitar enviar codigo a la nube.
- Pipelines de CI/CD: revision automatica de expresiones regulares en pull requests para detectar y sustituir patrones vulnerables antes de desplegar.
- Herramientas de parsing de logs: generacion de regex para extraer campos de lineas de log con garantias de seguridad frente a entradas maliciosas.
- Sanitizacion de entradas en APIs publicas: creacion de filtros regex para endpoints expuestos, donde un patron catastrofico podria tumbar el servicio.
- Formacion y auditoria de seguridad: generacion de ejemplos de regex seguras e inseguras para entrenar a equipos en deteccion de ReDoS.
- Procesamiento de texto en local con Ollama: despliegue en estaciones de trabajo sin GPU dedicada usando cuantizaciones Q4_K_M o Q5_K_M.

## Benchmarks y rendimiento

Datos publicados en la model card (PrismRegex-Hard, n = 500 tareas / 6.000 cadenas de prueba, evaluacion en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismRegex-27B (BF16) | 74,00% (+14,60 pts) | 80,80% | 96,20% | 47,6 (+3,5%) |
| Qwen/Qwen3.8-27B (base sin ajustar) | 59,40% | 65,40% | 95,20% | 46,0 |

Nota: las metricas corresponden al modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli y no tienen cifras de benchmark propias publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M ~15,84 GB, Q5_K_M ~18,29 GB, Q6_K ~20,89 GB (tamanos de archivo indicados en la model card; el consumo real en VRAM es algo superior por el contexto y buffers).
- GPU recomendadas: no especificadas en la informacion; por tamano, encajan GPU con 24 GB o mas (RTX 4090, RTX 3090, A6000) para Q4_K_M y Q5_K_M; Q6_K requiere margen adicional.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB no cabe en VRAM completa y requeriria offload a CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (All-12 Safe Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRegex-27B-GGUF | ~27,3B | no disponible | 74,00% (BF16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | 59,40% | no disponible en la informacion | Hugging Face |
| Otros modelos especializados en regex | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en otros idiomas.
- Riesgo de alucinacion en la generacion de regex: aunque la tasa de regex validas es del 96,20%, un 3,80% de salidas no son expresiones regulares validas.
- Las metricas de benchmark corresponden al modelo BF16/LoRA fusionado, no a las cuantizaciones GGUF; el rendimiento real de Q4_K_M, Q5_K_M y Q6_K puede degradarse respecto a BF16.
- No se documenta la longitud de contexto maxima, lo que limita planificar casos de uso con entradas largas.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; Apache-2.0 permite uso comercial con atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismRegex-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRegex-27B
- Dataset: flintglass/PrismRegex-Hard-Corpus (referenciado en la model card; no se proporciona URL directa)
- Qwen/Qwen3.8-27B (base original): https://huggingface.co/Qwen/Qwen3.8-27B (referenciado en la model card)
