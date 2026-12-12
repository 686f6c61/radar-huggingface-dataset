# mradermacher/OpenPangu-1B-Uncensored-i1-GGUF

## Resumen

OpenPangu-1B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo OpenPangu-1B-Uncensored, publicada por el usuario mradermacher en Hugging Face. Se trata de una version "uncensored" (sin los filtros de rechazo habituales) del modelo OpenPangu de 1B de parametros, orientada a ejecucion local en hardware de consumo mediante llama.cpp y derivados. El autor de la cuantizacion es mradermacher, conocido por producir versiones GGUF de modelos abiertos, mientras que el modelo base original procede de SakitsunaAI.

La relevancia de esta ficha es limitada: el repositorio presenta cero descargas y cero likes en el momento de la consulta, el tamano del repo figura como 0.0 GB y la model card apenas contiene metadatos tecnicos del proceso de cuantizacion (versiones, tipos de quant y origen del modelo base). No se dispone de informacion sobre arquitectura, contexto, licencia ni idiomas en la informacion proporcionada.

El dato de parametros totales reportado (801.086) es inconsistente con el nombre del modelo (1B) y con el tamano del repositorio, por lo que debe interpretarse con cautela: probablemente se refiera a un recuento parcial o erroneo del tensor de safetensors. Se recomienda tratar esta ficha como una referencia de disponibilidad del artefacto mas que como una evaluacion tecnica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base presumiblemente transformer, sin confirmar) |
| Parametros totales | 801.086 (dato reportado en safetensors; inconsistente con el nombre "1B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "OpenPangu" sugiere una variante abierta de la familia Pangu, pero no se confirma en la model card. El repositorio es exclusivamente una distribucion de cuantizaciones GGUF generadas a partir de https://huggingface.co/SakitsunaAI/OpenPangu-1B-Uncensored, con cuantizacion de tipo "weighted/imatrix" (según los metadatos de la model card), lo que indica que se empleo una matriz de importancia para preservar los pesos mas relevantes en las cuantizaciones de baja precision.

Los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que el proceso partio de pesos en formato Hugging Face y se convirtio a GGUF. No hay informacion sobre el dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas.

## Capacidades

- Generacion de texto autoregresiva (presumible, al ser un modelo de lenguaje).
- Modo "uncensored": el modelo base ha sido modificado para reducir los rechazos y filtros de contenido, segun el nombre del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion local con modelos de ~1B en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en CPU o GPU de gama baja mediante llama.cpp u Ollama, util para pruebas de concepto sin infraestructura dedicada.
- Investigacion sobre alineacion y censura: al tratarse de una variante "uncensored", puede emplearse en estudios comparativos sobre el comportamiento de modelos filtrados frente a no filtrados, siempre con las salvaguardas eticas correspondientes.
- Generacion de texto creativo sin restricciones tematicas: el modelo puede usarse para escritura de ficcion o guiones donde los filtros convencionales resultan limitantes, asumiendo la responsabilidad sobre el contenido generado.
- Prototipado rapido de asistentes conversacionales: con cuantizaciones Q2/Q3 puede desplegarse en entornos con muy poca VRAM para validar flujos de conversacion antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 23 variantes de quant, lo que permite medir el impacto de la precision en la calidad de salida sobre un mismo modelo base.
- Educacion y formacion: util para demostrar el pipeline completo de cuantizacion GGUF (conversion HF a GGUF, imatrix, publicacion) en cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~1B de parametros, las cuantizaciones Q4_K_M ocupan aproximadamente 0,6-0,8 GB, mientras que Q8 o FP16 requeririan 1-2 GB. Estas cifras son estimaciones generales por tamano, no datos verificados del repositorio.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) deberia ser suficiente para las cuantizaciones de 4 bits. Para Q6_K o superiores se recomienda 6-8 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI requieren pesos en safetensors, no disponibles en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OpenPangu-1B-Uncensored-i1-GGUF (este) | ~1B (reportado 801.086) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B totales / 3B activos (MoE) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | 9B | no disponible | no disponible | GGUF | Hugging Face |

La comparativa se limita a otros artefactos del mismo autor con enfoque "uncensored/abliterated", ya que no se dispone de datos de rendimiento ni de modelos directamente equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, y el tamano reportado es 0.0 GB, lo que sugiere que el artefacto puede no estar completamente disponible o ser de reciente publicacion sin validacion comunitaria.
- El recuento de parametros (801.086) es inconsistente con el nombre "1B"; podria tratarse de un error de metadatos o de un modelo mucho mas pequeno de lo que sugiere el nombre.
- Al ser una variante "uncensored", el modelo puede generar contenido inapropiado, ofensivo o danino sin los filtros habituales; no se recomienda su uso en produccion orientada al publico general sin moderacion adicional.
- No se dispone de informacion sobre la licencia, lo que impide determinar si el uso comercial esta permitido.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de alucinacion.
- La ausencia de benchmarks impide evaluar su calidad frente a alternativas.
- El modelo base original (SakitsunaAI/OpenPangu-1B-Uncensored) no ha sido verificado en esta ficha; se desconoce su procedencia y metodos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OpenPangu-1B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/SakitsunaAI/OpenPangu-1B-Uncensored
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
