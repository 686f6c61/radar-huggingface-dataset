# dinghhhhhhhhhhhhhhh/CreatiPhage-1.6-300M

## Resumen

CreatiPhage-1.6-300M es un modelo de lenguaje de ADN autorregresivo desarrollado por el usuario de Hugging Face dinghhhhhhhhhhhhhhh, orientado especificamente a genomas de bacteriofagos. Con 299.060.608 parametros, procesa un nucleotido por token y dispone de una ventana de contexto de 131.072 tokens, lo que permite modelar fragmentos genomicos muy extensos en una sola pasada. Es la version 1.6 de la familia CreatiPhage, que mejora a CreatiPhage-1.5 tanto en perplejidad como en la calidad estructural de las proteinas generadas.

El modelo resuelve el problema del modelado probabilistico de secuencias de ADN fagico: asignar verosimilitudes a secuencias, generar genomas sinteticos y servir como base para tareas predictivas downstream en biologia computacional. Su relevancia actual radica en que aproxima el rendimiento de modelos mucho mayores: obtiene una perplejidad de 2,7939 frente a 2,7412 de Evo 2 7B, con solo el 4,3 % de sus parametros.

La arquitectura combina atencion causal local de 4.096 tokens con capas globales, memoria de k-mers tipo Engram y normalizacion QK, sobre un backbone transformer de 16 capas. Los pesos se distribuyen en FP32 en formato SafeTensors bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atencion causal local (4.096 tokens) y capas globales (0, 4, 8, 12), memoria de k-mers Engram, block attention residuals, QK normalization, RoPE y SwiGLU |
| Parametros totales | 299.060.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (incluyendo tokens especiales) |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP32 y la model card recomienda mantenerlos en FP32 (BF16 autocast solo en CUDA para aceleracion) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural; solo acepta entrada ACGT) |
| Licencia | CC BY 4.0 (pesos); el codigo acompanante es Apache 2.0 |
| Formato de pesos | safetensors (255 tensores en FP32) |

## Arquitectura y entrenamiento

El backbone es un transformer autorregresivo de 16 capas con anchura oculta de 1.024, 16 cabezas de consulta y 4 cabezas de clave/valor (GQA con ratio 4:1). La atencion es causal local con ventana de 4.096 tokens, complementada con capas globales en las posiciones 0, 4, 8 y 12 que permiten propagar informacion a lo largo de todo el contexto. Incorpora memoria de k-mers tipo Engram, block attention residuals, normalizacion QK y RoPE, con capas feed-forward SwiGLU de anchura 4.608 (reducida a 2.304 en la capa final). Dispone de dos cabezas de lectura: una cabeza de siguiente token atada a los embeddings y una cabeza auxiliar de 64 clases para predecir los tres bases siguientes; la principal se usa para verosimilitudes y generacion.

El entrenamiento se realizo sobre un corpus de 918.726 registros virales que suman 39,90 Gbp. El checkpoint publicado corresponde al paso 43.562 de la receta final de preentrenamiento. La tokenizacion usa un vocabulario de 7 simbolos: BOS/PAD=0, A=1, T=2, C=3, G=4, EOS=5 y FRAGMENT=6, con registros completos en formato [BOS, bases, EOS] y fragmentos incompletos en [FRAGMENT, BOS, bases, EOS]. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Modelado de verosimilitud de secuencias de ADN fagico a nivel de nucleotido, con perplejidad de 2,7939 en 7.500 genomas de test.
- Generacion autorregresiva de genomas sinteticos condicionada por un primer (primer de secuencia) y longitud objetivo, con parada en EOS y temperatura por defecto de 0,95 sin top-k.
- Prediccion auxiliar de los tres nucleotidos siguientes mediante cabeza de 64 clases.
- Generacion de proteinas marcadoras con calidad estructural medida por ESMFold (pLDDT mediano de 52,12).
- Tareas predictivas downstream en Escherichia coli: fitness genico y eficiencia de traduccion (correlacion de Spearman).
- Procesamiento de contexto genomico largo (hasta 131.072 nucleotidos) gracias a la combinacion de atencion local y capas globales.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso en el sentido de los LLM de lenguaje natural.

## Casos de uso

- Anotacion y scoring de genomas de bacteriofagos: calcular verosimilitudes por nucleotido para detectar regiones anomalas o secuencias fuera de distribucion en genomas recien secuenciados, aprovechando la perplejidad como medida de ajuste.
- Generacion de genomas sinteticos de fagos para diseno experimental: producir secuencias candidatas a partir de un primer y filtrarlas por perplejidad y por la confianza estructural de sus proteinas marcadoras antes de validacion in vitro.
- Priorizacion de proteinas marcadoras: usar las secuencias generadas y sus predicciones ESMFold para seleccionar candidatos con mayor pLDDT mediano, reduciendo el espacio de busqueda experimental.
- Prediccion de fitness genico en E. coli: emplear las representaciones del modelo para estimar el efecto de variantes en genes bacterianos, tal como reporta la evaluacion del autor con correlacion de Spearman.
- Estimacion de eficiencia de traduccion: modelar secuencias codificantes y su contexto para predecir la eficiencia traduccional en experimentos de diseno de genes.
- Investigacion comparativa de modelos genomicos: servir como linea base ligera (299M) frente a modelos de 7B en tareas de modelado de ADN, con coste computacional muy inferior.
- Analisis de fragmentos genomicos incompletos: el token FRAGMENT permite procesar lecturas parciales o ensamblajes incompletos sin perder el marco de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | CreatiPhage-1.6-300M | CreatiPhage-1.5 | Evo 2 7B |
|---|---:|---:|---:|
| Perplejidad de test (7.500 genomas, menor es mejor) | 2,7939 | 2,9753 | 2,7412 |
| pLDDT mediano de proteinas marcadoras (ESMFold, mayor es mejor) | 52,12 | 36,06 | no disponible |
| Parametros | 299M | no disponible | 7B |

La perplejidad de CreatiPhage-1.6-300M es un 1,9 % superior a la de Evo 2 7B usando el 4,3 % de sus parametros. Los resultados de tareas predictivas en E. coli se presentan en la figura del autor como correlacion de Spearman con barras de error de una desviacion tipica sobre la media de cinco pliegues, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para pesos (299M x 4 bytes), mas activaciones y cache KV; con contexto de 131.072 tokens la cache KV puede dominar el consumo y requerir decenas de GB si se usa el contexto completo.
- GPU recomendadas: cualquier GPU con al menos 8 GB para contextos cortos en FP32; A100 o H100 para contextos largos o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, siempre que se limite la longitud de contexto.
- Despliegue: el cargador propio de la libreria creatiphage descarga model.safetensors y config.json directamente, sin necesidad de trust_remote_code ni de Transformers; tambien se puede ejecutar en CPU (el ejemplo rapido usa --device cpu). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad en fagos | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CreatiPhage-1.6-300M | 299M | 131.072 | 2,7939 | CC BY 4.0 | Hugging Face |
| CreatiPhage-1.5 | no disponible | no disponible | 2,9753 | no disponible | Hugging Face |
| Evo 2 7B | 7B | no disponible | 2,7412 | no disponible | no disponible en la informacion |

CreatiPhage-1.6-300M se posiciona como alternativa ligera a Evo 2 7B para modelado de genomas fagicos, con una penalizacion de perplejidad del 1,9 % a cambio de una reduccion de parametros de mas de 20 veces.

## Limitaciones y advertencias

- Solo acepta secuencias ACGT como entrada; no procesa lenguaje natural ni otros alfabetos.
- Entrenado sobre un corpus de registros virales (39,90 Gbp); su dominio se limita a genomas de bacteriofagos y virus, con posible degradacion fuera de ese ambito.
- Las secuencias generadas, predicciones proteicas y estimaciones de completitud son resultados computacionales; no demuestran actividad biologica ni seguridad experimental.
- Riesgo de alucinacion biologica: el modelo puede generar secuencias plausibles estadisticamente pero no viables o no funcionales.
- No se documentan sesgos especificos ni evaluaciones de sesgo en la informacion disponible.
- Licencia CC BY 4.0 en los pesos: permite uso comercial con atribucion; el codigo se distribuye aparte bajo Apache 2.0.
- La model card recomienda mantener los pesos en FP32; el casting a BF16 de los pesos almacenados no esta recomendado, solo el autocast en CUDA.
- No hay soporte documentado para ecosistemas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en produccion.
- Modelo con 44 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.6-300M
- Version anterior: https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.5
- Codigo: https://github.com/dhnihaoya/CreatiPhage-1.6
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
