# KarLexAI/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Cuenta con 35 000 millones de parametros nominales, de los cuales aproximadamente 3 000 millones estan activos por token, y anade una tabla de embeddings n-gram de 20 000 millones de parametros (`per_layer_token_embd`). Soporta entrada de texto e imagen (pipeline image-text-to-text), razonamiento con etiquetas think y conversacion multi-turno.

La ficha que nos ocupa, sin embargo, no es el modelo original: es la cuantizacion GGUF de baja precision publicada por KarLexAI bajo el nombre Qwen4-35B-A3B-GGUF. Esta pensada para ejecutarse en llama.cpp estandar y ofrece cuatro variantes entre 19,29 GB y 25,68 GB que comprimen especialmente la tabla n-gram a 2,25 bits (tipo `Q2_0`) para destinar el espacio ahorrado a los expertos. El autor reporta una divergencia KL entre un 16 % y un 42 % inferior a la de los ficheros Unsloth Dynamic del mismo tamano.

El interes actual de esta publicacion es practico: permite ejecutar un modelo MoE de 55 518 065 792 parametros reales (segun safetensors) en hardware de consumo o en una sola GPU profesional, con perdida de calidad medida y acotada frente a BF16. El repositorio acumula mas de 22 000 descargas y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tabla de embeddings n-gram (`per_layer_token_embd`); cuantizacion GGUF |
| Parametros totales | 55 518 065 792 (dato real de safetensors del modelo base); nominal 35B MoE + 20B de tabla n-gram |
| Parametros activos | ~3B por token (segun el nombre A3B del modelo base) |
| Longitud de contexto | no disponible (evaluado en categoria "long context" pero sin cifra publicada) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_S, IQ2_M (mezcla de tipos estandar GGUF; tabla n-gram a 2,25 bits `Q2_0`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con unos 35 000 millones de parametros de los que se activan aproximadamente 3 000 millones por token, mas una tabla de embeddings n-gram de 20 000 millones de parametros (`per_layer_token_embd`). Esta tabla constituye mas de la mitad del peso de los ficheros GGUF de baja precision habituales. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion es la estrategia de cuantizacion. En lugar de almacenar la tabla n-gram a 4,5 bits, los ficheros KLX la guardan a 2,25 bits (tipo `Q2_0`) y emplean el espacio liberado en expertos de mayor precision. El resultado son ficheros mas pequenos en disco y en RAM de sistema (la tabla se mapea en memoria, no en GPU), con una parte de pesos en GPU mayor que la de los ficheros Unsloth del mismo tamano. El autor valido los ficheros con llama.cpp estandar, midiendo divergencia KL sobre 11 conjuntos de texto, precision, tool calling, contexto largo, vision y velocidad, comparando contra seis ficheros Unsloth y BF16 con ajustes identicos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think).
- Comprension de imagenes (image-text-to-text, vision).
- Tool calling / function calling.
- Evaluado en contexto largo (categoria "long context").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecutable en llama.cpp estandar, sin parches.

## Casos de uso

- Despliegue local en una sola GPU de 24 GB: el fichero KLX-IQ1_S (19,29 GB, 13,25 GB de pesos en GPU) permite ejecutar el modelo con `-ngl 99` en tarjetas como RTX 4090 o A10, dejando la tabla n-gram en RAM de sistema.
- Asistente conversacional con imagenes: el pipeline image-text-to-text permite adjuntar capturas o documentos escaneados en conversaciones multi-turno; el fichero KLX-IQ1_M mantiene 85,2 puntos de vision frente a 86,0 de BF16.
- Agentes con tool calling: los ficheros KLX alcanzan 86,0-87,8 puntos en tool calling (BF16: 87,2), suficiente para pipelines de agentes que invocan APIs y funciones.
- Razonamiento con contexto largo: KLX-IQ1_M logra 98,7 en la categoria de contexto largo, por encima incluso de BF16 (97,3), lo que lo hace apto para analisis de documentos extensos.
- Prototipado e investigacion en hardware limitado: la variante IQ2_M (25,68 GB, KLD 0,078) ofrece la mayor fidelidad de la familia y sirve para experimentar con un MoE de 55B sin infraestructura de datacenter.
- Servicio de inferencia con restricciones de disco y RAM: al reducir la tabla n-gram de 11,5 GB a 5,8 GB, los ficheros KLX abaratan el almacenamiento y la memoria de sistema en despliegues con muchos modelos cargados.
- Generacion de codigo con cautela: los ficheros mayores pierden mas fidelidad en codigo (KLD 0,088 y 0,083; CRUXEval-O 93,3 y 93,0) que los Unsloth equivalentes, por lo que conviene reservar esta tarea a los tamanos IQ2.

## Benchmarks y rendimiento

Datos publicados por el autor (una H100 por fichero, BF16 en dos; KLD menor es mejor, precision mayor es mejor):

| Fichero | Tamano | KLD medio (11 sets) | Precision | Tool calling | Contexto largo | Vision |
|---|---|---|---|---|---|---|
| BF16 | 111,09 GB | 0 | 92,8 | 87,2 | 97,3 | 86,0 |
| KLX-IQ1_S | 19,29 GB | 0,185 | 92,0 | 86,8 | 95,3 | 83,3 |
| KLX-IQ1_M | 20,37 GB | 0,154 | 91,9 | 87,8 | 98,7 | 85,2 |
| UD-IQ1_S | 21,27 GB | 0,265 | 86,3 | 85,2 | 92,0 | 87,7 |
| UD-IQ1_M | 22,35 GB | 0,218 | 88,9 | 88,0 | 98,0 | 87,2 |
| UD-IQ2_XXS | 23,40 GB | 0,169 | 89,8 | 86,8 | 97,3 | 87,2 |
| UD-IQ2_XS | 24,47 GB | 0,140 | 90,7 | 87,8 | 94,7 | 88,0 |
| KLX-IQ2_S | 24,63 GB | 0,088 | 91,0 | 86,0 | 98,0 | 84,8 |
| UD-IQ2_S | 25,54 GB | 0,111 | 91,6 | 88,5 | 95,3 | 87,6 |
| KLX-IQ2_M | 25,68 GB | 0,078 | 90,9 | 87,2 | 96,7 | 86,4 |
| UD-IQ2_M | 26,61 GB | 0,093 | 92,5 | 86,0 | 97,3 | 87,7 |

El autor advierte que diferencias de unos 3 puntos o menos en precision, tool calling, contexto largo y vision estan dentro del ruido entre ejecuciones (intervalos de confianza del 95 % de ±2 a ±5 puntos). Las diferencias claras aparecen en los tamanos mas pequenos: KLX-IQ1_S e IQ1_M pierden menos de 1 punto de precision frente a BF16, mientras UD-IQ1_S pierde 6,4 y UD-IQ1_M 3,8. En codigo, los ficheros KLX mayores son peores que los Unsloth del mismo tamano (KLD de codigo 0,088 y 0,083 frente a 0,069 y 0,059; CRUXEval-O 93,3 y 93,0 frente a 96,3 y 95,7). En vision, los cuatro ficheros KLX quedan 1,3-4,4 puntos por debajo de los Unsloth de tamano similar, dentro del ruido de BF16.

## Requisitos de hardware

- VRAM estimada (pesos en GPU con `-ngl 99`): 13,25 GB (IQ1_S), 14,32 GB (IQ1_M), 18,59 GB (IQ2_S), 19,64 GB (IQ2_M); anadir la cache KV.
- RAM de sistema: la tabla n-gram se mapea en memoria; aproximadamente 5,8 GB en los ficheros KLX (frente a 11,5 GB en Unsloth UD-IQ1_S).
- GPU recomendadas: H100 (usada por el autor para las pruebas), A100, y en consumo RTX 4090 (24 GB) para IQ1_S, IQ1_M e IQ2_S; IQ2_M (19,64 GB de pesos) es ajustado en 24 GB y depende de la cache KV.
- Cabe en GPU de consumo: si, IQ1_S e IQ1_M en 24 GB con holgura; IQ2 en 24 GB con contexto moderado.
- Despliegue: llama.cpp estandar (sin parches); el autor no menciona otras opciones como vLLM u Ollama.
- Latencia y throughput: no disponibles (el autor evaluo velocidad pero no publica cifras en el extracto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLX-IQ1_S (esta ficha) | 55,5B reales (35B MoE, 3B activos) | no disponible | KLD 0,185; precision 92,0 | Apache 2.0 | GGUF en HF |
| UD-IQ1_S (Unsloth) | mismo base | no disponible | KLD 0,265; precision 86,3 | Apache 2.0 | GGUF en HF |
| UD-IQ2_M (Unsloth) | mismo base | no disponible | KLD 0,093; precision 92,5 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B BF16 | 55,5B reales | no disponible | KLD 0; precision 92,8 | Apache 2.0 | safetensors en HF |

La comparacion se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de categoria similar.

## Limitaciones y advertencias

- Perdida de calidad medible frente a BF16: incluso el mejor fichero (IQ2_M) presenta KLD 0,078 y 90,9 de precision frente a 92,8 de BF16.
- Codigo: los ficheros IQ2 son menos fieles que los Unsloth equivalentes (KLD 0,088 y 0,083 frente a 0,069 y 0,059; CRUXEval-O 93,3 y 93,0 frente a 96,3 y 95,7).
- Vision: todos los ficheros KLX quedan 1,3-4,4 puntos por debajo de Unsloth en vision; el autor senala que cambiar solo la plantilla de chat mueve el mismo fichero hasta 1,6 puntos.
- Las cifras de precision, tool calling, contexto largo y vision tienen intervalos de confianza de ±2 a ±5 puntos; no deben interpretarse diferencias menores como reales.
- La tabla n-gram ocupa RAM de sistema (unos 5,8 GB en KLX); en maquinas con poca memoria el modelo puede ir mal.
- Los pesos en GPU de los ficheros KLX son mayores que los de Unsloth del mismo tamano, lo que exige mas VRAM.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; verificar antes de desplegar en produccion multilingue.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- Datos de entrenamiento del modelo base no disponibles; no se puede evaluar la composicion del dataset ni posibles sesgos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros Unsloth comparados: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fichero KLX-IQ1_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_S.gguf
- Fichero KLX-IQ1_M: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_M.gguf
- Fichero KLX-IQ2_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_S.gguf
- Fichero KLX-IQ2_M: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_M.gguf
- Grafico de vision general: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/resolve/main/images/overview.png
- Grafico de memoria: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/resolve/main/images/memory.png
- Grafico de precision: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/resolve/main/images/accuracy.png
- Grafico de KLD por conjunto: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/resolve/main/images/kl_per_set.png
