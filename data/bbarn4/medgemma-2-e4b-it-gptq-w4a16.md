# bbarn4/medgemma-2-E4B-it-GPTQ-W4A16

## Resumen

`bbarn4/medgemma-2-E4B-it-GPTQ-W4A16` es una cuantizacion de 4 bits en formato GPTQ con esquema W4A16 del modelo `google/medgemma-2-E4B-it`, un modelo multimodal de tipo image-text-to-text (pipeline `any-to-any`) orientado al ambito medico y desarrollado por Google como parte de la familia MedGemma. El repositorio esta publicado por el usuario `bbarn4` y su proposito es reducir el peso y los requisitos de memoria del modelo original manteniendo activaciones en 16 bits, de modo que pueda desplegarse en infraestructura mas modesta o servirse con vLLM.

La relevancia de esta ficha radica en que se trata de una variante cuantizada de un modelo medico base restringido: el acceso al repositorio esta limitado (gated) y la licencia es `health-ai-developer-foundations`, por lo que su uso comercial o clinico exige revisar las condiciones de acceso y las obligaciones asociadas. La informacion disponible en la model card es escasa: no se publican detalles de arquitectura interna, numero de parametros, longitud de contexto ni resultados de benchmarks, por lo que varios campos se marcan como no disponibles.

El modelo esta etiquetado con `gemma4` y `compressed-tensors`, lo que indica que la cuantizacion se ha generado con la libreria compressed-tensors y que el checkpoint se distribuye en safetensors con configuracion compatible con transformers y vLLM. El tamano del repositorio es de 10,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4`; multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16 (4 bits en pesos, 16 bits en activaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (acceso restringido, gated) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/medgemma-2-E4B-it`. Las etiquetas del repositorio indican `gemma4` como familia de arquitectura y `image-text-to-text` como tarea, lo que implica un modelo multimodal capaz de recibir imagenes y texto y generar texto. El pipeline declarado es `any-to-any`.

El checkpoint aqui descrito no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento del modelo base: se aplica GPTQ con cuantizacion de pesos a 4 bits y activaciones a 16 bits (W4A16), generada con `compressed-tensors`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto multimodal: el pipeline `any-to-any` y la tarea `image-text-to-text` indican soporte para entrada de imagenes y texto con salida de texto.
- Aplicaciones medicas: el modelo esta etiquetado como `medgemma` y `medical`, orientado a tareas del dominio sanitario.
- Idiomas: soporte declarado unicamente para ingles (`en`).
- Compatibilidad con vLLM: el repositorio incluye la etiqueta `vllm` y `endpoints_compatible`.
- Cuantizacion de 4 bits: reduce el peso del modelo para inferencia con menor huella de memoria.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Analisis de imagenes medicas con soporte textual: el modelo puede recibir una imagen (por ejemplo, una radiografia o una fotografia clinica) junto con una pregunta en ingles y generar una descripcion o respuesta textual, gracias a su pipeline image-text-to-text.
- Asistencia a la documentacion clinica: generacion y resumen de notas o informes en ingles a partir de texto e imagenes adjuntas, aprovechando la naturaleza multimodal del modelo.
- Educacion y formacion medica: respuestas a preguntas sobre casos clinicos con imagenes de apoyo, en entornos de simulacion o estudio.
- Investigacion en procesamiento de lenguaje medico: uso como base para experimentos de evaluacion de modelos multimodales en dominio sanitario, con la ventaja de una cuantizacion de 4 bits que reduce el coste de inferencia.
- Despliegue en infraestructura limitada: al estar cuantizado en W4A16 y ser compatible con vLLM, puede servirse en GPUs con menos memoria que las necesarias para el modelo original en precision completa.
- Prototipado de asistentes medicos en ingles: integracion en aplicaciones de demostracion o entornos de desarrollo donde se requiera un modelo medico multimodal con menor requisito de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 10,0 GB, lo que da una referencia del espacio en disco de los pesos cuantizados, pero no se especifica la VRAM necesaria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la cuantizacion W4A16 sugiere que el modelo puede ejecutarse en GPUs con menos memoria que el modelo original, pero no se confirma ningun modelo concreto.
- Opciones de despliegue: vLLM (etiqueta `vllm` y `endpoints_compatible`) y transformers (libreria declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa, el modelo base `google/medgemma-2-E4B-it` es la version sin cuantizar de este checkpoint; la diferencia principal es el esquema de cuantizacion GPTQ W4A16 y el menor tamano de pesos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bbarn4/medgemma-2-E4B-it-GPTQ-W4A16 | no disponible | no disponible | no disponible | health-ai-developer-foundations | gated en Hugging Face |
| google/medgemma-2-E4B-it | no disponible | no disponible | no disponible | health-ai-developer-foundations | gated en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo medico entrenado principalmente en ingles, es previsible un sesgo hacia poblaciones y contextos anglosajones, aunque no se confirma en la model card.
- Riesgo de alucinacion: no se cuantifica; en un modelo de dominio medico el riesgo de generar informacion clinica incorrecta es relevante y debe mitigarse con revision humana.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles (`en`); no se especifica la longitud de contexto.
- Restricciones de licencia: la licencia `health-ai-developer-foundations` y el acceso restringido (gated) implican que el uso comercial o clinico requiere aceptar condiciones especificas en Hugging Face y revisar las obligaciones de la licencia.
- Caveat de cuantizacion: al tratarse de una cuantizacion GPTQ W4A16, puede haber degradacion de calidad respecto al modelo base en precision completa; no se publican evaluaciones que cuantifiquen esa perdida.
- Caveat de procedencia: el repositorio es una cuantizacion de terceros (`bbarn4`), no una publicacion oficial de Google; conviene verificar la fidelidad del checkpoint frente al modelo base.
- Uso clinico: no se documentan validaciones regulatorias ni certificaciones; el modelo no debe utilizarse como sustituto del juicio medico profesional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bbarn4/medgemma-2-E4B-it-GPTQ-W4A16
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
