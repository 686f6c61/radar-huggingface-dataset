# anoane/DeepSeek-V4.1-Flash-1017-fitq-hybrid-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1017-fitq-hybrid-3.0bpw es una cuantizacion de los expertos enrutados del modelo DeepSeek-V4.1-Flash-1017, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek. La cuantizacion ha sido realizada por el usuario anoane mediante su propio codificador Anemone, en el formato abierto FITQ 1.0, con un presupuesto de bytes de 434.862.387.200 bytes servidos (aproximadamente 3,0 bits por peso en los expertos).

El modelo base tiene 510 GB de checkpoint, de los cuales los expertos enrutados ocupan 296 GB. Esta cuantizacion reduce esos expertos a codigos trellis (familia QTIP/EXL3) con anchuras de 2,5 a 3 bits por peso, manteniendo el resto de tensores (atencion, expertos compartidos, router, normas, embedding, cabeza, cabeza de borrador, vision y tablas Engram) en su version oficial. El resultado es un artefacto de 163,1 GB en el repositorio, pensado para ser servido por Anemone v0.0.13-beta en configuracion TP4_FITQ sobre GPU.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion agresiva con evaluacion cuantitativa de calidad (NLL, KL, acuerdo top-1) frente al modelo original y frente a otras cuantizaciones de la misma familia, lo que permite evaluar el compromiso entre ahorro de memoria y degradacion de la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 40 capas MoE, expertos enrutados y expertos compartidos; incluye capas MTP (multi-token prediction) y modulo de vision |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el checkpoint base ocupa 510 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 con codigos trellis (t2 = 2 bits, t2p5 = 2,5 bits, t3 = 3 bits por peso) en los expertos enrutados; MXFP4 oficial de DeepSeek en las capas 9, 24-26, 28 y 29 y en las capas MTP; resto de tensores sin cuantizar (oficiales) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (solo los expertos enrutados; el resto de tensores se toma del checkpoint oficial) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas MoE. La cuantizacion solo afecta a los expertos enrutados de 34 de esas 40 capas; las capas 9, 24-26, 28 y 29, junto con las capas MTP, conservan los expertos enrutados en MXFP4 oficial. Todos los tensores no pertenecientes a expertos (atencion, expertos compartidos, router, normas, embedding, cabeza, cabeza de borrador, vision y tablas Engram) permanecen en su version oficial. Las tablas Engram ocupan 203 GB y se leen desde RAM o NVMe, nunca desde las GPU.

La tecnica de cuantizacion emplea codigos trellis de la familia QTIP/EXL3, donde cada peso se decodifica a partir de un estado recurrente que consume K bits nuevos por peso (2, 2,5 o 3 bits) mediante un codebook calculado. Se aplica procesamiento de incoherencia con rotaciones de Hadamard de signo aleatorio (`suh`/`svh`) sobre entradas y salidas de cada matriz para distribuir los valores atipicos. El redondeo es consciente del Hessiano mediante LDLQ por bloques con realimentacion de error (familia GPTQ/LDLQ), con amortiguacion 0,01 y contraccion consciente del recuento hacia el Hessiano medio de la capa. Se usa busqueda beam sobre rutas de codigo (`--keep 64 --lookahead --tail 256:2`) en lugar de una ruta voraz. Las escalas de fila se reajustan dos veces: una refit cerrada tras la codificacion y otra refit extremo a extremo en float32 contra la distribucion de salida del modelo original sobre texto de calibracion (c = 0,03). Los datos de calibracion son en su mayoria respuestas del propio modelo (autocalibracion) en seis dominios con esfuerzo de razonamiento desactivado y bajo, con objetivos de siguiente token solo en el asistente, mezclados con texto de calibracion generico.

## Capacidades

- Generacion de texto autoregresiva en pipeline `text-generation`.
- Razonamiento y respuestas multi-turno heredados del modelo base DeepSeek-V4.1-Flash-1017 (no se detallan capacidades especificas en la informacion disponible).
- Capacidades de vision: el checkpoint base incluye un modulo de vision (11 GB junto con otros tensores no-expertos), aunque la model card no detalla su uso en esta cuantizacion.
- Prediccion multi-token (MTP): el modelo base incluye capas MTP, conservadas en MXFP4.
- Tablas Engram: el modelo base incorpora tablas Engram de 203 GB, leidas desde RAM o NVMe.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento: la calibracion menciona esfuerzo de razonamiento desactivado y bajo, lo que sugiere que el modelo base soporta niveles de esfuerzo de razonamiento, aunque no se detalla en la ficha.

## Casos de uso

- Servicio de inferencia en produccion con presupuesto de memoria reducido: esta cuantizacion reduce los expertos enrutados de 296 GB a 434.862.387.200 bytes servidos, permitiendo desplegar el modelo en configuraciones TP4_FITQ sobre GPU donde el checkpoint completo de 510 GB no cabria. Es adecuado porque mantiene los tensores criticos (atencion, router, expertos compartidos, normas) sin cuantizar.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de NLL, KL y acuerdo top-1 frente al modelo original y frente a otras cuantizaciones (v3, r1, A4NX 3.0), lo que lo convierte en un caso de estudio para investigadores que comparan metodos de cuantizacion trellis con presupuesto de bytes fijo.
- Investigacion en formatos de cuantizacion abiertos: el formato FITQ 1.0 y el codificador Anemone son abiertos, por lo que el modelo sirve para validar la interoperabilidad de kernels de decodificacion trellis en GPU.
- Despliegue con tablas Engram fuera de GPU: las tablas Engram (203 GB) se leen desde RAM o NVMe, lo que permite separar el almacenamiento masivo del modelo de la memoria de las GPU; util en entornos con almacenamiento NVMe rapido y VRAM limitada.
- Experimentacion con modelos MoE de gran escala en entornos de investigacion: al reducir el peso de los expertos enrutados a 3 bits por peso, se facilita la experimentacion con el modelo base en clusters academicos con menos GPU que las necesarias para el checkpoint oficial.
- Benchmarking de calidad de cuantizacion en dominios especificos: el corpus golden publico (381 casos, 58.531 posiciones) permite reproducir la evaluacion de KL, NLL y acuerdo top-1 en tareas de generacion voraz.

## Benchmarks y rendimiento

La model card proporciona resultados de calidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se comparan cuatro variantes al mismo presupuesto de bytes o con su propio presupuesto.

Conjunto de desarrollo retenido (1.385 ventanas de 511 posiciones, 707.735 posiciones, evaluado en TP4_FITQ contra la salida PP5 del modelo original; KL sobre los 64 tokens mas probables de la referencia mas un bin de cola agrupado):

| Metrica | Este modelo | v3 | r1 | A4NX 3.0 |
|---|---:|---:|---:|---:|
| Bytes servidos | 434.862.387.200 | 434.862.387.200 | 432.989.106.176 | su propio presupuesto |
| KL | 0,057504 | 0,055787 | 0,060120 | 0,06712 |
| NLL | 1,746614 | 1,750802 | 1,752409 | 1,74694 |
| PPL | 5,73515 | 5,75922 | 5,76848 | 5,73702 |
| Acuerdo top-1 con el original | 92,045 % | 92,221 % | 91,961 % | 91,43 % |

El modelo original obtiene NLL 1,743992 (PPL 5,72013) en las mismas posiciones.

Corpus golden publico (381 casos retenidos, 58.531 posiciones, generaciones voraces del modelo exacto, evaluado sobre el vocabulario completo en TP4_FITQ; A4NX 3.0 en TP4_A4NX):

| Metrica | Este modelo | v3 | A4NX 3.0 | Este modelo - v3 |
|---|---:|---:|---:|---:|
| KL | 0,027879 | 0,029063 | 0,037615 | -0,001184 ± 0,000593 |
| NLL | 0,100696 | 0,100088 | 0,111031 | +0,000608 ± 0,001066 |
| Acuerdo top-1 | 97,041 % | 97,084 % | 96,504 % | -0,043 ± 0,072 puntos |

Resumen de la comparacion segun la model card: en el conjunto de desarrollo retenido, este modelo tiene el NLL mas bajo (mas cercano al original), pero queda por detras de v3 en KL y acuerdo top-1; supera a r1 en las tres metricas y a A4NX 3.0 en KL y acuerdo top-1. En el corpus golden publico tiene un KL menor que v3, con NLL y acuerdo top-1 dentro del ruido, y supera a A4NX 3.0 en las tres metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Los expertos enrutados cuantizados ocupan 434.862.387.200 bytes servidos (unos 405 GiB). El resto de tensores no-expertos (atencion, expertos compartidos, router, normas, embedding, cabeza, cabeza de borrador, vision) suman 11 GB y deben residir en GPU. Las tablas Engram (203 GB) se leen desde RAM o NVMe, no desde las GPU.
- GPU recomendadas: el despliegue documentado es TP4_FITQ (tensor parallel sobre 4 GPU) con Anemone v0.0.13-beta; no se especifica el modelo de GPU en la informacion disponible. Por el volumen de pesos servidos (unos 405 GiB repartidos en TP4), se requiere un nodo con al menos 4 GPU de gran memoria (clase 80 GB o superior) para alojar los expertos, mas espacio para los tensores no-expertos.
- Cabe en consumer GPU: no disponible; el volumen de pesos servidos excluye su ejecucion en GPU de consumo individual.
- Opciones de despliegue: Anemone v0.0.13-beta con `--placement=tp4_fitq` (I+D, opt-in, con perdida). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Bytes servidos | KL (dev) | NLL (dev) | Acuerdo top-1 (dev) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este modelo (anoane, FITQ hybrid 3.0 bpw) | 434.862.387.200 | 0,057504 | 1,746614 | 92,045 % | MIT | Hugging Face |
| v3 (hibrido de mattbelli/ds41-flash-3x80gb sobre Mbelli1 FITQ 3.0 bpw) | 434.862.387.200 | 0,055787 | 1,750802 | 92,221 % | no disponible | Hugging Face / GitHub |
| r1 (Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB) | 432.989.106.176 | 0,060120 | 1,752409 | 91,961 % | no disponible | Hugging Face |
| A4NX 3.0 (Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB) | su propio presupuesto | 0,06712 | 1,74694 | 91,43 % | no disponible | Hugging Face |

Todas las variantes fueron evaluadas con las mismas herramientas y en las mismas tarjetas segun la model card.

## Limitaciones y advertencias

- Cuantizacion con perdida: el despliegue TP4_FITQ esta marcado como I+D, opt-in y lossy; no es una configuracion de produccion estable.
- Solo se cuantizan los expertos enrutados; el modelo no es autocontenido: requiere el checkpoint oficial de deepseek-ai/DeepSeek-V4.1-Flash-1017 para el resto de tensores y para las capas 9, 24-26, 28, 29 y MTP.
- El repositorio tiene 163,1 GB, pero el checkpoint base completo ocupa 510 GB y las tablas Engram 203 GB adicionales, que deben estar accesibles en RAM o NVMe.
- Degradacion frente al modelo original: en el conjunto de desarrollo retenido, el acuerdo top-1 con el original es del 92,045 % (frente al 92,221 % de v3) y el NLL es 1,746614 frente a 1,743992 del original.
- Frente a v3, este modelo tiene peor KL (0,057504 frente a 0,055787) y peor acuerdo top-1 en el conjunto de desarrollo retenido; en el corpus golden la diferencia de KL es negativa pero con incertidumbre (±0,000593).
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano del modelo ni la VRAM a partir de el.
- Idiomas soportados: no disponible.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; deben asumirse los del modelo base DeepSeek-V4.1-Flash-1017.
- Licencia MIT en el repositorio de cuantizacion; no se detallan restricciones adicionales para uso comercial en la informacion disponible, pero el modelo base puede tener condiciones propias que deben verificarse.
- La model card no documenta el rendimiento en tareas especificas (MMLU, HumanEval, GSM8K); las metricas disponibles son de fidelidad de cuantizacion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1017-fitq-hybrid-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/1bae0e1088993b9b82de08f59de5be5a34e42170
- Codificador Anemone: https://github.com/anoane/anemone
- Conjunto golden: https://huggingface.co/datasets/anoane/anemone-ds41f1017-golden
- Hibrido v3 (mattbelli/ds41-flash-3x80gb): https://github.com/mattbelli/ds41-flash-3x80gb
- Checkpoint FITQ 3.0 bpw de Mbelli1: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw
- Variante r1: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB
- Variante A4NX 3.0: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB
