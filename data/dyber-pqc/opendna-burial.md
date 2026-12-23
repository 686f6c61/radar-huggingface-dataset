# dyber-pqc/opendna-burial

## Resumen

`opendna-burial` es un modelo de lenguaje de proteinas especializado en la prediccion de enterramiento de residuos (burial) y accesibilidad al solvente relativa (RSA) a nivel de residuo individual. Lo desarrolla el usuario `dyber-pqc` dentro del proyecto OpenDNA y se distribuye como un fine-tuning del modelo base ESM-2 de 150 millones de parametros (`facebook/esm2_t30_150M_UR50D`). La tarea es de regresion por residuo: para cada posicion de una secuencia de aminoacidos, el modelo estima un valor continuo de enterramiento en lugar de una simple clasificacion binaria.

El modelo es relevante porque la accesibilidad al solvente es una caracteristica estructural clave para el diseno de proteinas, la prediccion de sitios de union, la evaluacion de mutaciones y el estudio de interfaces proteina-proteina. Al estar construido sobre ESM-2, hereda las representaciones de un protein language model ampliamente validado, lo que permite obtener predicciones por residuo sin necesidad de predecir primero la estructura 3D completa.

El repositorio se encuentra en estado inicial (0 descargas, 0 likes, creado y actualizado en diciembre de 2026) y el acceso es restringido (gated), por lo que es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. No se ha publicado informacion sobre benchmarks ni sobre el proceso de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en ESM-2 (fine-tuning de `facebook/esm2_t30_150M_UR50D`) |
| Parametros totales | ~150 millones (heredados del modelo base ESM-2 t30 150M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ESM-2 t30 soporta secuencias de hasta 1022 residuos, aunque no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | opendna-community-1.0 (acceso restringido / gated) |
| Formato de pesos | no disponible (libreria `opendna`; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo se basa en ESM-2 (`esm2_t30_150M_UR50D`), un transformer encoder preentrenado con enmascaramiento de tokens sobre secuencias de proteinas (UniRef). Sobre esta base, `dyber-pqc` ha realizado un fine-tuning supervisado para una tarea de regresion por residuo: predecir el grado de enterramiento (burial) o la accesibilidad al solvente relativa (RSA) de cada aminoacido de la secuencia. La cabecera de regresion sustituye o acompana a la cabeza original de enmascaramiento, produciendo un valor continuo por posicion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset `dyber-pqc/opendna-burial`, ni sobre el uso de tecnicas como RLHF, DPO o decodificacion especulativa. Tampoco se detalla si el fine-tuning fue completo o mediante adaptadores (LoRA). La libreria declarada es `opendna`, lo que sugiere un formato y pipeline propios del proyecto OpenDNA.

## Capacidades

- Prediccion de enterramiento (burial) y accesibilidad al solvente relativa (RSA) por residuo a partir de una secuencia de aminoacidos.
- Regresion continua por posicion, adecuada para umbralizar o rankear residuos segun su exposicion.
- Representaciones contextuales de proteinas heredadas de ESM-2, utiles para tareas downstream.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multilingue en el sentido de lenguaje natural; opera sobre el alfabeto de aminoacidos.
- No se ha documentado modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.

## Casos de uso

- Prediccion de sitios de union en proteinas: el modelo asigna un valor de enterramiento a cada residuo, permitiendo identificar regiones expuestas al solvente candidatas a interaccion con ligandos o con otras proteinas.
- Evaluacion de mutaciones: al comparar el perfil de burial predicho para una secuencia wild-type y una variante, se puede estimar si una mutacion altera la exposicion de residuos clave en el core o en la superficie.
- Diseno de proteinas: en pipelines de generacion de secuencias, filtrar candidatos cuyos residuos hidrofobicos muestren un patron de enterramiento coherente con un core plegado.
- Anotacion funcional de proteinas: combinar el perfil de RSA con otras predicciones (dominios, motivos) para priorizar residuos funcionales en estudios de caracterizacion.
- Analisis de interfaces proteina-proteina: identificar residuos de interfaz como aquellos con alta exposicion en el monomer y cambios de burial en el complejo.
- Cribado de variantes en bioinformatica: procesar lotes de secuencias en pipelines de anotacion estructural ligera, sin requerir prediccion 3D completa.
- Investigacion en plegamiento: usar el perfil de burial como caracteristica auxiliar en modelos de prediccion de estructura o de estabilidad termica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (~150 M de parametros), la inferencia en precision completa (fp32) requeriria aproximadamente 0,6 GB de pesos, y en fp16/bf16 alrededor de 0,3 GB, mas el overhead de activaciones y del contexto de secuencia.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPUs consumer (por ejemplo, RTX 3060, RTX 4090) y con GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano de 150 M de parametros, aunque no se confirma en la ficha.
- Opciones de despliegue: no disponible; la libreria declarada es `opendna`, y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dyber-pqc/opendna-burial` | ~150 M (ESM-2 t30 150M) | no disponible | Regresion de burial/RSA por residuo | opendna-community-1.0 | Gated en Hugging Face |
| `facebook/esm2_t30_150M_UR50D` | ~150 M | 1022 residuos (segun ESM-2) | Protein language model (MLM) | MIT | Publico en Hugging Face |
| `facebook/esm2_t33_650M_UR50D` | ~650 M | 1022 residuos (segun ESM-2) | Protein language model (MLM) | MIT | Publico en Hugging Face |
| `biohub/esm2_t30_150M_UR50D` | ~150 M | no disponible | Protein language model (MLM) | no disponible | Publico en Hugging Face |

La comparativa se limita al modelo base y a variantes de ESM-2 de distinto tamano, ya que no se dispone de informacion sobre otros modelos especificos de prediccion de burial/RSA por residuo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de ESM-2, hereda los sesgos de los datos de preentrenamiento (UniRef), con posible sobrerrepresentacion de proteinas bien estudiadas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la regresion puede producir valores poco fiables en secuencias fuera de distribucion o en regiones desordenadas.
- Limitaciones de contexto o idioma: no se especifica la longitud maxima de secuencia soportada; el modelo base ESM-2 t30 tiene un limite de 1022 residuos, pero no se confirma para este fine-tuning. No es un modelo de lenguaje natural.
- Restricciones de licencia: licencia `opendna-community-1.0` con acceso restringido (gated); es necesario aceptar condiciones en Hugging Face. No se detallan las restricciones de uso comercial en la informacion disponible.
- Caveats para produccion: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay benchmarks publicados ni documentacion de entrenamiento. El tamano del repo es 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el formato no es el habitual. La libreria `opendna` es poco comun y su soporte no esta documentado. No se recomienda su uso en produccion sin validacion propia.
- No se ha documentado el pipeline de inferencia ni el formato exacto de entrada/salida.

## Enlaces

- Hugging Face: https://huggingface.co/dyber-pqc/opendna-burial
- Modelo base (segun ficha): https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Modelo base alternativo (segun tags): https://huggingface.co/biohub/esm2_t30_150M_UR50D
- Dataset: https://huggingface.co/datasets/dyber-pqc/opendna-burial
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
