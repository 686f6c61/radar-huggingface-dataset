# 1bit-MONSTER/qwen3.8-27b-loom-retired

## Resumen

`1bit-MONSTER/qwen3.8-27b-loom-retired` es un repositorio de Hugging Face publicado por el usuario 1bit-MONSTER que, segun su propia model card, constituye un duplicado erroneo y ya retirado. El autor indica explicitamente que este repositorio se publico por error: el script de publicacion derivo el nombre del repositorio desde el directorio de trabajo (`qwen3.8-27b`) en lugar de hacerlo desde el campo `repo` de la tarjeta, de modo que un mismo modelo genero dos tarjetas. La tarjeta valida y recomendada es `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.

El modelo subyacente seria una variante del hipotetico Qwen3.8 de 27B de parametros, empaquetada en formato GGUF y asociada a un supuesto motor de inferencia denominado "Loom", con comprobaciones de kernel y pruebas de decodificacion especulativa (MTP, multi-token prediction) segun los datos citados en la tarjeta. No obstante, la informacion disponible sobre arquitectura, datos de entrenamiento, contexto o idiomas es practicamente nula: la model card se limita a justificar la retirada del repositorio y a redirigir al valido.

Por tanto, esta ficha documenta un artefacto retirado y sin valor practico para evaluacion o despliegue. Se recomienda consultar el repositorio validado enlazado por el autor. Todos los datos tecnicos que no aparecen en la informacion proporcionada se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere una variante de Qwen3 de 27B, sin confirmar) |
| Parametros totales | 27B (inferido del identificador del repositorio, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio valido referenciado es GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible en este repositorio (el repositorio valido indicado es GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card de este repositorio. El identificador y las referencias del autor apuntan a un modelo de la familia Qwen3 de 27B de parametros, y el repositorio valido al que se redirige emplea formato GGUF. La tarjeta menciona un motor de inferencia propio ("Loom") con pruebas de kernel (211/211, cobertura de lanzamiento 153/153) y decodificacion especulativa mediante MTP con profundidad de borrador 3, medida contra un control sin borrador, pero no detalla la arquitectura del modelo ni el proceso de entrenamiento.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones arquitectonicas del modelo base. Toda esta informacion debe consultarse en el repositorio validado `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.

## Capacidades

- No se documentan capacidades funcionales en la model card de este repositorio retirado.
- El autor menciona pruebas de agente y de modo "think" desactivado (`agent`, `agent_think_off`) en el repositorio valido, lo que sugiere soporte de tool calling y razonamiento multi-paso, pero sin detalle verificable.
- Soporte multilingue: no disponible.
- Capacidades de vision, audio o thinking mode: no disponible.

## Casos de uso

- No aplicable como modelo de produccion: el repositorio esta retirado y el propio autor desaconseja su uso.
- Auditoria de trazabilidad: util unicamente para reconstruir el incidente de publicacion duplicada descrito en la tarjeta.
- Referencia de metadatos: sirve para verificar la correccion del pin del SDK mencionada por el autor.
- Para cualquier caso de uso real (generacion de texto, codigo, agentes o razonamiento), debe emplearse el repositorio validado `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.
- Integracion en pipelines: no recomendada, al no existir pesos ni configuracion validados en este repositorio.
- Evaluacion comparativa: sin datos de benchmarks ni pesos verificables, no es un candidato valido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no hay pesos confirmados en este repositorio).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el autor redirige a una variante GGUF, lo que sugeriria compatibilidad con llama.cpp u Ollama, sin confirmacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `1bit-MONSTER/qwen3.8-27b-loom-retired` | 27B (inferido) | no disponible | MIT | Retirado, duplicado |
| `1bit-MONSTER/Qwen3.8-27B-GGUF-loom` | 27B (inferido) | no disponible | no disponible | Valido segun el autor |
| Alternativas de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa tecnica rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Repositorio retirado por el propio autor: no debe usarse en produccion ni como fuente de pesos.
- Duplicado de otro repositorio; el mantenimiento y las correcciones se aplican unicamente al repositorio valido.
- Ausencia total de especificaciones tecnicas verificables (contexto, cuantizaciones, idiomas, formato de pesos).
- Sin resultados de benchmarks publicados; imposible evaluar calidad o sesgos.
- Riesgo de alucinacion y sesgos: no evaluable por falta de informacion.
- Licencia MIT declarada, pero al no haber pesos ni documentacion validada, su aplicabilidad practica es dudosa.
- El identificador "qwen3.8" no corresponde a ninguna version publicada oficialmente de Qwen en la informacion disponible; tratelo como no verificado.

## Enlaces

- Repositorio retirado: https://huggingface.co/1bit-MONSTER/qwen3.8-27b-loom-retired
- Repositorio valido recomendado por el autor: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
