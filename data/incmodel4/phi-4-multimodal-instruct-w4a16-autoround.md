# INCModel4/Phi-4-multimodal-instruct-W4A16-AutoRound

## Resumen

Phi-4-multimodal-instruct-W4A16-AutoRound es una version cuantizada a 4 bits del modelo multimodal microsoft/Phi-4-multimodal-instruct, publicada por el usuario INCModel4. La cuantizacion se ha generado con la herramienta AutoRound de Intel, aplicando un esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) con group_size 128 y simetria, tras 200 iteraciones de ajuste. El objetivo es reducir el peso del modelo manteniendo la mayor parte de la calidad del original en BF16.

El modelo base es un transformer multimodal de Microsoft que combina procesamiento de texto, vision y audio, con aproximadamente 2.780 millones de parametros segun los pesos en safetensors del repositorio. Esta version cuantizada conserva en BF16 los adaptadores LoRA, los embeddings de tokens, la cabeza de salida (lm_head), los componentes de vision y audio y las capas de normalizacion, mientras que solo las proyecciones lineales del decodificador de texto se almacenan en int4.

Es relevante para desarrolladores que necesitan desplegar un modelo multimodal de tamano contenido en entornos con VRAM limitada, ya que reduce el espacio de pesos de aproximadamente 5,6 GB en BF16 a unos 1,4 GB en int4, a costa de una perdida media de rendimiento de en torno al 1,8 % segun la evaluacion del autor. La licencia MIT del modelo base facilita su uso comercial, aunque el autor recomienda revision legal y pruebas de seguridad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision y audio) basado en Phi-4-multimodal-instruct |
| Parametros totales | 2.784.199.648 (2,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa max-model-len 4096 |
| Tipos de cuantizacion | W4A16 int4, group_size 128, simetrica; AutoRound con 200 iteraciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que integra un decodificador de lenguaje con componentes de vision y audio, siguiendo la linea Phi-4 de Microsoft. La version cuantizada mantiene intactos en BF16 los adaptadores LoRA, los embeddings de tokens, la cabeza de salida, los modulos de vision y audio y las capas de normalizacion, y solo cuantiza a int4 las proyecciones lineales del decodificador de texto. La cuantizacion se ha realizado con AutoRound, un metodo de redondeo de pesos mediante descenso de gradiente con signo, con 200 iteraciones, 128 muestras de calibracion y seqlen 2048.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card solo describe el proceso de cuantizacion. La innovacion tecnica principal de esta ficha es el propio esquema de cuantizacion: al mantener en BF16 los modulos multimodales y los adaptadores, se preserva la calidad de vision y audio mientras se reduce el coste de las capas de texto, que son las mas pesadas.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Reconocimiento automatico de voz (pipeline declarado: automatic-speech-recognition).
- Procesamiento de imagenes y entrada multimodal (vision y audio), heredado del modelo base.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K).
- Comprension lectora y conocimiento general (evaluado en MMLU, PIQA y HellaSwag).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion y analisis de audio: el modelo puede procesar entradas de audio y generar texto asociado, aprovechando el pipeline de reconocimiento automatico de voz y los componentes de audio conservados en BF16.
- Asistencia multimodal en dispositivos con VRAM limitada: al ocupar aproximadamente 1,4 GB en int4, puede desplegarse en GPU de consumo para tareas de descripcion de imagenes o preguntas y respuestas sobre imagenes.
- Razonamiento matematico en produccion: con un 78,54 % en GSM8K en la version cuantizada, es adecuado para resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de calculo asistido.
- Clasificacion y respuesta a preguntas sobre documentos: su rendimiento en MMLU (65,93) permite usarlo en tareas de conocimiento general y comprension de texto dentro de pipelines de atencion al cliente.
- Prototipado rapido de aplicaciones multimodales: la integracion con vLLM y transformers permite levantar un servidor compatible con OpenAI y probar flujos de vision, audio y texto sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de AutoRound W4A16 frente a BF16 en un modelo multimodal, con recuperacion media del 98,24 %.
- Despliegue en entornos con restricciones de memoria: al reducir el peso de los pesos a menos de una cuarta parte, encaja en instancias con poca VRAM o en configuraciones de inferencia con kv-cache ajustada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando BF16 con W4A16:

| Benchmark | BF16 | W4A16 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 77,53 | 77,75 | 100,28 % |
| HellaSwag | 52,30 | 51,42 | 98,32 % |
| MMLU | 67,36 | 65,93 | 97,88 % |
| GSM8K | 81,35 | 78,54 | 96,55 % |
| Media | 69,64 | 68,41 | 98,24 % |

No se han publicado resultados de benchmarks de vision o audio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB solo para pesos en int4; el repositorio ocupa 6,4 GB, por lo que conviene contar con al menos 4-6 GB de VRAM para margen de activaciones y kv-cache.
- GPU recomendadas: A100 o H100 para despliegues de produccion con concurrencia alta; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti o superiores, segun el contexto configurado.
- Opciones de despliegue: vLLM 0.33.0 con transformers 5.20.2 y trust-remote-code; tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el ejemplo de despliegue en vLLM usa max-model-len 4096, lo que limita el contexto efectivo en esa configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-multimodal-instruct-W4A16-AutoRound | 2,78 mil millones | no disponible | int4 W4A16 | MIT | Hugging Face |
| microsoft/Phi-4-multimodal-instruct (BF16) | 2,78 mil millones | no disponible | BF16 | MIT | Hugging Face |
| Otros modelos multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base en BF16, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente a la version BF16, la cuantizada reduce el peso de los pesos aproximadamente a una cuarta parte con una recuperacion media del 98,24 % en los benchmarks evaluados.

## Limitaciones y advertencias

- El modelo puede generar informacion factualmente incorrecta; no debe usarse como fuente de verdad sin verificacion.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de los datos de entrenamiento.
- La cuantizacion introduce una perdida de calidad: la recuperacion media es del 98,24 %, con mayor caida en GSM8K (96,55 %).
- No se dispone de informacion sobre idiomas soportados ni sobre el contexto maximo real del modelo base.
- La licencia MIT del modelo base permite uso comercial, pero el autor recomienda consultar a un abogado antes de usarlo comercialmente.
- Es necesario realizar pruebas de seguridad antes de desplegar el modelo en produccion.
- El despliegue en vLLM requiere trust-remote-code y una version concreta de vLLM y transformers, lo que puede complicar la integracion en entornos existentes.
- El repositorio tiene pocas descargas (109) y ningun like, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INCModel4/Phi-4-multimodal-instruct-W4A16-AutoRound
- Modelo base: https://huggingface.co/microsoft/Phi-4-multimodal-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-multimodal-instruct/resolve/main/LICENSE
- AutoRound (GitHub): https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
