# flintglass/PrismCode-27B-v2-GGUF

## Resumen

PrismCode-27B-v2 es un modelo de lenguaje especializado en generación de código desarrollado por flintglass, distribuido bajo licencia Apache 2.0. Esta ficha corresponde a la versión GGUF del modelo, publicada por el mismo autor para facilitar su despliegue en entornos de inferencia local mediante llama.cpp y Ollama. El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones), según los datos de safetensors, y está construido sobre la familia Qwen3, tal como indican las etiquetas del repositorio.

El modelo se posiciona como el buque insignia de código de la "Flintglass Stack", con resultados declarados de 90,85% en EvalPlus HumanEval+ y 88,04% en el benchmark out-of-distribution PrismCode-Hard. La versión GGUF ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q6_K) que permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM o en equipos Apple Silicon.

La relevancia de esta ficha radica en que permite evaluar rápidamente un modelo de código de tamano medio con licencia permisiva y pesos cuantizados listos para producción local. No obstante, la información publicada es limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni la longitud de contexto oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican familia Qwen3) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (~16 GB), Q5_K_M (~19 GB), Q6_K (~21 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 59,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo en la información disponible. Las etiquetas del repositorio lo asocian a la familia Qwen3, lo que sugiere una arquitectura transformer decoder-only, pero no se confirma el tipo exacto (densa o MoE), el número de capas, la dimensión de los embeddings ni el mecanismo de atención empleado.

Tampoco se dispone de datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La model card únicamente menciona que las cuantizaciones han sido verificadas con `llama-cli` y que el modelo base es `flintglass/PrismCode-27B-v2`. La única innovación destacable documentada es el rendimiento declarado en el benchmark OOD PrismCode-Hard, con una mejora de 8,69 puntos usando un 26% menos de tokens, lo que sugiere cierta eficiencia en la generación.

## Capacidades

- Generación de código: especializado en programación, con etiquetas que destacan Python y capacidades de coding en general.
- Razonamiento y resolución de problemas de programación: los benchmarks declarados (HumanEval+, PrismCode-Hard) evalúan la corrección funcional del código generado.
- Conversación multi-turno: la etiqueta `conversational` indica soporte para diálogo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles con OpenAI.
- Despliegue local: compatible con llama.cpp y Ollama mediante formato GGUF.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo con 24 GB de VRAM usando la cuantización Q4_K_M, ofreciendo generación de código sin depender de servicios en la nube y con licencia Apache 2.0 para uso comercial.
- Generación de tests unitarios: dado su rendimiento declarado en HumanEval+, es adecuado para generar funciones y casos de prueba en Python dentro de pipelines de CI/CD, reduciendo el trabajo manual de cobertura.
- Autocompletado de código en editores: la cuantización Q4_K_M (~16 GB) permite servir el modelo con `llama-server` en una GPU de consumo y conectarlo a extensiones de editor mediante una API compatible con OpenAI.
- Refactorización asistida: con 27,3 B de parámetros y capacidad conversacional, puede gestionar instrucciones de refactorización sobre fragmentos de código, explicando cambios y manteniendo coherencia entre turnos.
- Migración de código entre versiones o frameworks: el modelo puede recibir un fragmento y una instrucción de transformación, aprovechando su entrenamiento orientado a código para reescribir APIs obsoletas.
- Educación y revisión de código: puede usarse como revisor automático que detecta errores lógicos o malas prácticas en fragmentos enviados por estudiantes o desarrolladores junior, con la ventaja de ejecutarse en infraestructura propia.
- Prototipado de herramientas internas: al ser Apache 2.0 y compatible con endpoints, un equipo puede integrarlo en un servicio interno de generación de código sin restricciones de licencia ni coste por token.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y no incluyen tablas comparativas con otros modelos:

| Benchmark | Resultado declarado | Nota |
|---|---|---|
| EvalPlus HumanEval+ | 90,85% | +1,83 puntos respecto a la versión anterior |
| PrismCode-Hard (OOD) | 88,04% | +8,69 puntos con un 26% menos de tokens |

No se han publicado resultados de MMLU, GSM8K, MBPP ni otros benchmarks en la información disponible. Los datos de HumanEval+ y PrismCode-Hard no han sido verificados de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~16 GB, Q5_K_M ~19 GB, Q6_K ~21 GB, según los tamanos de archivo indicados por el autor.
- GPU recomendadas: el autor indica que Q4_K_M funciona en 24 GB de VRAM (por ejemplo, RTX 4090, RTX 3090) y en Apple Silicon; Q5_K_M para 24–32 GB; Q6_K para estaciones de 32 GB o más.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB de VRAM usando Q4_K_M o Q5_K_M; Q6_K requiere 32 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF. El ejemplo oficial usa `llama-server -hf flintglass/PrismCode-27B-v2-GGUF:Q4_K_M --port 8080 --ctx-size 16384 --jinja`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks verificados ni de especificaciones completas de modelos comparables en la información proporcionada. La comparativa se limita a lo que se puede inferir de las etiquetas y del repositorio:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-27B-v2 (GGUF) | ~27,3 B | no disponible | Apache 2.0 | GGUF | Especializado en código, familia Qwen3 |
| Qwen3 (modelos de la familia) | no disponible | no disponible | no disponible | no disponible | Etiqueta de referencia del autor; sin datos concretos |
| Alternativas de código de tamano similar | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información disponible |

No se han podido comparar parámetros, contexto ni rendimiento con alternativas concretas porque la información proporcionada no incluye esos datos.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés (`en`); su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto oficial; el ejemplo de despliegue usa 16384 tokens, pero no se confirma que sea el máximo soportado.
- Sesgos: no se ha publicado información sobre sesgos conocidos ni sobre el proceso de alineación del modelo.
- Alucinación: como todo modelo generativo de código, puede producir APIs inexistentes, imports incorrectos o código que compila pero no cumple la especificación; se recomienda validación con tests.
- Verificación de benchmarks: los resultados de HumanEval+ y PrismCode-Hard son declaraciones del autor y no han sido contrastados de forma independiente en esta ficha.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `flintglass/PrismCode-27B-v2` y de la familia Qwen3 subyacente antes de producción.
- Madurez del repositorio: el repositorio GGUF registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Cuantización: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la precisión respecto al modelo en safetensors; para tareas sensibles se recomienda Q6_K o el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-27B-v2
- llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
