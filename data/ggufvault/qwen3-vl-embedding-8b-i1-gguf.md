# ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF

## Resumen
Qwen3-VL-Embedding-8B-i1-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales Qwen/Qwen3-VL-Embedding-8B, desarrollado por el equipo Qwen (Alibaba). Esta reproduccion concreta la mantiene el usuario ggufvault y emplea cuantizacion con matrices ponderadas iMatrix (IQ4_NL e IQ4_XS) generadas con llama.cpp. El modelo convierte texto e imagenes en representaciones vectoriales comparables, lo que permite tareas de recuperacion, clasificacion, agrupamiento y similitud semantica multimodal.

La relevancia actual radica en que ofrece un rendimiento de referencia en tareas de embedding multimodal (77,9 de puntuacion global en el conjunto de 78 datasets recogido en la model card) en un tamano de 8,14 mil millones de parametros, y ahora en un formato que puede ejecutarse localmente en entornos de consumo con Ollama, llama.cpp o LM Studio sin necesidad de infraestructura de servidor. La arquitectura base es Qwen3VLForConditionalGeneration (qwen3_vl), la misma familia de los Qwen3-VL-Instruct, pero adaptada para extraccion de caracteristicas en lugar de generacion.

Al estar cuantizado a 4 bits con iMatrix, el repositorio ocupa 9,0 GB e incluye proyector multimodal (mmproj), plantilla de chat ChatML embebida en el GGUF y licencia Apache 2.0, lo que facilita su adopcion comercial y su despliegue en pipelines de busqueda semantica y RAG multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal con vision y proyector mmproj |
| Parametros totales | 8,14B (7.568.405.504 en metadatos del Hub; la model card indica 8,14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (i1-GGUF con matrices ponderadas iMatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj multimodal) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3-VL, del tipo Qwen3VLForConditionalGeneration, una arquitectura transformer multimodal que procesa imagenes y texto en un espacio conjunto. Sobre la linea Qwen3-VL-8B-Instruct, la variante Embedding se reorienta a extraccion de caracteristicas y similitud semantica (feature-extraction, sentence-similarity), integrandose tambien con sentence-transformers. El repositorio GGUF conserva la plantilla de chat ChatML embebida (5.519 caracteres) copiada del modelo original.

La cuantizacion se ha realizado con llama.cpp usando matrices ponderadas iMatrix para seleccionar los pesos mas sensibles, produciendo variantes IQ4_NL e IQ4_XS orientadas a menor huella de memoria con calidad preservada. Los parametros de muestreo por defecto del modelo fuente son temperature=0.7, top_p=0.8, top_k=20 y repetition_penalty=1.0, aunque para tareas de embedding lo relevante es el vector resultante y no la generacion. No se dispone de datos detallados sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades
- Extraccion de embeddings multimodales de texto e imagenes en un espacio vectorial comun.
- Similitud semantica entre consultas textuales, imagenes, documentos visuales y videos.
- Recuperacion de imagenes y video a partir de descripciones textuales (image RET, video RET).
- Clasificacion y agrupamiento de contenido multimodal.
- Preguntas y respuestas sobre imagenes (image QA) y video (video QA).
- Comprension de documentos visuales (VisDoc: VDRv1, VDRv2, VR, OOD) orientada a embeddings.
- Integracion con sentence-transformers y funciones de extraccion de caracteristicas.
- Despliegue en runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Busqueda semantica de imagenes en catalogos: el modelo permite indexar millones de imagenes como vectores y recuperar las mas cercanas a una consulta textual, gracias a sus buenas puntuaciones en Image RET (80,0 en el modelo 8B).
- RAG multimodal para documentacion tecnica: extraer embeddings de capturas, diagramas y paginas escaneadas para que un asistente recupere la evidencia visual relevante junto al texto.
- Moderacion y clasificacion de contenido visual: agrupar y etiquetar imagenes o videos por tematica mediante clustering y clasificacion en el espacio de embeddings.
- Organizacion automatica de librerias multimedia: generacion de clusters por similitud entre fotos, videoclips o miniaturas para ordenar o deduplicar contenido.
- Motores de busqueda de video con recuperacion por lenguaje natural: el modelo puntua 66,1 en Video Overall, lo que lo hace apto para consultas sobre clips indexados.
- Deteccion de duplicados y plagio visual: comparar embeddings de imagenes o documentos visuales para identificar copias cerca-identicas.
- Sistemas de recomendacion visual: calcular similitud entre elementos para proponer productos, articulos o peliculas con contenido visual parecido.
- Pipelines de analisis de documentos financieros o medicos: indexar tablas, graficos e imagenes de documentos y recuperar por descripcion.

## Benchmarks y rendimiento

Resultados del modelo base Qwen/Qwen3-VL-Embedding-8B (referencia pre-cuantizacion segun la model card):

| Modelo | Tamano | Image Overall | Video Overall | VisDoc Overall | All (78 datasets) |
|---|---|---|---|---|---|
| VLM2Vec | 2B | 59,7 | 28,6 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 64,9 | 34,6 | 69,2 | 59,2 |
| GME-2B | 2B | 51,9 | 33,6 | 76,8 | 55,3 |
| GME-7B | 7B | 56,0 | 38,4 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 72,7 | 53,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 77,9 | 59,2 | 79,5 | 74,1 |
| RzenEmbed | 8B | 75,9 | 55,7 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | no disponible | 78,0 | 67,7 | 82,2 | 76,9 |
| Qwen3-VL-Embedding-2B | 2B | 75,0 | 61,1 | 80,2 | 73,4 |
| **Qwen3-VL-Embedding-8B** | 8B | **80,1** | **66,1** | **83,3** | **77,9** |

Tabla adicional de MTEB-like (texto, media tarea/texto y por tipo, datos parciales en la informacion proporcionada):

| Modelo | Tamano | Mean (Task) | Mean (Type) | Bitext Mining | STS |
|---|---|---|---|---|---|
| NV-Embed-v2 | 7B | 56,29 | 49,58 | 57,84 | 71,10 |
| GritLM-7B | 7B | 60,92 | 53,74 | 70,53 | 73,33 |
| BGE-M3 | 0,6B | 59,56 | 52,18 | 79,11 | 74,12 |
| multilingual-e5-large-instruct | 0,6B | 63,22 | 55,08 | 80,13 | 76,81 |

Los resultados de la tabla MTEB-like para Qwen3-VL-Embedding-8B no aparecen completos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para IQ4_NL/IQ4_XS: aproximadamente 5 a 6 GB para los pesos del modelo de 8,14B a 4 bits, mas 1-2 GB adicionales para el proyector mmproj y el contexto de inferencia, según runtime y longitud de secuencia.
- GPU recomendadas: A100, H100, L40S, RTX A6000 y RTX 4090 para produccion o cargas grandes; RTX 4080/3090 para entornos avanzados de consumo.
- Cabe en GPU de consumo: si, con margen amplio en RTX 4090 (24 GB), 4080 (16 GB), 3090 (24 GB) y escenarios mas justos en tarjetas de 8-12 GB con contextos cortos.
- Opciones de despliegue: llama.cpp (runtime principal), Ollama, LM Studio, Jan, Open WebUI. La lib transformers y sentence-transformers son compatibles con el modelo base original, pero para los pesos GGUF el uso recomendado es llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All (78 ds) | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-8B (base) | 8,14B | no disponible | 77,9 | Apache 2.0 | version oficial en transformers |
| Qwen3-VL-Embedding-2B | ~2B | no disponible | 73,4 | Apache 2.0 | no indicado |
| Seed-1.6-embedding-1215 | no disponible | no disponible | 76,9 | no disponible | no |
| IFM-TTE | 8B | no disponible | 74,1 | no disponible | no |
| RzenEmbed | 8B | no disponible | 72,9 | no disponible | no |
| Ops-MM-embedding-v1 | 8B | no disponible | 68,9 | no disponible | no |

La version GGUF i1 de ggufvault replica exactamente el rendimiento del base, pero con un formato optimizado para ejecucion local y consumo reducido de memoria.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado sobre datos web y multimodal, puede heredar sesgos del corpus original de Qwen3-VL.
- Riesgo de alucinacion: bajo en tareas de embedding, pero puede producir similitudes erroneas si las entradas son muy atipicas o el dominio esta fuera de distribucion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la informacion proporcionada; los idiomas soportados no se detallan, aunque Qwen suele estar orientado a contenido multilingues.
- Cuantizacion a 4 bits: las variantes IQ4_NL e IQ4_XS pueden introducir pequeñas perdidas de calidad respecto al modelo en bf16 o fp16, especialmente en tareas de recuperacion finas. Para comparativa de calidad exacta, comprobar con benchmarks propios.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales reseñables.
- Requiere mmproj para manejar imagenes; si se despliega solo el GGUF principal sin proyector, no funcionan las entradas visuales.
- El repo data de creacion y actualizacion del 2026-12-29; contar con 0 descargas y 0 likes, por lo que aun no tiene validacion de comunidad amplia.
- Restricciones de generacion: aunque la plantilla de chat y los parametros de sampling estan presentes, el uso previsto es la extraccion de embeddings; usarlo como LLM conversacional no es su proposito.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Linea upstream: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante con cuantizaciones K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
