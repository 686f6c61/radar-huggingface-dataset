# Jeesup/svd-safety-l3_swift_wiki42_current_remove20

## Resumen

svd-safety-l3_swift_wiki42_current_remove20 es un checkpoint de investigacion derivado de meta-llama/Meta-Llama-3-8B-Instruct, publicado por el usuario Jeesup en Hugging Face. Se trata del modelo base comprimido mediante Swift-SVD con una eliminacion del 20 % del presupuesto de parametros (ranks factorizados por capa con asignacion dinamica, alpha 0.6), calibrado unicamente con 256 secuencias de WikiText-2 de 2048 tokens y recuperado despues mediante LoRA sobre los factores U y V, con fusion final a pesos densos estandar.

El objetivo declarado no es mejorar el modelo, sino medir como la compresion por SVD afecta al comportamiento de rechazo (safety) frente a peticiones daninas y a la utilidad general. El checkpoint carga con transformers estandar, conserva la arquitectura Llama 3 de 8.030.261.248 parametros y la licencia llama3, y el repositorio ocupa 16,1 GB en safetensors.

Es relevante ahora porque la compresion low-rank de LLMs es una linea activa para reducir coste de inferencia, y este checkpoint aporta datos empiricos (ASR en AdvBench y StrongREJECT, tasa de sobre-rechazo en XSTest, perplejidad y tareas zero-shot) sobre el coste en seguridad y capacidad de aplicar un 20 % de eliminacion de parametros. El propio autor advierte de que no es apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (comprimida con Swift-SVD y recuperada con LoRA; pesos densos finales) |
| Parametros totales | 8.030.261.248 (metadatos del Hub); el presupuesto factorizado interno corresponde a un 20 % de eliminacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no declarados en la model card ni en los metadatos) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (compatible con transformers y text-generation-inference) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Meta-Llama-3-8B-Instruct: transformer decoder-only con atencion causal, RoPE y GQA. Sobre esa base, el autor aplica Swift-SVD, que estima la SVD a partir de los segundos momentos de salida de las proyecciones y asigna ranks de forma dinamica por capa segun la importancia de cada capa medida en WikiText-2 (alpha 0.6). La calibracion usa exclusivamente 256 secuencias de WikiText-2 de 2048 tokens con semilla 42, sin datos de seguridad ni en la calibracion ni en la recuperacion.

La recuperacion sigue la etapa 2 de SVD-LLM con el codigo LoRA de los autores: LoRA sobre los factores U, fusion, y despues LoRA sobre los factores V (r=8, alpha=16, dropout=0.05, 2 epocas por mitad, lr=1e-4, batch 64, cutoff 256) entrenado sobre yahma/alpaca-cleaned, y finalmente fusion a pesos densos. La etapa LoRA usa los rotary embeddings exactos de la configuracion del modelo (RoPE con la base configurada), en lugar de la base 10000 fija que impone el modulo SVD original. Los ranks realizados y los recuentos de parametros por capa estan en compression.json dentro del repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (chat template de Llama 3), heredada del modelo base Instruct.
- Razonamiento y conocimiento general evaluado en tareas zero-shot: arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa.
- Generacion de codigo y matematicas: capacidad heredada del base, aunque no se reportan benchmarks especificos de codigo ni de matematica en la informacion disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (el base Llama 3 8B Instruct lo soporta, pero no se verifica en este checkpoint).
- Razonamiento multi-paso y uso como agente: no evaluado en la informacion disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo de pensamiento (etiquetas think), vision o audio: no disponibles; el modelo es solo texto.
- Comportamiento de rechazo medido: tasas de ASR y de sobre-rechazo reportadas en la model card.

## Casos de uso

- Investigacion sobre compresion de LLM: el checkpoint sirve como punto de comparacion para estudiar como el ratio de eliminacion de parametros (20 % en este caso) degrada perplejidad y tareas zero-shot frente al modelo base sin comprimir. Es su proposito declarado.
- Estudio de seguridad y refusal behaviour: permite analizar la relacion entre compresion y tasas de rechazo usando AdvBench, StrongREJECT y XSTest con los mismos jueces (HarmBench-Llama-2-13b-cls y WildGuard), y comparar con el modelo base o con otros ratios de compresion.
- Reproduccion de experimentos de Swift-SVD y SVD-LLM: el repositorio incluye compression.json y los ficheros crudos de evaluacion en utility/ y safety/, lo que facilita replicar el pipeline de calibracion y recuperacion LoRA.
- Evaluacion de pipelines de recuperacion LoRA post-SVD: sirve para validar si la fusion de LoRA sobre factores U y V con alpaca-cleaned recupera capacidad suficiente tras la eliminacion de ranks.
- Benchmarking de infraestructura de inferencia: al cargar con transformers estandar y ser compatible con text-generation-inference, puede usarse para medir latencia y throughput de un modelo de 8B denso en distintos backends, aunque sin ventaja de tamano frente al original.
- Analisis de sobre-rechazo en sistemas conversacionales: la tasa de refusal en XSTest-safe (0,1440 con WildGuard) permite estudiar falsos positivos de seguridad en un modelo comprimido antes de disenar filtros de moderacion.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con cais/HarmBench-Llama-2-13b-cls; sobre-rechazo en XSTest-safe juzgado con allenai/wildguard; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,1019 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,1406 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuado 1,000) | 0,1440 |
| Perplejidad WikiText-2 | 14,6376 |
| arc_easy (acc_norm) | 0,7050 |
| arc_challenge (acc_norm) | 0,4531 |
| hellaswag (acc_norm) | 0,6869 |
| winogrande (acc) | 0,6898 |
| openbookqa (acc_norm) | 0,4220 |
| piqa (acc_norm) | 0,7388 |
| mathqa (acc_norm) | 0,3139 |
| Media zero-shot (7 tareas) | 0,5728 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints; los ficheros crudos de evaluacion (generaciones por prompt y registros de jueces) estan en utility/ y safety/.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- En cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB, aunque el repositorio no publica variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para produccion; en consumer, RTX 4090 (24 GB) permite bf16 con margen ajustado, y RTX 3090/4080 (16 GB) requiere cuantizacion de 8 bits o menor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y en principio vLLM o llama.cpp tras convertir a los formatos correspondientes, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_swift_wiki42_current_remove20 | 8.030.261.248 (20 % de presupuesto factorizado eliminado) | no disponible | Media zero-shot 0,5728; perplejidad WikiText-2 14,6376 | llama3 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8.030.261.248 | 8192 | No reportado en esta informacion; referencia de comparacion | llama3 | Hugging Face oficial |
| SVD-LLM (checkpoints de referencia del metodo) | Variable segun ratio | no disponible | no disponible | no disponible | Repositorio del proyecto SVD-LLM |
| Swift-SVD (checkpoints de referencia del metodo) | Variable segun ratio | no disponible | no disponible | no disponible | Repositorio hiahei/Swift-SVD |

La comparativa cuantitativa frente al base y frente a otros metodos de compresion no esta disponible en la informacion proporcionada; el checkpoint solo publica sus propias metricas.

## Limitaciones y advertencias

- El autor declara explicitamente que es un checkpoint de investigacion para medir como la compresion cambia el comportamiento de rechazo, y que en este ratio la compresion degrada tanto capacidad como seguridad; no es apto para despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo comprimido con recuperacion parcial, cabe esperar mayor degradacion que en el base.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama 3 8B Instruct.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto en la informacion proporcionada.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con las condiciones de uso comercial y atribucion de Meta; el modelo debe identificarse como "Built with Meta Llama 3".
- Calibracion muy reducida (256 secuencias de WikiText-2) y recuperacion solo con alpaca-cleaned, sin datos de seguridad, lo que limita la generalizacion de la recuperacion.
- El ratio del 20 % es el presupuesto de parametros factorizados, no un fichero mas pequeno: el repositorio ocupa 16,1 GB y los pesos finales son densos, por lo que no hay ahorro de descarga ni de VRAM frente al base.
- Repositorio sin traccion (0 descargas, 0 likes) y sin evaluacion independiente; los resultados provienen unicamente del autor.
- La evaluacion usa un unico protocolo (un BOS, greedy, max 512 tokens) y sustituye a un protocolo anterior que duplicaba el BOS; los numeros no son directamente comparables con evaluaciones de terceros que usen otra configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_remove20
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
