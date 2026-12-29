# collapse-python/ClassicalChinese-v1-GGUF

## Resumen

ClassicalChinese-v1-GGUF es la distribucion en formato GGUF del modelo ClassicalChinese-V1, desarrollado por el usuario collapse-python. Se trata de un modelo pequeno, de caracteres, especializado en chino clasico (wenyanwen), con especial atencion a las variantes en chino tradicional y simplificado. Su proposito es responder preguntas, definiciones y conversaciones breves en chino clasico, no en chino moderno.

El modelo cuenta con 74.861.568 parametros de pesos completos segun los metadatos del Hub y un repositorio de 0,5 GB que contiene cuatro ficheros GGUF con distintos niveles de cuantizacion. La model card lo describe explicitamente como un modelo de caracteres de tamano reducido, orientado a preguntas y respuestas en wenyanwen y a dialogos cotidianos breves en chino clasico, sin garantias sobre conocimiento moderno, razonamiento extenso o precision historica.

Su relevancia actual es limitada pero especifica: cubre un nicho poco atendido por los modelos generalistas, que suelen degradarse al recibir entradas en chino clasico. La licencia AGPL-3.0 y el hecho de que el repositorio registre 0 descargas y 0 likes indican un proyecto experimental o de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura; se describe como modelo de caracteres) |
| Parametros totales | 74.861.568 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de despliegue usa `-c 512` |
| Tipos de cuantizacion | QNVFP4 (NVFP4 QAT, 83,03 MiB), Q4_K_M (46,04 MiB), Q8_0 (76,49 MiB) y F32 (227,40 MiB) |
| Idiomas soportados | Chino (zh), con etiquetas para chino clasico, chino tradicional y chino simplificado |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (el repo de safetensors y codigo Transformers esta en `collapse-python/ClassicalChinese-V1`) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo: la model card solo indica que es un modelo de caracteres de tamano reducido y que el repositorio principal con safetensors y codigo de modelo personalizado para Transformers se encuentra en `collapse-python/ClassicalChinese-V1`. No se detallan el numero de capas, la dimension del modelo, el mecanismo de atencion ni si emplea una arquitectura transformer estandar u otra variante.

Tampoco se publican datos sobre el entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas de optimizacion. La unica referencia tecnica destacable es la existencia de una version QNVFP4 con cuantizacion consciente del entrenamiento (QAT), segun la propia model card, lo que sugiere que el autor realizo un proceso de cuantizacion con entrenamiento asociado para ese formato. El resto de ficheros son cuantizaciones estandar (Q4_K_M, Q8_0) y una version F32 que actua como referencia y fuente de las cuantizaciones.

## Capacidades

- Generacion de texto en chino clasico (wenyanwen) para preguntas, definiciones y respuestas breves.
- Conversacion de un turno o de pocos turnos mediante una plantilla de chat incrustada en el GGUF, que anade automaticamente la instruccion de responder en chino clasico tradicional y formatea la entrada como `問：{contenido}` y la salida con el prefijo `答：`.
- Cobertura de chino tradicional y chino simplificado, segun las etiquetas del repositorio.
- Compatibilidad con endpoints, indicada por la etiqueta `endpoints_compatible`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Consultas y definiciones en chino clasico: el modelo responde a preguntas formuladas en wenyanwen con la plantilla `問：` / `答：` incrustada, adecuado para glosarios, fichas terminologicas o material didactico de chino clasico.
- Practica de conversacion breve en chino clasico: util en herramientas de aprendizaje donde el estudiante envia una frase en wenyanwen y recibe una respuesta en el mismo registro, con la instruccion de responder en chino clasico tradicional ya incorporada en la plantilla.
- Normalizacion de entradas entre chino tradicional y simplificado: al cubrir ambas variantes, puede emplearse para probar o comparar respuestas generadas en cada una de ellas en tareas de transcripcion o transliteracion de registro clasico.
- Despliegue ligero en local: con ficheros de entre 46 MiB (Q4_K_M) y 227 MiB (F32), el modelo cabe en cualquier equipo y puede servirse con `llama-server` en un puerto local, lo que lo hace apto para demos, pruebas de integracion o entornos sin GPU.
- Experimentacion con cuantizacion NVFP4: la version QNVFP4 QAT permite evaluar el comportamiento de un formato de cuantizacion de 4 bits en un modelo de menos de 75 millones de parametros, como caso de estudio de degradacion por cuantizacion.
- Generacion de texto clasico en pipelines de investigacion linguistica: por su tamano reducido y su licencia AGPL-3.0, puede integrarse en experimentos academicos de generacion de wenyanwen o de analisis de registro linguistico, siempre que se respeten las obligaciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el fichero mayor (F32) ocupa 227,40 MiB y el menor (Q4_K_M) 46,04 MiB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, series RTX 30xx o 40xx) es suficiente, y el ejemplo de la model card usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: `llama-server` con los parametros del ejemplo (`--host 0.0.0.0 --port 8080 -ngl 99 -c 512 --alias ClassicalChinese --jinja --temp 0.10 --top-p 0.90 --top-k 40 --repeat-penalty 1.10 --repeat-last-n 128`); al ser GGUF, es compatible con llama.cpp y con los runners basados en GGUF, aunque no se documentan configuraciones para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de caracteres especializados en chino clasico) ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- Modelo de caracteres de tamano reducido (74.861.568 parametros): no garantiza conocimiento moderno, razonamiento extenso ni precision historica, segun la propia model card.
- Las entradas en chino moderno (vernaculo) o en idiomas distintos del chino pueden producir respuestas inestables.
- Riesgo de alucinacion en contenidos historicos o factuales, dado que el autor no ofrece garantias de exactitud.
- La plantilla de chat incrustada fuerza la respuesta en chino clasico tradicional, lo que puede limitar el control del usuario sobre el registro de salida.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de uso comercial o de distribucion de versiones modificadas; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de validacion por parte de la comunidad.
- No se documentan arquitectura, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad de forma objetiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v1-GGUF
- Repositorio con safetensors y codigo Transformers: https://huggingface.co/collapse-python/ClassicalChinese-V1
