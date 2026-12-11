# mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Jumping-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario mradermacher. Se trata de una derivacion no oficial del modelo base master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored, que a su vez parece construirse sobre la familia Qwen3.5 con un proceso de "descensura" (eliminacion o relajacion de los filtros de rechazo alineados). El modelo cuenta con 9.197.093.888 parametros totales (aproximadamente 9,2 mil millones) y un tamano de repositorio de 14,1 GB, coherente con un conjunto de cuantizaciones que van desde IQ1_S hasta Q6_K.

La relevancia de esta ficha es limitada y debe enmarcarse con cautela: el repositorio no incluye model card descriptiva mas alla de metadatos tecnicos de cuantizacion, no declara licencia, no declara idiomas y no proporciona informacion sobre arquitectura, entrenamiento ni benchmarks. Las etiquetas disponibles (gguf, imatrix, conversational, endpoints_compatible) indican que se genero con cuantizacion ponderada mediante imatrix y que esta pensado para inferencia conversacional en llama.cpp y entornos compatibles con endpoints.

El modelo se publico el 11 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes. Toda la informacion tecnica que sigue procede exclusivamente de los metadatos del repositorio y de la model card del autor; cualquier dato no presente se marca como "no disponible" y no debe inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Qwen3.5, segun el nombre; sin confirmar en la model card) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |
| Tamano del repositorio | 14,1 GB |
| Etiquetas | gguf, endpoints_compatible, region:us, imatrix, conversational |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "Qwen3.5" sugiere que el modelo original se construyo sobre la familia Qwen3.5 de Alibaba, pero la model card no confirma arquitectura, numero de capas, dimensiones de atencion ni tipo de atencion (completa, lineal o hibrida). Tampoco se documenta el proceso de "descensura" aplicado por master-is-six: no se especifica si se trato de un fine-tuning con DPO, un ajuste supervisado con datos sin filtro, o una modificacion de la plantilla de rechazo.

En cuanto al proceso de cuantizacion, la cabecera de la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversion se hizo desde pesos en formato Hugging Face a GGUF. La etiqueta `imatrix` indica que se emplearon matrices de importancia para cuantizacion ponderada, una tecnica que reduce la perdida de calidad en cuantizaciones agresivas (IQ1, IQ2, IQ3) al ponderar los tensores segun su impacto en la salida. No se especifica el corpus de calibracion usado para generar la imatrix.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` sugiere uso en dialogos multi-turno, aunque no se documenta la plantilla de chat ni el formato de prompt.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse a traves de infraestructuras de inferencia compatibles con la API de Hugging Face.
- Ejecucion en llama.cpp y derivados: el formato GGUF permite inferencia en CPU y GPU con llama.cpp, Ollama y otros motores compatibles.
- Cuantizaciones de muy baja precision: la presencia de IQ1_S, IQ1_M e IQ2_XXS permite ejecutar el modelo en hardware con VRAM muy limitada, a costa de degradacion de calidad.
- Capacidades especificas (razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue): no disponibles; la model card no documenta ninguna.
- Modo "uncensored": el nombre indica que se relajaron los filtros de rechazo del modelo base, pero no se especifica el metodo ni el alcance.

## Casos de uso

- Experimentacion en local con hardware limitado: las cuantizaciones IQ1_S e IQ2_XXS permiten cargar los 9,2 B de parametros en equipos con 4-6 GB de VRAM o incluso en CPU, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Evaluacion de modelos "descensurados" en investigacion de alineacion: util para estudiar como cambia el comportamiento de rechazo respecto al modelo base, siempre que se respeten las politicas de uso aplicables.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el formato GGUF permiten integrar el modelo en un servidor llama.cpp con API compatible con OpenAI para pruebas de chatbot.
- Despliegue en entornos air-gapped: al ser un archivo GGUF autocontenido, puede ejecutarse sin conexion a internet, util en entornos con requisitos de privacidad estrictos.
- Benchmarking de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion, lo que permite comparar la degradacion de perplejidad entre IQ1, IQ2, Q3, Q4, Q5 y Q6 sobre el mismo modelo base.
- Filtrado y moderacion de contenido generado: dado el caracter "uncensored", puede emplearse como generador adversarial para probar sistemas de moderacion y clasificadores de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y tamano de 9,2 B):
  - IQ1_S / IQ1_M: aproximadamente 2,5-3,5 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 3,5-4,5 GB.
  - Q3_K_S / IQ3_XXS / IQ3_XS / IQ3_S / Q3_K_M / IQ3_M / Q3_K_L: aproximadamente 4,5-6 GB.
  - Q4_0 / Q4_1 / Q4_K_S / IQ4_XS / small-IQ4_NL / Q4_K_M: aproximadamente 6-7 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 7-8 GB.
  - Q6_K: aproximadamente 8-9 GB.
- GPU recomendadas: no disponibles en la documentacion. Para cuantizaciones Q4 o superiores se requiere una GPU con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070); para Q6_K se recomienda 10-12 GB (RTX 3080, RTX 4070). Para IQ1/IQ2 cabe en GPUs de 4-6 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q6_K con GPUs de gama media-alta; las cuantizaciones IQ1 e IQ2 caben en GPUs de gama baja.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a aspectos estructurales y de disponibilidad.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF | 9,2 B | no disponible | GGUF (24 cuantizaciones) | no disponible | Hugging Face, 0 descargas |
| Modelo base master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored | 9,2 B (presumible) | no disponible | safetensors (presumible) | no disponible | Hugging Face |
| Familia Qwen3.5 (modelos oficiales) | no disponible | no disponible | safetensors, GGUF | no disponible | Hugging Face |

No se conocen alternativas comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card descriptiva, ni ficha de entrenamiento, ni datos de evaluacion; esto impide validar el comportamiento del modelo en produccion.
- Licencia no declarada: sin licencia explicita, el uso comercial es juridicamente incierto y debe consultarse con el autor del modelo base antes de cualquier despliegue.
- Modelo "uncensored": la relajacion de filtros de rechazo puede producir contenido inapropiado, ofensivo o peligroso; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se ha evaluado; al ser una derivacion no oficial, no hay garantias de fidelidad factual.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Contexto no declarado: no se puede planificar el uso en tareas de contexto largo.
- Cuantizaciones agresivas (IQ1, IQ2): la perdida de calidad respecto al modelo original puede ser significativa y no esta medida.
- Origen no verificado: el autor de la cuantizacion (mradermacher) no es el autor del modelo base; no hay garantia de que la conversion sea fiel.
- Fecha de publicacion futura (diciembre de 2026): los metadatos deben tratarse con cautela.
- Sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
