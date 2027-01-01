# mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF

## Resumen

Llama-3.3-70B-Instruct-Faithful-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful, un ajuste fino de Llama 3.3 70B Instruct de Meta orientado a resumen fiel y a la reduccion de alucinaciones. El encargado de las cuantizaciones es mradermacher, que publica una coleccion de archivos GGUF estaticos de distintos niveles de precision (de Q2_K a Q8_0) para facilitar la ejecucion local con llama.cpp y herramientas compatibles.

El modelo hereda la arquitectura transformer de Llama 3.3 con 70.553.706.560 parametros totales y fuente abierta bajo licencia llama3.3. Su relevancia radica en que es una cuantizacion lista para produccion de un modelo de 70B pensado especificamente para tareas de resumen con faithfulness, publicada de forma continua y con 5.524 descargas en el Hub.

El pipeline declarado es summarization, el idioma soportado es ingles y los archivos GGUF cubren desde 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0), lo que permite desplegarlo en hardware de consumo o servidores con GPU de distinta capacidad. El repositorio cuenta con 481,3 GB en total, incluyendo los archivos de todas las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 |
| Idiomas soportados | en |
| Licencia | llama3.3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base presenta la arquitectura transformer de Llama 3.3 con 70.553.706.560 parametros totales en pesos completos segun los metadatos del Hub. La cuantizacion se ha realizado con quantize_version 2, output_tensor_quantised 1 y convert_type hf, partiendo de los pesos en formato Hugging Face de abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF, DPO o dial. El autor incluye la etiqueta dial y describe el ajuste como enfocado a summarization, faithfulness y reduccion de hallucination, pero sin proporcionar cifras de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Resumen (summarization) con enfasis en faithfulness y reduccion de alucinaciones.
- Razonamiento y generacion de codigo heredados de Llama 3.3 Instruct (no verificable con los datos disponibles).
- Soporte de tool calling / function calling no documentado en la informacion disponible.
- Capacidades multilingues limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Resumen de documentos largos: el modelo destaca en summarization fiel, por lo que es adecuado para resumir informes, actas o articulos manteniendo la fidelidad al texto fuente.
- Reduccion de alucinaciones en pipelines de generacion: util como modelo de verificacion o generacion anclada en tareas donde la fidelidad es critica.
- Despliegue local en hardware de consumo: las variantes Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB) caben en configuraciones tipo RTX 4090 o A6000 con offloading y permiten ejecucion privada sin dependencias cloud.
- Inferencia en servidores: las variantes Q8_0 y Q6_K ofrecen la maxima calidad para produccion en GPUs de 80 GB.
- Prototipado con llama.cpp u Ollama: los archivos GGUF permiten pruebas rapidas de evaluacion de calidad frente a la version completa.
- Evaluacion comparativa de cuantizaciones: la coleccion completa (Q2_K a Q8_0) permite medir el impacto de la cuantizacion sobre la fidelidad de los resumenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 26,5 GB (Q2_K) a 75,1 GB (Q8_0) solo para los pesos; para Q4_K_S y Q4_K_M se estiman 40,4 GB y 42,6 GB respectivamente.
- GPU recomendadas: A100/H100 80 GB para Q8_0 y Q6_K; A6000 48 GB o doble RTX 4090 para Q4_K_M/Q5_K_M; RTX 4090 unica con offloading para cuantizaciones Q3_K_L e inferiores.
- Cabe en consumer GPU: si, con cuantizaciones Q2_K, Q3_K y Q4_K_S, aunque con offloading parcial en modelos de 24 GB.
- Opciones de despliegue: llama.cpp y sus bindings (Ollama, LM Studio, text-generation-webui), y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-Faithful-GGUF | 70.553.706.560 | no disponible | GGUF | llama3.3 | Hugging Face (5.524 descargas) |
| abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful | no disponible | no disponible | safetensors (HF) | llama3.3 | Hugging Face |
| Llama-3.3-70B-Instruct | no disponible | no disponible | safetensors, GGUF (terceros) | llama3.3 | Hugging Face |

La comparativa detallada de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo unicamente en ingles; el rendimiento en castellano no esta garantizado.
- La cuantizacion puede introducir degradacion de calidad en tareas de faithfulness; las variantes Q3_K_M y Q2_K estan marcadas como de calidad inferior por el autor.
- Riesgo de alucinacion residual pese al ajuste orientado a fidelidad.
- Licencia llama3.3 con restricciones de uso comercial: es necesario revisar los terminos de la licencia community de Llama 3.3.
- No se proporcionan datos de entrenamiento, longitud de contexto ni benchmarks; la evaluacion en produccion requiere pruebas propias.
- Tamanos de archivo de 26,5 a 75,1 GB implican requisitos de almacenamiento y VRAM elevados.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Variantes i1/imatrix: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Llama-3.3-70B-Instruct-Faithful-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
