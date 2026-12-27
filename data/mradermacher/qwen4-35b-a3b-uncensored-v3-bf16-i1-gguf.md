# mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con el metodo imatrix (i1) a partir del modelo `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`, una variante "abliterated" y sin censura de un modelo Qwen4 de arquitectura MoE con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor de la cuantizacion es mradermacher, conocido por publicar versiones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local.

La relevancia de esta publicacion radica en que permite ejecutar en hardware de consumo un modelo de arquitectura Mixture-of-Experts de gran tamano total pero bajo coste computacional por token, con todas las ventajas de las cuantizaciones ponderadas por imatrix. Ademas, el modelo base conserva las capacidades multimodales (vision) del original, segun indica la propia model card, con lo que esta familia de cuantizaciones ofrece tambien inferencia multimodal en local si se usa el fichero mmproj correspondiente.

El repositorio ocupa 687,6 GB en total porque agrupa veinticinco cuantizaciones distintas, desde IQ1_S de 20,1 GB hasta Q6_K de 51,8 GB, lo que permite elegir el compromiso entre calidad y memoria en funcion del hardware disponible. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), etiqueta `qwen4_moe`; variante abliterated |
| Parametros totales | 56.376.690.560 (metadatos del Hub; nombre comercial 35B) |
| Parametros activos | no disponible de forma explicita (el sufijo A3B del nombre indica ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; existe tambien repositorio de cuantizaciones estaticas |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional); pesos originales en BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts etiquetada como `qwen4_moe`, con 56.376.690.560 parametros totales segun los metadatos del Hub. Al ser una variante MoE, solo una fraccion de los parametros se activa por token, lo que reduce de forma sustancial el coste de inferencia frente a un dense model de tamano equivalente. La variante es ademas multimodal (el autor la describe en la model card como "vision model" y recomienda usar los ficheros mmproj del repositorio de cuantizaciones estaticas para la entrada de imagenes).

El modelo ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos orientada a eliminar comportamientos de rechazo aprendidos durante el alineamiento, lo que da lugar a la variante sin censura. No se dispone en la informacion disponible de detalles sobre el dataset de entrenamiento, la composicion del corpus, el numero de tokens empleados, ni sobre si el alineamiento original uso RLHF o DPO. La cuantizacion se ha realizado con cuantizacion ponderada por imatrix (i1), que utiliza un fichero de importancias para reducir el error de cuantizacion en las capas mas sensibles.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Capacidades multimodales de vision segun la model card (entrada de imagenes mediante ficheros mmproj en la variante estatica).
- Cognicion de codigo y matematicas heredada de la familia Qwen4, si bien no se documentan resultados especificos.
- Comportamiento "uncensored"/abliterated: el modelo rechaza con menor frecuencia peticiones que un modelo alineado rechazaria.
- Etiquetas de razonamiento: no disponible (la model card no menciona etiquetas think).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas: ingles segun la model card; multilingue no disponible.
- Compatibilidad declarada con vLLM y endpoints compatibles; uso previsto con llama.cpp mediante GGUF.

## Casos de uso

- Inferencia local en estacion de trabajo con una sola GPU de gran VRAM (por ejemplo A100 80 GB o H100) usando cuantizaciones Q5 o Q6, aprovechando la eficiencia de un MoE para obtener latencias propias de un modelo mucho mas pequeno.
- Despliegue en un servidor con dos GPUs de 24 GB (por ejemplo dos RTX 4090) usando Q4_K_M (36,7 GB), para servir un asistente de codigo y texto con calidad cercana a BF16.
- Ejecucion en una unica GPU de consumo de 24 GB con cuantizaciones IQ3_M o Q3_K_L (28-31 GB no caben en 24 GB; serian necesarias Q2_K o IQ2_M de 24-26 GB, con la perdida de calidad que ello implica).
- Evaluacion de investigacion sobre comportamiento de modelos abliterated, comparando las respuestas de esta variante con el modelo original alineado para estudiar tasas de rechazo y sesgos.
- Analisis multimodal en local a partir de los ficheros mmproj del repositorio estatico, por ejemplo clasificacion o descripcion de imagenes en un entorno sin conexion a APIs externas.
- Generacion de cuantizaciones propias a partir del fichero imatrix publicado (0,5 GB), para ajustar el compromiso tamano/calidad a un hardware concreto.
- Experimentacion academica con arquitecturas MoE en entornos donde no hay acceso a GPU profesionales, usando cuantizaciones Q2 y Q3 en CPU o GPU con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: desde ~20 GB (IQ1_S, 20,1 GB) hasta ~52 GB (Q6_K, 51,8 GB); la cuantizacion recomendada Q4_K_M ocupa 36,7 GB.
- Cuantizaciones de maxima calidad (Q5_K_M, Q6_K): requieren GPU de 48-80 GB (A6000, A100 80 GB, H100).
- Cuantizaciones de calidad media (Q4_K_M, Q4_K_S): caben en configuraciones de dos RTX 4090 o A100 40 GB.
- Cuantizaciones de baja calidad (IQ2_M, Q2_K): ~24-26 GB, aptas para una unica RTX 4090 o para ejecucion hibrida CPU/GPU.
- Cuantizaciones extremas (IQ1_S, IQ1_M): ~20-21 GB, segun la propia model card "for the desperate", con degradacion severa de calidad.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM esta declarado en las etiquetas del modelo; el repositorio base en BF16 admite transformers.
- Nota: los ficheros mmproj para vision no estan en este repositorio de cuantizaciones ponderadas, sino en el repositorio de cuantizaciones estaticas enlazado en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (mradermacher Qwen4-35B-A3B-Uncensored-v3 i1 GGUF) | 56.376.690.560 | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal, 25 cuantizaciones |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | no disponible | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base del que deriva esta cuantizacion |
| mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF | no disponible | no disponible | Apache 2.0 | GGUF estatico | Misma base, cuantizaciones sin imatrix; contiene los ficheros mmproj |
| Qwen4 no abliterated (no disponible en la informacion) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos sobre el modelo original alineado |

## Limitaciones y advertencias

- El proceso de abliteration puede degradar el rendimiento en tareas que dependen de la calibracion del alineamiento y aumenta la probabilidad de respuestas inapropiadas o inseguras en produccion.
- Riesgo de alucinacion caracteristico de modelos de lenguaje; no hay datos de evaluacion especificos para esta variante.
- Las cuantizaciones extremadamente bajas (IQ1, IQ2, Q2_K) degradan de forma notable la calidad segun advierte el propio autor ("very low quality", "for the desperate").
- La model card declara unicamente el idioma ingles como soportado; el comportamiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una modificacion de pesos de terceros y conviene verificar las condiciones del repositorio original antes de fines comerciales.
- Los ficheros mmproj necesarios para vision no estan en este repositorio; residen en el repositorio estatico.
- El repositorio agrupa veinticinco cuantizaciones; descargar el conjunto completo supone 687,6 GB, por lo que conviene descargar solo el fichero requerido.
- No se documenta la longitud de contexto ni el soporte de tool calling; deben validarse experimentalmente antes de integrar en agentes.
- El modelo es de tipo conversacional sin pipeline declarado en el Hub ("Pipeline: no disponible"), lo que puede complicar el uso directo via la API de Inference Endpoints del Hub.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- Repositorio de cuantizaciones estaticas (con ficheros mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- README de ejemplo sobre uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
