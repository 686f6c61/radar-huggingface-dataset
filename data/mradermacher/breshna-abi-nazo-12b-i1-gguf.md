# mradermacher/Breshna-ABI-Nazo-12B-i1-GGUF

## Resumen

Breshna-ABI-Nazo-12B-i1-GGUF es la distribucion cuantizada en formato GGUF, generada por mradermacher, del modelo nassimjp/Breshna-ABI-Nazo-12B. Se trata de un modelo de lenguaje de 12.000 millones de parametros orientado a pastun (ps) e ingles, entrenado mediante ajuste fino con LoRA y Unsloth sobre una base de la familia Gemma 4 y con soporte multimodal (vision-lenguaje, image-text-to-text). Incluye un modo de razonamiento etiquetado por el autor como "3-level-reasoning" (etiquetas think).

La relevancia de esta publicacion radica en dos factores. Primero, el modelo base cubre un nicho poco atendido: el pastun, idioma con escasa representacion en los grandes modelos abiertos, para el que se ofrece un modelo conversacional instruido de 12B con capacidades de vision. Segundo, esta variante de mradermacher aplica cuantizacion ponderada con imatrix (tipo i1), lo que permite ejecutar el modelo en hardware de consumo con perdidas de calidad controladas frente a los pesos originales en fp16.

El repositorio GGUF ocupa 140,4 GB, aunque cada archivo individual de cuantizacion pesa entre 4,9 GB y 7,1 GB. La licencia es Apache 2.0 y los pesos se distribuyen en el formato propio de llama.cpp. El modelo muestra 0 descargas y 0 me gusta en el momento de la consulta, por lo que se trata de una publicacion reciente y sin adopcion constatada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (gemma4-unified), multimodal vision-lenguaje; ajuste fino con LoRA y Unsloth/TRL sobre el modelo base |
| Parametros totales | 12.000 millones (segun el nombre del modelo); recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q4_K_S y el resto de la familia de cuantizaciones del autor (ver detalles abajo); el README cita tambien Q2_K, IQ3_XS, Q3_K_S/M/L, Q4_K_M, Q5_K_M/S, Q6_K, IQ2_XXS/XS/S/M, IQ4_NL/XS, Q4_0, Q4_1, IQ3_S |
| Idiomas soportados | pastun (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); el modelo base original en safetensors/fp16 |

Detalle de cuantizaciones i1 con tamano publicado en el README:

| Cuantizacion | Tamano (GB) | Nota del autor |
|---|---|---|
| imatrix | 0,1 | fichero imatrix para crear cuantizaciones propias |
| i1-Q2_K | 4,9 | el autor sugiere que IQ3_XXS puede ser mejor |
| i1-IQ3_XXS | 4,9 | calidad inferior |
| i1-IQ3_M | 5,8 | - |
| i1-Q4_K_S | 7,1 | optima relacion tamano/velocidad/calidad |

## Arquitectura y entrenamiento

El modelo base es nassimjp/Breshna-ABI-Nazo-12B, descrito en sus etiquetas como de arquitectura gemma4 / gemma4-unified, multimodal y vision-lenguaje (image-text-to-text). El proceso de entrenamiento que indican las etiquetas del repositorio incluye ajuste fino (fine-tuning), instruction-tuning, uso de LoRA, Unsloth y TRL, con pesos en fp16 y safetensors. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La capa anadida por mradermacher es la cuantizacion ponderada con matriz de importancia (imatrix), marcada como quantize_version 2 y output_tensor_quantised 1, con conversion desde Hugging Face (convert_type: hf). Al tratarse de un modelo de vision, el README indica que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas, no en este. El modelo base declara un esquema de razonamiento en tres niveles (3-level-reasoning) mediante etiquetas think, segun las etiquetas del autor.

## Capacidades

- Generacion de texto conversacional e instruido, con modo de razonamiento en tres niveles mediante etiquetas think.
- Comprension de imagenes y texto (vision-lenguaje, image-text-to-text), heredada del modelo base multimodal.
- Razonamiento multi-paso y tareas de resolucion de problemas, segun las etiquetas reasoning y 3-level-reasoning.
- Soporte bilingue pastun (ps) e ingles (en), con enfasis declarado en el pastun.
- Uso como modelo de chat con plantilla de conversacion (pipeline text-generation, etiqueta conversational).
- Compatible con endpoints (etiqueta endpoints_compatible) y con el ecosistema transformers.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, audio ni generacion de codigo especializada.

## Casos de uso

- Atencion al ciudadano en pastun: el modelo permite atender consultas en pastun con respuestas en el mismo idioma, algo poco cubierto por los modelos abiertos generalistas; su ajuste instruido y su tamano de 12B lo hacen ejecutable en servidores modestos.
- Traduccion y asistencia bilingue pastun-ingles: para organismos humanitarios, medios o administraciones que necesitan traduccion y redaccion entre ambos idiomas con un modelo desplegable en local.
- Procesamiento de documentos con imagenes en regiones de habla pastun: al ser vision-lenguaje, puede extraer y resumir informacion de formularios, carteles o capturas en pastun combinados con texto en ingles.
- Educacion y tutoria en pastun: generacion de explicaciones, ejercicios y resumenes adaptados al idioma, con el modo de razonamiento para problemas matematicos o logicos sencillos.
- Analisis de redes sociales y prensa en pastun: clasificacion, resumen y extraccion de temas de contenido textual y visual, ejecutandose en local por la sensibilidad de los datos.
- Despliegue en entornos con recursos limitados: las cuantizaciones i1-Q4_K_S (7,1 GB) e i1-IQ3_M (5,8 GB) permiten inferencia en una GPU de consumo con 8-12 GB de VRAM, adecuado para prototipos y pruebas.
- Investigacion sobre modelos de bajo recurso: el modelo sirve como base para experimentos de ajuste fino o evaluacion de calidad en pastun, con la ventaja de la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (a partir del tamano de los ficheros GGUF, sin contar el mmproj de vision): aproximadamente 5-6 GB para i1-Q2_K o i1-IQ3_XXS; 6-7 GB para i1-IQ3_M; 8-9 GB para i1-Q4_K_S (7,1 GB de pesos mas overhead de contexto y KV cache). Si se usa el modo vision, hay que anadir la memoria del fichero mmproj y del codificador de imagen, cuyo tamano no esta disponible.
- GPU recomendadas: para cuantizaciones Q4 y superiores, tarjetas con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) son suficientes; para mayor velocidad o contextos largos, A100 o H100 no son necesarias, pero aceleran la inferencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q2/Q3, y en tarjetas de 12 GB o mas con Q4_K_S o superiores.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama, LM Studio, y servidores compatibles con GGUF via llama.cpp; para el modelo base en safetensors, transformers y vLLM/TGI.
- Latencia y throughput estimados: no disponible; dependera de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breshna-ABI-Nazo-12B-i1-GGUF (este) | 12B (no verificado) | no disponible | ps, en | Apache 2.0 | GGUF en Hugging Face |
| nassimjp/Breshna-ABI-Nazo-12B (base) | 12B (no verificado) | no disponible | ps, en | Apache 2.0 | safetensors fp16 en Hugging Face |
| mradermacher/Breshna-ABI-Nazo-12B-GGUF (cuantizaciones estaticas) | 12B (no verificado) | no disponible | ps, en | Apache 2.0 | GGUF estaticos, incluye mmproj |
| Modelos generalistas de 12B de la familia Gemma | ~12B | no disponible | multilingue | licencia propia de Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo para incluir en la tabla, ya que no se han publicado benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de 12B, agravado en un idioma de bajo recurso como el pastun, donde los datos de entrenamiento suelen ser escasos.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero cabe esperar sesgos derivados de los datos y del modelo base Gemma.
- Cobertura de idiomas limitada a pastun e ingles; no se garantiza un buen comportamiento en otros idiomas.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM de forma estricta.
- En el modo multimodal, los ficheros mmproj se alojan en el repositorio de cuantizaciones estaticas, no en este; hay que descargarlos aparte para usar vision.
- Las cuantizaciones Q2_K e IQ3_XXS tienen 4,9 GB y calidad reducida segun el propio autor; para produccion se recomienda i1-Q4_K_S o superior.
- El repositorio ocupa 140,4 GB en total; conviene descargar solo la cuantizacion deseada.
- El modelo base no documenta longitudes de contexto ni datos de entrenamiento, lo que dificulta evaluar su robustez en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incluido bajo Gemma puede arrastrar condiciones adicionales; se recomienda revisar la licencia del modelo base antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Breshna-ABI-Nazo-12B-i1-GGUF
- Modelo base: https://huggingface.co/nassimjp/Breshna-ABI-Nazo-12B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Breshna-ABI-Nazo-12B-GGUF
- Pagina auxiliar de descargas del autor: https://hf.tst.eu/model#Breshna-ABI-Nazo-12B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
