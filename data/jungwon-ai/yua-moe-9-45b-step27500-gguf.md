# jungwon-ai/YUA-MoE-9.45B-step27500-GGUF

## Resumen

YUA-MoE-9.45B-step27500-GGUF es la version cuantizada en formato GGUF del modelo base YUA-MoE-9.45B-step27500-mixtral, desarrollado por jungwon-ai. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de tipo Mixtral con aproximadamente 9.720 millones de parametros totales segun los metadatos del Hub, entrenado como modelo base (no ajustado para chat) y orientado a tareas de completado de texto en cuatro idiomas: coreano, ingles, japones y chino.

La relevancia de esta publicacion reside en su empaquetado para inferencia local: el archivo Q4_K_M ocupa 6,0 GB y funciona en llama.cpp y Ollama, incluso en CPU. El autor documenta una perplejidad en texto de chat reservado de 28,55 frente a la referencia Q8_0 de 28,22 (un incremento del 1,2%), lo que indica una degradacion muy contenida por la cuantizacion.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. No obstante, al ser un modelo base sin ajuste conversacional, no debe emplearse directamente como asistente de chat sin un post-entrenamiento adicional. La ficha se centra en la version GGUF, aunque se referencia el modelo original en formato Mixtral del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Mixtral |
| Parametros totales | 9.718.859.776 (aproximadamente 9,72 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (6,0 GB); referencia Q8_0 mencionada en la model card |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); el modelo base esta en formato Mixtral |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts al estilo Mixtral, segun las etiquetas de la model card y el nombre del modelo base. El modelo cuenta con 9.718.859.776 parametros totales, aunque no se especifica el numero de parametros activos por token ni el numero de expertos o la dimension del contexto de entrenamiento. El identificador "step27500" sugiere que la publicacion corresponde al checkpoint del paso 27.500 de un proceso de entrenamiento, pero no se detalla el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El autor documenta dos ajustes tecnicos relevantes en la conversion a GGUF. En primer lugar, las FFN de los expertos se rellenaron con ceros de 5.461 a 5.632 dimensiones para permitir la cuantizacion de todos los tensores, algo que el autor describe como exacto (silu(0)·0 = 0, con perplejidad f32 identica). En segundo lugar, se fijo `add_space_prefix = false` para que los tokens posteriores a la etiqueta de inicio de turno coincidan con el tokenizador SentencePiece original. El script de conversion empleado es `tools/hf_to_gguf_yua.py`, basado en el conversor de llama.cpp con esas dos correcciones.

## Capacidades

- Generacion de texto por completado: el modelo es un modelo base, por lo que su uso previsto es la continuacion de texto, no el dialogo conversacional.
- Capacidades multilingues en coreano, ingles, japones y chino.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas ni evaluaciones en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia en CPU mediante llama.cpp y Ollama.

## Casos de uso

- Completado de texto en coreano, japones o chino: el modelo puede emplearse para autocompletar o continuar fragmentos de texto en esos idiomas, aprovechando su entrenamiento multilingue y su formato de pesos GGUF para despliegue local.
- Generacion de texto en entornos con hardware limitado: al ocupar 6,0 GB en Q4_K_M y funcionar en CPU con llama.cpp, es adecuado para prototipos en portatiles o servidores sin GPU dedicada.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado o instruccion en dominios concretos antes de su uso en produccion.
- Investigacion sobre modelos MoE de escala media: su tamano de aproximadamente 9,72 mil millones de parametros y su arquitectura MoE lo hacen util para estudiar el comportamiento de expertos y la calidad de cuantizacion en este rango.
- Procesamiento de texto multilingue en pipelines locales: puede integrarse en flujos de normalizacion o generacion de contenido en los cuatro idiomas soportados, siempre aplicando la normalizacion de entrada que espera el tokenizador original.
- Experimentacion con Ollama: el repositorio incluye un Modelfile, lo que permite crear y ejecutar el modelo con `ollama create` y `ollama run` para pruebas rapidas de completado.

## Benchmarks y rendimiento

La model card unicamente reporta datos de perplejidad sobre texto de chat reservado para la cuantizacion:

| Cuantizacion | Tamano | Perplejidad (texto de chat reservado) | Nota |
|---|---|---|---|
| Q4_K_M | 6,0 GB | 28,55 | Referencia Q8_0: 28,22 (+1,2%) |
| Q8_0 | no disponible | 28,22 | Referencia de comparacion |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB para el archivo Q4_K_M; se recomienda dejar margen adicional para el contexto y el runtime (del orden de 1-2 GB extra).
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090.
- Cabe en GPU de consumo: si, con el archivo Q4_K_M en GPUs con 8 GB o mas de VRAM, y en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (via `llama-completion`), Ollama (con el Modelfile incluido) y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YUA-MoE-9.45B-step27500-GGUF | 9,72 mil millones | no disponible | Apache 2.0 | GGUF | Modelo base MoE, 4 idiomas, perplejidad Q4_K_M 28,55 |
| Mixtral 8x7B (referencia de arquitectura) | 46,7 mil millones | 32.768 tokens (tipico) | Apache 2.0 | safetensors, GGUF | Mayor escala; no comparable directamente por tamano |
| Modelos base de ~7-9B densos | 7-9 mil millones | variable | variable | safetensors, GGUF | Menor coste de inferencia, sin arquitectura MoE |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para chat: no debe usarse como asistente conversacional sin post-entrenamiento; el autor recomienda completado simple.
- El tokenizador de YUA convierte saltos de linea y tabulaciones en espacios y aplica normalizacion NFKC, mientras que llama.cpp no lo hace; es necesario normalizar la entrada con `yua.text.normalize` para obtener los mejores resultados.
- No se documentan sesgos conocidos, pero al ser un modelo multilingue entrenado con datos no especificados, pueden aparecer sesgos en los cuatro idiomas soportados.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo base, la generacion puede producir contenido factualmente incorrecto.
- Longitud de contexto no disponible, lo que limita la planificacion de cargas con contextos largos.
- La cuantizacion Q4_K_M introduce un incremento de perplejidad del 1,2% respecto a Q8_0, aceptable pero no despreciable en tareas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantias ni soporte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwon-ai/YUA-MoE-9.45B-step27500-GGUF
- Modelo base: https://huggingface.co/jungwon-ai/YUA-MoE-9.45B-step27500-mixtral
- Script de conversion: https://github.com/yuaone/yua/blob/main/tools/hf_to_gguf_yua.py
- Repositorio GitHub del proyecto: https://github.com/yuaone/yua
