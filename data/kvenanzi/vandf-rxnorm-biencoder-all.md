# kvenanzi/vandf-rxnorm-biencoder-all

## Resumen

VANDF-RxNorm bi-encoder es un modelo de similitud semantica especializado en normalizacion de farmacos. Lo desarrolla el usuario independiente kvenanzi y parte de SapBERT (cambridgeltl/SapBERT-from-PubMedBERT-fulltext), un BERT base afinado sobre terminologia biomedica. Su tarea concreta es mapear cadenas del VA National Drug File (VANDF) a su equivalente en RxNorm, en concreto a un clinical drug (SCD o SBD: ingrediente, concentracion y forma farmaceutica). Resuelve un problema de entity linking en el ambito de la salud: convertir descripciones heterogeneas de medicamentos en identificadores RxCUI estandarizados.

El modelo tiene 109,48 millones de parametros y una ventana de entrada de 96 tokens, suficiente para nombres de farmacos. Se distribuye como sentence-transformers con pesos safetensors y un repositorio de 0,4 GB que incluye artefactos auxiliares: configuracion de preprocesado, calibracion de scores y un fichero de candidatos con 27.287 nombres SCD/SBD activos de RxNorm. Esta version se entreno sobre las 14.369 cadenas VANDF con correspondencia SCD/SBD, de modo que todas las familias de ingredientes aparecen en entrenamiento.

Su relevancia practica esta en la calibracion: no solo devuelve el candidato mas probable, sino una probabilidad calibrada que permite enrutar automaticamente los casos seguros y derivar a revision farmaceutica los inciertos. El umbral por defecto (0,961) se eligio para obtener un 99% de precision, con una cobertura aproximada del 50%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bi-encoder de similitud), base SapBERT-from-PubMedBERT-fulltext |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens (max_seq_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

Se trata de un bi-encoder basado en BERT: codifica por separado la cadena de entrada y cada nombre candidato de RxNorm, y compara sus embeddings mediante similitud coseno. El entrenamiento usa MultipleNegativesRankingLoss sobre tripletas compuestas por cadena VANDF, nombre RxNorm correcto y un negativo duro; el negativo duro comparte ingredientes con el positivo pero difiere en concentracion o forma farmaceutica, lo que fuerza al modelo a discriminar esos atributos. Se aplica el normalizador determinista de concentraciones de la version anterior.

Los datos son todas las cadenas VANDF con un SCD/SBD en RxNorm del 2026-09-08: 14.369 cadenas y 14.372 pares, sin retener ninguna familia de ingredientes. El ajuste fue de una sola epoca, batch 64, learning rate 2e-5, 10% de warmup, fp16, max_seq_length 96 y semilla 42, ejecutado en una A100 de Colab. La calibracion combina una temperatura (0,0386) y una capa de Platt sobre coseno, margen top-1 menos top-2 y log softmax, ajustada con predicciones out-of-fold agrupadas de 12.227 cadenas VANDF emparejadas y 819 farmacos reales sin SCD/SBD.

## Capacidades

- Generacion de embeddings de similitud semantica para cadenas cortas de nombres de farmacos.
- Normalizacion de entidades: mapea descripciones VANDF a clinical drugs de RxNorm (SCD/SBD).
- Recuperacion top-5 de candidatos, util para sugerencias en revision manual.
- Confianza calibrada por prediccion, con umbral configurable para enrutamiento automatico.
- Discriminacion fina entre ingredientes iguales con distinta concentracion o forma farmaceutica.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No tiene capacidades de vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Normalizacion de catalogos farmaceuticos internos: dado un listado de medicamentos en formato VANDF, el modelo devuelve el RxCUI correspondiente para interoperar con sistemas que usan RxNorm.
- Enrutamiento con revision humana: usando la confianza calibrada y el umbral de 0,961, los casos seguros se aceptan automaticamente y los inciertos se derivan a un farmaceutico, reduciendo carga manual sin sacrificar precision.
- Deduplicacion de registros de medicacion: al proyectar las cadenas a un espacio comun, se pueden agrupar variantes de escritura del mismo clinical drug y consolidar historiales de pacientes.
- Enriquecimiento de datos de farmacia en pipelines ETL: el modelo se integra como paso de entity linking que anade codigos RxNorm a registros de origen VA.
- Sugerencia asistida en herramientas de codificacion clinica: se muestran los cinco candidatos mas probables junto a su probabilidad para que el codificador elija.
- Control de calidad de mapeos existentes: comparando el mapeo actual con la prediccion del modelo se detectan discrepancias de concentracion o forma farmaceutica que merecen revision.
- Busqueda de equivalencias entre vocabularios: aunque la precision cae a unos 0,75 en nombres de etiquetas FDA (MTHSPL), puede usarse como generador de candidatos en ese escenario con validacion posterior.

## Benchmarks y rendimiento

Resultados de validacion cruzada de la receta (siete particiones por hash de ingrediente), no medidos sobre este modelo concreto:

| Metrica | Valor | n |
|---|---|---|
| acc@1 agrupada out-of-fold | 0,894 (IC 95% Wilson 0,889–0,899) | 12.227 cadenas VANDF |
| recall@5 agrupado | 0,975 | 12.227 cadenas VANDF |
| Rango de acc@1 entre particiones | 0,864–0,932 | 1.533–1.890 por particion |

Comparacion con el primer modelo (vandf-rxnorm-biencoder) en cadenas no vistas por ambos:

| Conjunto | n | Primer modelo | Este modelo |
|---|---|---|---|
| Nombres FDA con ingredientes vistos por ambos | 28.464 | 0,729 | 0,753 |
| Nombres FDA con ingredientes solo vistos por este | 13.492 | 0,716 | 0,746 |
| Cadenas VA vistas por ambos | 9.287 | 0,939 | 0,909 |

Calibracion con umbrales elegidos en seis particiones y aplicados a la septima:

| Objetivo | Umbral (agrupado) | Precision en particion retenida | Cobertura |
|---|---|---|---|
| 95% | 0,735 | 0,922–0,967 | aprox. 0,81 |
| 99% (por defecto) | 0,961 | 0,986–0,998 | aprox. 0,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (109 millones de parametros, unos 0,22 GB de pesos) mas el indice de 27.287 candidatos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 o H100 solo necesarias para reentrenar, no para inferir.
- Cabe en GPU de consumo: si, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (tag text-embeddings-inference y endpoints_compatible), o el paquete propio rxnorm-vandf con la clase Mapper.
- Latencia y throughput: no disponible; el coste dominante es la busqueda sobre los 27.287 candidatos, que conviene precomputar como embeddings.
- Descarga del modelo: aproximadamente 450 MB segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| kvenanzi/vandf-rxnorm-biencoder-all | 109,5 M | 96 tokens | VANDF a RxNorm SCD/SBD | apache-2.0 | Entrenado con todas las familias de ingredientes; acc@1 estimada 0,894 |
| kvenanzi/vandf-rxnorm-biencoder | no disponible | 96 tokens | VANDF a RxNorm SCD/SBD | no disponible | Version previa; mejor en cadenas VA vistas (0,939) y peor en no vistas |
| cambridgeltl/SapBERT-from-PubMedBERT-fulltext | no disponible | no disponible | Similitud de entidades biomedicas | no disponible | Modelo base generalista; no resuelve por si solo el mapeo a SCD/SBD |

## Limitaciones y advertencias

- No dispone de conjunto de test propio: la precision indicada procede de validacion cruzada de la receta (una particion, una semilla), no de una medicion directa sobre estos pesos.
- Entrenado solo con cadenas VA: en nombres de etiquetas FDA la acc@1 baja a aproximadamente 0,75, y otros vocabularios no estan medidos.
- Los candidatos corresponden a RxNorm 2026-09-08; RxNorm se actualiza mensualmente, por lo que hay que reconstruir candidates.parquet con una version mas reciente.
- No apto para uso clinico no supervisado: debe usarse la confianza para derivar casos inciertos a un farmaceutico o presentar el top-5 como sugerencias.
- Solo ingles; no cubre descripciones en otros idiomas.
- Riesgo de alucinacion en el sentido de asignar un SCD/SBD incorrecto cuando la cadena de entrada no tiene correspondencia real; la calibracion mitiga pero no elimina este riesgo.
- Sesgos no documentados en la informacion disponible; el modelo hereda los del corpus PubMed y del vocabulario VA.
- Licencia apache-2.0, que permite uso comercial, pero la responsabilidad sobre el uso clinico recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvenanzi/vandf-rxnorm-biencoder-all
- Modelo base SapBERT: https://huggingface.co/cambridgeltl/SapBERT-from-PubMedBERT-fulltext
- Modelo previo: https://huggingface.co/kvenanzi/vandf-rxnorm-biencoder
- Dataset de pares: https://huggingface.co/datasets/kvenanzi/vandf-rxnorm-pairs
- Repositorio de codigo: https://github.com/kvenanzi/rxnorm
- Articulo tecnico: https://withinnoise.dev/blog/posts/vandf-rxnorm-interventions/
- Registro de experimentos: https://wandb.ai/within-noise/rxnorm-vandf/table
