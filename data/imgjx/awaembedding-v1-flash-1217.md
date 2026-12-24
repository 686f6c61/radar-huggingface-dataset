# imgjx/awaembedding-v1-flash-1217

## Resumen

awaembedding-v1-flash-1217 es un modelo de embeddings de frases desarrollado por imgjx, entrenado desde cero (sin destilacion de un modelo maestro) para texto en chino, tanto simplificado como tradicional. Con aproximadamente 12M de parametros, proyecta cada frase en un vector unitario de 256 dimensiones mediante pooling de media enmascarada seguido de blanqueado y normalizacion L2.

El modelo esta disenado para funcionar en CPU sin GPU, lo que lo hace adecuado para busqueda semantica, deduplicacion, agrupamiento y recuperacion de informacion en hardware modesto como portatiles o dispositivos edge. Su relevancia actual radica en que esta version (v1-1217) introduce entrenamiento con margen explicito que reduce la similitud coseno entre pares no relacionados a valores cercanos a cero, permitiendo umbrales de separacion claros (0,5-0,7) sin la zona gris habitual, y anade soporte de primera clase para chino tradicional con mejora en recuperacion cruzada simplificado-tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (Pre-LN) |
| Parametros totales | ~12M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino simplificado y tradicional) |
| Licencia | MIT |
| Formato de pesos | pytorch (0.0 GB en repo) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer bidireccional con normalizacion Pre-LN de 8 capas, tamano oculto de 256, 8 cabezas de atencion y un FFN de 1664. La capa de embeddings emplea un vocabulario BPE de 11,992 tokens (10,345 aprendidos y 1,647 anadidos), ampliado para cubrir caracteres tradicionales comunes y variantes frecuentes de nivel de frase. El pooling utiliza media enmascarada seguida de blanqueado y normalizacion L2, lo que produce vectores unitarios con buena utilizacion dimensional y permite usar similitud coseno directa.

Se entreno desde inicializacion aleatoria y sin destilacion. La innovacion destacada de esta version es el entrenamiento con margen explicito, que empuja la similitud coseno de pares no relacionados a una media de -0.01 (p95 = 0.18), y la incorporacion de evaluacion con corpora mixtos entre simplificado y tradicional.

## Capacidades

- Generacion de embeddings de frases en chino simplificado y tradicional con salida de 256 dimensiones.
- Busqueda y recuperacion semantica con similitud coseno directa.
- Recuperacion cruzada entre escrituras: consultas en simplificado pueden recuperar pasajes en tradicional (top1 de 0.960 en evaluacion con datos retenidos).
- Deduplicacion y agrupamiento de textos cortos.
- Identificacion de reformulaciones (paraphrase identification) y emparejamiento de frases dificiles.
- Discriminacion de negaciones y antonimos con precision del 0.850.
- Soporte de corpus mixtos en una misma consulta sin conversion previa de escrituras.
- No soporta tool calling, agentes ni generacion de texto; es un modelo estrictamente de encoding.
- Capacidades multilingues limitadas al chino; los tags indican zh como unico idioma.

## Casos de uso

- Busqueda semantica en bases documentales en chino: genera embeddings de 256 dimensiones para consultas y documentos; la ventana de 384 tokens y el umbral limpio (0,5-0,7) permiten filtrar resultados relevantes sin ajustes finos.
- Deduplicacion de registros de usuarios o noticias: al mapear pares no relacionados a coseno cercano a cero, una simple regla de umbral (por ejemplo, >0,8 para duplicados) funciona sin calibracion manual.
- Recuperacion de informacion en entornos sin GPU: el modelo corre en CPU con ~12M parametros, ideal para busqueda embebida en portatiles o dispositivos edge.
- Atencion al cliente automatizada con FAQs: permite emparejar preguntas de usuario con respuestas predefinidas usando similitud coseno, con soporte para consultas tanto en simplificado como en tradicional.
- Agrupamiento de opiniones o resenas: al normalizarse los vectores y separarse los pares no relacionados, el clustering con KMeans o similar opera sobre un espacio limpio sin umbrales ambiguos.
- Preprocesamiento de pipelines de NLP en chino: el modelo puede servir como extractor de caracteristicas textuales para tareas descendentes (clasificacion, reranking) sin requerir GPU.
- Busqueda cross-script en corpus mixtos: sin conversiones previas, las consultas en simplificado recuperan fragmentos en tradicional y viceversa.

## Benchmarks y rendimiento

| Benchmark | n | Release anterior | v1-1217 |
|---|---|---|---|
| LCQMC (Spearman) | 12,500 | 0.577 | 0.673 |
| STS-B (test, Spearman) | 1,361 | 0.639 | 0.629 |
| ATEC (dev, protocolo estandar) | 20,000 | 0.277 | 0.366 |
| BQ Corpus (test) | 10,000 | 0.490 | 0.569 |
| AFQMC (dev) | 4,316 | 0.179 | 0.267 |
| PAWS-X (zh test) | 2,000 | 0.064 | 0.061 |

| Sonda interna | Release anterior | v1-1217 |
|---|---|---|
| Coseno pares no relacionados (media, menor es mejor) | 0.239 | -0.008 |
| Coseno pares no relacionados (p95, menor es mejor) | 0.423 | 0.182 |
| Coseno pares negacion/antonimo (menor es mejor) | 0.923 | 0.805 |
| Precision de discriminacion de negacion | 0.093 | 0.850 |
| Recuperacion simplificado->tradicional top1 | 0.930 | 0.960 |

## Requisitos de hardware

- Con ~12M parametros y salida de 256 dimensiones, la inferencia es viable en CPU sin GPU.
- No se han publicado requisitos especificos de VRAM; no disponible.
- GPU recomendadas: no disponible. Cabe en cualquier GPU consumer (RTX 4090, etc.) por su tamano reducido.
- Opciones de despliegue: libreria PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LCQMC (Spearman) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| awaembedding-v1-flash-1217 | ~12M | 384 | 0.673 | MIT | Hugging Face |
| Baselines chinos de ~102M | ~102M | no disponible | territorio cercano a 0.673 (segun el autor) | no disponible | no disponible |
| Modelos mayores en STS-B y PAWS-X | mayores | no disponible | no disponible (superiores en STS-B y PAWS-X) | no disponible | no disponible |

El autor indica que este modelo de 12M no supera a modelos mayores en general, pero en LCQMC se aproxima al territorio de baselines de ~102M con un coste de ejecucion muy inferior. No se proporcionan modelos comparables concretos con nombre.

## Limitaciones y advertencias

- El autor reconoce que el modelo no supera a modelos mayores en benchmarks como STS-B y PAWS-X; PAWS-X obtiene valores muy bajos (0.061) por la debilidad conocida de la similitud coseno en pares con alto solapamiento lexico que no son reformulaciones.
- Regresion pequena (-0.9%) en STS-B respecto a la release anterior.
- Solo soporta chino; no hay capacidades multilingues fuera de zh y no es un modelo generativo.
- Casos de borde en chino tradicional: glifos variantes raros y tipografia especifica (texto vertical, marcas de formato) estan subrepresentados y pueden degradar ligeramente el rendimiento.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero el vector resultante puede no reflejar similitud semantica en dominios muy especializados.
- Licencia MIT permite uso comercial sin restricciones, pero conviene verificar el cumplimiento en produccion.
- El nombre colisiona con la libreria Python awadb por coincidencia, segun aclara el autor; no existe relacion entre ambos.

## Enlaces

- Hugging Face: https://huggingface.co/imgjx/awaembedding-v1-flash-1217
- Repositorio, paper o demo adicionales: no disponibles en la informacion proporcionada.
