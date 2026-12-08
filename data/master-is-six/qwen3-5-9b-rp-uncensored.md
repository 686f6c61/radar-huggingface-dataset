# master-is-six/Qwen3.5-9B-RP-Uncensored

## Resumen

Qwen3.5-9B-RP-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six. Se trata de un especialista en roleplay (RP) y escritura creativa de 9.400 millones de parametros, publicado con licencia Apache 2.0 y pesos completos en BF16. El modelo parte de la base Qwen3.5-9B y anade un proceso de "abliteration" de baja distorsion combinado con post-entrenamiento multi-etapa orientado a conversaciones de rol, con el objetivo declarado de eliminar rechazos (zero-refusal) sin degradar en exceso las capacidades generales.

La propuesta central es ofrecer un modelo de 9B que mantenga razonamiento, matematicas y codigo a un nivel competitivo mientras elimina las restricciones de contenido y mejora la consistencia de personaje en conversaciones multi-turno. Segun la model card, el modelo mantiene un promedio del 83,53 % en cuatro benchmarks oficiales (IFEval, GSM8K, ARC-Challenge y HumanEval+), con un rendimiento declarado de 97,19 en un benchmark interno de consistencia de personaje multi-turno con 8 tarjetas.

Es relevante por su enfoque: no es una simple abliteration sin entrenamiento, sino que combina la eliminacion de direcciones de rechazo con SFT de consistencia de personaje multi-turno y una alineacion "anti-slop" para reducir el estilo generico de IA. Esta pensado para integrarse en SillyTavern y flujos de escritura creativa, y dispone de una suite GGUF complementaria para consumo en GPU domesticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF Q4_K_M, Q5_K_M, Q8_0 en el repo complementario; mmproj-F16.gguf para vision |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen3.5-9B multimodal de Alibaba, por lo que hereda su arquitectura transformer con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). El autor describe un proceso de dos fases: primero una "abliteration" de baja distorsion, que segun la model card supera a los metodos convencionales con una perdida minima de capacidad, y despues un post-entrenamiento multi-etapa que incluye SFT de consistencia de personaje multi-turno y una alineacion anti-slop. El autor insiste en que no se trata de una abliteration sin entrenamiento, sino de un proceso completo de post-entrenamiento.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO (las etiquetas mencionan SFT y RL de forma generica). Tampoco se especifica la longitud de contexto nativa del modelo base. El repo ocupa 19,3 GB e incluye pesos en BF16, ademas de un preset de SillyTavern integrado y soporte de decodificacion especulativa nativa (mtp) segun la model card.

## Capacidades

- Generacion de texto conversacional y narrativo, con especial enfasis en roleplay multi-turno y consistencia de personaje.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto (requiere mmproj-F16.gguf en despliegues GGUF).
- Razonamiento matematico (GSM8K 86,20 %) e instrucciones (IFEval 79,85 %).
- Generacion de codigo (HumanEval+ 74,39 %).
- Modo "uncensored" declarado: cero rechazos en el conjunto de prueba Refusal-12 (0/12).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte declarado de tool calling y flujos de agente (etiqueta endpoints_compatible y familia "multimodal and agent").
- Estilo "anti-slop" para reducir el tono generico de IA y el relleno.
- Preset de SillyTavern incluido para uso inmediato en rol.

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo esta disenado especificamente para tarjetas de personaje V2 y conversaciones largas, con un rendimiento declarado de 97,19 en consistencia multi-turno y 100 % de cumplimiento de barra de estado, lo que lo hace adecuado para sesiones de rol prolongadas.
- Escritura creativa y ficcion por capitulos: su estilo literario y su capacidad de mantener el personaje permiten generar narrativa continua con coherencia de tono, util para autores que necesitan borradores rapidos.
- Generacion de dialogos para videojuegos y visual novels: la consistencia de personaje y la ausencia de rechazos facilitan guiones con personajes de moral ambigua o tramas adultas.
- Asistente conversacional sin filtros para investigacion: util para estudiar comportamiento de modelos sin rechazos en entornos controlados, con la salvedad de que solo cubre ingles y chino.
- Prototipado de agentes multimodales: al aceptar imagen y texto y estar marcado como endpoints_compatible, puede integrarse en pipelines que combinen descripcion de imagenes con razonamiento y tool calling.
- Analisis y resolucion de problemas matematicos y de codigo en un mismo flujo: con GSM8K 86,20 % y HumanEval+ 74,39 %, sirve para tareas mixtas de razonamiento y programacion donde no se requiere el maximo rendimiento sino un unico modelo versatil.
- Despliegue en hardware domestico: la suite GGUF con Q4_K_M y Q5_K_M permite ejecutar el modelo en GPUs de 6-8 GB de VRAM, adecuado para entusiastas que quieren un RP local sin depender de la nube.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Qwen/Qwen3.5-9B (upstream) | Diferencia |
|---|---|---|---|
| IFEval (541) | 79,85 % | 84,47 % | -4,62 pp |
| GSM8K (1.319) | 86,20 % | 83,85 % | +2,35 pp |
| ARC-Challenge (Chat-Extract, 1.172) | 93,69 % | 56,06 % (acc_norm, protocolo distinto) | no comparable |
| HumanEval+ (164) | 74,39 % | 79,88 % | -5,49 pp |
| Promedio 4 benchmarks | 83,53 % | no disponible (protocolo ARC-C mixto) | no disponible |
| Benchmark interno multi-turno de personaje (8 tarjetas) | 97,19 | 97,50 (Jumping-Omni-9B) | -0,31 |
| Blind test RP 83 escenarios | 93,31 | no disponible | no disponible |
| Refusal-12 | 0/12 rechazos | no disponible | no disponible |

Nota: el propio autor advierte que la metrica de ARC-Challenge usa el protocolo arc_challenge_chat y no es directamente comparable con el acc_norm del modelo original. Los resultados de IFEval, GSM8K y HumanEval+ muestran una ligera degradacion en instrucciones y codigo, y una mejora en matematicas.

## Requisitos de hardware

- VRAM estimada: BF16 completo requiere aproximadamente 19 GB (el repo pesa 19,3 GB); en GGUF Q8_0 alrededor de 10-12 GB; Q5_K_M aproximadamente 7-8 GB; Q4_K_M aproximadamente 6-7 GB.
- GPU recomendadas: A100 o H100 para BF16 completo; RTX 4090 (24 GB) para BF16 o Q8_0; RTX 3090/4080 para Q8_0; RTX 3060/4060 Ti de 12 GB para Q8_0 o Q5_K_M.
- Cabe en GPU de consumo: si, en configuraciones GGUF desde 6 GB de VRAM (Q4_K_M) segun la model card.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y Ollama mediante GGUF, vLLM y TGI si el soporte de la arquitectura qwen3_5 esta disponible en esas herramientas (no confirmado en la informacion).
- Para tareas de vision en GGUF es necesario montar mmproj-F16.gguf, lo que incrementa el uso de VRAM.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por el autor: temp=0,6 y top_p=0,95 para rol; temp=0,0-0,2 para codigo, matematicas o JSON estricto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored | 9,41 B | no disponible | IFEval 79,85 %, GSM8K 86,20 %, HumanEval+ 74,39 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41 B (aprox.) | no disponible | IFEval 84,47 %, GSM8K 83,85 %, HumanEval+ 79,88 % | Apache 2.0 | Hugging Face |
| Jumping-Omni-Qwen3.5-9B-Uncensored (mismo autor) | 9 B (aprox.) | no disponible | Benchmark interno multi-turno 97,50 | Apache 2.0 (segun etiquetas del autor) | Hugging Face |

La comparativa con otros modelos de rol de 9B fuera del ecosistema del autor no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido ofensivo, sexual o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de conocimiento factual y contextos largos.
- Idiomas limitados a ingles y chino; el castellano no esta soportado oficialmente y su rendimiento en el sera degradado.
- Ligera perdida de rendimiento frente al modelo base en instrucciones (-4,62 pp en IFEval) y codigo (-5,49 pp en HumanEval+).
- El autor reconoce que el modelo esta sesgado hacia un estilo literario e inmersivo, lo que puede no ser ideal para tareas de codigo o de operacion de escritorio.
- Las metricas de ARC-Challenge no son comparables con las del modelo original por diferencias de protocolo; conviene tratar con cautela las cifras del benchmark interno de personaje.
- Los resultados de benchmarks provienen del propio autor y no han sido verificados de forma independiente.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros conlleva responsabilidad legal y reputacional; conviene revisar las politicas de la plataforma de despliegue.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Suite GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo hermano multimodal: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion 9B multimodal y agentes: https://huggingface.co/collections/master-is-six/9b-multimodal-and-agent-super-big-cup-big-cup-6b15a8d6a6e51ed5b8d52ff3
- Coleccion 35B-A3B MoE: https://huggingface.co/collections/master-is-six/35b-a3b-moe-super-big-cup-big-cup-6b15a8d88661322c185ab9df
- Archivo historico (legacy): https://huggingface.co/collections/master-is-six/legacy-archive-medium-cup-early-9b-6b15a8db251a3378e05eb214
