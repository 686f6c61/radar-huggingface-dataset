# AmjadKha/ergo-quantization-study

## Resumen

Ergo-quantization-study no es un modelo de lenguaje en si, sino un repositorio de investigacion publicado por el usuario AmjadKha en Hugging Face que documenta un estudio empirico de cuantizacion sobre Amazon Ergo, un modelo de mezcla de expertos (MoE) de 1,1 billones de parametros desarrollado por Amazon-FMR. El repositorio contiene el metodo, el codigo, un cuaderno de Colab y los resultados medidos, pero no publica pesos cuantizados: el modelo original en BF16 ocupa 2,2 TB y no cabe en un entorno gratuito de Colab ni en un portatil convencional.

El trabajo responde a una pregunta concreta: cuanto error de precision introduce cada formato de cuantizacion (MXFP4, MXFP8, INT8, INT4-g128, NF4, GPTQ y variantes de 3 y 2 bits) sobre los expertos enrutados de Ergo, que representan el 97,9 % de los parametros, y cuanto reduce cada uno el tamano del checkpoint. Para ello emplea peticiones HTTP con rangos sobre los ficheros safetensors del modelo original, de modo que solo descarga las matrices necesarias y nunca mantiene en memoria mas de un experto (128 MB) de una capa MoE de 34 GB.

La relevancia actual del estudio es metodologica: demuestra que es posible caracterizar la cuantizacion de un modelo de escala frontera sin disponer de un cluster de GPU, y aporta comparaciones cuantitativas entre formatos sobre activaciones reales, incluyendo la reproduccion bit a bit de la release oficial MXFP4 de Amazon. El repositorio esta etiquetado como text-generation, en ingles y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion global; 64 capas, 256 expertos enrutados mas 1 experto compartido por capa MoE, enrutamiento top-8 |
| Parametros totales | 1,1 T (1.100.000 millones) |
| Parametros activos | 55 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, MXFP8, INT8, INT4-g128, NF4, GPTQ (a 2, 3 y ~4,2 bits), round-to-nearest y GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 original de 2,2 TB, 65 shards); el repositorio no publica pesos |

## Arquitectura y entrenamiento

El objeto de estudio es Amazon Ergo, un transformer de tipo MoE con 64 capas. Cada capa MoE contiene 256 expertos enrutados y un experto compartido, con enrutamiento top-8 por token, lo que da 1,1 T de parametros totales y 55 B activos por token. La capa 0 es una MLP densa y la capa 3 es la primera con atencion global. La distribucion de parametros es muy asimetrica: los expertos enrutados (63 capas x 256 x up/down) suman 1.082,3 B (97,90 %), la atencion 9,7 B (0,87 %), los expertos compartidos 8,5 B (0,76 %), los embeddings y la LM head 2,1 B + 2,1 B (0,39 %) y la MLP densa de la capa 0, el router y las normas 0,8 B (0,07 %).

El repositorio no entrena ningun modelo ni documenta el dataset de preentrenamiento de Ergo. Lo que describe es el procedimiento de cuantizacion: estudio de pesos sobre las capas 0, 1, 16, 32, 48 y 63 (64 matrices, 3,5 B de pesos, 6,9 GB leidos); proyeccion de tamano leyendo solo las cabeceras de los 65 shards para calcular el tamano exacto de los 1.149 tensores en cada formato; y estudio de activaciones con 4 secuencias de 1.024 tokens (2 de prosa WikiText-2 y 2 de codigo HumanEval) a traves de las capas 0-3 reales, transmitiendo los 256 expertos de cada capa MoE (unos 106 GB leidos). La politica principal cuantiza solo los expertos enrutados y mantiene el resto en BF16, igual que la release oficial de Amazon; se reporta tambien una variante all-linear para el calculo de tamano. No se menciona RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto: el modelo subyacente es de tipo text-generation, aunque el repositorio no evalua calidad generativa.
- Razonamiento y codigo: el estudio usa secuencias de HumanEval como parte del conjunto de activaciones, lo que indica uso previsto sobre codigo.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.
- Aportacion del repositorio: metodologia reproducible para medir error de cuantizacion sobre activaciones reales de un MoE de escala frontera sin cluster de GPU.

## Casos de uso

- Evaluacion de formatos de cuantizacion antes de desplegar un MoE grande: el estudio permite decidir entre MXFP4, INT4-g128, NF4 o GPTQ comparando error de salida de los expertos (3,8 % vs 5,1 % a ~4,2 bits) y tamano resultante (613-626 GB frente a 2.216 GB en BF16).
- Planificacion de infraestructura: la proyeccion de tamano sobre las cabeceras de los shards da cifras exactas de checkpoint por formato (477 GB a 3 bits, 360 GB a 2 bits), utiles para dimensionar almacenamiento y memoria antes de rentar hardware.
- Reproduccion de una release oficial: el cuaderno verifica bit a bit la conversion MXFP4 de Amazon en 40 de 40 matrices de expertos muestreadas, lo que sirve como test de conformidad para pipelines propios de cuantizacion.
- Investigacion en cuantizacion de MoE: el codigo separa estudio de pesos, proyeccion de tamano, estudio de activaciones y comparativa GPTQ frente a round-to-nearest, y puede reutilizarse con otros checkpoints en safetensors accesibles por HTTP.
- Formacion y docencia: el flujo completo se ejecuta en un runtime gratuito de Colab o en un portatil de 4 nucleos y 15 GB de RAM, lo que permite ilustrar tecnicas de cuantizacion sin presupuesto de GPU.
- Auditoria de error por profundidad y tipo de tensor: el estudio reporta error de pesos por capa y por grupo (atencion wqkv/wo, experto compartido, expertos enrutados), aplicable a la seleccion de que tensores cuantizar en produccion.
- Analisis de calibracion: la comparativa GPTQ frente a RTN (reduccion del error de 1,8-2,4x en todos los anchos de bit) orienta sobre el coste de calibracion en despliegues con requisitos estrictos de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio reporta metricas de error de cuantizacion y de tamano, que se resumen a continuacion.

| Metrica | Resultado |
|---|---|
| Tamano BF16 | 2.216 GB |
| Tamano a ~4,2 bits (solo expertos) | 613-626 GB (3,5x menor) |
| Tamano a 3 bits | 477 GB |
| Tamano a 2 bits | 360 GB (6,2x menor) |
| Error de salida de expertos enrutados, INT4-g128 vs MXFP4 (~4,2 bits) | 3,8 % vs 5,1 % (media capas 1-3) |
| Elecciones de experto sin cambios tras 3 capas | 97,8 % (INT4-g128) vs 97,2 % (MXFP4) |
| Error de salida, INT8 / MXFP8 | 0,5 % / 1,5 % |
| Error de salida a 2 bits (round-to-nearest) | 15-19 % por capa; 8,5 % de elecciones de experto cambiadas tras 3 de 64 capas |
| GPTQ vs RTN en atencion qkv (INT4) | 1,5 % vs 3,1 % |
| GPTQ 3,15 bits vs MXFP4 RTN 4,25 bits | GPTQ 3,15 bits con menor error pese a mayor error de pesos |
| Reproduccion de MXFP4 oficial | bit a bit en 40 de 40 matrices de expertos muestreadas |

## Requisitos de hardware

- Inferencia del modelo completo: no es viable en hardware de consumo; incluso a 2 bits el checkpoint ocupa 360 GB.
- VRAM estimada: 360 GB a 2 bits, 477 GB a 3 bits y 613-626 GB a ~4,2 bits solo para pesos, sin contar cache KV ni overhead.
- GPU recomendadas: nodos multi-GPU de clase H100 o B200; el autor indica que ejecutar benchmarks reales antes y despues requeriria alquilar un nodo de 8xH100 o 8xB200.
- GPU de consumo: no cabe en ninguna GPU consumer; el estudio se ejecuto sin GPU, en CPU (4 nucleos, 15 GB de RAM) o en un runtime gratuito de Colab (~12 GB de RAM, ~100 GB de disco, una GPU de 16 GB).
- Opciones de despliegue: el repositorio no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el codigo se organiza en modulos ergo_quant (remote.py, quant.py, layers.py) y scripts 01-04.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

El repositorio compara formatos de cuantizacion sobre el mismo modelo mas que modelos entre si. A continuacion se comparan las releases oficiales de Amazon Ergo y los formatos estudiados.

| Variante | Parametros | Tamano | Precision | Licencia |
|---|---|---|---|---|
| Ergo-bf16 | 1,1 T (55 B activos) | 2.216 GB | BF16 | no disponible en la informacion |
| Ergo-mxfp8 | 1,1 T (55 B activos) | 1.167 GB | MXFP8 | no disponible en la informacion |
| Ergo (MXFP4 oficial) | 1,1 T (55 B activos) | 626 GB | MXFP4 | no disponible en la informacion |
| Estudio INT4-g128 (~4,2 bits) | 1,1 T (55 B activos) | 613-626 GB | INT4-g128 | MIT (repositorio) |
| Estudio 3 bits | 1,1 T (55 B activos) | 477 GB | ~3 bits | MIT (repositorio) |
| Estudio 2 bits | 1,1 T (55 B activos) | 360 GB | ~2 bits | MIT (repositorio) |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un estudio de metodo y resultados; no puede usarse para inferencia directamente.
- El estudio de activaciones cubre solo las capas 0-3 de 64, con 4 secuencias de 1.024 tokens; los resultados no se extrapolan automaticamente al modelo completo.
- No se miden benchmarks de calidad downstream (MMLU, HumanEval, GSM8K) ni latencia o throughput; el impacto real en calidad generativa queda sin cuantificar.
- El estudio no mide el rendimiento de hardware de MXFP4 (tensor cores FP4 nativos), por lo que la ventaja practica de ese formato en produccion no se evalua.
- La cuantizacion a 2 bits con round-to-nearest rompe el modelo (15-19 % de error por capa y 8,5 % de elecciones de experto cambiadas tras 3 capas).
- El idioma documentado es solo ingles; no hay evidencia de comportamiento multilingue.
- La licencia MIT del repositorio cubre el codigo y los resultados, no los pesos de Amazon Ergo, cuya licencia no se detalla en la informacion disponible.
- Riesgo de sesgos y alucinacion del modelo subyacente: no evaluado en el estudio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmjadKha/ergo-quantization-study
- Modelo base (MXFP4 oficial): https://huggingface.co/Amazon-FMR/Ergo
- Modelo base en BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo base en MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Paper de referencia citado en las etiquetas (arXiv 2210.17323): https://arxiv.org/abs/2210.17323
