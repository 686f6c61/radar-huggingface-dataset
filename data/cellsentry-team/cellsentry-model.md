# cellsentry-team/cellsentry-model

## Resumen

CellSentry-model es un checkpoint generativo historico de tipo multi-tarea, construido sobre Qwen2.5-1.5B mediante ajuste fino (el autor menciona LoRA en las etiquetas, aunque el artefacto publicado es un GGUF con pesos ya fusionados). Lo desarrolla el equipo CellSentry y esta orientado a tareas de auditoria de hojas de calculo: revision de alertas de formulas, deteccion de PII y extraccion estructurada de datos. No es un modelo de proposito general, sino un artefacto de compatibilidad mantenido para descargas existentes y rollback de flujos locales ya fijados a este fichero.

El modelo se distribuye unicamente como `cellsentry-1.5b-v3-q4km.gguf` (986.047.968 bytes, SHA256 `4ae17b38...0f7cd3`), un cuantizado Q4_K_M para llama.cpp. Segun la model card, no hay checkpoint MLX ni adaptador LoRA en el inventario actual, y el autor advierte explicitamente de que este artefacto no es intercambiable con los clasificadores mmBERT de nueva generacion que el equipo esta separando en repositorios restringidos.

Su relevancia es acotada: no es un modelo recomendado para nuevos desarrollos, sino una pieza de compatibilidad con licencia MIT y atribucion upstream a Qwen. Cualquier evaluacion de sus capacidades debe hacerse contra los protocolos historicos de cada tarea (ChatML/JSON), que no son equivalentes entre si ni constituyen una garantia de precision en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B), ajuste fino multi-tarea |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (`cellsentry-1.5b-v3-q4km.gguf`, 986.047.968 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con 1.543.714.304 parametros, y se ha ajustado para tres tareas historicas diferenciadas: revision de alertas de formulas, deteccion de PII y extraccion estructurada. La model card menciona LoRA entre las etiquetas, pero el artefacto disponible contiene pesos fusionados en formato GGUF para inferencia con llama.cpp; no se publica el adaptador ni el checkpoint base sin fusionar. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento extendido). El autor insiste en que las descripciones de entrenamiento historicas no constituyen una validacion nueva ni una garantia de recall general de PII o de precision en produccion, y que cada tarea tiene su propio protocolo y evaluacion.

## Capacidades

- Generacion de texto condicionada a protocolos ChatML/JSON especificos de cada tarea historica.
- Revision de alertas de formulas en hojas de calculo (formula-audit).
- Deteccion de PII sobre contenido de hojas de calculo.
- Extraccion estructurada de datos (salida JSON).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en y zh segun metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- No es un clasificador: no sustituye a los encoders mmBERT con cabeza de clasificacion del mismo equipo.

## Casos de uso

- Auditoria de formulas en hojas de calculo: el modelo recibe el contexto de celdas y formulas y genera una revision de alertas, adecuado por su ajuste especifico a formula-audit y su tamano reducido para ejecucion local.
- Deteccion de PII en libros de Excel: se usa como paso generativo dentro de un flujo que marca celdas con datos personales, con la advertencia de que el autor no garantiza recall general de PII.
- Extraccion estructurada a JSON: conversion de contenido tabular a esquemas definidos por la aplicacion llamante mediante el protocolo JSON esperado.
- Rollback de flujos locales fijados al artefacto: mantener compatibilidad en pipelines que ya apuntan a este fichero concreto, sin cambiar el modelo configurado por defecto.
- Procesamiento en local sin GPU dedicada: al ser un GGUF Q4_K_M de menos de 1 GB, se puede ejecutar en CPU con llama.cpp para tareas de bajo volumen.
- Reproduccion de evaluaciones historicas: permite reejecutar las pruebas de las tres tareas originales sobre el mismo binario y hash, util para comparaciones de regresion.
- Prototipado de asistentes de hoja de calculo en entornos con restricciones de red: el fichero unico y su hash permiten despliegues offline verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos Q4_K_M; en la practica, unos 1-2 GB de memoria total incluyendo contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien ejecutable en CPU.
- Cabe en GPU consumer: si (RTX 3050, GTX 1650, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp como runtime principal segun la model card; Ollama u otros frontends compatibles con GGUF de forma indirecta, no confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CellSentry-model (este) | 1,54 B | no disponible | MIT | GGUF Q4_K_M | Checkpoint historico multi-tarea, sin benchmarks publicados |
| Qwen2.5-1.5B (base) | 1,54 B | no disponible en esta ficha | Apache 2.0 (upstream Qwen) | safetensors, GGUF de terceros | Modelo generalista; el ajuste de CellSentry anade tareas especificas |
| Clasificadores mmBERT de CellSentry | no disponible | no disponible | no disponible | repositorios restringidos | En revision; no intercambiables con este GGUF |

## Limitaciones y advertencias

- Artefacto historico: el autor lo marca como legacy-baseline y compatibility-artifact, no como modelo recomendado para nuevos desarrollos.
- No es intercambiable con los clasificadores mmBERT del mismo equipo; sustituir ficheros o rutas no equivale a migrar de modelo.
- Sin benchmarks publicados: no hay evidencia de precision en produccion ni de recall de PII.
- Las descripciones de entrenamiento historicas no constituyen validacion nueva.
- Idiomas limitados a en y zh; el castellano no esta soportado segun metadatos.
- Riesgo de alucinacion inherente a un modelo generativo de 1,5 B ajustado a tareas concretas; las salidas deben validarse en el pipeline llamante.
- Protocolo de uso estricto (ChatML/JSON por tarea); usarlo fuera de ese contrato degrada la calidad.
- Licencia MIT permite uso comercial, pero se mantiene la atribucion upstream a Qwen; verificar terminos del modelo base.
- El comando de descarga de la model card apunta a `OriginTone/cellsentry-model` mientras el ID del repositorio es `cellsentry-team/cellsentry-model`; conviene confirmar la ruta antes de automatizar descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellsentry-team/cellsentry-model
- Pagina del proyecto CellSentry: https://github.com/almax000/cellsentry
- Model card historica (revision fija): https://huggingface.co/OriginTone/cellsentry-model/blob/f980626974cd1722ea516ef3caacf598d17a64b4/README.md
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
