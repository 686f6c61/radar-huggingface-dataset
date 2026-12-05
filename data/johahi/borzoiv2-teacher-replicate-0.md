# johahi/borzoiV2-teacher-replicate-0

## Resumen

borzoiV2-teacher-replicate-0 es un modelo de prediccion de funcion genomica a partir de secuencia de ADN, desarrollado por el autor johahi como parte de la familia BorzoiV2. Se trata de uno de los cuatro modelos "teacher" publicados de esta receta (replicas 0 a 3, identicas salvo la semilla aleatoria), de los cuales se destila un unico modelo estudiante. A partir de 524.288 pares de bases de ADN, predice tracks genomicos a resolucion de 32 bp, con una cabeza de salida independiente por especie y conjunto de datos.

El modelo resuelve el problema de sequence-to-function: dado un fragmento de genoma, estima senales experimentales como RNA-seq, DNase-seq, ATAC-seq y Fiber-seq de accesibilidad de cromatina. La cabeza humana (GRCh38) produce 4.316 tracks, incluyendo un track fusionado por tejido GTEx; la de raton (mm10) reproduce los 828 tracks de Borzoi, y se anaden 12 cabezas para gato, chimpance, vaca, perro (dos ensamblados), cabra, caballo, macaco, raton (mouse_ms), cerdo, conejo y oveja, mayoritariamente RNA-seq.

Con aproximadamente 249 M parametros (248.751.853 segun los pesos en safetensors), es relevante para investigacion en regulacion genica y prediccion de efectos de variantes, y sirve como base para ensembles (promediar replicas mejora los resultados) y para destilacion en un estudiante unico. La arquitectura y las salidas coinciden con las de johahi/borzoiV2-distilled.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BorzoiV2 (red convolucional de secuencia a funcion, derivada de la arquitectura Borzoi; detalles completos en config.json) |
| Parametros totales | 248.751.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 524.288 bp de ADN de entrada |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; la model card menciona entrenamiento y evaluacion con autocast bf16 en GPU) |
| Idiomas soportados | no aplica (modelo genomico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, fp32), mas config.json, tracks.tsv y MD5SUMS |

## Arquitectura y entrenamiento

La arquitectura sigue la receta BorzoiV2, con la misma estructura y salidas que johahi/borzoiV2-distilled (unos 249 M parametros). El modelo procesa 524.288 bp de ADN y emite predicciones a resolucion de 32 bp mediante multiples cabezas de salida, una por especie y conjunto de datos: 4.316 tracks humanos (RNA-seq con un track fusionado por tejido GTEx, DNase-seq, ATAC-seq y Fiber-seq), 828 tracks de raton y 12 cabezas adicionales para otras especies, cada una leyendo el ensamblado genomico de su especie. La salida humana tiene forma [1, 4316, 6144] promediando forward y reverse complement.

El entrenamiento se realizo sobre todos los folds genomicos, con tracks de cobertura de humano y raton mas los conjuntos de las otras especies, aplicando una perdida multispecies con peso reducido. Se enmascararon en la perdida las bases de baja mapeabilidad. El calendario consta de 150.000 pasos con batch 16 y una segunda fase de 150.000 a 300.000 pasos que recalentó la tasa de aprendizaje durante 10.000 pasos hasta un pico de 1e-4 y la decae con coseno hasta 1e-5. Se eliminaron las filas de cabeza que nunca recibieron perdida (filas CAGE/ChIP estandar de las cabezas humana y de raton), manteniendo el resto de pesos sin cambios. La model card no detalla el numero total de tokens ni la composicion exacta del dataset.

## Capacidades

- Prediccion de tracks genomicos a partir de secuencia de ADN: RNA-seq, DNase-seq, ATAC-seq y Fiber-seq de accesibilidad de cromatina.
- Prediccion multi-especie con cabezas independientes para humano, raton y 12 especies adicionales (gato, chimpance, vaca, perro en dos ensamblados, cabra, caballo, macaco, raton mouse_ms, cerdo, conejo y oveja).
- Prediccion de efectos de variantes (variant effect prediction) mediante comparacion de salidas entre secuencias.
- Salida promediada de forward y reverse complement para la cabeza humana.
- Capacidad de formar ensembles promediando predicciones de varias replicas (0 a 3), con mejora creciente al promediar mas replicas.
- No dispone de entrada de tipo celular: cada biosample es un track de salida separado.
- No es un modelo linguistico: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Prediccion de efectos de variantes no codificantes: comparar las salidas del modelo para la secuencia de referencia y la variante permite priorizar SNPs en regiones regulatorias antes de validacion experimental.
- Analisis de accesibilidad de cromatina: usar las cabezas de DNase-seq, ATAC-seq y Fiber-seq para estimar regiones abiertas en distintos tejidos humanos sin necesidad de datos experimentales.
- Estudio de regulacion genica tejido-especifica: los 4.316 tracks humanos, con un track fusionado por tejido GTEx, permiten explorar patrones de expresion RNA-seq por tejido a partir de la secuencia.
- Genomica comparada entre especies: las 12 cabezas adicionales, cada una leyendo su propio ensamblado, permiten comparar predicciones funcionales entre humano, raton, perro, vaca y otras especies.
- Generacion de hipotesis para validacion experimental: priorizar regiones candidatas para ensayos de RNA-seq o ATAC-seq en laboratorio, reduciendo el espacio de busqueda.
- Construccion de ensembles y destilacion: promediar las replicas 0 a 3 para obtener predicciones mas robustas, o usar este teacher como fuente para destilar un estudiante unico (como johahi/borzoiV2-distilled).
- Investigacion en biologia computacional: servir de baseline reproducible (semilla 0 documentada) en estudios de sequence-to-function.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte ademas que el modelo fue entrenado sobre todos los folds genomicos, por lo que cualquier benchmark sobre los genomas vistos mide rendimiento en regiones ya vistas, no en regiones reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 1 GB (tamano del repo), por lo que la inferencia cabe holgadamente en GPUs de consumo; con autocast bf16 el uso de memoria es menor.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y suficiente memoria; la model card usa .cuda() con autocast bf16. Una RTX 4090 o superior es adecuada; A100/H100 no son necesarias por tamano, aunque pueden acelerar el throughput.
- Cabe en GPU de consumo: si, dado el tamano de parametros (unos 249 M) y el peso del repo (1 GB).
- Opciones de despliegue: PyTorch con la libreria borzoiv2 (BorzoiV2.from_pretrained), autocast bf16 en CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo genomico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Salidas | Licencia | Notas |
|---|---|---|---|---|---|
| borzoiV2-teacher-replicate-0 | 248.751.853 | 524.288 bp | 4.316 tracks humanos + 828 raton + 12 cabezas de especies | MIT | Teacher de la receta BorzoiV2, semilla 0 |
| johahi/borzoiV2-distilled | ~249 M | 524.288 bp | Mismas salidas | no disponible en la informacion | Estudiante unico destilado de 64 teachers, 150k pasos |
| Borzoi (original) | no disponible en la informacion | no disponible en la informacion | 828 tracks de raton | no disponible en la informacion | Referencia de la que deriva la receta; la model card cita sus 828 tracks de raton |

## Limitaciones y advertencias

- Sin regiones reservadas: el modelo se entreno sobre todos los folds genomicos, por lo que ha visto todas las regiones de todos los genomas de entrenamiento; cualquier benchmark sobre esos genomas mide rendimiento en regiones vistas.
- Precisión numerica: entrenado y evaluado con autocast bf16 en GPU; los efectos de variantes distales pequenos estan cerca del error de redondeo de bf16.
- Sin entrada de tipo celular: cada biosample es un track de salida separado, lo que limita la modelizacion de contextos celulares no representados en los tracks.
- Uso previsto exclusivamente de investigacion en regulacion genica y prediccion de efectos de variantes; no es para uso clinico.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, aunque el uso previsto declarado es la investigacion.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones son estimaciones estadisticas que requieren validacion experimental.
- Sesgos conocidos: no documentados en la informacion disponible; la composicion del dataset de entrenamiento y el desbalance entre especies (perdida multispecies con peso reducido) pueden sesgar las cabezas de especies minoritarias.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/johahi/borzoiV2-teacher-replicate-0
- Codigo, instalacion y ejemplos: https://github.com/johahi/borzoiV2
- Modelo estudiante destilado: https://huggingface.co/johahi/borzoiV2-distilled
- Replicas adicionales: https://huggingface.co/johahi/borzoiV2-teacher-replicate-1, https://huggingface.co/johahi/borzoiV2-teacher-replicate-2, https://huggingface.co/johahi/borzoiV2-teacher-replicate-3
