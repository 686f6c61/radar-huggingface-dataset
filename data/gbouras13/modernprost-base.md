# gbouras13/modernprost-base

## Resumen

ModernProst-base es un modelo de aprendizaje profundo desarrollado por gbouras13 (GitHub/Hugging Face) que predice secuencias del alfabeto estructural Foldseek 3Di (20 estados) y del alfabeto estructural de 12 estados a partir de la secuencia de aminoacidos de una proteina. Es decir, traduce una cadena lineal de residuos a una representacion estructural discreta que puede usarse directamente como query o target en busquedas Foldseek, sin necesidad de predecir primero la estructura 3D completa. El modelo tiene aproximadamente 1.040 millones de parametros (1B) y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`).

La relevancia practica es notable: sustituye el pipeline clasico de prediccion estructural (por ejemplo, AlphaFold) seguido de conversion a 3Di por un unico paso autorregresivo por residuo, lo que reduce drasticamente el coste computacional de generar perfiles estructurales a gran escala. El modelo se entrena sobre el dataset `gbouras13/ModernProst-3di12st` y se complementa con una variante para perfiles PSSM (`modernprost-pssm`).

En noviembre de 2026 el autor anadio un cabezal opcional de prediccion de pLDDT por residuo (338K parametros) entrenado sobre el backbone congelado, sin modificar los pesos ni el codigo del modelo principal. Esto permite obtener, en una sola pasada, tanto la secuencia 3Di/12st como una estimacion de confianza estructural por residuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabezales de clasificacion multiples (3Di 20 estados y alfabeto estructural 12 estados); codigo personalizado (`custom_code`) |
| Parametros totales | 1.040.968.768 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (una entrada = una proteina, un token por residuo, sin BOS/EOS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteinas); idiomas naturales no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 4.2 GB) |
| Cabezal pLDDT | Opcional, 338K parametros, lee todas las capas del encoder |
| Tokenizacion | Un token por residuo, `add_special_tokens=False` |
| Alfabetos de salida | 3Di: ACDEFGHIKLMNPQRSTVWY; 12st: ACDEFGHIKLMN |

## Arquitectura y entrenamiento

La model card describe un transformer encoder que recibe la secuencia de aminoacidos (un token por residuo, sin tokens especiales de inicio o fin) y emite dos cabezales de clasificacion en paralelo: uno sobre el alfabeto 3Di de 20 estados y otro sobre el alfabeto estructural de 12 estados. La salida se interpreta con `argmax` sobre `out.logits["3di"]` y `out.logits["12st"]`, lo que produce una secuencia discreta alineada residuo a residuo con la entrada. El modelo requiere `trust_remote_code=True`, lo que indica que la implementacion no es un transformer estandar de Hugging Face sino codigo propio del autor.

El entrenamiento se realizo sobre el dataset `gbouras13/ModernProst-3di12st`, que no se detalla en la informacion disponible (numero de tokens, composicion, si hubo RLHF/DPO o tecnicas de aumento de datos). El cabezal pLDDT, anadido en noviembre de 2026, se entreno por separado sobre el backbone congelado con etiquetas de pLDDT de AFDB, ColabFold y BFVD, usando 18.000 proteinas reservadas (5,16 millones de residuos) para validacion, con mejor paso en 8.000. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de secuencias 3Di (20 estados) a partir de secuencia de aminoacidos, residuo a residuo.
- Prediccion simultanea del alfabeto estructural de 12 estados.
- Generacion de queries y targets para busquedas Foldseek sin predecir estructura 3D.
- Extraccion de caracteristicas (`pipeline: feature-extraction`) mediante el encoder.
- Prediccion opcional de pLDDT por residuo (0-100) con el cabezal auxiliar.
- Procesamiento por lotes con padding (`padding=True`, `return_tensors="pt"`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado en proteinas, no un LLM de proposito general.
- Capacidades multilingues: no aplica.

## Casos de uso

- Anotacion estructural masiva de proteomas: dado un proteoma completo, generar secuencias 3Di para cada proteina y usarlas como queries contra bases de datos Foldseek, evitando el coste de predecir estructuras con AlphaFold o ColabFold.
- Busqueda de homologos remotos: usar la secuencia 3Di predicha como target en Foldseek para detectar relaciones estructurales distantes que la busqueda por secuencia no encuentra, con un coste de inferencia de una sola pasada por proteina.
- Filtrado previo de candidatos en metagenomica: procesar millones de ORFs cortos y descartar aquellos cuya prediccion 3Di/12st sea inconsistente, antes de invertir en modelado estructural completo.
- Priorizacion de dianas terapeuticas: combinar la prediccion 3Di con el pLDDT por residuo para identificar regiones de baja confianza estructural y orientar experimentos de cristalografia o criomicroscopia.
- Clasificacion funcional asistida por estructura: agrupar proteinas por similitud de sus secuencias 3Di predichas en lugar de por identidad de secuencia, util en familias con baja homologia primaria.
- Integracion en pipelines de bioinformatica: cargar el modelo con `AutoModel.from_pretrained(..., trust_remote_code=True)` y ejecutarlo por lotes en GPUs de consumo para anotar datasets de tamano medio.
- Control de calidad de modelos de estructura: comparar el pLDDT predicho por el cabezal con el pLDDT de AlphaFold o ColabFold para detectar proteinas mal modeladas.

## Benchmarks y rendimiento

Solo se han publicado metricas del cabezal pLDDT (18.000 proteinas reservadas, 5,16 millones de residuos, mejor paso 8.000):

| Metrica | Valor |
|---|---|
| RMSE | 8,48 |
| MAE | 5,39 |
| Pearson | 0,920 |
| Pearson por proteina | 0,924 |
| AUROC pLDDT < 70 | 0,972 |
| AUROC pLDDT < 50 | 0,979 |

No se han publicado resultados de benchmarks para los cabezales 3Di o 12st (precision por residuo, recall de busqueda Foldseek) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4,2 GB solo de pesos, mas activaciones; en fp16/bf16, alrededor de 2,1 GB de pesos.
- GPU recomendadas: A100 o H100 para procesar proteinas largas y lotes grandes; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y potencialmente en 6 GB con cuantizacion (no documentada por el autor).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM generativo de texto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernProst-base | ~1B | no disponible | 3Di 20 estados + 12st + pLDDT | no disponible | Hugging Face |
| modernprost-pssm | no disponible | no disponible | Perfiles PSSM | no disponible | Hugging Face |
| Foldseek (conversion desde estructura) | no aplica (herramienta) | no aplica | 3Di desde PDB/mmCIF | no disponible | Herramienta open source |
| AlphaFold / ColabFold | no disponible | no disponible | Estructura 3D + pLDDT | no disponible | Codigo y pesos publicos |

La comparativa directa con otros predictores de 3Di desde secuencia no esta disponible en la informacion proporcionada. La diferencia clave frente a Foldseek y AlphaFold es que ModernProst evita el paso intermedio de prediccion estructural 3D.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- No se documentan sesgos, pero al ser un modelo entrenado sobre un dataset concreto (`ModernProst-3di12st`) puede generalizar peor en familias proteicas poco representadas.
- Riesgo de predicciones 3Di incorrectas en proteinas intrinsecamente desordenadas o con plegamientos raros; el pLDDT auxiliar ayuda a detectarlas pero no las corrige.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento multi-paso.
- La longitud maxima de entrada no esta documentada; proteinas muy largas pueden requerir truncamiento o ventanas deslizantes.
- El cabezal pLDDT se entreno con etiquetas de predictores (AFDB, ColabFold, BFVD), por lo que hereda sus errores sistematicos.
- No hay datos publicados de cuantizacion ni de latencia, lo que dificulta planificar despliegues a gran escala.
- El modelo se actualizo en noviembre de 2026 solo con el cabezal pLDDT; la version anterior esta etiquetada como `jul26`.

## Enlaces

- Hugging Face: https://huggingface.co/gbouras13/modernprost-base
- Variante PSSM: https://huggingface.co/gbouras13/modernprost-pssm
- Dataset de entrenamiento: https://huggingface.co/datasets/gbouras13/ModernProst-3di12st
- Foldseek (herramienta de busqueda estructural): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
