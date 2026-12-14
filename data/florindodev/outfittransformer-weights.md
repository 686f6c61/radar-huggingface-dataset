# FlorindoDev/OutfitTransformer-weights

## Resumen

OutfitTransformer-weights es un repositorio de pesos y embeddings precalculados para la implementacion propia de OutfitTransformer desarrollada por FlorindoDev. No se trata de un modelo de lenguaje generativo, sino de un transformer especializado en moda que resuelve dos tareas concretas: prediccion de compatibilidad (CP, Compatibility Prediction) entre prendas de un conjunto, y recuperacion de articulos complementarios (CIR, Complementary Item Retrieval). El repositorio publica checkpoints entrenados sobre las dos particiones clasicas del dataset Polyvore (`nondisjoint` y `disjoint`), junto con los embeddings precalculados de FashionCLIP (y de Marqo FashionSigLIP para `nondisjoint`) para los splits de entrenamiento, validacion y prueba.

El interes del artefacto es practico: permite reproducir los resultados del proyecto sin necesidad de recalcular los embeddings de imagen, que son la parte mas costosa del pipeline. El repositorio ocupa 52,3 GB, dominado casi por completo por los ficheros de embeddings y los checkpoints por epoca. La model card documenta con detalle las metricas de test, las configuraciones de entrenamiento y la organizacion de directorios, lo que facilita la trazabilidad de cada run.

Conviene subrayar que este repositorio no contiene un modelo listo para `transformers` ni una pipeline de Hugging Face: el codigo, la arquitectura y las instrucciones de uso viven en el repositorio de GitHub del autor. La licencia no esta declarada en la informacion disponible, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OutfitTransformer (transformer especializado en conjuntos de moda; implementacion propia del autor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre conjuntos de prendas, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, it (segun tags del repositorio) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`); embeddings precalculados en cache |
| Tareas | Compatibility Prediction (CP), Complementary Item Retrieval (CIR) |
| Backbone de embeddings | FashionCLIP (ambos subsets); Marqo FashionSigLIP (solo `nondisjoint`) |
| Tamano del repositorio | 52,3 GB |
| Splits incluidos | train, validation, test |
| Checkpoints por run | `best.pt`, `config.json`, checkpoints por epoca en `epochs/`, graficas en `plots/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer disenado para razonar sobre conjuntos de prendas representadas mediante embeddings visuales y textuales precalculados. El pipeline separa la extraccion de caracteristicas (FashionCLIP o FashionSigLIP) del entrenamiento del transformer de compatibilidad, de modo que los pesos publicados operan sobre caches de embeddings y no sobre imagenes en bruto. Se publican cuatro runs: CP y CIR para `nondisjoint`, y CP y CIR para `disjoint`, cada uno con su `config.json` y su `best.pt`.

El entrenamiento se planifico para 200 epocas en los cuatro casos, con seleccion del mejor checkpoint por `val_auc` en CP y por `val_fitb_accuracy` en CIR. En `nondisjoint`, el mejor CP se alcanzo en la epoca 76 (con 106.612 ejemplos de entrenamiento y 10.000 de validacion) y el mejor CIR en la epoca 19 (53.248 ejemplos de entrenamiento y 5.000 de validacion). En `disjoint`, el mejor CP se alcanzo en la epoca 76 (33.990 ejemplos de entrenamiento y 6.000 de validacion) y el mejor CIR en la epoca 22 (16.960 ejemplos de entrenamiento y 3.000 de validacion). Las pruebas de CIR se ejecutaron sin `category_emb`. No se documentan en la informacion disponible detalles sobre composicion del dataset mas alla de Polyvore, ni sobre uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Prediccion de compatibilidad (CP): clasifica si un conjunto de prendas es compatible, con salida probabilistica evaluable mediante ROC AUC.
- Recuperacion de articulos complementarios (CIR): localiza prendas que completan un conjunto, evaluado con FITB accuracy, MRR y Recall@2.
- Generacion de embeddings de conjuntos a partir de embeddings de item precalculados (FashionCLIP y FashionSigLIP).
- Soporte bilingue a nivel de documentacion y tags (ingles e italiano); no es un modelo linguistico, por lo que no genera texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de modo thinking, vision nativa ni audio: la vision se delega en el extractor de embeddings externo.
- Reutilizacion de caches de embeddings para train, validation y test, lo que acelera la experimentacion.

## Casos de uso

- Recomendacion de conjuntos en e-commerce: dado un conjunto parcial, el checkpoint CIR recupera prendas complementarias usando los embeddings precalculados, lo que permite integrar la recomendacion sin reindexar el catalogo en cada peticion.
- Filtrado de outfits generados por otros sistemas: el checkpoint CP puntua la compatibilidad de un conjunto candidato y descarta combinaciones incoherentes antes de mostrarlas al usuario.
- Motor de "complete the look" en aplicaciones de moda: el modelo CIR con FITB accuracy de 0,68 en `nondisjoint` ofrece una base medible para funcionalidades de estilo en produccion.
- Investigacion academica sobre Polyvore: los checkpoints y las caches publicadas permiten reproducir las metricas de la model card sin reentrenar el extractor de embeddings, lo que reduce el coste computacional de la comparacion con nuevos metodos.
- Evaluacion de extractores visuales de moda: al publicar caches de FashionCLIP y FashionSigLIP para `nondisjoint`, el repositorio sirve para comparar el impacto del backbone en las tareas CP y CIR manteniendo fijo el transformer.
- Prototipado de asistentes de armario virtual: el modelo puede puntuar combinaciones propuestas por el usuario y sugerir alternativas complementarias, con la salvedad de que requiere un pipeline propio de extraccion de embeddings para prendas nuevas.
- Benchmark interno de sistemas de recomendacion: las metricas documentadas (ROC AUC 0,9513 en CP `nondisjoint`, MRR 0,8169 en CIR `nondisjoint`) sirven como linea base para comparar modelos propios.

## Benchmarks y rendimiento

Resultados en Polyvore, split `test`, con embeddings precalculados. Metricas en escala 0-1, redondeadas a cuatro decimales.

### Nondisjoint

| Metrica / detalle | CP | CIR FITB |
|---|---:|---:|
| Epoca del checkpoint | 76 | 19 |
| Ejemplos evaluados | 20.000 | 10.000 |
| Accuracy | 0,8478 | 0,6807 (FITB) |
| Precision | 0,9489 | no disponible |
| Recall | 0,7352 | no disponible |
| F1 | 0,8285 | no disponible |
| ROC AUC | 0,9513 | no disponible |
| MRR | no disponible | 0,8169 |
| Recall@2 | no disponible | 0,8782 |

### Disjoint

| Metrica / detalle | CP | CIR FITB |
|---|---:|---:|
| Epoca del checkpoint | 76 | 22 |
| Ejemplos evaluados | 30.290 | 15.145 |
| Accuracy | 0,6904 | 0,6640 (FITB) |
| Precision | 0,9816 | no disponible |
| Recall | 0,3880 | no disponible |
| F1 | 0,5561 | no disponible |
| ROC AUC | 0,9202 | no disponible |
| MRR | no disponible | 0,8063 |
| Recall@2 | no disponible | 0,8664 |

Las pruebas de CIR se ejecutaron sin `category_emb`. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no documenta el numero de parametros del transformer ni el consumo en inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo presumiblemente sobre GPU, pero no se especifica el hardware.
- Ajuste en GPU de consumo: no disponible. El cuello de botella real no es el transformer, sino el almacenamiento de las caches de embeddings (52,3 GB en total) y la extraccion de embeddings de nuevas prendas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza a traves del codigo del repositorio de GitHub del autor, cargando los `.pt` con PyTorch.
- Latencia y throughput: no disponibles.
- Almacenamiento: planificar al menos 52,3 GB para el repositorio completo, o descargar selectivamente solo los checkpoints y caches del subset de interes.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de alternativas en la informacion proporcionada. La comparativa se limita a la categoria funcional.

| Modelo | Tarea | Backbone de embeddings | Licencia | Disponibilidad |
|---|---|---|---|---|
| OutfitTransformer-weights (FlorindoDev) | CP y CIR sobre Polyvore | FashionCLIP, FashionSigLIP | no disponible | Pesos en Hugging Face, codigo en GitHub |
| Alternativas de la misma categoria | CP y CIR | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede asumir permiso para uso comercial sin consultar al autor.
- El repositorio no es un modelo de `transformers`: requiere el codigo del repositorio de GitHub para cargar y ejecutar los checkpoints.
- El rendimiento cae de forma notable en la particion `disjoint`: el recall de CP baja de 0,7352 a 0,3880 y el F1 de 0,8285 a 0,5561, lo que refleja la dificultad de generalizar a prendas no vistas durante el entrenamiento.
- El modelo depende de embeddings precalculados de FashionCLIP o FashionSigLIP; cualquier prenda nueva debe pasar por el mismo extractor para mantener la coherencia del espacio vectorial.
- Las metricas de CIR se obtuvieron sin `category_emb`, por lo que no reflejan el comportamiento con esa caracteristica activada.
- El dominio esta acotado a moda y al dataset Polyvore; no es transferible a otras tareas sin reentrenamiento.
- No hay informacion sobre sesgos demograficos, geograficos o de estilo del dataset Polyvore, que suele estar sesgado hacia ciertos estilos y mercados.
- Riesgo de sobreajuste: en `nondisjoint` el mejor CP se selecciona en la epoca 76 de 200 planificadas, y en `disjoint` solo se conservan las epocas 50-76, lo que sugiere inestabilidad en el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de los resultados por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlorindoDev/OutfitTransformer-weights
- Codigo y arquitectura en GitHub: https://github.com/FlorindoDev/OutfitTransformer
- Configuracion CP `nondisjoint`: https://huggingface.co/FlorindoDev/OutfitTransformer-weights/blob/main/checkpoints/nondisjoint/cp_precomputed-flashionclip/config.json
- Configuracion CIR `nondisjoint`: https://huggingface.co/FlorindoDev/OutfitTransformer-weights/blob/main/checkpoints/nondisjoint/cir_precomputed-flashionclip/config.json
- Configuracion CP `disjoint`: https://huggingface.co/FlorindoDev/OutfitTransformer-weights/blob/main/checkpoints/disjoint/cp_precomputed-flashionclip/config.json
- Configuracion CIR `disjoint`: https://huggingface.co/FlorindoDev/OutfitTransformer-weights/blob/main/checkpoints/disjoint/cir_precomputed-flashionclip/config.json
