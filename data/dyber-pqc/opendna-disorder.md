# dyber-pqc/opendna-disorder

## Resumen

OpenDNA-disorder es un modelo de clasificacion por residuo (token classification) para la prediccion de regiones de desorden intrinseco en proteinas (IDP, *intrinsically disordered proteins*). Lo publica el espacio de nombres `dyber-pqc` como parte del ecosistema OpenDNA, con la libreria `opendna` como runtime oficial y licencia `opendna-community-1.0`. No es un modelo de lenguaje generativo: su salida es una etiqueta por aminoacido de la secuencia de entrada.

El modelo parte de un fine-tuning del checkpoint ESM-2 de 150M de parametros (`facebook/esm2_t30_150M_UR50D`, 30 capas, ventana de 512 tokens en su formulacion original), adaptado a una tarea de proteina especifica mediante el dataset `dyber-pqc/opendna-disorder`. El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere pesos alojados fuera del repo o un estado de publicacion incompleto en el momento de la consulta; el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Es relevante para investigadores que necesitan anotar regiones desordenadas a escala de proteoma con un modelo pequeno, ejecutable en una unica GPU consumer, integrable en pipelines bioinformaticos como sustituto o complemento de predictores clasicos tipo IUPred o metapredict. Ahora bien, la informacion publica disponible (0 descargas, 0 likes, repo vacio y ficha sin model card detallada) obliga a tratar la ficha como preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo ESM-2 (base `esm2_t30_150M_UR50D`, 30 capas) con cabeza de token classification |
| Parametros totales | ~150 millones (heredados del modelo base ESM-2 150M; no disponible el detalle del checkpoint subido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia (limite estandar de `esm2_t30_UR50D`); no disponible confirmacion para el fine-tune |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica: entrada de secuencia de aminoacidos (alfabeto proteico de ESM-2), sin idioma natural |
| Licencia | opendna-community-1.0 (`license:other`), con acceso restringido mediante gate en Hugging Face |
| Formato de pesos | No disponible (tamano de repo declarado: 0.0 GB) |
| Pipeline | token-classification |
| Tarea | Prediccion por residuo de desorden intrinseco (IDP) |
| Libreria de inferencia | `opendna` |
| Dataset de entrenamiento | `dyber-pqc/opendna-disorder` |

## Arquitectura y entrenamiento

El backbone es `esm2_t30_150M_UR50D`: un transformer encoder bidireccional de ESM-2 entrenado originalmente con modelado de lenguaje enmascarado sobre secuencias de proteinas (UniRef). Sobre ese backbone se anade una cabeza de clasificacion por token que produce, para cada residuo de la secuencia de entrada, una etiqueta relacionada con desorden intrinseco. El pipeline declarado (`token-classification`) y los tags (`per-residue`, `intrinsic-disorder`, `idp`) confirman este diseno de salida secuencia-a-secuencia etiquetada.

No se dispone de informacion publica sobre el numero de tokens, la composicion del dataset de entrenamiento, la estrategia de ajuste (congelacion total, LoRA o fine-tuning completo), el numero de epochs, la funcion de perdida ni si se aplico calibracion de etiquetas o post-procesado. Tampoco consta el esquema de etiquetas exacto (binario orden/desorden o multi-clase tipo DisProt) ni el umbral de decision asociado. Cualquier afirmacion al respecto seria especulativa y debe tratarse como no disponible hasta que se publique la model card.

## Capacidades

- Prediccion de desorden intrinseco a nivel de residuo sobre secuencias de proteinas de hasta 512 aminoacidos por ventana.
- Anotacion de proteinas completas mediante ventaneo por solapamiento en un pipeline externo.
- Integracion en flujos de bioinformatica como tarea `token-classification` asociada a la libreria `opendna`.
- Extraccion de representaciones contextuales de secuencia gracias al backbone ESM-2, si el framework expone acceso a los hidden states.
- Evaluacion por residuo mediante metricas de segmentacion (MCC, F1 por residuo, AUC a nivel de residuo), si el post-procesado lo habilitan; depends del esquema de etiquetas, no confirmado.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de biologia computacional.

## Casos de uso

- Anotacion de proteomas a gran escala: aplicar el modelo sobre bases de datos tipo UniProt para generar mapas de regiones desordenadas por proteina, aprovechando que el backbone de 150M de parametros permite procesar decenas de miles de secuencias por GPU y hora.
- Priorizacion de dianas terapeuticas: identificar regiones desordenadas como candidatas a sitios de union, modificacion postraducional o interaccion proteina-proteina antes de disenar farmacos o peptidos.
- Enriquecimiento de pipelines de estructura proteica: marcar residuos desordenados para descartarlos en predicciones de estructura (AlphaFold y similares) o en estudios de crio-EM, donde las regiones flexibles degradan la calidad del modelo.
- Clasificacion de mutaciones en regiones desordenadas: evaluar como variantes clinicas de novelas se ubican en segmentos desordenados, relevantes en oncologia y enfermedades geneticas.
- Construccion y validacion de datasets: usar el modelo como predictor automatico para curar conjuntos de anotacion de IDP en laboratorios con presupuesto limitado, comparando contra curación manual de DisProt.
- Analisis de eslabones en genoma-to-fenotipo: anotar ORFs de genomas recien secuenciados sin anotacion experimental, como metagenomica o genomes de referencia en construccion.
- Feature engineering para modelos aguas abajo: incorporar la probabilidad de desorden por residuo como caracteristica en clasificadores de solubilidad, agregacion o biofisica de proteinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No consta metrica alguna en la ficha de Hugging Face, ni comparativa frente a predictores de IDP de referencia, ni registro de evaluacion sobre DisProt, CASP o similares. El repositorio declara 0 descargas y 0 likes, por lo que no existe evidencia empirica externa.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0.3-0.6 GB para los pesos del backbone de 150M de parametros, mas activaciones y memoria de contexto (batch variable).
- Es suficientemente pequeno para ejecutarse en GPU consumer: RTX 3060 (8 GB), RTX 4060, RTX 4090, inclusive en integradas con VRAM compartida para lotes pequenos.
- GPU de datacenter (A100, H100, L40S) solo recomendables si se busca throughput alto sobre proteomas completos.
- Opciones de despliegue: la libreria oficial referenciada es `opendna`; el backbone ESM-2 es compatible con PyTorch/Transformers, lo que abre la puerta a exportacion a ONNX u otros runtimes si la articulacion del checkpoint lo permite. La conversion a GGUF debe considerarse experimental, ya que `llama.cpp` no tiene soporte nativo para ESM-2.
- Latencia y throughput: no disponibles. Como referencia del backbone, ESM-2 150M procesa lotes de decenas de secuencias de 512 tokens por segundo en una RTX 4090, pero no hay medicion oficial para este fine-tune.
- Acceso restringido: cualquier despliegue requiere aceptar la licencia en Hugging Face antes de descargar pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dyber-pqc/opendna-disorder | ~150M (ESM-2 150M) | 512 tokens | Clasificacion de desorden por residuo | opendna-community-1.0, gated | Repo vacio en apariencia (0.0 GB), acceso gated |
| ESM-2 150M (`facebook/esm2_t30_150M_UR50D`) | 150M | 512 tokens | Modelo base de representaciones, sin cabeza especifica | MIT | Abierta, muy descargado |
| IUPred2A | No basado en redes neuronales | Secuencia completa | Prediccion de IDP | Uso academico | Servidor web y libreria |
| metapredict | Basado en redes pequeñas sobre secuencia | Variable | Prediccion de IDP | MIT (verificar) | Codigo abierto |

La comparativa con ESM-2 base es directa: opendna-disorder es el mismo backbone con cabeza de clasificacion reentrenada, pero la model card publica no permite cuantificar la mejora. Frente a predictores clasicos como IUPred2A o metapredict, el argumento de opendna-disorder es una representacion contextual de proteinas potencialmente mejor generalizacion, pero sin datos publicados no es posible verificar esa ventaja.

## Limitaciones y advertencias

- La ficha de Hugging Face no contiene model card detallada: se desconoce el esquema de etiquetas, el umbral de decision, el dataset concreto (distribucion de proteinas, balance de clases) y las metricas de validacion.
- El repositorio declara 0.0 GB y 0 descargas, con actualizacion reciente: existe riesgo de que el checkpoint no este completo o de que la carga fallida no sea representativa de su calidad real.
- Acceso restringido (`gated`): hay que aceptar la licencia `opendna-community-1.0` en la interfaz de Hugging Face. Conviene revisar si esta permite uso comercial, ya que el campo `license` aparece como `other`.
- Riesgo de sesgo heredado del dataset de entrenamiento: segmentos de proteinas con anotacion experimental escasa (por ejemplo, proteinas no estudiadas en DisProt) pueden recibir predicciones poco calibradas.
- Limitacion de contexto: maximo 512 tokens; proteinas de mas de 512 residuos requieren ventaneo, lo que introduce artefactos en los extremos de las ventanas.
- Solo aminoacidos estandar: secuencias con caracteres no canonicos (X, B, Z, U, O) pueden degradar la prediccion o provocar errores segun la tokenizacion.
- No es un predictor de estructura: la etiqueta "desorden" no equivale a region flexible en un estado conformacional concreto ni a una prediccion de un ensemble estructural.
- Sin benchmarks publicados: no se debe asumir superioridad frente a IUPred2A, metapredict o fine-tunes de ESM-2 equivalentes sin realizar evaluacion local.
- El autor `dyber-pqc` no dispone de historial publico de contribuciones en Hugging Face, lo que reduce la senal de confianza en el proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dyber-pqc/opendna-disorder
- Modelo base ESM-2 150M: https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Dataset declarado: https://huggingface.co/datasets/dyber-pqc/opendna-disorder
- Perfil del autor: https://huggingface.co/dyber-pqc
- Licencia opendna-community-1.0: no disponible como URL publica en la informacion proporcionada
