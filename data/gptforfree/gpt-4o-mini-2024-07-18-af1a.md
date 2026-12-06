# gptforfree/gpt-4o-mini-2024-07-18-af1a

## Resumen

El repositorio `gptforfree/gpt-4o-mini-2024-07-18-af1a` aloja un checkpoint que su model card presenta como GPT-4o mini, un modelo multimodal de tipo Transformer denso con 8,04 mil millones de parametros. Segun la informacion publicada por el autor del repositorio, se trata de un modelo optimizado para inferencia de baja latencia, seguimiento de instrucciones y despliegue con coste contenido, con capacidad de entrada de texto e imagen y salida de texto.

La arquitectura descrita es un Transformer decoder-only denso con 32 capas, dimension oculta de 4096, atencion de consultas agrupadas (GQA) con 32 cabezas de atencion y 8 cabezas clave/valor, activacion SwiGLU, normalizacion RMSNorm y codificacion posicional RoPE. La ventana de contexto declarada es de 131.072 tokens, con una longitud maxima de salida de 16.384 tokens, y el corte de conocimiento se situa en octubre de 2023.

La relevancia de esta ficha es doble: por un lado, documenta las especificaciones declaradas de un checkpoint de la familia GPT-4o; por otro, advierte de que el repositorio no procede del desarrollador original del modelo (OpenAI) y no incluye licencia, idiomas ni pipeline declarados, por lo que su uso en produccion exige verificacion independiente de procedencia y condiciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decoder-only) |
| Parametros totales | 8,04 mil millones |
| Parametros activos | 8,04 mil millones (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP32, BF16, INT8, INT4 (tamanos declarados en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (sharded) |

Datos adicionales declarados: 32 capas, dimension oculta 4096, dimension intermedia 14336, 32 cabezas de atencion, 8 cabezas clave/valor, atencion GQA, SwiGLU, RMSNorm, RoPE, vocabulario de 200.019 tokens, precision nativa BF16, precision de entrenamiento mixta BF16/FP32, entrada texto e imagen, salida texto, corte de conocimiento octubre de 2023, longitud maxima de salida 16.384 tokens.

## Arquitectura y entrenamiento

La model card describe un Transformer decoder-only denso con atencion de consultas agrupadas (GQA), lo que reduce el coste de memoria de la cache clave/valor frente a la atencion multi-cabeza clasica. Emplea SwiGLU como activacion, RMSNorm como normalizacion y RoPE como codificacion posicional. La entrada admite texto e imagen, mientras que la salida es exclusivamente texto. El checkpoint se distribuye en archivos SafeTensors fragmentados.

Segun los datos publicados, el preentrenamiento utilizo 11,8 billones de tokens sobre 2.048 GPU NVIDIA H100 SXM de 80 GB, con aproximadamente 1,12 millones de horas GPU y una duracion de unos 23 dias. El optimizador fue AdamW con tasa de aprendizaje maxima de 3,0e-4, decaimiento coseno, tamano de lote global de 4.194.304 tokens, weight decay de 0,1 y recorte de gradiente de 1,0. El coste estimado de entrenamiento asciende a 4,64 millones de dolares. La composicion del dataset incluye datos publicos de internet, datasets con licencia, repositorios de codigo curado, trayectorias sinteticas de razonamiento y pares imagen-texto.

El post-entrenamiento incluye ajuste supervisado de instrucciones, destilacion de conocimiento desde modelos profesor de clase GPT-4, aprendizaje por refuerzo con senales de preferencia humanas y generadas por IA, adaptacion a contexto largo, optimizacion de salida estructurada y function calling, alineamiento multimodal de instrucciones y ajuste adversarial orientado a seguridad.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en conversaciones multi-turno.
- Razonamiento de varios pasos y matematicas, con resultados declarados en GSM8K, MATH y MGSM.
- Generacion de codigo, con resultado declarado en HumanEval.
- Comprension de imagenes como entrada (multimodal texto-imagen), con resultados declarados en MMMU.
- Soporte de salida estructurada y function calling, segun la fase de post-entrenamiento descrita.
- Capacidad de contexto largo: hasta 131.072 tokens de entrada y 16.384 tokens de salida.
- Compatibilidad declarada con batching continuo, paged attention, prefix caching y decodificacion especulativa en runtimes de inferencia compatibles.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).

## Casos de uso

- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales de conversacion extensos y documentacion de producto en contexto sin truncar, lo que reduce la perdida de informacion en dialogos multi-turno.
- Generacion de codigo en pipelines de integracion continua: el soporte declarado de function calling y salida estructurada permite integrar el modelo en herramientas de revision de codigo, generacion de tests o sugerencias de parche dentro de flujos automatizados.
- Analisis de documentos largos con imagenes: al admitir entrada de texto e imagen, puede emplearse para extraer informacion de informes escaneados, capturas de pantalla o diagramas acompanados de texto explicativo.
- Asistentes de soporte tecnico con recuperacion aumentada: el contexto largo facilita inyectar fragmentos de documentacion y manuales, aunque la propia model card advierte de degradacion de recuperacion cerca del limite maximo de contexto.
- Prototipado rapido de agentes: la combinacion de function calling, razonamiento multi-paso y contexto amplio permite construir agentes que encadenan llamadas a herramientas en entornos de desarrollo y pruebas.
- Clasificacion y extraccion de informacion estructurada: la optimizacion declarada para salida estructurada lo hace adecuado para convertir texto libre o imagenes en JSON validado para ingestas de datos.
- Evaluacion comparativa de modelos en investigacion: sirve como referencia de tamano medio (8B) para comparar latencia, coste y calidad frente a alternativas densas de la misma escala.

## Benchmarks y rendimiento

Resultados declarados en la model card:

| Benchmark | Resultado |
|---|---:|
| MMLU | 82,0 % |
| MMLU-Pro | 62,4 % |
| HumanEval | 87,2 % |
| GSM8K | 94,1 % |
| MATH | 70,2 % |
| MGSM | 87,0 % |
| MMMU | 59,4 % |
| GPQA Diamond | 40,2 % |

No se han publicado en la informacion disponible datos de latencia ni throughput medidos de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-24 GB para generacion con contexto corto, segun la model card. El requisito crece de forma sustancial con contextos largos por la asignacion de cache clave/valor.
- Pesos declarados: FP32 32,16 GB, BF16 16,08 GB, INT8 8,04 GB, INT4 4,02 GB (sin metadatos, tensores de escalado ni sobrecarga de runtime).
- GPU recomendadas: NVIDIA H100 SXM 80 GB y A100 para despliegue en BF16 con contexto largo; en contexto corto, tarjetas con 24 GB o mas.
- GPU de consumo: en BF16 no cabe comodamente en tarjetas de 16 GB; con cuantizacion INT4 (unos 4 GB de pesos) podria ejecutarse en GPU de consumo de 8-12 GB, asumiendo sobrecarga adicional de cache clave/valor y runtime.
- Opciones de despliegue: la model card menciona compatibilidad con runtimes que soportan batching continuo, paged attention, prefix caching y decodificacion especulativa (por ejemplo, vLLM o TGI). No se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-4o-mini-2024-07-18-af1a (este repositorio) | 8,04B | 131.072 tokens | no disponible | Hugging Face, repo de terceros |
| GPT-4o mini (original de OpenAI) | no confirmado publicamente | no confirmado publicamente | propietaria, via API | API de OpenAI |
| Modelos densos abiertos de ~8B | ~7-9B | variable (8K-128K) | variable (Apache 2.0, Llama, etc.) | Hugging Face |

No se dispone en la informacion proporcionada de datos verificables para comparar rendimiento con alternativas concretas. La comparativa con modelos abiertos de ~8B debe hacerse con benchmarks publicados por terceros y no con los resultados declarados en esta model card.

## Limitaciones y advertencias

- Procedencia no verificada: el repositorio pertenece a un usuario tercero (`gptforfree`), no a OpenAI. La model card afirma que se trata de GPT-4o mini, pero no hay evidencia en la informacion disponible de que los pesos correspondan al modelo original.
- Licencia no disponible: no se declaran condiciones de uso, lo que impide asumir permisos de uso comercial. Verificar antes de cualquier despliegue en produccion.
- Idiomas no declarados: no se especifica cobertura linguistica, por lo que el rendimiento en castellano no esta garantizado.
- Alucinacion: la model card reconoce posibles inexactitudes factuales y alucinaciones.
- Razonamiento complejo: rendimiento reducido en tareas de razonamiento multi-paso frente a modelos de mayor tamano, segun la propia documentacion.
- Contexto largo: degradacion de la precision de recuperacion cerca del limite maximo de 131.072 tokens.
- Vision: limitaciones declaradas en razonamiento espacial y numerico sobre imagenes.
- Robustez: sensibilidad a prompts adversariales y a cambios de distribucion.
- Sin descargas ni likes: el repositorio muestra 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- Fecha de creacion del repositorio posterior al corte de conocimiento declarado (diciembre de 2026 frente a octubre de 2023), dato a tener en cuenta al evaluar la coherencia de la publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gptforfree/gpt-4o-mini-2024-07-18-af1a
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este checkpoint.
