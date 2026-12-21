# CTranslate2HQ/phi-4-ct2-int8

## Resumen

Phi-4 (CTranslate2) es la conversion del modelo microsoft/phi-4 al formato y runtime de CTranslate2, realizada por el usuario CTranslate2HQ, con cuantizacion int8. El modelo base, Phi-4, es un transformer decoder-only de Microsoft orientado a generacion de texto, razonamiento y conversacion, entrenado principalmente en ingles. Esta conversion no modifica la arquitectura ni los datos de entrenamiento: solo adapta los pesos para su ejecucion eficiente en CPU y GPU mediante la libreria CTranslate2.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de Phi-4 en entornos donde no se dispone de GPUs de gran memoria, gracias a la cuantizacion int8 y al soporte de CTranslate2 para inferencia optimizada. El repositorio ocupa 14,7 GB y mantiene la licencia MIT del modelo original. La model card incluye una evaluacion rapida de MMLU zero-shot con 200 preguntas aleatorias y decodificacion greedy en CPU, con una precision del 71,0 %.

Se trata de una conversion comunitaria, no oficial de Microsoft, por lo que los datos sobre entrenamiento, arquitectura interna y capacidades deben consultarse en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3/Phi-4, segun tags del repositorio) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (repositorio de 14,7 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de una conversion de microsoft/phi-4 a CTranslate2 con cuantizacion int8, generada con `ct2-transformers-converter` usando CTranslate2 4.9.4 y transformers 5.10.0. Los tags del repositorio incluyen `phi3`, lo que sugiere que la arquitectura subyacente pertenece a la familia Phi-3/Phi-4 de Microsoft, es decir, un transformer decoder-only. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni innovaciones tecnicas especificas en la informacion disponible.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Toda esa informacion debe consultarse en la model card original de microsoft/phi-4, a la que remite la conversion. La unica innovacion tecnica documentada en esta ficha es la propia cuantizacion int8 para CTranslate2, que reduce el uso de memoria y acelera la inferencia en CPU y GPU.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno, segun el pipeline `text-generation` y el ejemplo de uso con plantilla de chat.
- Razonamiento y respuesta a preguntas, evidenciado por la evaluacion MMLU zero-shot incluida en la model card.
- Soporte de plantillas de chat mediante `apply_chat_template` y tokens de fin de turno (`<|end|>`, `<|im_end|>`, `<|endoftext|>`).
- Generacion por lotes (`generate_batch`) con control de muestreo (`sampling_topk`, `max_length`).
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: ["en"]`.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno aplicando la plantilla de chat y deteniendose en los tokens de fin de turno, con inferencia en CPU mediante CTranslate2.
- Generacion de texto en servidores sin GPU: la cuantizacion int8 y el runtime CTranslate2 permiten desplegar Phi-4 en maquinas CPU-only, util para entornos de desarrollo, pruebas o servicios de baja concurrencia.
- Evaluacion rapida de calidad en pipelines de investigacion: la model card documenta un script de evaluacion MMLU zero-shot con 200 preguntas y decodificacion greedy, replicable para comparar conversiones cuantizadas.
- Procesamiento por lotes de textos en ingles: `generate_batch` permite generar respuestas para multiples prompts en una sola llamada, adecuado para tareas de resumen, reescritura o clasificacion generativa offline.
- Prototipado de asistentes conversacionales: el ejemplo de uso incluido en la model card sirve como base para integrar el modelo en aplicaciones Python con `ctranslate2` y `transformers` como tokenizador.
- Despliegue en entornos con restricciones de memoria: al ser una conversion int8, reduce el footprint respecto al modelo original en precision completa, facilitando su ejecucion en infraestructura limitada.
- Integracion en servicios de traduccion o generacion con CTranslate2: al compartir runtime con otros modelos convertidos a CTranslate2, puede gestionarse junto a ellos en la misma infraestructura de inferencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MMLU (zero-shot) | 71,0 % de precision | 200 preguntas aleatorias, decodificacion greedy, CPU (auto) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 14,7 GB en disco con cuantizacion int8, lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la evaluacion documentada se realizo en CPU con `device="auto"` y `compute_type="auto"`.
- Opciones de despliegue: CTranslate2 (libreria `ctranslate2`), con tokenizador de `transformers` y descarga via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta la precision de MMLU en CPU, sin tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/phi-4-ct2-int8 | no disponible | no disponible | MMLU zero-shot 71,0 % (200 preguntas, CPU) | MIT | Hugging Face (CTranslate2) |
| microsoft/phi-4 | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | MIT (segun la conversion) | Hugging Face |
| Otras conversiones CTranslate2 de Phi-4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion comunitaria: no es una publicacion oficial de Microsoft; la model card remite a la del modelo base para usos previstos y terminos de licencia.
- Idioma: el modelo esta etiquetado solo para ingles (`language: ["en"]`), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es un riesgo inherente a los modelos generativos; deben aplicarse validaciones en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Contexto: la longitud de contexto no se especifica en esta ficha; debe consultarse en la model card de microsoft/phi-4.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.
- Evaluacion limitada: el unico benchmark documentado usa 200 preguntas aleatorias de MMLU con decodificacion greedy, una muestra pequena que no permite extrapolar el rendimiento global.
- Cuantizacion int8: puede introducir degradacion de calidad respecto al modelo en precision completa; no se documenta la magnitud de esa perdida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria visible.

## Enlaces

- Hugging Face: https://huggingface.co/CTranslate2HQ/phi-4-ct2-int8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
