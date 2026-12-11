# Jiayou124/halo-ft-gpt-oss-redocred-adapter

## Resumen

Halo-ft-gpt-oss-redocred-adapter es un adaptador PEFT de tipo LoRA publicado por el usuario Jiayou124 sobre el modelo base `openai/gpt-oss-20b`, un transformer denso de 20 mil millones de parametros desarrollado por OpenAI. El adaptador esta especializado en extraccion de relaciones (relation extraction) sobre documentos, entrenado con el corpus Re-DocRED de Tan et al. y con el catalogo de relaciones de DocRED. El repositorio se creo en el contexto de la White Circle Halo Competition y corresponde al checkpoint 764 de la evaluacion held-out reportada por el autor.

El problema que resuelve es concreto: dado un documento en prosa (principalmente articulos de Wikipedia), el modelo debe identificar entidades y las relaciones tipadas que las conectan, devolviendo triples anotados. No se trata de un modelo generalista nuevo, sino de un ajuste fino parametrizado eficientemente (LoRA) que adapta las capacidades del GPT-OSS-20B a una tarea estructurada de IE (information extraction).

La relevancia es doble. Por un lado, demuestra el patron habitual de adaptacion de modelos abiertos de gran tamano a tareas de nicho con PEFT, manteniendo la licencia Apache-2.0 y el formato safetensors. Por otro, el adaptador esta anclado a una revision concreta del modelo base (`6cee5e81ee83917806bbde320786a8fb61efebee`), lo que facilita la reproducibilidad, aunque obliga a cargar exactamente esa revision para garantizar la compatibilidad de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 20B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es predominantemente ingles, DocRED/Re-DocRED) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT sobre el modelo `openai/gpt-oss-20b`, fijado a la revision `6cee5e81ee83917806bbde320786a8fb61efebee`. El repositorio contiene unicamente los pesos del adaptador (checkpoint 764), no los pesos completos del modelo base, por lo que el tamano del repo es practicamente nulo (0.0 GB). El SHA-256 de `adapter_model.safetensors` es `d68b8045f0b57247974adb4ce962e0ce8bfaeae77e799982266f1ac853808d2a`, dato util para verificar integridad en pipelines de despliegue.

El entrenamiento se realizo sobre el dataset `Jiayou124/halo-ft-gpt-oss-redocred-data`, derivado de Re-DocRED (Tan et al., commit `ccfb54f5ddf5836027c87badda10f6dfc56efaac`, MIT) y del catalogo de relaciones de DocRED (revision `7985b4e0371e6c61a756feb41b7b27becf71c666`, MIT). El pipeline de preparacion filtra documentos solapados, selecciona un catalogo de relaciones y reformatea los documentos como prompts con triples anotados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; el autor solo indica que es el checkpoint 764 de la evaluacion held-out reportada.

## Capacidades

- Extraccion de relaciones sobre documentos en prosa: dado un texto, identifica entidades y las relaciones tipadas entre ellas, devolviendo triples anotados.
- Procesamiento de documentos largos (la ventana efectiva depende del modelo base GPT-OSS-20B, no especificada en la informacion disponible).
- Formato de salida estructurado en forma de triples, apto para pipelines de IE.
- Capacidades generales heredadas del modelo base (generacion de texto, razonamiento), aunque el ajuste esta orientado a la tarea de extraccion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el corpus de entrenamiento (DocRED/Re-DocRED) es mayoritariamente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no documentadas para este adaptador.

## Casos de uso

- Construccion de grafos de conocimiento a partir de articulos enciclopedicos: el adaptador convierte prosa de Wikipedia en triples (entidad, relacion, entidad) que pueden cargarse directamente en una base de datos de grafos o en un triple store, reduciendo el trabajo manual de anotacion.
- Enriquecimiento de bases de datos documentales internas: en un corpus de informes o contratos, el modelo extrae relaciones entre personas, organizaciones y eventos, alimentando procesos de busqueda semantica o de auditoria.
- Preprocesamiento para sistemas RAG: las relaciones extraidas pueden usarse como metadatos estructurados que mejoren la recuperacion y el filtrado en pipelines de retrieval-augmented generation.
- Analisis de noticias y monitorizacion de medios: extraccion de relaciones (quien, que, con quien) en flujos de noticias para construir resumenes estructurados o alertas tematicas.
- Investigacion en procesamiento del lenguaje natural: el adaptador sirve como baseline reproducible para experimentos de relation extraction, dado que el checkpoint y la revision del modelo base estan fijados y verificables por hash.
- Evaluacion comparativa de tecnicas PEFT: al ser un LoRA sobre un modelo de 20B, permite medir el coste/beneficio del ajuste parametrizado eficiente frente a fine-tuning completo en tareas de IE.
- Construccion de datasets de entrenamiento: las salidas del adaptador pueden usarse como preanotaciones que luego se revisan manualmente, acelerando la creacion de corpus etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que el adaptador corresponde al checkpoint 764 de la evaluacion held-out reportada, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni metricas especificas de relation extraction (precision, recall, F1) en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. Al requerir el modelo base `openai/gpt-oss-20b` (20B parametros), la VRAM dependera de la cuantizacion elegida para el base; en FP16 se estima del orden de 40 GB, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, serian necesarias GPU de clase profesional (A100, H100) o configuraciones multi-GPU para precision completa.
- Compatibilidad con GPU de consumo: no confirmada. Dependera de la cuantizacion aplicada al modelo base; no se documenta en la informacion disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base fijado a la revision indicada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para relation extraction sobre GPT-OSS-20B) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El adaptador requiere cargar el modelo base `openai/gpt-oss-20b` en la revision exacta `6cee5e81ee83917806bbde320786a8fb61efebee`; otras revisiones pueden producir incompatibilidades de pesos.
- El repositorio contiene solo los pesos del adaptador LoRA, no el modelo completo; el despliegue exige descargar el base por separado.
- El entrenamiento se limita al catalogo de relaciones de DocRED/Re-DocRED y a documentos de ese dominio; el rendimiento fuera de ese esquema de relaciones o en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente al modelo base: el adaptador puede generar triples plausibles pero no presentes en el texto fuente; se recomienda validacion contra el documento original.
- Sesgos: no documentados en la informacion disponible; el corpus de origen (Wikipedia/Wikidata) puede introducir sesgos de cobertura geografica y tematica.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento derivan de Re-DocRED y DocRED (MIT) y de material de Wikipedia (CC BY-SA) y Wikidata (CC0); el uso comercial debe respetar las condiciones de atribucion de esas fuentes.
- No se documentan capacidades de tool calling, agentes ni multilingue para este adaptador concreto; asumirlas por herencia del base sin validacion es arriesgado en produccion.
- El proyecto esta vinculado a una competicion (White Circle Halo Competition); no hay evidencia de validacion independiente ni de mantenimiento posterior a la publicacion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Jiayou124/halo-ft-gpt-oss-redocred-adapter
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision fijada del modelo base: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Dataset de entrenamiento preparado: https://huggingface.co/datasets/Jiayou124/halo-ft-gpt-oss-redocred-data
- Avisos de licencia del dataset: https://huggingface.co/datasets/Jiayou124/halo-ft-gpt-oss-redocred-data/blob/main/licenses/README.md
- Codigo de la submission: https://github.com/KenWuqianghao/halo/tree/submit/ft-gpt-oss-redocred
- Fuente Re-DocRED (fijada): https://github.com/tonytan48/Re-DocRED/tree/ccfb54f5ddf5836027c87badda10f6dfc56efaac
- Fuente DocRED (fijada): https://huggingface.co/datasets/thunlp/docred/tree/7985b4e0371e6c61a756feb41b7b27becf71c666
