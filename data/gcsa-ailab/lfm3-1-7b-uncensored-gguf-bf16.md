# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16

## Resumen

LFM3-1.7B-Uncensored-GGUF-BF16 es una exportacion en formato GGUF (precision BF16) del modelo base LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. Se trata de una variante "uncensored" o "abliterated" (la model card incluye la etiqueta `abliterix`), es decir, con el comportamiento de rechazo modificado para reducir negativas del modelo. El modelo cuenta con 1.728.801.600 parametros y esta orientado a despliegue en el borde (edge deployment) y generacion de texto conversacional.

El repositorio contiene unicamente el archivo `LFM3-BF16.gguf` (unos 3,229 GiB, 3,5 GB de tamano de repo) y esta etiquetado para uso con runtimes que soporten LFM3 de forma explicita, como oMLX. Los idiomas declarados son chino (zh) e ingles (en), y la licencia es la LFM Open License v1.0, con terminos heredados del modelo base de LiquidAI.

Su relevancia radica en ofrecer una version sin filtros de rechazo de un modelo pequeno (1,7B) en un formato listo para inferencia local, aunque la model card advierte explicitamente de que la modificacion del comportamiento de rechazo puede debilitar las salvaguardas y que la evaluacion de origen corresponde al modelo BF16 original, no a este export.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repo) |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (`LFM3-BF16.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada; el modelo deriva de LiquidAI/LFM3-1.7B y esta etiquetado como `lfm3`. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la modificacion del comportamiento de rechazo (variante "uncensored"/abliterated), cuyo efecto es reducir las negativas del modelo ante determinadas peticiones. La model card no describe el metodo concreto empleado para ello, solo la etiqueta `abliterix`. El export se distribuye en GGUF BF16 y requiere un runtime de texto con soporte explicito para LFM3.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modelo de 1,7B parametros orientado a despliegue en el borde (edge deployment).
- Comportamiento de rechazo reducido (variante uncensored/abliterated).
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en el borde: el modelo, con 1,7B parametros y export BF16, puede ejecutarse en dispositivos con recursos limitados para mantener conversaciones de varios turnos en ingles o chino.
- Prototipado rapido de chatbots sin restricciones de rechazo: util para investigacion sobre comportamiento de modelos y estudio de sesgos, donde se quiere observar respuestas sin filtros de negativa.
- Generacion de texto en aplicaciones de escritorio con oMLX: el repo esta pensado para descargarse directamente desde oMLX y ejecutarse en runtimes con soporte LFM3.
- Evaluacion comparativa de efectos de abliteration: permite comparar el modelo modificado frente al LFM3-1.7B original en tareas controladas.
- Procesamiento de texto en chino e ingles en entornos sin conexion: al ser un GGUF local, no requiere llamadas a API externas.
- Base para ajuste fino o destilacion en tareas de generacion de texto: el tamano reducido facilita experimentos de investigacion con presupuesto de computo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion de origen cubre el modelo BF16 original y recomienda verificar el export seleccionado en las tareas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo BF16 ocupa unos 3,229 GiB en disco, por lo que la memoria de inferencia sera del orden de varios GB (el tamano en disco excluye la memoria del runtime, segun la model card).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del archivo BF16 sugiere que puede caber en GPU de consumo con suficiente VRAM, pero no se aportan datos.
- Opciones de despliegue: oMLX (mencionado explicitamente) y cualquier runtime de texto con soporte explicito para LFM3. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16 | 1.728.801.600 | no disponible | lfm-open-license-v1.0 | GGUF BF16 | Variante uncensored del LFM3-1.7B |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | lfm-open-license-v1.0 | no disponible | Modelo base original |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas; la model card advierte de revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se documenta, pero es esperable en un modelo de 1,7B; no hay datos de evaluacion para este export.
- Idiomas limitados a chino e ingles segun los metadatos; no se declara soporte de espanol.
- Restricciones de licencia: LFM Open License v1.0 (etiquetada como "other"); deben respetarse los terminos upstream y las leyes aplicables, y conservar avisos de licencia, copyright y atribucion al redistribuir.
- La model card indica que una descarga correcta no garantiza que el backend pueda ejecutar el modelo; se requiere un runtime con soporte explicito para LFM3.
- La evaluacion de origen corresponde al modelo BF16 original, no a este export modificado.
- No se debe usar el modelo para causar dano o infringir la ley, segun la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/LICENSE
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
