# colt2822/nova-science-4b-lora-preview

## Resumen

Nova Science 4B LoRA (public preview) es un adaptador LoRA de dominio cientifico e ingenieria industrial desarrollado por colt2822 (marca ELYRAON) y publicado bajo licencia Apache 2.0. Se entrena sobre el modelo base Qwen/Qwen3.5-4B mediante la libreria PEFT, con un unico adaptador de aproximadamente 0,1 GB de peso, lo que lo convierte en un complemento ligero sobre un modelo de 4.000 millones de parametros.

El adaptador se ha entrenado con 40.651 pares verificados procedentes de fuentes publicas del gobierno estadounidense (NIST WebBook, NASA NTRS, NIOSH, ATSDR y OSTI, entre otras), recogidos en el dataset colt2822/usgov-industrial-science-40k. La motivacion es especializar un modelo local en consultas de propiedades termofisicas, conversiones de unidades, calculos de ingenieria, higiene industrial y preguntas sobre materiales y mecanizado, manteniendo el despliegue en GPU de consumo de 8 GB.

Es relevante porque representa una plantilla de ajuste fino de bajo coste (entrenado en una Tesla P40 de 24 GB) orientada a nichos tecnicos regulados, con corpus de dominio publico y trazabilidad de la fuente de datos. Al ser un preview publico y con 35 descargas en dos dias, debe tratarse como material experimental y no como un modelo validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen/Qwen3.5-4B |
| Parametros totales | No disponible el numero de parametros del adaptador; el modelo base tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No especificados; al ser LoRA se puede combinar con cuantizaciones del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) aplicado sobre el modelo base Qwen/Qwen3.5-4B, cargado con la libreria transformers y peft. Los pesos se distribuyen en formato safetensors y el repositorio ocupa aproximadamente 0,1 GB, lo que confirma que solo se publican las matrices de bajo rango y no el modelo completo. No se detallan en la informacion disponible el rango (rank) del adaptador, el modulo objetivo (q_proj, v_proj, etc.), ni los hiperparametros de entrenamiento.

El entrenamiento se realizo sobre 40.651 pares verificados del dataset colt2822/usgov-industrial-science-40k, procedente de fuentes del gobierno de Estados Unidos de dominio publico. La model card menciona el uso de una unica NVIDIA Tesla P40 (24 GB) y cita fuentes como NIST WebBook, NASA NTRS, NIOSH, ATSDR y OSTI. No se indica el numero de tokens totales, la composicion exacta del dataset, la presencia de RLHF o DPO, ni si se aplico decodificacion especulativa u otras tecnicas de inferencia.

## Capacidades

- Consulta y calculo de propiedades termofisicas (densidad, viscosidad, calor especifico, etc.) a partir de datos de NIST WebBook y NASA NTRS.
- Conversiones de unidades y calculos de ingenieria (por ejemplo, numero de Reynolds en flujos de tuberia, segun el ejemplo de la model card).
- Higiene industrial y limites de exposicion (NIOSH, ATSDR).
- Preguntas y respuestas sobre materiales y mecanizado.
- Razonamiento tecnico multi-paso procedente de documentacion de dominio publico (FAA, NIST, NASA, OSHA en datasets relacionados).
- Despliegue local en GPU de consumo de 8 GB, segun la propia model card.
- Las capacidades de tool calling, uso de agentes, vision, audio o modo de razonamiento no estan confirmadas en la informacion disponible y dependen del modelo base.

## Casos de uso

- Asistente tecnico en laboratorio de ingenieria: responder consultas de propiedades termofisicas y conversiones de unidades de forma local y sin conexion, usando el adaptador sobre Qwen3.5-4B en una GPU de 8 GB.
- Soporte a higiene industrial: resolver dudas sobre limites de exposicion y fichas de seguridad a partir de fuentes NIOSH y ATSDR, con la ventaja de que el corpus es de dominio publico y auditable.
- Calculo preliminar de ingenieria: generar calculos guiados como el numero de Reynolds o caidas de presion a partir de parametros de proceso.
- Formacion y documentacion tecnica: redactar explicaciones sobre materiales y mecanizado para manuales internos, partiendo de fuentes OSTI y NASA NTRS.
- Prototipado en entornos aislados (air-gapped): desplegar el adaptador en plantas industriales sin acceso a internet, donde el modelo base Qwen3.5-4B y el LoRA caben en una GPU de consumo.
- Evaluacion de calidad de pipelines de datos cientificos: usar el adaptador como generador de referencia para validar respuestas extraidas de documentos del gobierno estadounidense.
- Investigacion academica sobre ajuste fino de bajo coste: replicar el entrenamiento con una Tesla P40 y el dataset publico para estudiar el efecto del LoRA en dominios tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3.5-4B en fp16 requiere aproximadamente 8-10 GB, y con cuantizacion a 4 bits puede reducirse a 3-4 GB (depende del esquema de cuantizacion, no especificado). El adaptador LoRA anade unos 0,1 GB.
- GPU recomendadas: la model card indica despliegue en GPU de consumo de 8 GB; el entrenamiento se realizo en una NVIDIA Tesla P40 (24 GB).
- Cabe en GPU de consumo: si, segun la model card, en GPU de 8 GB; para cuantizaciones de 4 bits podria caber en GPU de 6-8 GB, aunque conviene verificarlo con la libreria de cuantizacion elegida.
- Opciones de despliegue: transformers + peft (ejemplo incluido en la model card). No se confirman vLLM, llama.cpp, Ollama ni TGI para este adaptador; con llama.cpp/Ollama habria que fusionar el LoRA con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion consultada; las alternativas naturales (el modelo base Qwen/Qwen3.5-4B sin adaptar, u otros LoRA de dominio cientifico) no tienen datos de rendimiento publicados en esta ficha.

## Limitaciones y advertencias

- Es una version preview publica con 35 descargas y 0 likes; no hay senales de validacion externa ni evaluaciones.
- No se han publicado benchmarks, por lo que no se puede cuantificar la mejora real frente al modelo base.
- El adaptador hereda los sesgos y las limitaciones del modelo base Qwen3.5-4B y puede alucinar propiedades o valores numericos si la consulta queda fuera del corpus de entrenamiento.
- El corpus es exclusivamente estadounidense (NIST, NASA, NIOSH, ATSDR, OSTI); la normativa de otros paises o regiones no esta cubierta.
- No se especifican los idiomas soportados; el corpus es en ingles, por lo que el rendimiento en castellano no esta garantizado.
- La licencia del adaptador es Apache 2.0, pero el uso comercial debe respetar tambien la licencia del modelo base Qwen/Qwen3.5-4B.
- No se detallan los hiperparametros de entrenamiento ni el esquema de evaluacion; la reproducibilidad es limitada.
- Al ser un LoRA, depende de compatibilidad exacta con la version del modelo base; cambios en Qwen/Qwen3.5-4B pueden romper la carga del adaptador.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/colt2822/nova-science-4b-lora-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/colt2822/usgov-industrial-science-40k
- Dataset relacionado: https://huggingface.co/datasets/colt2822/usgov-engineering-wave2
- Dataset relacionado: https://huggingface.co/datasets/colt2822/hermes-systems-130k
- Dataset relacionado: https://huggingface.co/datasets/colt2822/edge-routing-train-175k
- Dataset relacionado: https://huggingface.co/datasets/colt2822/edge-routing-eval-43k
