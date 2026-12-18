# jekunz/Qwen3-4B-is-Base-CPT-IR

## Resumen

Qwen3-4B-is-Base-CPT-IR es una variante en islandes del modelo Qwen3-4B de Alibaba, publicada por el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado (continued pre-training, CPT). El modelo parte de Qwen3-4B-Base (4.022 millones de parametros en pesos completos) y se somete a CPT sobre 3 millones de contextos de texto en islandes extraidos de FineWeb2. Posteriormente se le aplica la tecnica de "residuales de instruccion": se suma a los pesos la diferencia entre Qwen3-4B (la version instruction-tuned) y Qwen3-4B-Base, con alpha = 1.

La relevancia de esta ficha radica en que documenta una metodologia concreta para adaptar un modelo grande a un idioma de bajos recursos (islandes) sin perder la alineacion conversacional original. El resultado es un modelo de 4B de parametros, licencia Apache 2.0, con soporte para generacion de texto conversacional en islandes y compatible con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), segun el modelo base Qwen3-4B |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | islandes (is) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B-Base. El proceso de entrenamiento consta de dos fases documentadas en la model card: primero, un continued pre-training sobre 3 millones de contextos de texto en islandes procedentes del dataset FineWeb2 (HuggingFaceFW/fineweb-2); segundo, la aplicacion de residuales de instruccion, que consiste en sumar a los pesos del modelo tras CPT la diferencia theta(Qwen3-4B) - theta(Qwen3-4B-Base) con un factor alpha = 1. Esta tecnica busca restaurar el comportamiento instruction-following que el CPT sobre texto crudo tiende a degradar.

No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales. La model card indica que este modelo forma parte de una coleccion comparativa ("Instruction Residuals collection") que contrasta residuales de instruccion, fine-tuning sobre datos de instruccion traducidos automaticamente y continued pre-training del modelo instruction-tuned.

## Capacidades

- Generacion de texto en islandes, con comportamiento conversacional segun la pipeline declarada (text-generation, conversational).
- Recuperacion de la capacidad de seguir instrucciones mediante la tecnica de residuales de instruccion, aunque no se detalla el grado de exito.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: el modelo esta etiquetado unicamente para islandes (is); no se confirma el mantenimiento de capacidades en otros idiomas.

## Casos de uso

- Generacion de texto en islandes para aplicaciones editoriales o de contenido: el modelo puede producir texto conversacional en islandes gracias al CPT sobre 3 millones de contextos de FineWeb2, siendo adecuado para prototipos de redaccion asistida en ese idioma.
- Investigacion sobre adaptacion linguistica de LLMs: el modelo sirve como referencia reproducible para estudiar el efecto de los residuales de instruccion frente a otras tecnicas de recuperacion de alineacion tras CPT.
- Experimentos academicos de bajo coste: con 4B de parametros y licencia Apache 2.0, es viable para laboratorios que investigan transferencia linguistica a idiomas de bajos recursos.
- Evaluacion comparativa de metodos de CPT: al formar parte de una coleccion con configuraciones alternativas, permite comparar sistematicamente la calidad de cada enfoque.
- Base para fine-tuning posterior en tareas especificas en islandes: el modelo puede servir como punto de partida para ajuste supervisado en dominios concretos (traduccion, resumen, atencion al cliente) en islandes.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B, puede ejecutarse en GPUs de consumo con cuantizacion, aunque no se documentan cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general para un modelo de 4B en fp16 se requeririan aproximadamente 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano (4B) seria plausible en GPUs como RTX 4090 o RTX 3090, pero no hay datos oficiales.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles segun los tags del repositorio. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-is-Base-CPT-IR | 4.022 M | no disponible | islandes | Apache 2.0 | Hugging Face (jekunz) |
| Qwen/Qwen3-4B-Base | 4B (aprox.) | no disponible | multilingue | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B (aprox.) | no disponible | multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la version instruction-tuned de los que deriva, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en islandes; su rendimiento en otros idiomas no esta documentado y podria haberse degradado tras el CPT.
- No hay benchmarks publicados que permitan verificar la calidad de la generacion ni el grado real de recuperacion de la capacidad de seguir instrucciones.
- La tecnica de residuales de instruccion con alpha = 1 es experimental; no se documentan analisis de sensibilidad ni comparaciones cuantitativas con las otras configuraciones de la coleccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; al entrenarse sobre FineWeb2 en islandes, podria heredar sesgos del corpus web.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset FineWeb2 y del modelo base Qwen3-4B.
- No se documentan cuantizaciones oficiales ni soporte para tool calling o agentes, lo que limita su uso en pipelines de produccion complejos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-is-Base-CPT-IR
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
