# apple/simplefold2_410m

## Resumen

SimpleFold2-410M es la variante compacta de SimpleFold2, una familia de modelos de flow matching para co-folding biomolecular desarrollada por Apple Machine Learning Research. A diferencia de los enfoques tipo AlphaFold, SimpleFold2 genera la estructura atomica completa de proteinas, ADN, ARN, ligandos, residuos modificados y glicanos utilizando exclusivamente bloques transformer de proposito general, sin representaciones de pares, actualizaciones triangulares, codificaciones MSA profundas ni modulos equivariantes. El modelo tiene 411 millones de parametros y se entrena con los mismos datos que la variante de 3.3B (PDB mas destilacion de monomeros de OpenFold3).

Su relevancia radica en la simplicidad arquitectonica: al eliminar los componentes especializados de las arquitecturas AlphaFold, el modelo puede ejecutarse con PyTorch en GPU y de forma nativa con MLX en Apple silicon, lo que reduce la barrera de entrada para investigacion en plegamiento de proteinas. La variante de 410M esta pensada para escenarios con recursos computacionales limitados, manteniendo el mismo esquema de entrenamiento que los modelos mayores de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de proposito general con flow matching (sin representaciones de pares ni modulos equivariantes) |
| Parametros totales | 411M (410.627.687 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | apple-amlr (Apple Machine Learning Research Model license) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.6 GB |

## Arquitectura y entrenamiento

SimpleFold2 emplea una arquitectura de flow matching construida unicamente con bloques transformer estandar. El modelo genera estructuras all-atom mediante un proceso generativo de flow matching, evitando los sesgos inductivos de AlphaFold (representaciones de pares, triangle updates, MSA profunda y modulos equivariantes). Esta decision de diseno busca demostrar que los transformers de proposito general son suficientes para tareas de co-folding biomolecular complejo.

El entrenamiento utiliza datos del Protein Data Bank (PDB) combinados con destilacion de monomeros de OpenFold3, el mismo dataset que emplea la variante SimpleFold2-3B. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, que por otra parte son poco habituales en modelos estructurales. En tiempo de inferencia, el pipeline descarga los modelos de lenguaje de proteinas ESMC-6B y E1-600M, cuyas licencias se detallan en el repositorio de GitHub del proyecto.

## Capacidades

- Prediccion de estructura all-atom de proteinas, ADN, ARN, ligandos, residuos modificados y glicanos.
- Co-folding biomolecular: genera simultaneamente la estructura de complejos con multiples tipos de moleculas.
- Generacion de multiples muestras por entrada (`--num-samples`) para explorar el espacio conformacional.
- Ejecucion en GPU con PyTorch y de forma nativa en Apple silicon mediante MLX (`--backend mlx`).
- Integracion con modelos de lenguaje de proteinas (ESMC-6B y E1-600M) descargados automaticamente.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de estructuras proteicas individuales: el modelo puede generar la estructura all-atom de una proteina a partir de su secuencia, util en pipelines de anotacion funcional o cribado estructural.
- Modelado de complejos proteina-ligando: al soportar co-folding de ligandos, sirve para estudiar sitios de union y orientar campanas de diseno de farmacos en fases tempranas.
- Analisis de complejos proteina-ADN/ARN: permite predecir la conformacion de interfaces nucleoproteicas relevantes en regulacion genica.
- Modelado de residuos modificados y glicanos: util para estudiar estructuras con modificaciones postraduccionales que otros predictores simplifican.
- Prototipado en Apple silicon: gracias al backend MLX, investigadores con Mac pueden ejecutar inferencia local sin GPU dedicada, adecuado para validacion rapida de hipotesis.
- Generacion de conjuntos conformacionales: con `--num-samples` se pueden obtener multiples muestras para analizar flexibilidad o ensamblajes alternativos.
- Docencia y experimentacion metodologica: al no requerir MSA profundas ni modulos equivariantes, es un modelo didactico para entender flow matching aplicado a biologia estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (RMSD, TM-score, lDDT u otras) para esta variante de 410M ni comparaciones cuantitativas con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1.6 GB en safetensors, por lo que la inferencia en precision completa rondaria varios GB, pero no se confirma el pico de memoria.
- GPU recomendadas: no especificadas; el modelo esta disenado para ejecutarse con PyTorch en GPU y con MLX en Apple silicon.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano de 411M sugiere que podria caber en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: inferencia via CLI `simplefold2 predict` del repositorio `ml-simplefold`; backend PyTorch (GPU) y backend MLX (Apple silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota: en el primer uso se descargan tambien ESMC-6B y E1-600M, lo que incrementa los requisitos de almacenamiento y memoria en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleFold2-410M | 411M | no disponible | Flow matching con transformers | apple-amlr | Hugging Face |
| SimpleFold2-850M | 856M | no disponible | Flow matching con transformers | apple-amlr | Hugging Face |
| SimpleFold2-3B | 3.3B | no disponible | Flow matching con transformers | apple-amlr | Hugging Face |
| SimpleFold2-155M | 155M | no disponible | Flow matching con transformers | apple-amlr | Hugging Face |

La comparativa natural es dentro de la propia familia SimpleFold2, donde 410M se situa entre la variante de 155M y la de 850M, compartiendo datos de entrenamiento con la de 3B. No se dispone de datos comparativos frente a AlphaFold u OpenFold3 en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con PDB, podria heredar el sesgo de composicion del banco estructural.
- Riesgo de alucinacion estructural: no se documenta explicitamente, pero al ser un modelo generativo de flow matching puede producir conformaciones plausibles pero incorrectas, especialmente en regiones flexibles o sin cobertura en PDB.
- Limitaciones de contexto o idioma: no aplica como modelo linguistico; la longitud de contexto no esta disponible.
- Restricciones de licencia: los pesos se publican bajo Apple Machine Learning Research Model license, no bajo una licencia permisiva tipo MIT; es necesario revisar sus terminos para uso comercial. El codigo si es MIT. Los modelos auxiliares ESMC-6B y E1-600M tienen sus propias licencias.
- Dependencia de modelos externos: la inferencia requiere descargar ESMC-6B y E1-600M, lo que anade dependencias y requisitos de recursos.
- Caveat para produccion: el modelo tiene 2 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica un despliegue muy reciente y poca validacion comunitaria; conviene evaluar su rendimiento en el dominio concreto antes de usarlo en produccion.
- No se ofrecen datos de benchmarks ni de latencia, lo que dificulta estimar su rendimiento real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/apple/simplefold2_410m
- Paper: https://arxiv.org/abs/2612.08478
- GitHub: https://github.com/apple-aiml-research/ml-simplefold
- Licencia del modelo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE_MODEL
- Licencia del codigo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE
- Agradecimientos y licencias de modelos auxiliares: https://github.com/apple-aiml-research/ml-simplefold/blob/main/ACKNOWLEDGEMENTS
- SimpleFold2-3B: https://huggingface.co/apple/simplefold2_3b
- SimpleFold2-3B-PDB-only: https://huggingface.co/apple/simplefold2_3b_pdbonly
- SimpleFold2-850M: https://huggingface.co/apple/simplefold2_850m
- SimpleFold2-155M: https://huggingface.co/apple/simplefold2_155m
- SimpleFold2-Confidence: https://huggingface.co/apple/simplefold2_confidence
