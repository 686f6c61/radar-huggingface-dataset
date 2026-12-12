# mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF

## Resumen

llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized, que a su vez deriva de Llama 3 8B Instruct de Meta. El modelo base aplica dos tecnicas de interpretabilidad mecanica y seguridad: "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) y ortogonalizacion de pesos, orientadas a reducir las negativas del modelo a peticiones que el alineamiento original bloquea. El repositorio es, por tanto, una distribucion de pesos cuantizados, no un modelo entrenado desde cero.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de cuantizacion con imatrix (importancia matricial) sobre un modelo de 8.030.261.248 parametros, con un catalogo de 24 variantes que van desde IQ1_S (2,1 GB) hasta Q6_K, lo que permite ejecutar el modelo en hardware muy modesto. Por otro lado, ilustra el ecosistema de modelos "abliterated", una linea de trabajo controvertida dentro de la IA open source que busca medir y modificar los mecanismos internos de rechazo de los modelos alineados.

El modelo conserva la arquitectura transformer decoder-only de Llama 3 8B, con 8.000 millones de parametros, contexto nativo de 8.192 tokens y licencia Llama 3. Los idiomas declarados se limitan al ingles. La ficha describe las caracteristicas tecnicas de la cuantizacion y advierte de las implicaciones de seguridad y licencia del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), densa, no MoE |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredado de Llama 3 8B; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (24 variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (i1, con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 93,8 GB (todas las variantes) |
| Metodo de cuantizacion | imatrix / weighted quants, quantize_version 2, output_tensor_quantised 1 |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3 8B Instruct, un transformer decoder-only denso con 8.000 millones de parametros, atencion multi-cabeza con grouped-query attention y normalizacion RMSNorm. Sobre esa base, el autor del modelo original (Ravindudil5han) aplica tecnicas de interpretabilidad mecanica: abliteration, que identifica y sustrae la direccion de activacion asociada al rechazo, y ortogonalizacion de pesos, que proyecta los pesos fuera de esa direccion para reducir la interferencia con el comportamiento general. No se dispone de informacion sobre el volumen de datos de entrenamiento adicional ni sobre si hubo fine-tuning con RLHF o DPO en esta variante.

La aportacion de mradermacher es exclusivamente de cuantizacion. El repositorio incluye un fichero imatrix (0,1 GB) generado a partir de datos de calibracion, que se usa para ponderar la importancia de cada tensor durante la cuantizacion y mejorar la calidad de las variantes de baja precision. Las cuantizaciones i1 (IQ) suelen ofrecer mejor relacion calidad/tamano que las Q estandar de tamano equivalente, segun las propias notas del autor. El proceso se realizo con quantize_version 2 y salida con tensores cuantizados.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste instruct de Llama 3 8B.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo y explicaciones tecnicas a nivel de modelo de 8B.
- Reduccion de rechazos ante peticiones que el modelo alineado original bloquea, gracias a la abliteration (comportamiento objetivo de la tecnica, no una garantia).
- Ejecucion local en CPU y GPU mediante llama.cpp y derivados, gracias al formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo en infraestructura de inferencia.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio, tool calling nativo ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanica: comparar las activaciones y los pesos del modelo abliterated con el Llama 3 8B Instruct original para estudiar donde reside la direccion de rechazo y como afecta la ortogonalizacion al resto de capacidades.
- Evaluacion de seguridad de tecnicas de desalineamiento: usar el modelo como sujeto de pruebas en pipelines de red teaming que midan la tasa de cumplimiento ante prompts maliciosos frente a la version alineada.
- Despliegue local en hardware de consumo: las variantes Q4_K_M (5,0 GB) o IQ4_XS (4,5 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM o en CPU con 8-16 GB de RAM, util para prototipos sin conexion.
- Generacion de texto creativo sin filtros en entornos controlados: escritura de ficcion, guiones o dialogos donde el alineamiento estandar produce negativas excesivas, siempre con revision humana.
- Experimentos de cuantizacion comparada: el catalogo de 24 variantes con imatrix permite medir la degradacion de perplejidad y calidad entre IQ1 y Q6_K sobre el mismo modelo base.
- Base para fine-tuning ligero: partir de una cuantizacion de alta precision (Q6_K) o del modelo en safetensors para adaptaciones con LoRA en tareas de dominio especifico en ingles.
- Docencia y divulgacion: demostrar en un aula o taller el funcionamiento de la cuantizacion GGUF y de las tecnicas de abliteration con un modelo de 8B que cabe en un portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): IQ1_S ~2,1 GB; IQ2_M ~3,0 GB; IQ3_M ~3,9 GB; IQ4_XS ~4,5 GB; Q4_K_M ~5,0 GB; Q5_K_M y Q6_K por encima de 5,5 GB (el tamano exacto de Q5_K_M y Q6_K no figura en el fragmento disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para las variantes medias y altas; A100 o H100 solo si se sirven muchas peticiones concurrentes o se usa el modelo en safetensors.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con IQ3_M o IQ4_XS, y con holgura en cualquier GPU de 8 GB o mas con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI requieren los pesos en safetensors del modelo base, no las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (i1-GGUF) | 8,03 B | 8.192 (heredado) | llama3 | GGUF (24 variantes) | Cuantizacion imatrix de un modelo abliterated |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 | llama3 | safetensors, GGUF | Modelo alineado original; rechaza peticiones daninas |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE) | no disponible | no disponible | GGUF | Alternativa abliterated de mayor tamano y arquitectura MoE |
| Llama 3.1 8B Instruct (Meta) | 8,03 B | 128.000 | llama3 | safetensors, GGUF | Version posterior con contexto mucho mayor y alineamiento estandar |

## Limitaciones y advertencias

- El objetivo declarado de la abliteration es reducir los rechazos del modelo; esto implica que puede generar contenido danino, ofensivo o ilegal si se le solicita. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo elevado de alucinacion, agravado en las cuantizaciones de baja precision (IQ1, IQ2, Q2_K), que el propio autor etiqueta como "for the desperate" o "very low quality".
- La ortogonalizacion de pesos puede degradar capacidades no relacionadas con el rechazo; no hay benchmarks publicados que cuantifiquen esa perdida.
- Soporte limitado al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Llama 3 Community License: permite uso comercial con condiciones (incluida la clausula de 700 millones de usuarios mensuales y obligaciones de atribucion); requiere revisar el texto completo antes de produccion.
- El repositorio pesa 93,8 GB en total; descargar solo la variante necesaria para evitar consumo innecesario de disco y ancho de banda.
- El modelo no incluye salvaguardas de seguridad propias; cualquier despliegue en produccion debe incorporar moderacion externa.
- La fecha de creacion indicada (diciembre de 2026) es la que figura en los metadatos de Hugging Face y no se ha verificado de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF
- Modelo base: https://huggingface.co/Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#llama-3-8b-instruct-abliterated-Orthogonalized-i1-GGUF
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Modelo abliterated comparable de mradermacher: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
