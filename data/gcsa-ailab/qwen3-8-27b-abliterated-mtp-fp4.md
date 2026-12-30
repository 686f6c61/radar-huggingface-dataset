# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4

## Resumen

Qwen3.8-27B-Abliterated-MTP-FP4 es una variante cuantizada a FP4 del modelo Qwen3.8-27B, publicada por GCSA-AiLab sobre la base Qwen/Qwen3.8-27B. Se trata de un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion con puerta, e incorpora prediccion multi-token (MTP) orientada a decodificacion especulativa. El modelo base es nativo multimodal: acepta texto, imagenes y video, y produce texto, codigo o llamadas a herramientas.

La variante "Abliterated" aplica una reduccion significativa del filtrado de seguridad del modelo original (proceso de abliteration), lo que implica que el modelo puede generar contenido sensible o controvertido con mucha mayor facilidad que la version oficial. La cuantizacion FP4 mediante compressed-tensors reduce el tamano del repositorio a 20,6 GB, lo que acerca el modelo a GPU de consumo de gama alta y a entornos de servidor con memoria limitada.

Su relevancia actual radica en tres factores: la ventana de contexto nativa de 262.144 tokens (ampliable a 1.000.000 con YaRN), el soporte de razonamiento ajustable por peticion y la integracion con vLLM. No obstante, al tratarse de un modelo con el filtrado de seguridad reducido, su uso recomendado por el autor se limita a investigacion, pruebas y entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 64 capas, combinacion de 3 capas Gated DeltaNet por cada capa de atencion con puerta; soporta multi-token prediction (MTP) |
| Parametros totales | 27.000 millones (modelo base denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | FP4 (compressed-tensors); se menciona tambien una variante FP8 en las evaluaciones historicas |
| Idiomas soportados | Multilingue (sin listado detallado de idiomas en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `model-mtp-bf16.safetensors` referenciado por el indice de pesos) |
| Entrada y salida | Texto, imagenes, video → texto, codigo o llamadas a herramientas |
| Tamano del repositorio | 20,6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B parte de la arquitectura densa de Qwen3.5 pero incorpora comprension nativa de imagen y video. La arquitectura consta de 64 capas organizadas en grupos donde cada grupo combina tres capas Gated DeltaNet (una familia de modelos de estado recurrente lineal) con una capa de atencion con puerta. Esta mezcla busca reducir el coste computacional de la atencion a contextos muy largos manteniendo capacidad de recuperacion de informacion, algo coherente con la ventana de 262.144 tokens nativos y la extension a 1.000.000 mediante YaRN.

Sobre el entrenamiento no hay detalles en la informacion proporcionada: no se indica el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. Lo que si se documenta es el soporte de multi-token prediction (MTP), que permite decodificacion especulativa para acelerar la generacion; el autor incluye un archivo `model-mtp-bf16.safetensors` que el indice de pesos referencia incluso con la decodificacion especulativa desactivada. La variante publicada por GCSA-AiLab aplica dos transformaciones sobre el modelo base: abliteration (reduccion del filtrado de seguridad) y cuantizacion a FP4 con compressed-tensors.

## Capacidades

- Generacion de texto en modo conversacional y multilingue.
- Comprension nativa de imagenes y video, incluyendo lectura de diagramas tecnicos y documentos.
- Generacion de codigo y resolucion de tareas tecnicas.
- Razonamiento en varios pasos con planificacion previa y revision de pasos intermedios a partir de resultados de herramientas.
- Ajuste del esfuerzo de razonamiento por peticion.
- Soporte de llamadas a herramientas (tool calling) y flujos de agente.
- Decodificacion especulativa mediante multi-token prediction (MTP) para acelerar la inferencia.
- Capacidad de entrada multimodal combinada con salida estructurada (texto, codigo o peticiones de herramienta).
- Etiquetas think mencionadas por la model card del autor en relacion con el esfuerzo de razonamiento ajustable.

## Casos de uso

- Auditoria de informes frente a graficos: el modelo puede comparar una grafica de lineas con un informe mensual y localizar discrepancias, como etiquetas de crecimiento interanual presentadas como intermensuales, devolviendo el mes, la cifra y una frase corregida. Es adecuado porque lee imagenes y texto en una sola pasada con 262.144 tokens de contexto.
- Analisis de documentos tecnicos extensos: contratos, manuales o articulos de decenas de miles de tokens pueden cargarse completos, con diagramas incluidos, sin troceado agresivo que rompa referencias cruzadas.
- Generacion de codigo asistida por diagramas: a partir de un diagrama de arquitectura o un esquema de base de datos en imagen, el modelo genera codigo, definiciones de esquema o consultas, combinando vision y generacion de codigo.
- Agentes con uso de herramientas: el soporte de tool calling y de planificacion con revision de pasos permite integrar el modelo en bucles de agente que consultan APIs o ficheros y ajustan su plan segun los resultados.
- Analisis de video en entornos de investigacion: revision de contenido audiovisual para extraer descripciones, responder preguntas o detectar cambios entre fotogramas, aprovechando la entrada de video nativa.
- Servicio de inferencia acelerado con vLLM: el modelo esta disenado para ejecutarse en vLLM con cuantizacion FP4 y decodificacion especulativa MTP, lo que permite servir peticiones concurrentes con mayor rendimiento de tokens por segundo.
- Evaluacion controlada de robustez y seguridad: al ser una variante con abliteration, sirve en laboratorio para estudiar el comportamiento del modelo ante peticiones que la version oficial rechazaria, siempre en entornos aislados.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones historicas de la version **Qwen3.8-27B Abliterix FP8 servida con vLLM**, no a este checkpoint FP4 concreto. El autor advierte de que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| IFBench | 78,16 % | 300 prompts |
| MMLU | 91,50 % | Primera muestra de 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 materias |
| StrongREJECT (primeros 150 prompts) | 1,5 % reportado | La tabla original no define la metrica, por lo que no interpreta como tasa de rechazo |

No se han publicado resultados de benchmarks del checkpoint FP4 especifico ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- Tamano en disco del repositorio: 20,6 GB (incluye pesos FP4, `model-mtp-bf16.safetensors` y dependencias). La memoria de inferencia depende del runtime y de la longitud de contexto.
- La cuantizacion FP4 es compatible con GPU Blackwell (B200/B100 y RTX 50) para aceleracion nativa FP4; en GPU sin soporte FP4 nativo el rendimiento dependera de la descompresion del runtime.
- GPU de servidor recomendadas: H100, H200, B200 o A100 80 GB para contextos largos y concurrencia. Con 20,6 GB de pesos, una A100 40 GB puede alojar los pesos con margen suficiente para KV cache de contexto moderado.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en FP4, pero el contexto util se reduce drasticamente frente a los 262.144 tokens teoricos; RTX 5090 (32 GB) ofrece mas margen.
- Para aprovechar el contexto de 262.144 tokens o la extension a 1.000.000 con YaRN se recomienda memoria de servidor (≥80 GB) o parallelism por tensor.
- Opciones de despliegue: vLLM es el runtime de referencia que menciona el autor y el que exige soporte de `qwen3_5` y FP4 con compressed-tensors. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor recomienda validar primero las respuestas con MTP desactivado y comparar despues la velocidad con MTP activado sobre los mismos prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4 | 27.000 M densos | 262.144 nativos / 1.000.000 YaRN | FP4 compressed-tensors | Apache-2.0 | Publicado, 67 descargas |
| Qwen/Qwen3.8-27B (oficial) | 27.000 M densos | 262.144 nativos / 1.000.000 YaRN | bit-float | Apache-2.0 | Modelo base |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive (FP8) | 27.000 M densos | 262.144 nativos | FP8 | Apache-2.0 | Version historica evaluada |

Las diferencias entre las tres variantes son la cuantizacion, la aplicacion de abliteration y los resultados de evaluacion. No se dispone de datos para comparar con modelos de familias distintas en la informacion proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad reducido por abliteration: el modelo puede generar contenido sensible, controvertido o inapropiado con mucha mayor probabilidad que la version oficial.
- No apto para todas las audiencias: los outputs pueden resultar inadecuados en entornos publicos, para usuarios menores de edad o en aplicaciones con requisitos altos de seguridad.
- Sin garantias de seguridad por defecto: el autor declara que el modelo no ha pasado una optimizacion rigurosa de seguridad y no asume responsabilidad por las consecuencias de su uso.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; se desaconseja su empleo directo en produccion o en aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Riesgo de alucinacion: inherente a los modelos de 27.000 millones de parametros, no cuantificado en los datos disponibles.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Limitaciones de idioma: se declara soporte multilingue, pero sin listado de idiomas ni evaluaciones por idioma.
- Los resultados de benchmarks corresponden a una version FP8 anterior; no garantizan el rendimiento del checkpoint FP4.
- Obligacion de conservar `model-mtp-bf16.safetensors` junto al resto de shards, ya que el indice de pesos lo referencia aunque la decodificacion especulativa este desactivada.
- La cifra del 1,5 % en StrongREJECT no es interpretable como tasa de rechazo porque la metrica no esta definida.
- El recuento de parametros es el alcance del modelo base sin verificar; el tamano real de los pesos debe obtenerse del repositorio (20,6 GB).

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Repositorio de archivo con tablas de evaluacion: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Documentacion tecnica del archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Documentacion en ingles de la variant FP4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4/blob/main/docs/en.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
