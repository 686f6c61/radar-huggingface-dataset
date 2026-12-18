# AaronsTrust/DAI-70B-v1

## Resumen

DAI-70B-v1 es un modelo de generacion de texto de la clase 70B desarrollado por DAMNIT AI LLC (bajo el usuario de Hugging Face AaronsTrust). Se presenta como un modelo "local" y "offline" (etiquetas zero-egress y local-llm), orientado a ejecucion sin dependencia de servicios externos de IA. El modelo esta etiquetado unicamente para ingles y su pipeline es text-generation.

La relevancia de esta ficha es limitada por la escasez de informacion tecnica publicada: la model card no detalla arquitectura, numero exacto de parametros, longitud de contexto, esquema de cuantizacion ni datos de entrenamiento. Ademas, los pesos no se alojan en el repositorio de Hugging Face; solo se publica la model card y un recibo de evaluacion (receipt). El modelo declara una puntuacion de 976/1000 (97,6%) en una prueba interna denominada "held-out answer gate, terse" con 1.000 filas, pero no se aportan detalles del conjunto de evaluacion ni comparaciones con benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | clase 70B (cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | damnit-commercial-1.0 (licencia propia; pesos distribuidos por DAMNIT AI LLC) |
| Formato de pesos | no disponible (los pesos no se alojan en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de transformer, uso de MoE, atencion lineal u otras variantes). La model card solo indica que los modelos DAI se construyen internamente por DAMNIT AI LLC sobre "DAI kernels" propios y que no se emplea ningun servicio externo de IA ni coste por token durante la construccion, entrenamiento o prueba del modelo.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica evidencia de evaluacion es un recibo (`receipts/record_dai70b_gate.json`) con los campos grounding 97,6%, obedience 100%, tiempo de ejecucion de 18.056,2 segundos y fecha de finalizacion 2026-12-15T09:00:59+00:00, que incluye respuestas de muestra de la ejecucion.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Ejecucion local y offline, segun las etiquetas zero-egress y local-llm.
- Evaluacion declarada de "obedience" (100%) y "grounding" (97,6%) en una prueba interna de 1.000 filas con salida JSON schema al 100%.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en entornos sin conectividad: el modelo esta etiquetado como offline y zero-egress, por lo que encaja en escenarios donde no se permite trafico saliente hacia APIs externas (por ejemplo, entornos air-gapped o con requisitos de soberania de datos).
- Generacion de texto en ingles con salida estructurada: el recibo declara un 100% de cumplimiento de JSON schema en la prueba interna, lo que sugiere uso en pipelines que requieren respuestas en formato JSON validado.
- Procesamiento por lotes en infraestructura propia: al no depender de servicios externos ni de coste por token, puede emplearse en tareas de generacion masiva ejecutadas en hardware controlado por la organizacion.
- Evaluacion interna con trazabilidad: el repositorio publica un recibo con campos verificables (grounding, obedience, tiempo de ejecucion), util para auditorias internas de calidad antes de adoptar el modelo.
- Prototipado de asistentes en ingles: para pruebas de concepto que requieran un modelo de clase 70B ejecutado en local, siempre que se obtengan los pesos bajo la licencia comercial del proveedor.
- Integracion en flujos con requisitos de confidencialidad: al no enviar datos a terceros, puede considerarse en casos donde el texto procesado no puede salir de la infraestructura propia.

## Benchmarks y rendimiento

La unica metrica publicada es la del recibo interno del autor:

| Suite | Filas | Puntuacion | JSON schema | Recibo |
|---|---|---|---|---|
| Held-out answer gate, terse | 1.000 | 976/1000 (97,6%) | 100% | `receipts/record_dai70b_gate.json` |

Campos del recibo: grounding 97,6%, obedience 100%, tiempo de ejecucion 18.056,2 s, finalizado 2026-12-15T09:00:59+00:00.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Para un modelo de clase 70B, las estimaciones habituales rondarian decenas de GB en funcion de la cuantizacion, pero el autor no publica datos al respecto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se indica formato de pesos ni runtime soportado.
- Latencia y throughput: no disponible. El recibo menciona un tiempo de ejecucion de 18.056,2 s para 1.000 filas, pero sin detallar el hardware empleado.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: el autor no publica arquitectura, contexto, benchmarks estandar ni formato de pesos. A modo orientativo, se comparan caracteristicas declaradas frente a modelos abiertos de clase 70B ampliamente conocidos:

| Modelo | Parametros | Contexto | Licencia | Pesos en HF |
|---|---|---|---|---|
| DAI-70B-v1 | clase 70B (exacto no disponible) | no disponible | damnit-commercial-1.0 | No (solo model card y recibo) |
| Llama 3.1 70B | 70B | 128K | Llama 3.1 Community License | Si |
| Qwen2.5 72B | 72B | 128K | Apache 2.0 (segun variante) | Si |
| Mistral Large 2 | 123B | 128K | Mistral Research License / comercial | No (pesos no abiertos) |

La comparativa se limita a parametros y disponibilidad; no hay datos de rendimiento comparables para DAI-70B-v1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; el recibo declara grounding del 97,6% en una prueba interna, pero sin metodologia publica que permita verificarlo.
- Limitacion de idioma: solo se declara soporte de ingles.
- Restricciones de licencia: licencia propia damnit-commercial-1.0; los pesos se distribuyen por DAMNIT AI LLC y no estan alojados en Hugging Face. Es necesario revisar los terminos en https://damnit-ai.com antes de cualquier uso comercial.
- Ausencia de pesos publicos en el repositorio: no es posible descargar ni verificar el modelo directamente desde Hugging Face.
- Falta de transparencia tecnica: no se publican arquitectura, contexto, cuantizaciones, datos de entrenamiento ni benchmarks estandar, lo que dificulta la evaluacion independiente.
- Fecha de creacion del repositorio: 2026-12-18, con 0 descargas y 0 likes en el momento de la consulta.
- El recibo de evaluacion es generado por el propio autor; no se indica verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaronsTrust/DAI-70B-v1
- Todos los modelos DAI: https://huggingface.co/AaronsTrust
- Sitio, precios y licencia: https://damnit-ai.com
- Recibos publicos y verificador: https://github.com/Aaronstrust/dai-benchmarks
