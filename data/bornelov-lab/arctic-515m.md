# Bornelov-lab/ARCTIC-515M

## Resumen

ARCTIC-515M es un modelo de lenguaje de codones para secuencias codificantes (CDS) eucariotas, desarrollado por el grupo Bornelov-lab. A diferencia de los modelos genomicos basados en nucleotidos, opera directamente sobre codones (tripletes) e incorpora el token especial `SSS` para marcar sitios de splicing, lo que permite modelar la estructura exonica de forma explicita. Se trata de un encoder ModernBERT de 515 millones de parametros preentrenado mediante prediccion enmascarada de codones sobre aproximadamente 34 millones de CDS de RefSeq.

El modelo resuelve un problema concreto en genomica computacional: representar secuencias codificantes preservando el marco de lectura y la informacion de uso de codones, algo que los tokenizadores por nucleotido diluyen. Al producir un vector por secuencia, ARCTIC-515M sirve como extractor de embeddings para tareas posteriores como prediccion de expresion, clasificacion funcional o analisis de sesgo de uso de codones.

Es relevante porque combina una arquitectura moderna de encoder (ModernBERT, con atencion eficiente y contexto amplio para su escala) con un tokenizador biologico especifico, y se distribuye con licencia Apache 2.0, lo que facilita su uso tanto en investigacion como en desarrollos comerciales. El repositorio pesa 2,1 GB y el modelo esta disponible en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (28 capas, hidden size 1.280, 20 cabezas de atencion) |
| Parametros totales | 515.604.550 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2.046 codones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ARCTIC-515M emplea la arquitectura ModernBERT, un encoder transformer con mejoras de eficiencia respecto a BERT clasico: atencion con rotaciones posicionales, capas alternas de atencion global y local, y normalizacion previa. En esta configuracion concreta cuenta con 28 capas, dimension oculta de 1.280 y 20 cabezas de atencion, lo que arroja 515 millones de parametros. El vocabulario es biologico y compacto: los 64 codones posibles, el token `SSS` para sitios de splicing y los tokens especiales estandar `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`.

El preentrenamiento se realizo mediante prediccion enmascarada de codones sobre aproximadamente 34 millones de CDS eucariotas de RefSeq. No se documenta en la informacion disponible el uso de RLHF, DPO ni fases de ajuste fino supervisado; el modelo se presenta como base preentrenada para extraccion de embeddings y probing. La innovacion principal es la tokenizacion por codones con marcado explicito de splicing, que preserva el marco de lectura y permite al modelo aprender patrones de uso de codones y estructura exonica de forma conjunta.

## Capacidades

- Generacion de embeddings por secuencia CDS: produce un vector representativo por cada secuencia codificante de entrada.
- Modelado de uso de codones: aprende la distribucion y sesgo de codones en eucariotas.
- Representacion de estructura exonica: el token `SSS` marca sitios de splicing, permitiendo modelar la organizacion de exones.
- Extraccion de caracteristicas para probing: las representaciones internas sirven para entrenar clasificadores ligeros sobre tareas biologicas.
- Procesamiento de secuencias de hasta 2.046 codones (equivalente a 6.138 nucleotidos).
- Inferencia en CPU o GPU mediante la libreria propia del proyecto.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas generales: es un modelo de dominio especifico.

## Casos de uso

- Prediccion de niveles de expresion genica: los embeddings de CDS pueden alimentar un regresor que estime expresion a partir de caracteristicas de la secuencia, aprovechando que el modelo captura patrones de uso de codones asociados a eficiencia traduccional.
- Clasificacion funcional de genes: usar los vectores por secuencia como entrada a un clasificador que asigne familias o funciones proteicas, reduciendo la necesidad de alineamientos multiples.
- Analisis de sesgo de uso de codones: comparar embeddings de genes altamente expresados frente a poco expresados para identificar patrones de optimizacion de codones.
- Deteccion de senales de splicing: emplear el marcado `SSS` y las representaciones del modelo para estudiar la conservacion de sitios de splicing en CDS eucariotas.
- Anotacion genomica asistida: integrar los embeddings en pipelines de anotacion para priorizar o validar CDS candidatos.
- Investigacion en biologia sintetica: evaluar disenos de secuencias codificantes optimizadas mediante la similitud de sus embeddings con genes de referencia de alta expresion.
- Estudios comparativos entre especies: proyectar CDS de distintos organismos en el espacio latente para medir proximidad funcional y de uso de codones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que hay un paper en preparacion y no incluye metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 1 GB para pesos.
- El modelo cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores.
- Tambien es viable la inferencia en CPU para lotes pequenos, segun la documentacion del proyecto (`device="cpu"`).
- GPU profesionales recomendadas para procesar grandes lotes de secuencias: A100, H100, L40S.
- Opciones de despliegue: la libreria oficial del repositorio GitHub (basada en PyTorch/Hugging Face Transformers); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARCTIC-515M | 515M | 2.046 codones | Codones + `SSS` | Apache 2.0 | Hugging Face |
| Nucleotide Transformer | 500M (variante) | Miles de nucleotidos | k-mers de nucleotidos | Licencia abierta (varia por variante) | Hugging Face |
| DNABERT-2 | ~117M | ~10.000 pb | BPE sobre nucleotidos | Apache 2.0 | Hugging Face |
| GENA-LM | ~110M-336M | Variable | BPE sobre nucleotidos | Apache 2.0 | Hugging Face |

La comparativa se ofrece a nivel de categoria (modelos de lenguaje genomicos de escala similar). Los datos de rendimiento de ARCTIC-515M frente a estas alternativas no estan disponibles, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un modelo de lenguaje general y no debe usarse para generacion de texto, codigo ni tareas linguisticas.
- Sesgo de datos: entrenado exclusivamente sobre CDS eucariotas de RefSeq, por lo que su cobertura de procariotas, virus o secuencias no canonicas es limitada.
- Riesgo de alucinacion: al ser un encoder de prediccion enmascarada, no genera secuencias de forma autoregresiva; el riesgo se traslada a posibles predicciones erroneas en tareas de probing.
- Limitacion de contexto: secuencias superiores a 2.046 codones deben truncarse o fragmentarse, lo que puede perder informacion estructural.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda citar el repositorio segun indica el autor.
- Estado de validacion: sin paper publicado ni benchmarks publicos; el rendimiento en tareas downstream no esta verificado de forma independiente.
- Madurez del ecosistema: sin soporte documentado en frameworks de despliegue estandar (vLLM, TGI, llama.cpp), lo que limita su integracion en infraestructuras de produccion ya existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bornelov-lab/ARCTIC-515M
- Repositorio GitHub: https://github.com/Bornelov-lab/ARCTIC
- Notebooks de ejemplo: https://github.com/Bornelov-lab/ARCTIC/tree/main/examples
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper de ARCTIC: en preparacion (no disponible)
