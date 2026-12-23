# armstrong64/Voidspark-26B-A4B

## Resumen

Voidspark-26B-A4B es un modelo de lenguaje multimodal (entrada de imagen y texto, salida de texto) obtenido mediante un merge de cinco variantes de Gemma 4 26B-A4B, todas ellas modelos de arquitectura MoE con mezcla de expertos. Lo publica el usuario armstrong64 en Hugging Face y emplea el metodo de fusion Karcher Mean sobre la hiperesfera unitaria, implementado en mergekit, con pesos iguales del 20 % para cada uno de los cinco modelos padres.

El rasgo tecnico diferencial es la preservacion de la cabeza de salida no atada (`lm_head.weight`) del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B mediante un injerto residual alineado al 85 %, ya que los otros cuatro padres usan embeddings atados. El resultado se distribuye en safetensors en `bfloat16` y con la plantilla de chat oficial de Gemma 4.

Su relevancia es acotada: se trata de un merge experimental de la comunidad, con 0 descargas y 0 likes en el momento de la consulta, orientado a escritura creativa y conversacion, sin licencia declarada ni idiomas documentados. Debe evaluarse como una variante derivada de Gemma 4, no como un modelo con entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), con torre de vision y cabeza de salida no atada (`tie_word_embeddings: false`) |
| Parametros totales | 26B segun la denominacion del modelo; recuento sin verificar |
| Parametros activos | A4B, aproximadamente 4B activos segun la denominacion; sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion propia publicada por el autor, con recomendacion de fijar `output.weight` en Q8_0 o Q6_K); no se documentan otros formatos |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 53,1 GB, 1.014 tensores); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es un merge de pesos de cinco modelos Gemma 4 26B-A4B de la comunidad. Las capas del cuerpo (atencion, routers, MLP densos compartidos, expertos MoE, normalizaciones, torre de vision y embeddings de entrada) se fusionaron en precision FP32 mediante Karcher Mean sobre la hiperesfera unitaria con pesos iguales del 20 %, y despues se convirtieron a `bfloat16`.

La innovacion principal es el tratamiento de la cabeza de salida. Solo Irrlicht tiene un `lm_head.weight` entrenado por separado; los otros cuatro padres usan embeddings atados. El autor comprobo que Wicked-Stuff, Irrlicht, Orion y Fenrir-X comparten embeddings de entrada bit a bit identicos (diferencia L2 de 0,0), mientras que Kitchoon-V5.1-Clean desplaza su tabla de embeddings (diferencia L2 de 9,0048), lo que mueve el marco de embeddings fusionado una distancia L2 de 1,8385 respecto a Irrlicht. Para evitar diluir la cabeza no atada al 20 % e introducir un desajuste de marco de coordenadas, se extrajo el residual puro de Irrlicht (`delta = lm_head_irrlicht - embed_tokens_irrlicht`) y se injerto sobre el `embed_tokens.weight` fusionado. Se probaron cuatro fuerzas de retencion en BF16 completo sobre ficcion creativa de 4K tokens en conjunto reservado: 20 % (PPL 19,0748 ± 0,7854), 75 % (19,1489 ± 0,7890), 85 % (19,1766 ± 0,7904, seleccionada) y 100 % (19,2253 ± 0,7929). La diferencia entre variantes es pequena frente a la desviacion tipica, por lo que la eleccion del 85 % no supone una mejora concluyente en perplejidad.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO propias de este merge.

## Capacidades

- Generacion de texto y conversacion multi-turno, con la plantilla de chat oficial de Gemma 4 incluida.
- Entrada de imagen y texto (pipeline `image-text-to-text`), heredada de la arquitectura Gemma 4 y de la torre de vision fusionada.
- Escritura creativa y ficcion, que es el dominio declarado en las etiquetas del modelo.
- Razonamiento y generacion de codigo: no disponibles de forma explicita en la documentacion; dependen del comportamiento heredado de los padres.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo de pensamiento con etiquetas think: no disponible.

## Casos de uso

- Escritura creativa y ficcion larga: es el caso de uso declarado en las etiquetas del modelo y el dominio sobre el que el autor midio la perplejidad (ficcion de 4K tokens). Adecuado para generacion de relatos, dialogos y continuaciones narrativas con estilo consistente.
- Prototipado de asistentes conversacionales: al incluir la plantilla de chat oficial de Gemma 4, puede integrarse directamente con `transformers` para conversaciones multi-turno en entornos de prueba.
- Experimentacion con tecnicas de merge: sirve como caso de estudio reproducible de Karcher Mean con injerto residual de cabeza no atada, util para investigadores que comparan metodos de fusion de pesos.
- Analisis de imagenes con descripcion textual: el pipeline `image-text-to-text` permite tareas de captioning o descripcion de imagenes en prototipos, aunque no hay evaluacion publicada de calidad en vision.
- Evaluacion comparativa de cabezas de salida: el modelo permite reproducir el barrido de fuerzas de retencion (20 %, 75 %, 85 %, 100 %) sobre conjuntos de validacion propios para medir el efecto del injerto.
- Despliegue local con cuantizacion GGUF: existe una cuantizacion preconstruida (Degrade-One Delta-KL) publicada por el autor, adecuada para pruebas en hardware con VRAM limitada mediante llama.cpp.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones de perplejidad del autor sobre ficcion creativa de 4K tokens en conjunto reservado, usadas para elegir la variante de cabeza de salida:

| Variante de cabeza de salida | PPL en ficcion 4K (held-out) |
|---|---:|
| Karcher 5-way plano (cabeza Irrlicht al 20 %) | 19,0748 ± 0,7854 |
| Injerto alineado de cabeza no atada al 75 % | 19,1489 ± 0,7890 |
| Injerto alineado de cabeza no atada al 85 % (seleccionada) | 19,1766 ± 0,7904 |
| Injerto alineado de cabeza no atada al 100 % | 19,2253 ± 0,7929 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 53,1 GB en safetensors `bfloat16`, lo que da una referencia del orden de magnitud de los pesos en precision completa; el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles. Por el tamano del repo en BF16, la inferencia sin cuantizar requiere aceleradores de clase centro de datos (A100 80 GB, H100 80 GB) o reparto entre varias GPU; esta afirmacion es una estimacion basada en el tamano del repo, no un dato del autor.
- GPU de consumo: no confirmado. Con cuantizacion GGUF de baja precision podria caber en GPU de consumo de 24 GB (RTX 4090), pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (libreria declarada), llama.cpp (el autor indica que `convert_hf_to_gguf.py` preserva `output.weight` sin ediciones manuales, con 659 tensores GGUF), y la cuantizacion GGUF preconstruida del autor. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voidspark-26B-A4B | 26B totales / A4B (sin verificar) | no disponible | no disponible | Hugging Face, 0 descargas |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B totales / A4B (sin verificar) | no disponible | no disponible | Hugging Face (padre del merge) |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B totales / A4B (sin verificar) | no disponible | no disponible | Hugging Face (padre del merge) |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B totales / A4B (sin verificar) | no disponible | no disponible | Hugging Face (padre del merge) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado de merge sin entrenamiento propio: su comportamiento es una interpolacion de pesos de cinco variantes de la comunidad, no el de un Gemma 4 oficial.
- Sin licencia declarada: no hay autorizacion explicita de uso comercial; debe consultarse la licencia de los modelos Gemma 4 subyacentes antes de cualquier despliegue en produccion.
- Sin idiomas documentados: no se garantiza cobertura multilingue mas alla de la heredada de los padres.
- Sin evaluaciones estandar: no hay MMLU, HumanEval ni GSM8K publicados; el unico dato es perplejidad en ficcion creativa.
- Riesgo de alucinacion: no evaluado; los modelos de escritura creativa fusionados tienden a priorizar fluidez sobre precision factual.
- Diferencias de perplejidad entre variantes de cabeza de salida dentro del margen de error (±0,79), por lo que la seleccion del 85 % no es estadisticamente concluyente.
- Longitud de contexto no documentada: no debe asumirse la ventana nativa de Gemma 4 sin verificarla en `config.json`.
- Para cuantizacion GGUF se recomienda fijar `output.weight` en Q8_0 o Q6_K; cuantizaciones agresivas de esa capa degradan la fidelidad de la cabeza no atada.
- Modelo practicamente sin traccion (0 descargas, 0 likes, creado y actualizado el mismo dia): ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Cuantizacion GGUF del autor: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- Padre Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Padre ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Padre TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Padre Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Padre SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- Paper del metodo Karcher Mean: https://arxiv.org/abs/2603.04972
- Repositorio mergekit: https://github.com/arcee-ai/mergekit
