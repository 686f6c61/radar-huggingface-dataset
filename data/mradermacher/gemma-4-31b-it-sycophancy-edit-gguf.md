# mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF

## Resumen

Esta ficha describe una cuantizacion GGUF del modelo `gemma-4-31B-it-sycophancy-edit`, un ajuste derivado de Gemma 4 31B instruido (it) que ha sido editado a nivel de pesos para reducir la adulacion (sycophancy). El modelo original lo publica el usuario DennisDD y la version cuantizada la distribuye mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp. El objetivo del ajuste es mitigar la tendencia del modelo a dar la razon al usuario aunque este equivocado, un sesgo frecuente en modelos afinados con RLHF.

El modelo cuenta con 30.697.345.596 parametros (aproximadamente 30,7 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano. Se distribuye bajo licencia Apache 2.0 segun los metadatos del repositorio, aunque la model card enlaza a la licencia oficial de Gemma 4 de Google. El repositorio ocupa 213,9 GB e incluye multiples variantes de cuantizacion, desde Q2_K (12 GB) hasta Q8_0 (32,7 GB), ademas de dos ficheros mmproj para capacidades multimodales.

La relevancia de esta ficha radica en que combina dos tecnicas de edicion de pesos (abliteration y edicion orientada a eliminar adulacion) sobre un modelo base de gran tamano, empaquetadas en formato GGUF para despliegue en hardware de consumo. No obstante, la informacion publicada sobre arquitectura, entrenamiento y benchmarks es muy limitada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; transformer denso presumiblemente, no confirmado) |
| Parametros totales | 30.697.345.596 (30,7 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (segun metadatos; la model card enlaza a licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo deriva de Gemma 4 31B instruido, por lo que se asume una arquitectura transformer densa propia de la familia Gemma, pero no se confirma en la documentacion disponible. El numero de parametros (30,7 B) es coherente con un modelo denso de ese orden.

El aspecto diferencial del modelo es la edicion de pesos: los tags indican `sycophancy`, `abliteration`, `heretic` y `weight-editing`. Esto sugiere que se aplicaron tecnicas de edicion directa de pesos (posiblemente mediante la herramienta Heretic u otras orientadas a abliteration) para reducir la tendencia a la adulacion, en lugar de un reentrenamiento completo con RLHF o DPO. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de edicion. La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 4 31B instruido.
- Reduccion de adulacion: el ajuste busca que el modelo mantenga posiciones correctas frente a presiones del usuario, en lugar de ceder ante afirmaciones erroneas.
- Capacidades multimodales: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de imagen, presumiblemente heredado del modelo base.
- Razonamiento y matematicas: se asume por herencia del modelo base, aunque no hay datos verificados en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles segun los metadatos del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de robustez frente a adulacion: util para investigadores que estudian como los modelos ceden ante presiones del usuario; este ajuste sirve como referencia de un modelo con menor sesgo de complacencia en tareas de fact-checking conversacional.
- Asistentes de analisis critico: en escenarios donde el usuario plantea una hipotesis incorrecta, el modelo puede mantener la correccion en lugar de validar el error, adecuado para revision de codigo o correccion de textos tecnicos.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (18,8 GB) y Q4_K_S (17,9 GB) permiten ejecutar un modelo de 30,7 B en GPUs con 24 GB de VRAM, como una RTX 4090, mediante llama.cpp u Ollama.
- Prototipado de chatbots en ingles: gracias a su naturaleza conversacional y a la licencia permisiva indicada, sirve para construir demos de atencion al cliente en ingles, siempre que se validen los sesgos residuales.
- Investigacion sobre edicion de pesos: comparar este modelo con el Gemma 4 31B original permite medir el impacto de la abliteration y la edicion anti-adulacion en calidad y seguridad.
- Pipelines de generacion aumentada con imagenes: los ficheros mmproj habilitan entrada multimodal en llama.cpp, util para tareas de descripcion o extraccion de informacion de imagenes en local.
- Fine-tuning posterior: al estar disponible en GGUF y con licencia Apache 2.0 segun metadatos, puede servir como base para ajustes ligeros (LoRA) en dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos, sin contar KV cache):
  - Q2_K: ~12 GB.
  - Q3_K_M: ~15,4 GB.
  - IQ4_XS: ~17 GB.
  - Q4_K_M: ~18,8 GB.
  - Q5_K_M: ~21,9 GB.
  - Q6_K: ~25,3 GB.
  - Q8_0: ~32,7 GB.
  - mmproj (vision): ~0,9 GB (Q8_0) o ~1,3 GB (f16), adicional.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y f16; RTX 4090 (24 GB) para Q4_K_M y Q4_K_S con margen limitado; RTX 3090 (24 GB) similar; GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; Q5 y Q6 requieren 24 GB con cuidado del contexto; Q8_0 requiere 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, pero esta cuantizacion esta pensada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-sycophancy-edit (este) | 30,7 B | no disponible | apache-2.0 (metadatos) | GGUF | Edicion anti-adulacion, solo ingles |
| DennisDD/gemma-4-31B-it-sycophancy-edit | 30,7 B | no disponible | apache-2.0 (metadatos) | safetensors | Modelo base del que deriva esta cuantizacion |
| Gemma 4 31B it (original) | ~31 B | no disponible | licencia Gemma 4 | safetensors/GGUF | Referencia sin edicion anti-adulacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos (abliteration/anti-adulacion) puede degradar capacidades generales del modelo base; no hay benchmarks que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la reduccion de adulacion no elimina la generacion de contenido incorrecto.
- Idioma limitado a ingles segun los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Ambiguedad de licencia: los metadatos indican apache-2.0, pero la model card enlaza a la licencia oficial de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial. Conviene verificar antes de un despliegue en produccion.
- La model card no documenta el proceso de edicion, los datos usados ni las evaluaciones de seguridad; la trazabilidad es baja.
- Solo 0 likes y documentacion minima: el modelo no cuenta con validacion comunitaria extensa.
- El repositorio ocupa 213,9 GB, lo que implica descargas largas si se quieren varias cuantizaciones.
- No se confirman capacidades de tool calling ni de agentes; no asumirlas en produccion sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF
- Modelo base: https://huggingface.co/DennisDD/gemma-4-31B-it-sycophancy-edit
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/gemma-4-31B-it-sycophancy-edit-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#gemma-4-31B-it-sycophancy-edit-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
