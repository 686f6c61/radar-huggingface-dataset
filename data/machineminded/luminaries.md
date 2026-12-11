# MachineMinded/luminaries

## Resumen

luminaries es un modelo publicado en Hugging Face por el usuario MachineMinded bajo licencia Apache 2.0. El repositorio tiene un tamano de 20,4 GB, lo que sugiere pesos en precision de 16 bits para un modelo de aproximadamente 10 000 millones de parametros, aunque el autor no confirma esta cifra en ningun momento. La model card es practicamente inexistente: se limita a una linea de bienvenida al repositorio y a invitar a publicar peticiones en la pestana Community o a contactar directamente con el autor. No se documenta arquitectura, contexto, datos de entrenamiento ni capacidades.

La relevancia de esta ficha es, por tanto, limitada y fundamentalmente cautelar. Un repositorio de 20,4 GB con licencia permisiva y ocho likes puede atraer a desarrolladores que busquen un modelo abierto de gran tamano, pero la ausencia total de documentacion tecnica impide validar su calidad, su procedencia o sus condiciones reales de uso. Cualquier evaluacion seria exige descargar los pesos, inspeccionar la configuracion (`config.json`, `tokenizer_config.json`) y ejecutar pruebas propias antes de considerarlo en produccion.

El modelo se creo el 25 de septiembre de 2026 y se actualizo el 25 de octubre de 2026, sin descargas registradas hasta la fecha de consulta. No hay pipeline declarado, ni idiomas, ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el tamano del repo, 20,4 GB, es compatible con ~10 000 M en fp16, pero no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni cuantizados en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el autor no especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no menciona si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida con capas de estado o cualquier otra variante. Tampoco se documenta el tokenizador, la funcion de activacion, el esquema de atencion ni el uso de tecnicas como decodificacion especulativa o atencion lineal.

Respecto al entrenamiento, se desconoce por completo el volumen de tokens, la composicion del corpus, la existencia de fases de ajuste supervisado, RLHF o DPO, y cualquier proceso de filtrado o deduplicacion. El unico dato objetivo es el tamano del repositorio (20,4 GB) y la licencia Apache 2.0 declarada en las etiquetas y en el README. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades

- No se documenta ninguna capacidad especifica en la informacion disponible.
- No se confirma soporte de generacion de texto, razonamiento, codigo o matematicas.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingue ni se listan idiomas.
- No se confirma modo de razonamiento extendido, vision, audio ni ninguna modalidad adicional.
- La unica via de informacion ofrecida por el autor es la pestana Community del repositorio o el contacto directo.

## Casos de uso

- Evaluacion interna controlada: descargar los pesos, inspeccionar la configuracion y ejecutar una bateria propia de prompts para determinar si el modelo genera texto coherente y en que idiomas, antes de plantear cualquier uso.
- Pruebas de integracion en pipelines de inferencia: verificar si los pesos cargan correctamente en vLLM, llama.cpp o TGI y que formato tienen, como paso previo a cualquier despliegue.
- Investigacion sobre modelos no documentados: analizar el repositorio para estudiar practicas de publicacion en Hugging Face y los riesgos de distribuir pesos sin model card.
- Prototipado exploratorio en entornos aislados: usar el modelo como banco de pruebas para comparar salidas con alternativas bien documentadas, sin exponerlo a usuarios finales.
- Fine-tuning experimental: si los pesos resultan ser safetensors en fp16, podrian servir de base para ajuste con LoRA en tareas concretas, siempre que una evaluacion previa confirme que el modelo base es funcional.
- Docencia y formacion: emplear el caso como ejemplo practico de por que la documentacion tecnica es imprescindible para evaluar un modelo open source.

En ningun caso se recomienda su uso en atencion al cliente, generacion de codigo en produccion, analisis de documentos o cualquier aplicacion con usuarios reales sin una validacion exhaustiva previa, dado que no existe informacion verificable sobre su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Como referencia orientativa, un modelo denso de ~10 000 M de parametros en fp16 requiere del orden de 20 GB solo para los pesos, mas cache KV; en cuantizacion de 4 bits rondaria los 6-7 GB, pero se desconoce si existen pesos cuantizados.
- GPU recomendadas: no disponible. Por tamano del repo, un modelo de este volumen en fp16 encajaria en A100 40 GB, H100 80 GB o L40S 48 GB, pero es una estimacion no confirmada.
- Compatibilidad con GPU de consumo: no confirmada. Si los pesos son fp16, no cabria en una RTX 4090 de 24 GB sin cuantizar; con cuantizacion a 4 bits podria intentarse, pero no hay artefactos publicados.
- Opciones de despliegue: no disponible. No se confirma compatibilidad con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa rigurosa porque se desconocen parametros, contexto y rendimiento del modelo. A modo de referencia estructural, se comparan alternativas abiertas bien documentadas de orden de magnitud similar:

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| MachineMinded/luminaries | no disponible | no disponible | Apache 2.0 | practicamente inexistente |
| Llama 3.1 8B | 8 000 M | 128 000 tokens | Llama 3.1 Community | model card completa y benchmarks |
| Mistral 7B v0.3 | 7 200 M | 32 000 tokens | Apache 2.0 | model card completa y benchmarks |
| Qwen2.5 7B | 7 600 M | 128 000 tokens | Apache 2.0 | model card completa y benchmarks |

La comparacion se ofrece solo como marco de referencia; no implica equivalencia de rendimiento ni de arquitectura con luminaries.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, datos ni evaluaciones, lo que impide auditar sesgos o comportamientos.
- Riesgo elevado de alucinacion y de salidas impredecibles: sin benchmarks ni evaluaciones publicadas no puede estimarse la fiabilidad del modelo.
- Procedencia de los datos de entrenamiento desconocida: no puede descartarse el uso de corpus con derechos de autor o con sesgos no mitigados.
- Idiomas y contexto desconocidos: no es posible planificar su uso en aplicaciones multilingues ni con documentos largos.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero al no existir documentacion sobre el origen de los pesos ni sobre posibles restricciones adicionales, conviene revisar el repositorio y contactar con el autor antes de un uso comercial.
- Cero descargas registradas: no hay evidencia de comunidad, mantenimiento ni soporte.
- El autor remite a la pestana Community o al contacto directo para obtener informacion, lo que indica que la documentacion puede ampliarse en el futuro; conviene revisar el repositorio antes de cualquier decision.
- No se recomienda su uso en produccion sin una evaluacion propia exhaustiva de calidad, seguridad y sesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MachineMinded/luminaries
- Pestana Community del repositorio: https://huggingface.co/MachineMinded/luminaries/discussions
- Perfil del autor en Hugging Face: https://huggingface.co/MachineMinded
