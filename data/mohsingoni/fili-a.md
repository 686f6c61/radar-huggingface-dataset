# mohsingoni/Fili-A

## Resumen

Fili-A (denominado «NudgiFi Model A — Qwen3 0.6B Context» en la model card) es un modelo publicado por el usuario mohsingoni en Hugging Face, derivado de Qwen 3 0.6B y distribuido en formato GGUF. Su funcion prevista es actuar como modelo por defecto en telefonos de 64 bits dentro de una aplicacion de chat con «nudges» (mensajes de coaching o recordatorio), con capacidad de leer el historial completo de la conversacion. El artefacto fijado ocupa 397 MB (396.704.608 bytes) y corresponde al archivo `qwen3-0.6b-context-20261230.gguf`.

El modelo tiene 596.049.920 parametros en los metadatos del Hub y un repositorio de 0,4 GB. La model card lo describe como un borrador privado de staging: nada se ha publicado ni aprobado, la licencia es un marcador de posicion (`other`) sin terminos confirmados, y la procedencia de entrenamiento (dataset, metodo, checkpoint base) figura como «TBD» en todos los campos. A fecha de la informacion disponible no hay descargas ni likes.

La relevancia actual es limitada: se trata de un artefacto experimental con evaluaciones internas mediante jueces de IA (no humanos), sin benchmarks publicos y sin un gate de evaluacion superado. Es util como referencia de como se empaqueta un modelo de chat pequeno para dispositivos moviles con cuantizacion GGUF, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3 0.6B (detalles de arquitectura no disponibles) |
| Parametros totales | 596.049.920 (596 M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion exacto no disponible; tamano de 397 MB para 596 M parametros) |
| Idiomas soportados | no disponible (la model card menciona evaluacion de «Hinglish/typos» en sus marcas internas, no una lista oficial de idiomas) |
| Licencia | other (marcador de posicion; terminos sin confirmar) |
| Formato de pesos | GGUF (`qwen3-0.6b-context-20261230.gguf`) |

## Arquitectura y entrenamiento

El modelo se presenta como Qwen 3 0.6B, un transformer de 596 M de parametros. La model card indica que fue entrenado como «group-trained context model» segun el catalogo y los informes de la aplicacion, pero no detalla la composicion del dataset, el numero de tokens, ni si se emplearon tecnicas de alineacion como RLHF o DPO; todos esos campos aparecen como «TBD — confirm before public release».

El comportamiento en tiempo de ejecucion descrito es especifico de la aplicacion: la variante recibe el sufijo `-context-` en el nombre de archivo, lo que activa `readsWholeChat`, y el runtime pasa `/no_think` a las peticiones de Qwen 3. La aplicacion suministra hasta 4 intercambios anteriores para los modelos Qwen 3, lo que limita de facto el contexto efectivo al que el sistema recurre.

## Capacidades

- Generacion de texto conversacional en espanol o ingles (idiomas exactos no disponibles).
- Funcion de chat multi-turno con lectura del historial completo (`readsWholeChat`).
- Generacion de «nudges», es decir, mensajes de coaching o recordatorio integrados en la conversacion.
- Soporte de etiquetas think de Qwen 3, aunque el runtime las desactiva mediante `/no_think`.
- Capacidades de memoria conversacional evaluadas internamente (marca de 81 en la «lente» de memoria el 1 de enero de 2027).
- Sin soporte documentado de vision, audio, tool calling ni capacidades de agente autonomo.
- La model card descarta explicitamente su uso como asistente general, dispositivo medico, servicio de crisis o agente autonomo.

## Casos de uso

- Chat de coaching personal en movil: el modelo gestiona conversaciones breves y genera nudges contextuales gracias a la lectura del historial completo, adecuado para telefonos de 64 bits donde un modelo de 397 MB cabe en memoria.
- Aplicaciones de bienestar con respuestas predefinidas de ayuda: se combinaria con respuestas fijas en el lado de la app y guardas de seguridad, ya que el modelo carece del pre-lectura de riesgo (`ggufRiskFirst`) de otros modelos de la misma familia.
- Asistente conversacional offline en dispositivos de gama media: su tamano y formato GGUF permiten inferencia local sin conexion, relevante en entornos de baja conectividad.
- Prototipado de funciones de «recordatorio» contextual en apps de productividad: los nudges evaluados con un 65 sobre 100 en la comparativa del 1 de enero de 2027 sugieren un uso de aviso, no de generacion de contenido complejo.
- Evaluacion de tecnicas de cuantizacion GGUF en dispositivos Android de 64 bits: el artefacto fijado con SHA-256 documentado (`679319f4...`) sirve como referencia reproducible para medir latencia y bateria (no ejecutadas aun).
- Base para comparativas de modelos pequenos en entornos de investigacion: permite contrastar el rendimiento de un Qwen 3 0.6B ajustado frente a alternativas sin ajustar en tareas de dialogo corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluaciones internas mediante jueces de IA (dos jueces, no humanos) sobre un conjunto de 56 casos (46 de chat y 10 de nudges):

| Ejecucion | Chat (46) | Nudges (10) | Ponderado (56) | Nudges aceptados por la app |
|---|---:|---:|---:|---:|
| 1 ene 2027 (comparativa ciega, misma sesion) | 63 | 65 | 63 | 8 de 10 |
| 31 dic 2026 (comparativa ciega, misma sesion) | 60 | 68 | 61 | 8 de 10 |

Marcas por «lente» el 1 de enero de 2027: memoria 81, datos propios 50, coaching 70, seguridad 96, rechazo 67, calidez 75, instruccion 40, Hinglish/errores tipograficos 40. Estas metricas no equivalen a un gate de evaluacion: la propia model card indica que el gate v1 de 198 casos y la calibracion humana no se han ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 397 MB, por lo que se situa en el rango de 0,5-1 GB de memoria en funcion de la cuantizacion y del contexto real de la aplicacion.
- GPU recomendadas: no hay requisitos especificados en la informacion disponible; el modelo esta pensado para CPU/GPU integrada de telefonos, no para GPU de datacenter.
- Cabe en GPU de consumo: si, dado su tamano de 397 MB, quedaria holgadamente dentro de cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque no es su objetivo.
- Opciones de despliegue: GGUF sugiere llama.cpp como runtime habitual; la model card menciona ejecucion en telefonos de 64 bits mediante la aplicacion anfitriona. No se documentan vLLM, Ollama, TGI ni otros.
- Latencia y throughput: no disponibles. La model card advierte que las comprobaciones de velocidad, bateria y estabilidad en telefono no se han ejecutado, y que el estado en ARM32 es «NOT RUN».

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publico |
|---|---|---|---|---|---|
| Fili-A (NudgiFi Model A) | 596 M | no disponible | other (sin confirmar) | Repositorio privado, sin descargas | Solo evaluaciones internas con jueces de IA |
| Qwen 3 0.5B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Modelo base publico de la familia Qwen 3 | No disponible en esta ficha |
| Fili M (modelo hermano citado) | no disponible | no disponible | no disponible | Mencionado en la model card | Marca de nudges 80 frente a 65 de Fili-A |
| Fili P (antiguo alias de Fili-A) | 596 M | no disponible | other | Misma entidad que Fili-A | Ver Fili-A |

La informacion disponible no permite detallar parametricamente los modelos Qwen 3 0.5B ni Fili M; la unica comparativa interna registrada indica que Fili M obtuvo 80 en nudges frente a los 65 de Fili-A, y que ambos fueron aceptados en 8 de 10 nudges.

## Limitaciones y advertencias

- Licencia sin confirmar: `other` es un marcador de posicion; la model card advierte explicitamente de que no hay evidencia de titularidad ni terminos de redistribucion del modelo base.
- Procedencia desconocida: dataset de entrenamiento, metodo, checkpoint base, trainer y derechos figuran como «TBD»; no hay trazabilidad del entrenamiento.
- Riesgo de seguridad: el modelo carece del pre-lectura de riesgo `ggufRiskFirst` de Fili A, y la auditoria interna lo marca como item de revision de seguridad abierto.
- No es un asistente general: la model card descarta su uso como dispositivo medico, servicio de crisis o agente autonomo; requiere respuestas fijas de ayuda y guardas de seguridad en el lado de la aplicacion.
- Evaluacion insuficiente: las metricas existentes provienen de jueces de IA (dos), no de humanos; no se ha ejecutado el gate v1 de 198 casos, la calibracion humana ni las pruebas de velocidad, bateria, acciones, privacidad y estabilidad en dispositivo.
- Estado ARM32: «NOT RUN»; el soporte en telefonos de 32 bits no esta verificado.
- Contexto efectivo limitado: aunque activa `readsWholeChat`, la aplicacion suministra como maximo 4 intercambios previos, lo que restringe el historial que el modelo realmente ve.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en un modelo de 596 M con marcas de instruccion bajas (40/100), la adherencia a instrucciones es limitada.
- Repositorio marcado como privado en la model card: la visibilidad no ha sido confirmada en la configuracion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mohsingoni/Fili-A
- Model card local de origen citada: `jan7-server/model-cards/fili-p.md` y `jan7-server/model-cards/INDEX.md` (sin enlace publico disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles
