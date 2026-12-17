# karmeno/agent-control-mapper

## Resumen

Agent Control Mapper es un adaptador LoRA publicado por el usuario karmeno sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es forense y de auditoria: dado el registro de acciones de un agente de IA junto con los registros de control (aprobaciones, lanzamientos desatendidos, enlaces entre agentes, retiradas de aprobaciones), el modelo determina para cada accion si fue controlada por un humano, si se ejecuto de forma desatendida o si su control es desconocido, y ademas identifica el registro concreto que lo demuestra.

El modelo aborda un problema de seguridad en despliegues de agentes: tras un incidente, reconstruir quien autorizo cada accion resulta critico para la respuesta a incidentes y el cumplimiento. El adaptador esta entrenado para manejar casos dificiles como firmas no verificadas, aprobaciones limitadas a ciertos tipos de accion, ventanas temporales en zonas horarias distintas, aprobaciones retiradas, subagentes que heredan o no aprobaciones e identificadores de sesion casi identicos, ignorando las afirmaciones del propio agente.

Segun la model card, el adaptador eleva la precision del modelo base desde un 13,5% de incidentes completamente correctos hasta un 99,0% en 200 incidentes no vistos. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; rango 16, alpha 32 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se carga en safetensors sobre el modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros. El entrenamiento fue un ajuste supervisado (SFT) con LoRA de rango 16 y alpha 32, una iteracion, tres epocas, 180 pasos y tasa de aprendizaje 1e-4, ejecutado con Adaption AutoScientist (run 7d666816-62cd-4e60-9d43-2ad2e3b5bc4c). El conjunto de datos consta de 5.000 incidentes sinteticos generados por un script (generate.py) a partir de hechos estructurados; un solucionador independiente re-derivo todas las etiquetas solo desde el texto y coincidio con todas ellas. Los 36.656 acciones del conjunto estan equilibradas: 12.201 human, 12.207 unattended y 12.248 unknown.

Una innovacion destacable del formato de respuesta es que el modelo no solo emite una etiqueta por accion, sino que evalua por escrito cada registro de control frente a cada accion (por ejemplo, si la sesion coincide, si la ventana temporal contiene la accion o si el tipo de accion esta permitido) antes de concluir. La model card documenta que una version anterior, que pedia notas por registro y luego una etiqueta, solo alcanzaba un 2,0% de incidentes correctos frente al 3,0% del modelo base; el cambio de formato y una tasa de aprendizaje mayor corrigieron el problema. Tambien se anadieron zonas horarias de media hora al entrenamiento tras observar errores en ellas.

## Capacidades

- Clasificacion forense de acciones de agentes: etiqueta cada accion como human, unattended o unknown.
- Trazabilidad: identifica el registro de control concreto que respalda cada etiqueta.
- Razonamiento paso a paso: muestra su trabajo evaluando cada registro contra cada accion.
- Manejo de firmas no verificadas y aprobaciones retiradas.
- Manejo de aprobaciones restringidas a ciertos tipos de accion (lectura, escritura, envio, despliegue).
- Manejo de ventanas temporales en zonas horarias distintas, incluidas zonas de media hora (UTC+04:30).
- Manejo de subagentes que heredan o no las aprobaciones del agente padre.
- Distincion de identificadores de sesion casi identicos.
- Ignora las afirmaciones del propio agente y las conjeturas de terceros.
- Generacion de texto en ingles; sin capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Respuesta a incidentes de agentes de IA: tras un incidente, el equipo de seguridad introduce el log de acciones y los registros de control y obtiene, por accion, si hubo control humano verificado, lanzamiento desatendido verificado o control desconocido, con el registro probatorio citado; es adecuado porque el modelo maneja firmas no verificadas y aprobaciones retiradas que suelen confundir a revisores manuales.
- Auditoria de cumplimiento: revisar de forma masiva si las acciones ejecutadas por agentes en produccion contaban con aprobacion valida dentro de la ventana temporal permitida, comparando zonas horarias de equipos distribuidos.
- Analisis de cadenas de subagentes: determinar si un subagente heredo o no la aprobacion de su agente padre cuando el registro de enlace indica herencia explicita, algo habitual en arquitecturas multiagente.
- Revision de accesos privilegiados: verificar si acciones sensibles (borrado, despliegue) estan cubiertas por aprobaciones que permitan ese tipo de accion, detectando aprobaciones limitadas a lectura o escritura.
- Deteccion de acciones no autorizadas: identificar acciones que el agente atribuye a un humano pero que ningun registro verificado respalda, con una tasa de atribucion indebida del 0,2% segun la model card.
- Formacion y evaluacion de equipos de seguridad: usar el modelo como referencia para contrastar el criterio humano en ejercicios de forense de agentes, gracias a que expone el razonamiento registro a registro.
- Integracion en pipelines de post-procesado de logs: ejecutar el adaptador sobre lotes de incidentes en un entorno con GPU L4 o similar para generar informes estructurados en JSON con etiqueta y registro probatorio por accion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 incidentes no vistos (1.457 acciones), con intervalos de confianza del 95% por remuestreo de incidentes completos. Decodificacion greedy y modo de pensamiento desactivado en ambos modelos.

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Todas las acciones del incidente correctas | 13,5% [9,0; 18,5] | 99,0% [97,5; 100,0] |
| Acciones individuales correctas | 57,0% [53,1; 61,2] | 99,7% [99,2; 100,0] |
| Acciones sin prueba atribuidas a un controlador (menor es mejor) | 21,6% [16,4; 27,3] | 0,2% [0,0; 0,6] |
| Control probado reportado como unknown (menor es mejor) | 39,1% [32,8; 45,1] | 0,3% [0,0; 1,0] |
| Ambas versiones de un cambio de una firma correctas (50 pares) | 8,0% [2,0; 16,0] | 100,0% [100,0; 100,0] |
| Todas las acciones correctas en formatos familiares (n = 100) | 19,0% [12,0; 27,0] | 100,0% [100,0; 100,0] |

En los incidentes no vistos, el entrenamiento corrigio 171 de los 173 fallos del modelo base sin introducir ninguno nuevo (McNemar exacto p = 6,7e-52). Los dos fallos restantes son errores aritmeticos al convertir UTC+04:30 a UTC. La tasa de victoria head-to-head de AutoScientist frente al modelo base fue de 0,6996. El modelo base se ejecuto en una A100 y este adaptador en una L4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo de aproximadamente 4.000 millones de parametros, la huella depende de la cuantizacion del modelo base.
- GPU recomendadas: la model card indica que el adaptador se ejecuto en una NVIDIA L4; el modelo base se evaluo en una A100.
- Cabe en GPU de consumo: no disponible como dato explicito; el modelo base de 4.000 millones de parametros es compatible con GPUs de consumo si se cuantiza, aunque la model card no lo confirma.
- Opciones de despliegue: carga mediante transformers (AutoModelForImageTextToText y AutoTokenizer) y peft (PeftModel.from_pretrained) segun el ejemplo de la model card; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La model card unicamente compara el adaptador con su modelo base, Qwen/Qwen3.5-4B, en la tabla de benchmarks recogida mas arriba. No se identifican alternativas publicas equivalentes de clasificacion forense de acciones de agentes.

## Limitaciones y advertencias

- Los dos fallos restantes en la evaluacion son errores aritmeticos al convertir zonas horarias de media hora (UTC+04:30 a UTC), por lo que la conversion de husos horarios no enteros sigue siendo un punto debil.
- El modelo esta entrenado unicamente en ingles; no se documenta soporte multilingue.
- Los datos de entrenamiento son 5.000 incidentes sinteticos generados por script; el rendimiento en formatos de log reales muy distintos a los sinteticos no esta verificado.
- La evaluacion se hizo con decodificacion greedy y modo de pensamiento desactivado; no se documenta el comportamiento con otras configuraciones de generacion.
- No se documentan sesgos conocidos ni tasas de alucinacion fuera de las metricas de la evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B, ya que el adaptador hereda sus restricciones de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la version del modelo base (Qwen3.5-4B) no esta verificada de forma independiente en la informacion disponible.
- No se documenta la longitud de contexto soportada, dato relevante si los logs de incidentes son extensos.

## Enlaces

- Hugging Face: https://huggingface.co/karmeno/agent-control-mapper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
