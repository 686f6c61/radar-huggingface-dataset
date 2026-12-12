# mradermacher/gemma4-e4b-vi-unslop-GGUF

## Resumen

El modelo `gemma4-e4b-vi-unslop-GGUF` es una cuantizacion estatica en formato GGUF del modelo base `manh231/gemma4-e4b-vi-unslop`, publicada por el usuario mradermacher. Se trata de un modelo de la familia Gemma 4 (identificador interno "e4b") afinado mediante la tecnica Unsloth, y posteriormente convertido a GGUF en multiples niveles de cuantizacion para facilitar su despliegue en entornos con recursos limitados. El repositorio cuenta con 1.614 descargas y esta etiquetado como compatible con endpoints y text-generation-inference.

El modelo base declarado tiene 7.518.069.290 parametros totales (aproximadamente 7,5 mil millones), lo que lo situa en la gama media de modelos densos. La model card no especifica la longitud de contexto, la composicion del dataset de entrenamiento ni los idiomas soportados mas alla del ingles (etiqueta `en`). La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo Gemma 4 afinado en hardware de consumo, gracias a la disponibilidad de cuantizaciones desde Q2_K (4,5 GB) hasta f16 (15,1 GB), con recomendaciones explicitas de Q4_K_S y Q4_K_M como opciones rapidas y recomendadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas; detalles no disponibles) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (segun etiqueta de la model card); no se detallan mas idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base, segun dato de parametros) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Gemma 4 y su naturaleza transformer densa (7,5 mil millones de parametros sin indicios de mezcla de expertos). El modelo base `manh231/gemma4-e4b-vi-unslop` fue afinado con la tecnica Unsloth, segun la etiqueta `unsloth` presente en la model card, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La model card del repositorio cuantizado es generica y se centra en la descripcion del proceso de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf) mas que en los detalles del entrenamiento del modelo original. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational`, lo que indica soporte para dialogos multi-turno.
- Compatibilidad con text-generation-inference y endpoints, segun las etiquetas del repositorio.
- Capacidades multilingues: la unica etiqueta de idioma es `en`, por lo que el soporte de otros idiomas no esta confirmado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (5,4 GB) el modelo puede ejecutarse en GPUs de consumo con 8 GB de VRAM, lo que permite prototipar asistentes conversacionales sin infraestructura cloud.
- Generacion de texto en ingles para aplicaciones de chat: dado que la unica etiqueta de idioma es `en`, es adecuado para asistentes conversacionales orientados a usuarios angloparlantes.
- Integracion en pipelines de text-generation-inference: el repositorio esta etiquetado como compatible con TGI y endpoints, lo que facilita su despliegue como servicio HTTP en produccion.
- Experimentacion con cuantizaciones: la disponibilidad de 12 niveles de cuantizacion permite comparar el equilibrio calidad/velocidad en funcion del hardware disponible, desde Q2_K hasta f16.
- Fine-tuning posterior sobre el modelo cuantizado: al estar basado en un modelo afinado con Unsloth, sirve como punto de partida para adaptaciones adicionales en entornos con recursos limitados.
- Evaluacion comparativa de la familia Gemma 4: util para investigadores que necesiten medir el comportamiento de la variante "e4b" frente a otros modelos de 7-8 mil millones de parametros en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,5 GB; Q3_K_S ~4,8 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB.
- GPU recomendadas: para Q4_K_M, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 se recomienda una RTX 4090 (24 GB) o una A100; para f16 se requiere una GPU con al menos 16 GB de VRAM libre, como A100 40 GB o H100.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun etiquetas), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma4-e4b-vi-unslop-GGUF (este) | 7,5 B | no disponible | Apache 2.0 | GGUF | Cuantizacion estatica de un afinado Unsloth de Gemma 4 |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE, 3 B activos) | no disponible | no disponible | GGUF | Mismo autor de cuantizaciones; mayor tamano y arquitectura MoE |
| Gemma 4 base (familia) | no disponible | no disponible | no disponible | safetensors | Modelo original sin afinar ni cuantizar |

La comparacion con alternativas de la misma categoria (modelos densos de ~7-8 B) no puede completarse con los datos disponibles, ya que la informacion proporcionada no incluye resultados de benchmarks ni especificaciones de contexto de modelos competidores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 4, podria heredar sesgos del modelo base, pero no se confirma.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: la unica etiqueta de idioma es `en`; el soporte de castellano u otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `manh231/gemma4-e4b-vi-unslop` y de la familia Gemma original, que pueden imponer terminos adicionales.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad; la model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y de buena calidad. El modelo base es un afinado de terceros (no oficial de Google), por lo que su calidad y seguridad no estan avaladas por el desarrollador original de Gemma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-GGUF
- Modelo base: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma4-e4b-vi-unslop-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
