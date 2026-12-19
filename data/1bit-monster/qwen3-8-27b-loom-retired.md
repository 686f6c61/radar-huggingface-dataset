# 1bit-MONSTER/qwen3.8-27b-loom-retired

## Resumen
Este repositorio, `1bit-MONSTER/qwen3.8-27b-loom-retired`, no es un modelo funcional sino una tarjeta duplicada publicada por error. Segun la propia model card, el script de publicacion derivo el nombre del repositorio del directorio de trabajo (`qwen3.8-27b`) en lugar del campo `repo` de la tarjeta, generando dos entradas para un mismo modelo. El autor marca explicitamente el repositorio como retirado ("retired") y remite al repositorio validado `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.

Por tanto, no existe informacion tecnica verificable sobre arquitectura, parametros, contexto o entrenamiento en este repositorio: la model card solo documenta el incidente de publicacion y las pruebas del repositorio canonico (tests de kernel 211/211, cobertura de lanzamiento 153/153, gates `LEVEL=quick` en PASS, especulacion 13/13 identica y borrador MTP de profundidad 3). Cualquier dato de arquitectura o rendimiento debe consultarse en el repositorio activo enlazado.

La relevancia de esta ficha es documental: sirve para identificar que este ID es un artefacto duplicado y evitar su uso en produccion o su descarga como si fuera un release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del ID sugiere 27B, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio canonico indica GGUF en su nombre) |

## Arquitectura y entrenamiento
No disponible. La model card de este repositorio no describe arquitectura, datos de entrenamiento, tokens procesados ni metodologia de alineacion (RLHF/DPO). El unico detalle tecnico mencionado es que el repositorio canonico utiliza borrador especulativo MTP de profundidad 3, medido frente a su propio control sin borrador, y que supera pruebas de kernel (211/211) y de lanzamiento (153/153), ademas de gates `LEVEL=quick` (golden, compare, consistency, spec 13/13, agent, agent_think_off, sampling). Estos datos corresponden al repositorio validado, no a este.

## Capacidades
- No disponible: la model card no enumera capacidades del modelo.
- La unica referencia funcional es indirecta: el repositorio canonico menciona pruebas de "agent" y "agent_think_off", lo que sugiere soporte de agentes y de un modo de razonamiento con etiquetas think, pero no se detalla en este repositorio.
- No se documenta soporte de tool calling, vision, audio ni multilingueismo en la informacion disponible.

## Casos de uso
- Ninguno recomendado: el repositorio esta retirado y es un duplicado publicado por error.
- Trazabilidad y auditoria: consultar este repositorio para verificar el incidente de publicacion descrito en la model card (issue engine#3730 y decision engine#3723).
- Referencia de nombres: usar este ID para evitar confusiones al resolver dependencias que apunten al nombre derivado del directorio de trabajo.
- Migracion: redirigir cualquier script o descarga hacia `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.
- Documentacion interna: incluir el aviso de retirada en catalogos de modelos para evitar descargas accidentales.
- Formacion de equipos: usar el caso como ejemplo de fallo en scripts de publicacion que derivan nombres de repositorio de rutas locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el repositorio canonico sugiere formato GGUF, compatible con llama.cpp y Ollama, pero no se confirma aqui).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No hay datos tecnicos de este repositorio para comparar con alternativas. El unico comparable directo es el repositorio canonico del mismo autor:

| Modelo | Estado | Licencia | Notas |
|---|---|---|---|
| 1bit-MONSTER/qwen3.8-27b-loom-retired | Retirado (duplicado) | MIT | Publicado por error; no usar |
| 1bit-MONSTER/Qwen3.8-27B-GGUF-loom | Activo (validado) | MIT | Repositorio canonico recomendado por el autor |

## Limitaciones y advertencias
- Repositorio retirado: el autor lo declara duplicado y no release; no debe usarse en produccion.
- Ausencia total de especificaciones: no hay arquitectura, parametros, contexto ni formatos de pesos documentados.
- Riesgo de confusion: el nombre del ID (`qwen3.8-27b`) puede llevar a descargar este artefacto en lugar del canonico.
- Licencia MIT declarada, pero sin garantias tecnicas asociadas al contenido del repositorio.
- Sin datos de sesgos, alucinacion o limitaciones idiomaticas: no evaluables a partir de la informacion disponible.
- El nombre sugiere una base Qwen3.8 de 27B, pero no esta confirmado en la model card; no asumir capacidades derivadas de esa suposicion.

## Enlaces
- Repositorio retirado: https://huggingface.co/1bit-MONSTER/qwen3.8-27b-loom-retired
- Repositorio canonico recomendado: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Referencias de seguimiento citadas en la model card: engine#3730 (tarjeta Qwen3.8-27B Loom) y engine#3723 (decision de retirada); no se proporcionan URL directas.
