# mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF

## Resumen

AfriqueQwen3.5-4B-ful-sft-v1-GGUF es la version cuantizada en formato GGUF del modelo SaarAI/AfriqueQwen3.5-4B-ful-sft-v1, un ajuste fino supervisado (SFT) del modelo base Qwen3.5 de 4B parametros orientado al idioma fula (pulaar, fulfulde), hablado principalmente en Africa occidental y central. La cuantizacion la ha realizado mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos abiertos, y esta pensada para su uso en herramientas de inferencia local como llama.cpp u Ollama.

El modelo original parte de una arquitectura transformer densa de aproximadamente 4.200 millones de parametros (4.205.751.296 segun los pesos en safetensors), con capacidades multimodales segun los ficheros mmproj incluidos en el repositorio. El ajuste fino se ha realizado con el dataset SaarAI/ful-post-training mediante full fine-tuning, y esta declarado para los idiomas fula (ff), ingles (en) y frances (fr), una combinacion coherente con el contexto linguistico del fula en paises francoparlantes y angloparlantes de Africa occidental.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo afinado en un idioma de bajos recursos como el fula en hardware de consumo, gracias a las cuantizaciones disponibles desde Q2_K (2,1 GB) hasta f16 (8,5 GB). No obstante, la informacion publicada por el autor de la cuantizacion es escasa: se limita a los metadatos de la model card y a la lista de ficheros, sin benchmarks ni detalles de entrenamiento mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5), con componentes multimodales (ficheros mmproj) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Fula (ff), ingles (en), frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 40,2 GB (incluye todas las cuantizaciones) |
| Modelo base | SaarAI/AfriqueQwen3.5-4B-ful-sft-v1 |
| Dataset de ajuste | SaarAI/ful-post-training |
| Metodo de ajuste | Full fine-tuning (SFT) con llama-factory |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso derivado de la familia Qwen3.5, con 4.205.751.296 parametros. El repositorio incluye ficheros mmproj (multi-modal projector) en Q8_0 y f16, lo que indica que el modelo base incorpora algun componente multimodal, presumiblemente vision, aunque la model card no detalla que modalidades cubre ni como se ha entrenado esa parte.

El ajuste fino se ha realizado mediante full fine-tuning supervisado (SFT) usando llama-factory sobre el dataset SaarAI/ful-post-training, orientado al idioma fula. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO posteriores al SFT. Tampoco se documentan innovaciones tecnicas especificas del ajuste (por ejemplo, decodificacion especulativa o atencion lineal). La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), con variantes ponderadas/imatrix publicadas en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en fula, ingles y frances, segun los idiomas declarados en la model card.
- Ajuste especifico para el dominio linguistico del fula (pulaar, fulfulde), un idioma de bajos recursos.
- Capacidades multimodales potenciales derivadas de los ficheros mmproj incluidos, aunque no se detalla en la informacion disponible que modalidades cubre exactamente.
- Uso conversacional: la model card incluye la etiqueta "conversational" y el pipeline declarado en los metadatos de Hugging Face es de tipo conversacional.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Traduccion y generacion de contenido en fula: el modelo puede redactar y traducir textos entre fula, frances e ingles, aprovechando el ajuste SFT especifico sobre el dataset ful-post-training; es adecuado para organizaciones que necesitan contenido en un idioma de bajos recursos donde los modelos generalistas rinden peor.
- Atencion al cliente en fula: permite construir asistentes conversacionales multi-turno para usuarios fulaparlantes en paises de Africa occidental, desplegables en local con cuantizaciones Q4 o Q5 en hardware modesto.
- Educacion y alfabetizacion: generacion de materiales didacticos, ejercicios y explicaciones en fula para programas educativos, con la ventaja de que el modelo cabe en equipos de consumo y puede ejecutarse sin conexion.
- Preservacion linguistica y digitalizacion: apoyo a la creacion de corpus y contenidos digitales en fula, un idioma con escasa representacion en internet, mediante generacion asistida y traduccion.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones desde 2,1 GB (Q2_K) hasta 3,2 GB (Q5_K_M), el modelo puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada de gama alta, util para ONG y proyectos de campo.
- Investigacion en PLN multilingue: servir como linea base afinada para experimentos sobre rendimiento en idiomas de bajos recursos y para comparar estrategias de cuantizacion en dichos idiomas.
- Asistencia bilingue frances-fula: atencion en servicios publicos o sanitarios en regiones donde el frances es lengua administrativa y el fula lengua comunitaria, con capacidad de alternar entre ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,1 GB (Q2_K), 2,8 GB (Q4_K_M), 3,2 GB (Q5_K_M), 4,6 GB (Q8_0) y 8,5 GB (f16). A estos valores hay que sumar la memoria para la cache KV segun la longitud de contexto.
- Ficheros mmproj adicionales: 0,5 GB (Q8_0) y 0,8 GB (f16) si se usan las capacidades multimodales.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4 y Q5; una RTX 3060, RTX 4060 o superior es suficiente. Para f16 se recomienda una GPU con 10-12 GB o mas (RTX 3080/4080, A100, H100).
- Cabe en GPU consumer: si, practicamente en todas las cuantizaciones excepto f16 en GPUs de gama baja.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destacados | Licencia | Formato |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-ful-sft-v1 (este) | 4,2B | no disponible | fula, en, fr | CC-BY-4.0 | GGUF, safetensors |
| Qwen3.5-4B (base, sin ajuste fula) | aproximadamente 4B | no disponible | multilingue general | no disponible | safetensors, GGUF |
| Modelos afinados en idiomas africanos de tamano similar | no disponible | no disponible | segun modelo | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay benchmarks, ni detalles de contexto, ni documentacion del dataset de entrenamiento, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente mayor en un idioma de bajos recursos como el fula por la menor disponibilidad de datos de entrenamiento de calidad.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgos ni de seguridad.
- Limitaciones de idioma: aunque se declaran fula, ingles y frances, no se especifica el nivel de competencia en cada uno ni si el ajuste ha podido degradar capacidades en ingles o frances respecto al modelo base.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Qwen3.5 original, que pueden imponer restricciones adicionales.
- El modelo es una cuantizacion: las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en un idioma de bajos recursos; se recomienda Q4_K_M o superior para produccion.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deberia asumirse su disponibilidad en produccion sin validacion previa.
- El repositorio ocupa 40,2 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF
- Modelo base: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-ful-sft-v1
- Dataset de ajuste: https://huggingface.co/datasets/SaarAI/ful-post-training
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#AfriqueQwen3.5-4B-ful-sft-v1-GGUF
- Guia de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la cuantizacion: https://www.nethype.de/
