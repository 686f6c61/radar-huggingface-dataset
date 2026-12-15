# apple/simplefold2_confidence

## Resumen

SimpleFold2-Confidence es un modelo de prediccion de confianza estructural para proteinas desarrollado por Apple, disenado para puntuar las estructuras generadas por los modelos de la familia SimpleFold2. Tecnicamente no es un modelo de plegamiento autonomo, sino la troncal (trunk) de SimpleFold2-3B con sus pesos de entrenamiento (no la media movil) a la que se ha anadido una cabeza de confianza al estilo AlphaFold3 que predice pAE, pDE, un distograma y pLDDT por atomo.

El modelo resuelve un problema critico en biologia estructural computacional: estimar la fiabilidad de una estructura predicha antes de usarla en aplicaciones downstream. Reporta pLDDT, pAE, pTM, ipTM y el ranking score de AlphaFold3 para cada estructura. Con 3.5B parametros y pesos en safetensors (14.1 GB en el repositorio), se distribuye bajo licencia Apple Machine Learning Research Model.

Su relevancia radica en que forma parte del ecosistema SimpleFold2, una familia de modelos de co-folding biomolecular basados en transformers y flow matching, publicada junto al paper arXiv:2612.08478 y con codigo abierto en el repositorio ml-simplefold de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching y cabeza de confianza estilo AlphaFold3 (pAE, pDE, distograma, pLDDT por atomo) |
| Parametros totales | 3.5B (3.295.011.795 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biologia estructural, no de lenguaje) |
| Licencia | apple-amlr (Apple Machine Learning Research Model license) |
| Formato de pesos | safetensors |
| Modelo base | apple/simplefold2_3b |
| Tamano del repositorio | 14.1 GB |

## Arquitectura y entrenamiento

SimpleFold2-Confidence reutiliza la troncal de SimpleFold2-3B (3.3B parametros) con sus pesos de entrenamiento en lugar de la media movil (EMA), y le anade una cabeza de confianza de inspiracion AlphaFold3. Esta cabeza predice cuatro salidas: error alineado predicho (pAE), error de distancia predicho (pDE), un distograma y pLDDT por atomo. A partir de estas salidas, el modelo calcula pLDDT, pAE, pTM, ipTM y el ranking score de AlphaFold3.

La cabeza se entreno y evaluo exclusivamente sobre estructuras generadas por SimpleFold2-3B. Segun la model card, tambien puede puntuar estructuras de otros modelos de la familia SimpleFold2, pero su rendimiento en esos casos no ha sido evaluado. La familia SimpleFold2 emplea flow matching como paradigma generativo y se entrena con datos del PDB combinados con destilacion de monomeros de OpenFold3 (para el modelo 3B). El pipeline completo descarga ademas los modelos de lenguaje de proteinas ESMC-6B y E1-600M en el primer uso.

## Capacidades

- Prediccion de confianza estructural: genera pLDDT, pAE, pDE, distograma, pTM, ipTM y ranking score de AlphaFold3 para estructuras proteicas.
- Puntuacion de estructuras generadas por SimpleFold2-3B (entrenamiento y evaluacion) y, sin evaluar, de otros modelos SimpleFold2.
- Integracion en el pipeline de inferencia de SimpleFold2 mediante el flag `--confidence` y `--confidence-model`.
- Ejecucion en backend MLX para Apple silicon, con soporte de `--offload-plm` en equipos con 64 GB de memoria.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Filtrado de estructuras en pipelines de plegamiento: tras generar candidatos con SimpleFold2-3B, usar este modelo para obtener pLDDT y pAE por residuo y descartar predicciones de baja confianza antes de analisis downstream.
- Seleccion de mejores modelos en docking o co-folding: emplear pTM e ipTM para rankear complejos proteina-ligando o proteina-proteina y priorizar los candidatos mas fiables.
- Validacion de regiones desordenadas: usar el pLDDT por atomo para identificar dominios bien plegados frente a regiones intrinsecamente desordenadas en un diseño proteico.
- Control de calidad en descubrimiento de farmacos: integrar el ranking score en un flujo de cribado virtual para reducir el numero de estructuras que pasan a simulacion molecular o docking experimental.
- Anotacion de datasets estructurales: puntuar grandes lotes de estructuras generadas para construir conjuntos de datos filtrados por fiabilidad, utiles para entrenar otros modelos.
- Investigacion en biologia estructural: comparar la confianza de estructuras generadas con distintas variantes de SimpleFold2 (3B, 850M, 410M, 155M) para estudiar el efecto del tamano del modelo en la calidad de la prediccion.
- Despliegue local en Apple silicon: ejecutar el pipeline completo con backend MLX en un Mac con 64 GB de memoria para experimentos sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan 14.1 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria mas overhead para cargar el modelo en precision completa.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado; el tamano de pesos (14.1 GB) sugiere que no cabe en GPUs consumer de 8-12 GB sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: CLI `simplefold2 predict` del repositorio ml-simplefold, con backend MLX en Apple silicon (con `--offload-plm` para equipos de 64 GB). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el pipeline descarga adicionalmente ESMC-6B y E1-600M, lo que incrementa los requisitos de memoria y almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleFold2-Confidence | 3.5B | No disponible | No disponible | apple-amlr | Hugging Face (apple/simplefold2_confidence) |
| SimpleFold2-3B | 3.3B | No disponible | No disponible | apple-amlr | Hugging Face (apple/simplefold2_3b) |
| SimpleFold2-850M | 856M | No disponible | No disponible | apple-amlr | Hugging Face (apple/simplefold2_850m) |
| SimpleFold2-410M | 411M | No disponible | No disponible | apple-amlr | Hugging Face (apple/simplefold2_410m) |
| SimpleFold2-155M | 155M | No disponible | No disponible | apple-amlr | Hugging Face (apple/simplefold2_155m) |

SimpleFold2-Confidence se diferencia de los demas modelos SimpleFold2 en que no genera estructuras, sino que las puntua. No se dispone de datos comparativos de rendimiento frente a cabezas de confianza de AlphaFold3 u otros modelos de biologia estructural en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza de confianza se entreno y evaluo solo sobre estructuras de SimpleFold2-3B; su fiabilidad al puntuar estructuras de otros modelos SimpleFold2 (850M, 410M, 155M) no ha sido evaluada.
- No es un modelo de proposito general: no genera texto, codigo ni mantiene conversaciones; su unico uso es la puntuacion de confianza estructural.
- No se documentan datos de sesgo, alucinacion ni limitaciones de contexto en la informacion disponible.
- Licencia apple-amlr: es necesario revisar los terminos del Apple Machine Learning Research Model license antes de cualquier uso comercial.
- El pipeline depende de modelos de lenguaje de proteinas externos (ESMC-6B y E1-600M) con sus propias licencias, detalladas en el archivo ACKNOWLEDGEMENTS del repositorio.
- El modelo tiene muy pocas descargas (2) y ningun like en el Hub en el momento de la consulta, lo que indica un despliegue muy reciente y poca validacion comunitaria.
- No se dispone de informacion sobre cuantizacion ni sobre despliegue en GPUs consumer, lo que limita las opciones de produccion en hardware asequible.

## Enlaces

- Hugging Face: https://huggingface.co/apple/simplefold2_confidence
- Paper: https://arxiv.org/abs/2612.08478
- GitHub: https://github.com/apple-aiml-research/ml-simplefold
- Modelo base: https://huggingface.co/apple/simplefold2_3b
- Licencia del modelo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE_MODEL
- Licencia del codigo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE
- Agradecimientos y licencias de modelos externos: https://github.com/apple-aiml-research/ml-simplefold/blob/main/ACKNOWLEDGEMENTS
