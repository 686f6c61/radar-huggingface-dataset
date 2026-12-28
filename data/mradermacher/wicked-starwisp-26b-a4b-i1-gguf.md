# mradermacher/Wicked-Starwisp-26B-A4B-i1-GGUF

## Resumen

Wicked-Starwisp-26B-A4B-i1-GGUF es la distribucion en formato GGUF, cuantizada por mradermacher con metodo imatrix (variante i1), del modelo Wicked-Starwisp-26B-A4B publicado por armstrong64. El modelo subyacente es un merge construido con mergekit a partir de un modelo de arquitectura Gemma 4 con cabeza de salida desacoplada (untied-head), orientado a escritura creativa y conversacion en ingles. Los metadatos del Hub indican 25.971.339.550 parametros totales, y la nomenclatura A4B apunta a una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros activos.

La relevancia practica de esta ficha no esta en el modelo original sino en el paquete de cuantizaciones: mradermacher ofrece 24 variantes i1 desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB), lo que permite ejecutar un modelo de ~26.000 millones de parametros en GPUs de consumo y en CPU, algo inviable con los pesos completos en precision original. El repositorio ocupa 309,0 GB en total y acumula 7901 descargas desde su creacion el 25 de diciembre de 2026.

Conviene senalar de entrada que la model card no documenta licencia, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que cualquier evaluacion de idoneidad en produccion requiere pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (etiqueta `gemma4`), con cabeza de salida desacoplada (`untied-head`) y nomenclatura MoE A4B (no confirmado en la documentacion) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B segun la nomenclatura A4B; no confirmado explicitamente |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (`en` en los metadatos del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo transformado con `convert_type: hf`); el modelo base usa safetensors en transformers |

## Arquitectura y entrenamiento

El modelo base `armstrong64/Wicked-Starwisp-26B-A4B` es un merge generado con mergekit, segun las etiquetas del repositorio (`mergekit`, `merge`, `gemma4`, `untied-head`). La etiqueta `gemma4` indica que la arquitectura de partida pertenece a la familia Gemma 4 de Google, y `untied-head` senala que la matriz de proyeccion de salida no se comparte con la matriz de embeddings, un ajuste frecuente en merges orientados a escritura creativa para preservar identidades y estilos del vocabulario. El sufijo A4B del nombre sugiere una configuracion de mezcla de expertos con unos 4.000 millones de parametros activos sobre 26.000 millones totales, aunque la model card disponible no lo confirma explicitamente.

Esta publicacion concreta no es un modelo entrenado sino un proceso de cuantizacion en dos pasos: primero se genero un fichero imatrix (`Wicked-Starwisp-26B-A4B.imatrix.gguf`, 0,2 GB) a partir de los datos a los que tuvo acceso el cuantizador y despues se produjeron las variantes i1 con cuantizacion ponderada por importancia. El campo `output_tensor_quantised: 1` y `quantize_version: 2` de los metadatos internos documentan el pipeline. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, porque el modelo es un merge y no un entrenamiento desde cero.

## Capacidades

- Generacion de texto en ingles, con foco declarado en escritura creativa (`creative-writing`) y uso conversacional.
- Conversacion multi-turno: el tag `conversational` figura en los metadatos del modelo base.
- Capacidad multimodal: la model card indica explicitamente "This is a vision model" y remite a los ficheros mmproj del repositorio estatico. La inferencia de vision requiere esos ficheros, que no estan en esta publicacion i1.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el paquete cumple los requisitos para despliegue gestionado tipo Inference Endpoints.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): no disponible.
- Multilingue: no disponible; los metadatos solo declaran ingles.

## Casos de uso

- Escritura creativa asistida en local: el modelo esta etiquetado como `creative-writing` y el merge con cabeza desacoplada busca preservar la fidelidad estilistica del vocabulario; con la variante Q5_K_M (19,7 GB) se puede ejecutar en una RTX 4090 o A6000 para generar narrativa, dialogos y reescrituras sin salida a la nube.
- Prototipado de asistentes conversacionales con requisitos de privacidad: al correr con llama.cpp u Ollama sobre hardware propio, el texto de usuario no sale del entorno; la variante Q4_K_M (17,3 GB) es el compromiso recomendado por el autor entre tamano y calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes i1 mas un imatrix, lo que permite construir bancos de pruebas internos de perplejidad y calidad subjetiva frente a las cuantizaciones estaticas del repo `Wicked-Starwisp-26B-A4B-GGUF`, y elegir el punto de la curva tamano/calidad para un despliegue concreto.
- Generacion de contenido en entornos sin GPU dedicada: las variantes IQ2_XS (10,2 GB) o IQ3_XS (12,1 GB) caben en GPUs de 12-16 GB o incluso en inferencia hibrida CPU+GPU con llama.cpp, aunque con perdida de calidad apreciable segun las advertencias del propio cuantizador.
- Servidor de inferencia on-premise para tareas de redaccion: la etiqueta `endpoints_compatible` y el formato GGUF permiten cargarlo con llama.cpp server, Ollama u otras vias basadas en GGUF; conviene limitar la exposicion a usuarios internos dada la ausencia de licencia documentada.
- Integracion con pipelines de vision en local: si se copian los ficheros mmproj del repositorio estatico, la variante Q4_K_M puede usarse para tareas que combinen imagen y texto (descripcion de imagenes, generacion de pie de foto) siempre que una GPU de al menos 24 GB este disponible en ese nodo.
- Afinado de la calibracion para nuevos merges: el fichero imatrix publicado (0,2 GB) permite a otros tecnicos reproducir las cuantizaciones i1 del modelo con su propia pipeline de llama.cpp, sin partir de los tensores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, perplejidad ni comparativas numericas. El unico dato grafico referenciado es el grafico de perplejidad de tipos de cuantizacion de ikawrakow enlazado desde el README, que es generico para GGUF y no especifico de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (los tamanos de fichero coinciden aproximadamente con el hueco de memoria necesario, sumando 1-4 GB de sobrecarga por el contexto):
  - i1-IQ1_S: ~8,6 GB de pesos; requiere al menos 10-12 GB de VRAM para contexto corto.
  - i1-IQ2_XXS a i1-IQ2_M: 9,6 a 10,8 GB.
  - i1-IQ3_S / i1-Q3_K_M: 12,6 a 13,7 GB.
  - i1-IQ4_XS a i1-Q4_K_M: 14,4 a 17,3 GB.
  - i1-Q5_K_M: 19,7 GB.
  - i1-Q6_K: 23,3 GB, equivalente practico a Q6_K estatico segun el autor.
- GPU recomendadas:
  - RTX 3090 o RTX 4090 (24 GB): caben hasta i1-Q6_K (23,3 GB) con contexto corto, o Q5_K_M con margen. Son las opciones consumer concretas mas razonables para las variantes de calidad.
  - RTX 4070 Ti / 4080 (12-16 GB): caben i1-IQ3_S (12,6 GB) o i1-IQ4_XS (14,4 GB) respectivamente.
  - A100 40 GB, H100 80 GB y L40S 48 GB: admiten las variantes de mayor calidad con contexto amplio, aunque esta publicacion es GGUF, pensada para llama.cpp y no para TensorRT-LLM o vLLM con tensores originales.
- Cabe en GPU consumer: si, tal como se detalla arriba, para la practica totalidad de las variantes i1 salvo con contextos muy largos.
- Opciones de despliegue: llama.cpp (referencia del formato GGUF), Ollama, llama-cpp-python y cualquier servidor GGUF compatible; vLLM y TGI no son la via habitual para GGUF i1 y para esos motores seria preferible el modelo base en safetensors. La model card apunta a los README de TheBloke como guia de uso y concatenacion de ficheros multiparte.
- Latencia y throughput: no disponible; el autor no publica mediciones. Como orientacion no medida, con 4.000 millones de parametros activos estimados el coste por token deberia ser inferior al de un modelo denso de 26.000 millones, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Starwisp-26B-A4B-i1-GGUF (este) | ~26B totales, ~4B activos segun nombre | no disponible | GGUF i1 (24 variantes) | no disponible | Hugging Face, 7901 descargas |
| Wicked-Starwisp-26B-A4B-GGUF (cuantizaciones estaticas de mradermacher) | misma arquitectura | no disponible | GGUF estaticas + mmproj | no disponible | Hugging Face, referenciado en la model card |
| armstrong64/Wicked-Starwisp-26B-A4B (original) | 25,97B totales | no disponible | safetensors via transformers | no disponible | Hugging Face, modelo base declarado |
| Gemma 4 (modelo de partida, segun etiqueta `gemma4`) | no disponible para esta version | no disponible | no disponible | no disponible en esta informacion | no disponible |

No se dispone de datos suficientes para comparar rendimiento en benchmarks con alternativas de la misma categoria; las filas anteriores reflejan unicamente la relacion entre el original, el paquete GGUF estatico y esta publicacion i1.

## Limitaciones y advertencias

- Ausencia de licencia documentada: ni la ficha del Hub ni la model card indican terminos de uso. No debe asumirse permiso de uso comercial hasta verificar la licencia del modelo base que haya heredado.
- Solo ingles: los metadatos declaran `language: en`; no hay evidencia de competencia en castellano ni en otros idiomas.
- Longitud de contexto desconocida: no hay dato del contexto nativo; asumir contextos amplios sin pruebas puede degradar gravemente la calidad.
- Riesgo de alucinacion propio de los merges: los modelos obtenidos por merging con mergekit no se entrenan especificamente para adherencia factual y tienden a una mayor deriva cuando se les exige precision; requieren validacion humana en tareas de datos.
- Cuantizaciones agresivas: las variantes por debajo de Q3 (IQ1, IQ2, Q2_K_S) llevan advertencias explicitas del propio cuantizador ("for the desperate", "very low quality", "mostly desperate"). No deben usarse en produccion sin medir la perdida frente a Q4_K_M o superiores.
- Vision no incluida: la model card declara que es un modelo de vision, pero los ficheros mmproj residen en el repositorio estatico, no en esta publicacion i1; sin ellos, la entrada multimodal no funciona.
- Merge no auditado: al ser un merge no existe una model card con dataset, sesgos o evaluaciones de seguridad del modelo subyacente; los sesgos del original se heredan sin control documentado.
- Repositorio de 309,0 GB: la descarga completa es inviable para la mayoria de equipos; conviene descargar solo una o dos variantes especificas, preferiblemente Q4_K_M o Q5_K_M, y el fichero imatrix si se va a re-cuantizar.
- Compatibilidad de la arquitectura Gemma 4: verificar que la version de llama.cpp u Ollama instalada soporta esta arquitectura y el esquema untied-head antes de desplegar; una version antigua puede fallar al cargar los tensores.
- Sin mediciones de rendimiento: no hay datos de latencia, throughput ni consumo de memoria en contexto cargado; cualquier presupuesto de infraestructura debe validarse con mediciones propias.

## Enlaces

- Repositorio i1-GGUF en Hugging Face: https://huggingface.co/mradermacher/Wicked-Starwisp-26B-A4B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Wicked-Starwisp-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Starwisp-26B-A4B
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#Wicked-Starwisp-26B-A4B-i1-GGUF
- Guia de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de solicitudes y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Grafico de tipos de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones GGUF: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
