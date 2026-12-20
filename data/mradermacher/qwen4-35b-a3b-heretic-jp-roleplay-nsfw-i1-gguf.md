# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW. Se trata de un modelo derivado de la familia Qwen4 de arquitectura MoE (Mixture of Experts), afinado mediante LoRA con Unsloth sobre un dataset sintetico de rol en japones con contenido NSFW, y sometido a un proceso de "abliteration" o "heretic" que elimina las capas de rechazo del modelo base. El resultado es un modelo conversacional sin censura orientado a juegos de rol en japones, ingles y chino.

El repositorio contiene unicamente pesos cuantizados en GGUF (con cuantizaciones ponderadas por imatrix y tambien estaticas en un repositorio hermano), pensados para su uso con llama.cpp, Ollama u otros motores compatibles con GGUF. El modelo base declara 35.000 millones de parametros totales con 3.000 millones activos por token, segun la nomenclatura A3B, aunque el recuento de parametros no esta verificado en la informacion disponible. La licencia declarada es Apache 2.0.

Su relevancia radica en cubrir un nicho concreto: inferencia local de un modelo MoE grande con capacidad de rol sin filtros de contenido, distribuyendo el modelo en cuantizaciones desde ~20 GB hasta ~37 GB, lo que lo hace desplegable en GPUs de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, segun etiquetas `qwen4_moe`; detalles de capas no disponibles |
| Parametros totales | 35B (segun nomenclatura del nombre; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M y superiores (Q5, Q6, IQ4_NL small, IQ3_M, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_XS, IQ3_S, Q3_K_S, Q3_K_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_S, IQ3_M, Q4_K_M, Q4_1, Q4_0, Q3_K_L, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ4_NL small, Q4_K_S, Q4_K_M, Q5_K_S, Q6_K) |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas por imatrix i1; repositorio estatico separado con cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es una variante de la familia Qwen4 con arquitectura MoE, segun las etiquetas `qwen4` y `qwen4_moe` del repositorio. El modelo ha sido afinado con LoRA mediante Unsloth sobre el dataset `Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted`, un conjunto sintetico de aproximadamente 20.000 ejemplos de rol en japones con contenido NSFW generado con DeepSeek-V3-0324. Ademas, el modelo ha pasado por un proceso de "heretic" o "abliteration", que elimina o atenua las direcciones de rechazo en los pesos para reducir los filtros de contenido del modelo base.

La cuantizacion GGUF ha sido realizada por mradermacher con cuantizaciones ponderadas por imatrix (prefijo i1), lo que permite ajustar la precision de cada tensor segun su importancia, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye un fichero imatrix (0,5 GB) para que los usuarios puedan generar sus propias cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a juegos de rol (roleplay).
- Generacion de contenido NSFW sin filtros de rechazo, gracias al proceso de abliteration.
- Capacidad multilingue en japones, ingles y chino, con especial enfasis en japones.
- Modelo de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Juegos de rol conversacionales en japones: el modelo se ha afinado especificamente con un dataset de rol en japones, por lo que es adecuado para chatbots de personajes y narrativa interactiva en ese idioma con contexto de personaje persistente.
- Creacion de contenido narrativo para adultos: la abliteration elimina los rechazos, permitiendo generar ficcion con tematicas maduras sin bloqueos, algo util para autores que necesitan asistencia en generacion de escenas.
- Simulacion de personajes para videojuegos o novelas visuales: el modelo puede mantener personalidad y estilo a lo largo de conversaciones multi-turno, integrándose en motores de dialogo locales.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF con cuantizaciones desde ~20 GB, puede ejecutarse en GPUs de consumo de gama alta (RTX 3090/4090 con 24 GB) usando llama.cpp u Ollama, sin depender de la nube.
- Prototipado de asistentes multilingues ja/en/zh: el soporte de tres idiomas permite probar flujos conversacionales en esos idiomas antes de desplegar modelos mas grandes.
- Investigacion sobre abliteration y seguridad de modelos: el modelo sirve como caso de estudio para evaluar como el proceso heretic afecta a la calidad y a la tasa de rechazo en modelos MoE.
- Analisis de imagenes (si se usa con los ficheros mmproj del repositorio estatico): al ser un modelo de vision, puede emplearse para descripcion de imagenes o dialogos multimodales, aunque no se documentan detalles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~20 GB (i1-IQ1_S, 20,1 GB) y ~37 GB (i1-Q4_K_M, 36,7 GB) solo para los pesos; hay que anadir el espacio de contexto KV cache, que depende de la longitud de contexto (no disponible).
- Cuantizaciones recomendadas: i1-Q4_K_M (36,7 GB) como opcion equilibrada; i1-Q4_K_S (35,3 GB) como optima en relacion tamano/velocidad/calidad; i1-IQ3_M (28,2 GB) o i1-IQ3_S (28,0 GB) para GPUs de 24 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones Q4/Q5/Q6 con contexto largo; RTX 4090 / RTX 3090 (24 GB) para cuantizaciones IQ3/IQ4 con contexto reducido; GPUs de 16 GB solo con cuantizaciones IQ2/IQ3 muy agresivas y contexto corto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de ~24-28 GB (IQ2_M, Q2_K, IQ3_XXS, IQ3_XS) y contexto limitado; en GPUs de 16 GB solo con cuantizaciones IQ1/IQ2 de baja calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el repositorio tambien declara `endpoints_compatible` y libreria `transformers` para el modelo base.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF (este) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF (i1) | Rol NSFW en japones, abliterated |
| sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo base sin cuantizar del que deriva este |
| mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF (estaticas) | Cuantizaciones estaticas del mismo modelo |
| Modelos Qwen4 MoE oficiales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta marcado como `not-for-all-audiences` y genera contenido para adultos; no es apto para uso general ni para entornos sin control de edad.
- Abliteration: la eliminacion de filtros de rechazo puede degradar la calidad en tareas generales y aumentar la probabilidad de generar contenido danino o no deseado; requiere filtros externos si se usa en produccion.
- Sesgos conocidos: no hay informacion publicada sobre sesgos; al entrenarse con un dataset sintetico de rol en japones, puede presentar sesgos de ese dataset.
- Riesgo de alucinacion: no se han publicado evaluaciones; los modelos abliterated suelen mostrar mayor tendencia a generar afirmaciones no fundamentadas.
- Limitaciones de contexto e idioma: el contexto maximo no esta documentado; el soporte se limita a japones, ingles y chino, con enfasis en japones.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero el contenido NSFW puede estar sujeto a restricciones legales segun la jurisdiccion; el uso en produccion debe revisarse.
- Caveats de produccion: el recuento de parametros no esta verificado; las cuantizaciones IQ1/IQ2 tienen calidad muy baja segun la propia model card; el modelo base y el repositorio de cuantizaciones estaticas deben consultarse para ficheros mmproj de vision.
- El modelo es una cuantizacion GGUF de un modelo derivado; no se garantiza la fidelidad respecto al modelo base sin cuantizar.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
