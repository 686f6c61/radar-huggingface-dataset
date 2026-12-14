# cortex-ai-nova/Swift-Qwen4-35B-A3B

## Resumen

Swift Qwen4-35B-A3B es un ajuste fino derivado de Qwen4-35B-A3B desarrollado por UkisAI (publicado en Hugging Face bajo el espacio de nombres cortex-ai-nova). Su objetivo es reducir el sobrepensamiento en modelos de razonamiento: penaliza los tokens de alta entropia asociados a cadenas de razonamiento patologicamente largas sin recompensar directamente la brevedad, logrando un 54,2 % menos de tokens de pensamiento (mediana en Terminal-Bench 2.1; 48,2 % menos en media) manteniendo o mejorando la precision en tareas de codigo, matematicas, seguimiento de instrucciones y agentes.

El modelo hereda la arquitectura MoE con atencion hibrida de Qwen4-35B-A3B (35B parametros totales, ~3B activos) y el pipeline image-text-to-text, por lo que conserva capacidades multimodales de entrada. La relevancia actual reside en la eficiencia de tokens: en despliegues agénticos de horizonte largo cada token de razonamiento cuesta latencia y dinero, y este modelo demuestra que es posible recortar casi la mitad del razonamiento sin degradar el rendimiento, algo poco habitual en la literatura de post-entrenamiento.

La licencia es Apache 2.0, lo que facilita su adopcion comercial, y se distribuye en safetensors (transformers) ademas de variantes GGUF, GSQ-RCO GGUF y MLX publicadas por el autor. El repo ocupa 113,7 GB, coherente con pesos en precision alta de un modelo de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (qwen4_moe) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, GSQ-RCO GGUF, MLX (variantes publicadas por el autor); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con atencion hibrida, y aplica un post-entrenamiento centrado en eficiencia de razonamiento. La receta combina destilacion on-policy contextual (paper arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901), una tecnica que identifica tokens de alta entropia ligados a sobrepensamiento patologico y los penaliza sin premiar directamente cadenas mas cortas. Ademas, introduce destilacion on-policy desacoplada por modulos adaptada a la arquitectura MoE con atencion hibrida: en los bloques enrutados MoE/MLP se fuerza una reduccion agresiva de tokens y se busca ganancia en matematicas y codigo, mientras que las capas de atencion se anclan con KL respecto al modelo base para preservar la precision agéntica de horizonte largo.

No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los detalles tecnicos publicados se limitan a las dos referencias arXiv citadas y a la descripcion del desacoplamiento por modulos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), disenado para reducir tokens de razonamiento sin perder precision.
- Razonamiento matematico: mejora de +1,3 pp en AIME 2026 respecto al base.
- Generacion y razonamiento sobre codigo: +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1.
- Capacidades agénticas y de terminal: +7,0 pp en Terminal-Bench 2.1, con enfasis en tareas de horizonte largo.
- Entrada multimodal image-text-to-text (pipeline declarado), aunque no se detallan capacidades de vision en la model card.
- Seguimiento de instrucciones mejorado respecto al modelo base (mencionado cualitativamente, sin cifra concreta).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta optimizado para Terminal-Bench 2.1 y reduce el numero de tokens de razonamiento, lo que abarata cada paso de un agente que ejecuta comandos y verifica resultados en bucles largos.
- Asistencia de codigo en produccion: con +7,1 pp en LiveCodeBench sobre el base, es adecuado para generacion y revision de parches, integrable en pipelines de CI/CD donde la latencia por token importa.
- Razonamiento matematico asistido: para resolucion de problemas tipo competicion (AIME 2026) con cadenas de razonamiento mas cortas, util en entornos educativos o de validacion formal donde el coste por consulta es critico.
- Agentes de horizonte largo con muchas llamadas a herramientas: el anclaje KL en capas de atencion preserva la precision agéntica mientras se recorta el gasto en tokens, lo que reduce el coste acumulado de conversaciones multi-turno.
- Despliegue en hardware de gama alta con cuantizacion: las variantes GGUF y MLX publicadas permiten servir el modelo en estaciones de trabajo y Macs con Apple Silicon, ampliando el acceso frente al base en safetensors.
- Evaluacion comparativa de eficiencia de razonamiento: util como referencia en investigacion sobre sobrepensamiento, ya que el autor publica protocolos de evaluacion reproducibles (repositorio Benchmark_configs) y cinco semillas por modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo base Qwen4-35B-A3B con Swift Qwen4-35B-A3B (medias de cinco semillas, protocolos guardados):

| Benchmark | Base | Swift | Cambio | Reduccion tokens (mediana) |
|---|---|---|---|---|
| Terminal-Bench 2.1 | no disponible (valor absoluto) | no disponible (valor absoluto) | +7,0 pp | 54,2 % |
| LiveCodeBench | no disponible | no disponible | +7,1 pp | no disponible |
| AIME 2026 | no disponible | no disponible | +1,3 pp | no disponible |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp | no disponible |

La model card solo publica las diferencias relativas y la reduccion de tokens (54,2 % en mediana y 48,2 % en media en Terminal-Bench 2.1); los valores absolutos de cada benchmark no estan disponibles en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repo en safetensors ocupa 113,7 GB; en FP16 un modelo de 35B requiere aproximadamente 70 GB solo para pesos, mas KV cache. Las variantes GGUF y MLX permiten reducir el requisito segun cuantizacion, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles en la informacion. Por tamano, un modelo de 35B en precision alta requiere GPUs de clase A100 80 GB o H100; las cuantizaciones de 4-8 bits podrian caber en una RTX 4090 (24 GB) solo con cuantizaciones agresivas y contexto reducido, extremo no confirmado.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion y del contexto, no documentado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama a traves de los GGUF publicados, MLX en Apple Silicon; vLLM y TGI no confirmados.
- Latencia y throughput: no disponibles. La reduccion de tokens de razonamiento (48,2 % en media) sugiere una mejora proporcional en latencia para tareas de razonamiento, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | +7,0 pp Terminal-Bench 2.1 vs base | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Referencia de comparacion | no disponible en esta ficha | Hugging Face |
| Alternativas de razonamiento eficiente | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros derivados de razonamiento eficiente de la misma categoria; la informacion proporcionada solo permite la comparacion con el modelo base.

## Limitaciones y advertencias

- El recuento de parametros (35B totales, ~3B activos) procede del nombre del modelo y no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- La model card esta marcada como `gated: true`, lo que puede requerir aceptar condiciones de acceso en Hugging Face.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma; al ser un ajuste sobre Qwen4, hereda los del base, no detallados aqui.
- La reduccion de tokens de razonamiento puede degradar tareas que requieren cadenas de pensamiento muy largas; el autor solo reporta mejoras agregadas en los benchmarks citados.
- Los benchmarks publicados son del propio autor y no han sido verificados de forma independiente; solo se ofrecen diferencias relativas, no valores absolutos.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de licencia enlaza a un repositorio del autor (ukisai) distinto del espacio de nombres de publicacion (cortex-ai-nova), lo que conviene verificar antes de desplegar en produccion.
- No se confirma soporte de tool calling ni capacidades multilingues, relevantes para despliegues agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Protocolos de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Demo en video: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/resolve/main/swift-qwen4-demo-7x.mp4
