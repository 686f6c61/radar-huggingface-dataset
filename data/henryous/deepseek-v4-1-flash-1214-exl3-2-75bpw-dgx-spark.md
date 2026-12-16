# HeNryous/DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark es una cuantizacion EXL3 del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario HeNryous. El modelo base es un transformer de arquitectura MoE (mixture of experts) de DeepSeek, con soporte multimodal de entrada imagen-texto, ventana de contexto de 1.048.576 tokens y tool calling. Esta version cuantizada reduce los pesos a una media de 2,75 bits por peso (bpw) mediante un plan de bits por experto, lo que permite ejecutar el modelo en dos nodos DGX Spark / GB10 de 128 GB cada uno con tensor parallelism 2.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de gran tamano puede servirse en hardware de escritorio de gama alta (dos GB10) manteniendo una fidelidad alta respecto al checkpoint nativo: KLD de 0,0159 y acuerdo top-1 del 96,24 % en el panel de evaluacion de sudoingX. El repositorio ocupa 198,8 GB y requiere descargar aparte dos tablas Engram de ~203 GB desde el repo base, lo que eleva el espacio en disco necesario a unos 420 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de vision y tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` (exllamav3); expertos enrutados 2-5 bpw, media 2,75 bpw; atencion y expertos compartidos 5 bpw; cabeza de salida 6 bpw; drafter DSpark denso 5 bpw y expertos 2 bpw; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis); requiere tablas Engram FP8 del repo base |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con expertos enrutados y expertos compartidos, ademas de dos tablas Engram de n-gramas (`layers.1.engram.embed` y `layers.14.engram.embed`, ~95 GiB cada una en FP8) que se leen tal cual desde el checkpoint base. Incluye una torre de vision en BF16 identica bit a bit a los archivos oficiales y un drafter DSpark para decodificacion especulativa.

La cuantizacion EXL3 aplica un plan de bits por experto (per-expert bit plan) generado a partir de una pasada de sensibilidad que mide el error de salida ponderado por la frecuencia con que el router selecciona cada experto. La distribucion resultante es: 40,8 % de expertos a 2 bpw, 43,8 % a 3 bpw, 15,0 % a 4 bpw y 0,4 % a 5 bpw, con un limite de asignacion de 3,10 bpw por token decodificado. El plan completo esta en `exl3_moe_plan.json`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con torre de vision incluida.
- Tool calling / function calling segun la model card.
- Razonamiento agente multi-paso (dominio "agentic" evaluado en el panel KLD).
- Capacidades multilingues (dominio "multilingual" presente en la evaluacion, aunque sin lista de idiomas).
- Decodificacion especulativa mediante drafter DSpark.
- Ventana de contexto de 1.048.576 tokens para tareas de contexto largo.
- Modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historial extenso y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica con acceso a herramientas externas.
- Analisis de documentos largos con imagenes: al aceptar entrada imagen-texto, puede procesar informes, capturas o diagramas junto a texto extenso en una unica ventana de contexto.
- Agentes autonomos multi-paso: el dominio agentic evaluado y el soporte de tool calling lo hacen adecuado para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Asistentes de investigacion y conocimiento: el dominio "knowledge" del panel KLD sugiere uso en recuperacion y sintesis de informacion, con la ventaja de contexto largo.
- Despliegue en infraestructura de escritorio de gama alta: al caber en dos DGX Spark / GB10 con TP 2, permite servir un MoE grande en entornos sin cluster de datacenter.
- Traduccion y tareas multilingues: el dominio multilingue esta evaluado, aunque la lista concreta de idiomas no esta disponible.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al checkpoint nativo 1214, medidos en el panel KLD de sudoingX (199 conversaciones, 254.846 posiciones puntuadas):

| Modelo | KL medio ↓ | p99 | top-1 ↑ |
|---|---|---|---|
| Este repo (dense K5, head K6) | 0,0159 | 0,214 | 96,24 % |
| Mismo plan con dense K4 | 0,0182 | 0,239 | 95,90 % |
| Cuantizacion 1017 del mismo autor, contra nativo 1017 | 0,0201 | 0,285 | 95,96 % |

KL medio por dominio (1214 de este repo frente a 1017):

| Dominio | 1214 | 1017 |
|---|---|---|
| code | 0,0101 | 0,0125 |
| math | 0,0130 | 0,0152 |
| agentic | 0,0154 | 0,0183 |
| long | 0,0194 | 0,0258 |
| knowledge | 0,0285 | 0,0382 |
| writing | 0,0351 | 0,0514 |
| chat | 0,0367 | 0,0482 |
| multilingual | 0,0493 | 0,0601 |

NLL del panel: 0,5242 (nativo) frente a 0,5291 (esta cuantizacion). Referencia externa: el checkpoint de 2,8 bpw de Avifenesh para 1214 mide 0,01462 / 96,43 % en el mismo panel con 189,67 GiB de pesos core; con peso igual por dominio, 0,0246 alli frente a 0,0259 aqui. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 87,33 GiB por rango con tensor parallelism 2, es decir, dos nodos DGX Spark / GB10 de 128 GB cada uno.
- GPU recomendadas: dos DGX Spark / GB10; no esta previsto para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) por el tamano total de pesos mas tablas Engram (~420 GB en disco).
- Opciones de despliegue: imagen Docker `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v38` con vLLM fijado y el plugin `vllm_exl3_moe`, mas los parches 0030-0099 del repositorio GitHub. Los kernels JIT del plugin deben compilarse antes del primer arranque para evitar agotar la memoria del nodo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica misma velocidad y memoria que la cuantizacion 1017.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (1214 EXL3 2,75 bpw) | no disponible (MoE) | 1.048.576 | 0,0159 / 96,24 % | MIT | Hugging Face, 198,8 GB + 203,1 GB Engram |
| Cuantizacion 1017 EXL3 2,75 bpw (mismo autor) | no disponible (MoE) | 1.048.576 | 0,0201 / 95,96 % | MIT | Hugging Face |
| Avifenesh 1214 2,8 bpw | no disponible (MoE) | no disponible | 0,01462 / 96,43 % (189,67 GiB core) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Las tablas Engram no estan incluidas en este repo: hay que descargar los shards 47 y 48 del repo base 1214 y verificar su sha256, ya que los shards de 1017 tienen el mismo nombre y tamano pero contenido distinto.
- El espacio en disco necesario es de ~420 GB, muy superior al tamano del repo.
- La cuantizacion introduce perdida de fidelidad (KLD 0,0159, top-1 96,24 %), con mayor degradacion en los dominios writing, chat y multilingual.
- Requiere un stack de serving especifico (vLLM fijado + plugin `vllm_exl3_moe` + parches 0030-0099); no es un checkpoint generico para llama.cpp, Ollama o TGI.
- La compilacion de kernels JIT debe hacerse antes de cargar los pesos para evitar OOM.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT en el repo base y en esta cuantizacion, sin restricciones comerciales conocidas.
- Idiomas soportados: no disponibles; el dominio multilingue muestra el mayor KLD de la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1214-EXL3-2.75bpw-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion 1017 del mismo autor: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- Repositorio de serving: https://github.com/HeNryous/deepseek-v41-1017-dgx-spark
- Receta de sudoingX: https://github.com/sudoingX/dgx-spark-deepseek-v41
- exllamav3: https://github.com/turboderp-org/exllamav3
