# Carangueijo-Labs/Carangas-26B

## Resumen

Carangas-26B es un modelo de lenguaje experimental publicado por Carangueijo-Labs, un proyecto centrado en modelos open-weight para portugues de Brasil. Se trata de un ajuste fino (finetune) del modelo base `thinkingmachines/Inkling-2-Mini`, una arquitectura Looped MoE con 26.388.641.280 parametros totales y 5.4B parametros activos, segun los metadatos del Hub y la model card.

El modelo aborda la adaptacion al portugues brasileiro con un corpus curado de 44.531 ejemplos (Super-Corpus v3) y un entrenamiento de refuerzo on-policy denominado Anti-Loop RLVR, orientado a eliminar bucles vacios en generacion de codigo y a reducir rechazos excesivos. La model card reporta 67,18% en ENEM, 65,64% en BLUEX, 55,00% en MMLU-Pro y 78,05% en HumanEval pass@1.

Su relevancia actual radica en que combina una licencia permisiva Apache-2.0 con un modelo MoE de 26B parametros totales y solo 5,4B activos, lo que reduce el coste de inferencia frente a un denso equivalente. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (mezcla de expertos con bucle), derivada de `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 5,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card cita Q4 solo para modelos de la comparativa, no para este) |
| Idiomas soportados | pt (pt-BR), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 52,8 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Looped MoE heredada de `thinkingmachines/Inkling-2-Mini`: 26,4B parametros totales con 5,4B activos por token. El termino "looped" indica que el bloque transformer se ejecuta de forma iterativa, reutilizando pesos en varias pasadas; la model card no detalla el numero de iteraciones ni la configuracion de expertos (numero de expertos, top-k, capacidad). Tampoco se especifica la longitud de contexto ni el esquema de atencion.

El entrenamiento descrito se apoya en el Super-Corpus v3, con 44.531 ejemplos curados y una distribucion de 41,5% portugues de Brasil y cultura brasilena, 34,1% codigo, 16,1% razonamiento y matematicas, y 8,2% tool calling. La model card afirma que no se emplea destilacion de modelos cerrados y que todos los profesores son open-weight bajo Apache-2.0. Para la variante de 26B se aplica adaptacion PT-BR junto con Anti-Loop RLVR on-policy, con el objetivo declarado de eliminar 37 de 37 bucles vacios en HumanEval. Los detalles de la recompensa, el algoritmo RLVR concreto y los hiperparametros no estan disponibles.

## Capacidades

- Generacion de texto en portugues de Brasil e ingles.
- Razonamiento y matematicas de nivel de bachillerato, segun los resultados reportados en ENEM, BLUEX y MMLU-Pro.
- Generacion de codigo, con 78,05% pass@1 en HumanEval (128/164).
- Tool calling y function calling: el corpus de entrenamiento incluye un 8,2% de ejemplos de esta categoria.
- Reduccion de bucles vacios en generacion de codigo mediante Anti-Loop RLVR on-policy.
- Comportamiento anti-rechazo: la model card declara 4/4 en seguridad practica sin sermon, es decir, respuestas utiles sin rechazos innecesarios.
- Estilo controlado: la model card indica 0 guiones em y 0 cliches en el corpus de ajuste.
- Capacidades de agente multi-paso y modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo esta ajustado especificamente en PT-BR y cultura brasilena (41,5% del corpus), lo que lo hace adecuado para conversaciones de soporte con registro local. La longitud de contexto no esta publicada, por lo que habria que validar el limite real antes de desplegar turnos largos.
- Generacion de codigo asistida en repositorios lusofonos: con 78,05% pass@1 en HumanEval y un 34,1% del corpus dedicado a codigo, es util para autocompletado y generacion de funciones, especialmente cuando se requiere explicacion en portugues.
- Evaluacion educativa y preparacion de examenes: los resultados en ENEM (67,18%) y BLUEX (65,64%) lo sitúan como candidato para tutoria de bachillerato en Brasil, con generacion de explicaciones paso a paso.
- Pipelines de tool calling: el 8,2% del corpus cubre llamadas a funciones, por lo que puede integrarse en flujos que requieran invocar APIs o consultar bases de datos desde lenguaje natural.
- Razonamiento matematico de nivel escolar: el 16,1% del corpus en razonamiento y matematicas permite usarlo en generacion de problemas resueltos y verificacion de ejercicios.
- Despliegue self-hosted con coste contenido: al ser un MoE con 5,4B parametros activos y licencia Apache-2.0, encaja en entornos donde se quiere un modelo de 26B de calidad con inferencia mas barata que un denso equivalente y sin restricciones comerciales.
- Traduccion y adaptacion EN-PT-BR: el soporte bilingue pt/en permite tareas de traduccion y localizacion de contenido tecnico.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, en `mode=instruct` y con splits completos:

| Modelo | Parametros (activos) | ENEM (1.432) | BLUEX (812) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---|---:|---:|---:|---:|---:|
| Carangas-4B | 4,2B denso | 76,68% | 67,00% | 48,60% | 76,83% (126/164) | 67,28% |
| Carangas-26B | 26,4B Looped MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| maritaca-ai/S5-nano (ref 4B) | 4,2B denso | 79,50% | 69,50% | 45,80% | 65,80% (108/164) | 65,15% |
| Polygl0t/Tucano3-4B-Instruct (ref 4B) | 4B denso | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |
| Carangas-0.8B | 0,75B denso | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B (base <1B) | 0,75B denso | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Polygl0t/Tucano3-0.5B-Instruct (ref <1B) | 0,5B denso | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU estandar, GSM8K, BBH o evaluaciones de contexto largo) en la informacion disponible. Los numeros provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa: el repositorio ocupa 52,8 GB en safetensors, lo que corresponde aproximadamente a pesos en BF16/FP16 (26,4B x 2 bytes). Se necesitarian del orden de 55-60 GB de VRAM para cargar los pesos completos mas la cache KV, sin contar overhead.
- En cuantizacion de 8 bits: aproximadamente 27-30 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 14-16 GB de VRAM, aunque la model card no confirma que existan pesos GGUF o AWQ publicados para este modelo.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para precision nativa; A100 40GB o L40S 48GB para 8 bits; RTX 4090 (24 GB) o RTX 3090 (24 GB) solo en cuantizacion de 4 bits, con margen ajustado.
- Cabe en GPU de consumo: previsiblemente si, en 4 bits, en tarjetas de 24 GB como RTX 4090 o RTX 3090, siempre que se generen o consigan pesos cuantizados.
- Opciones de despliegue: vLLM y TGI para servidores con GPU; llama.cpp u Ollama si se dispone de GGUF (no confirmado). El pipeline no esta declarado en el Hub.
- Latencia y throughput estimados: no disponible. Al ser un MoE con 5,4B activos, el coste por token deberia acercarse al de un modelo denso de ~5-6B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (media de los 4 benchmarks del autor) | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-26B | 26,4B Looped MoE (5,4B act) | no disponible | Apache-2.0 | 66,47% | Hub, 0 descargas |
| Carangas-4B | 4,2B denso | no disponible | Apache-2.0 | 67,28% | Hub |
| maritaca-ai/S5-nano | 4,2B denso | no disponible | no disponible | 65,15% | referencia citada por el autor |
| Polygl0t/Tucano3-4B-Instruct | 4B denso | no disponible | no disponible | 54,72% | referencia citada por el autor |
| Qwen/Qwen3.5-0.8B | 0,75B denso | no disponible | no disponible | 34,14% | referencia citada por el autor |

La comparativa directa con modelos de tamano similar (MoE de ~25-30B) no esta disponible en la informacion proporcionada. Cabe senalar que, segun los propios datos del autor, el modelo denso Carangas-4B obtiene una media superior (67,28% frente a 66,47%), aunque el 26B gana en MMLU-Pro (55,00% frente a 48,60%) y en HumanEval (78,05% frente a 76,83%).

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos. El ajuste esta fuertemente orientado a portugues de Brasil y cultura brasilena (41,5% del corpus), lo que puede introducir sesgo de dominio y degradar el rendimiento en portugues europeo o en otros idiomas distintos de pt/en.
- Riesgo de alucinacion: no hay evaluaciones independientes de factualidad. Los benchmarks reportados son de opcion multiple y codigo, no de generacion abierta con verificacion de hechos.
- Contexto: la longitud de contexto no esta publicada, lo que impide garantizar ventanas largas en produccion.
- Idiomas: solo se declaran pt y en; no hay evidencia de soporte para castellano u otras lenguas.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y clausulas estandar. No obstante, el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia que conviene verificar antes de uso comercial.
- Madurez: el modelo se presenta como experimental, con 0 descargas y 0 likes en el Hub, pipeline no declarado y creado y actualizado el mismo dia. No hay evidencia de uso en produccion.
- Benchmarks autodeclarados: todos los resultados proceden de la model card del autor, sin verificacion independiente, y la comparativa incluye modelos de referencia de distinto tamano (0,5B a 4,2B) que no son equivalentes al 26B.
- Bucles y repeticiones: aunque la model card afirma 0 bucles vacios en HumanEval tras Anti-Loop RLVR, no hay datos sobre este comportamiento en otros dominios (conversacion, resumen, matematicas).
- Cuantizaciones: no se confirma la disponibilidad de pesos GGUF, AWQ o GPTQ, lo que puede limitar el despliegue en hardware de consumo.
- Formato de prompt y modo instruct: la model card menciona `mode=instruct`, pero no se documenta la plantilla de chat ni los tokens especiales, lo que dificulta la integracion correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano Carangas-4B: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Modelo hermano Carangas-0.8B: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Referencia maritaca-ai/S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Referencia Polygl0t/Tucano3-4B-Instruct: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct
- Referencia Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
