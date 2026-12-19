# erick489/hexakey-atlas

## Resumen

HexaKey Atlas es un modelo de lenguaje de 1,2 mil millones de parametros distribuido en formato GGUF cuantizado a Q4_K_M, derivado mediante ajuste fino del modelo base LiquidAI/LFM2.5-1.2B-Instruct. Lo publica el usuario erick489 en Hugging Face y esta especializado en la mejora de frases en portugues brasileno, segun indica su model card.

El modelo se orienta a tareas conversacionales de edicion y refinamiento de texto en portugues. Su tamano reducido y su cuantizacion de 4 bits lo hacen apto para ejecucion local en hardware modesto, con un archivo de aproximadamente 697 MiB.

La relevancia de este modelo radica en su caracter de ajuste fino ligero sobre una base pequena de Liquid AI, lo que permite disponer de un asistente de redaccion en portugues ejecutable en CPU o en GPUs de consumo. La informacion publicada es muy escasa: no se detallan datos de entrenamiento, benchmarks ni hiperparametros del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | portugues (pt) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Al ser un ajuste fino de LiquidAI/LFM2.5-1.2B-Instruct, hereda la arquitectura del modelo base, pero la model card no especifica si se trata de un transformer clasico, un modelo hibrido o de estado espacial (SSM).

Respecto al entrenamiento, la model card unicamente indica que se trata de un ajuste fino del HexaKey para mejora de frases en portugues brasileno. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas especificas del ajuste.

## Capacidades

- Generacion de texto conversacional en portugues brasileno.
- Mejora y refinamiento de frases en portugues, segun la descripcion del autor.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el modelo declara unicamente portugues.

## Casos de uso

- Correccion y mejora de redaccion en portugues brasileno: el modelo puede recibir frases u oraciones y devolver versiones refinadas, aprovechando su ajuste especifico para esta tarea.
- Asistencia a la escritura en entornos locales: al caber en un archivo GGUF de unos 697 MiB, puede ejecutarse en portatiles sin GPU dedicada para ayudar a redactar correos, mensajes o documentos en portugues.
- Integracion en pipelines de edicion de contenido: puede usarse como paso de postprocesado para pulir textos generados por otros sistemas antes de su publicacion.
- Prototipado de chatbots en portugues: su naturaleza conversacional permite desplegar asistentes basicos en aplicaciones de mensajeria o formularios web.
- Herramientas de aprendizaje de portugues: puede emplearse para reescribir frases de estudiantes y mostrar versiones mas naturales.
- Aplicaciones embebidas o de bajo consumo: su tamano reducido permite integrarlo en dispositivos con recursos limitados para tareas de reescritura de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en cuantizacion Q4_K_M, segun el contexto utilizado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU.
- Cabe en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HexaKey Atlas | 1,17 B | no disponible | LFM Open License v1.0 | GGUF Q4_K_M | Ajuste fino en portugues |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2 B (aprox.) | no disponible | LFM Open License v1.0 | safetensors / GGUF | Modelo base sin ajuste especifico en portugues |
| Otros modelos de ~1B en portugues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay datos de entrenamiento, benchmarks ni evaluaciones de calidad.
- Riesgo de alucinacion inherente a modelos de este tamano; no se ha evaluado su comportamiento.
- El modelo esta orientado exclusivamente al portugues; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El modelo se distribuye unicamente en cuantizacion Q4_K_M, lo que puede degradar la calidad respecto a los pesos originales en precision completa.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/erick489/hexakey-atlas
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
