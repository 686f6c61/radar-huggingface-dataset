# InfronAI/Qwen2.5-7B-Instruct-Code

## Resumen

InfronAI/Qwen2.5-7B-Instruct-Code es un ajuste fino (fine-tuning) de Qwen/Qwen2.5-7B-Instruct, publicado por InfronAI, especializado en generacion y resolucion de problemas de codigo mediante un pipeline de aprendizaje por refuerzo verificado con ejecucion (RLVR). El modelo parte del checkpoint base de 7.615.616.512 parametros de Qwen y aplica una combinacion de auto-distilacion on-policy (RFT), DAPO/Dr. GRPO con recompensa jerarquica basada en pruebas unitarias y consolidacion final con control adaptativo de KL.

Su relevancia reside en que, segun la model card, mejora la tasa de acierto pass@1 en codigo del 16,0% al 22,0% empleando solamente 720 ejemplos generados por el sistema CAPS (648 problemas de entrenamiento del split TACO), y a la vez reporta mejoras en otros dominios evaluados por CAPS (matematicas, finanzas, medicina, derecho). El checkpoint se distribuye como pesos BF16 fusionados en formato safetensors, sin adaptador LoRA, y reutiliza la plantilla de chat original de Qwen2.5-7B-Instruct.

El modelo es relevante ahora porque documenta un flujo reproducible de RLVR sobre un modelo de 7B denso con datos de entrenamiento extremadamente reducidos y verificacion en sandbox, un enfoque que se ha convertido en referencia para especializacion barata de modelos abiertos de codigo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (arquitectura Qwen2, no MoE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se publican pesos BF16 completos; cuantizaciones GGUF/INT8 no indicadas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 339 tensores, 15,2 GB en el repo) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del checkpoint base Qwen/Qwen2.5-7B-Instruct: transformer decoder-only denso de 7.615.616.512 parametros. El ajuste se realizo con un pipeline de tres fases documentado en la model card: primero, un calentamiento de auto-distilacion on-policy (RFT) con K=32 rollouts por problema sobre 648 problemas del split TACO (20.736 rollouts, T=0,85, top_p=0,95, top_k=50), evaluados en sandbox Python 3.12 (taco-py312-v2) y filtrando hasta 3 soluciones AST-distintas con 100% de acierto por problema (455 trayectorias, 107.561 tokens). Esta fase uso LoRA de rango r=32, alpha=64, dropout 0,0, sobre todas las lineas (80,7M parametros, 1,05%), batch=16 y lr=3e-5 con coseno uniforme por token.

La segunda fase aplico DAPO / Dr. GRPO RLVR con KL exacta anclada al modelo base original (KL_BETA=0,015, estimador Schulman k3), G=16 rollouts online por prompt, SUPER_BATCH=32 (512 rollouts por paso), FlashAttention-2 con micro_batch por longitud, Clip-Higher [0,80, 1,28] y una recompensa jerarquica de ejecucion (de 0,00 a 1,00 segun pruebas superadas), con un banco de replay de soluciones verificadas on-policy. La tercera fase (polish-2, el checkpoint publicado) consolido con clipping simetrico PPO [0,80, 1,20], un controlador adaptativo de KL (kl_beta inicial 0,030, multiplicador 1,35x si kl>0,025 o entropia>0,26; relajacion 0,90x si kl<0,014 y entropia<0,20; fusible si entropia>0,45) y un LR bajo de 2,0e-5 a 2,0e-6 con coseno. El LoRA final (r=32, alpha=64) se fusiono en los pesos BF16 base.

Otros datos de entrenamiento: los splits Dev-72 (9 fuentes, 72 problemas) y TACO100-medium-v1 (100 problemas, 12.114 casos de prueba) se mantuvieron disjuntos y de solo lectura; el banco de replay crecio de 194 a 318/648 problemas resueltos en polish-2 y a 325/648 (50,15%) en polish-4.

## Capacidades

- Generacion de texto en ingles y chino con conversacion multi-turno (pipeline text-generation, plantilla de chat de Qwen2.5-7B-Instruct).
- Resolucion de problemas de programacion en Python mediante codigo de un solo bloque, con comportamiento orientado a pasar pruebas unitarias verificadas en sandbox.
- Razonamiento y generacion de codigo con pasos intermedios; la model card reporta ganancias en matematicas (+11,7 pp) y otras areas, aunque el checkpoint publicado es la variante de codigo.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct lo incorpora, pero esta ficha no lo confirma como capacidad verificada de este checkpoint).
- Capacidades de agente multi-paso: no documentadas en la informacion disponible.
- Modo de razonamiento o etiquetas think: no documentado en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Complecion y generacion de funciones Python: el modelo produce soluciones de un bloque de codigo como las del prompt de entrenamiento TACO (alineado a "cleaned_user" con un unico bloque de codigo), lo que lo hace adecuado para generacion asistida en editores y notebooks con prompts cortos y bien delimitados.
- Resolucion automatizada de problemas competitivos: entrenado sobre TACO con recompensa binaria por pruebas, es la aplicacion mas directa y la que la model card evalua (pass@1 de 22,0% en el benchmark Code de CAPS).
- Especializacion por destilacion de datos: el pipeline descrito puede replicarse para generar datos de entrenamiento verificados y aplicar RLVR sobre otros dominios, como demuestran los resultados reportados en CAPS para finanzas (+25 pp) y medicina (+33 pp).
- Educacion y apoyo a estudiantes de programacion: puede explicar o reescribir soluciones en ingles o chino con la plantilla de chat original de Qwen2.5-7B-Instruct, sin necesidad de cargar un adaptador LoRA.
- Integracion ligera en servicios de inferencia: al ser un checkpoint de 7,6B parametros en BF16 con licencia Apache 2.0 y tags de endpoints_compatible, se puede desplegar como sustituto directo del modelo base en infraestructura ya configurada para Qwen2.5-7B-Instruct.
- Evaluacion de pipelines RLVR y baselines de investigacion: los checkpoints intermedios (rft-2, dapo-1, polish-2, polish-4) y las metricas por etapa (Dev-72, TACO100-medium-v1) lo convierten en un caso de estudio util para comparar SFT off-policy frente a RL on-policy en modelos de 7B.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1, benchmark CAPS):

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (este modelo) | Mejora |
|---|---:|---:|---:|
| Matematicas | 62,8% | 74,4% | +11,7 pp |
| Codigo | 16,0% | 22,0% | +6,0 pp |
| Finanzas | 10,0% | 35,0% | +25,0 pp |
| Medicina | 28,0% | 61,0% | +33,0 pp |
| Derecho | 72,0% | 84,0% | +12,0 pp |

Metricas internas de entrenamiento y validacion documentadas:

| Etapa | Metrica | Valor |
|---|---|---:|
| Base Qwen2.5-7B-Instruct | TACO100-medium-v1 | 16/100 |
| Base Qwen2.5-7B-Instruct | Dev-72 (greedy) | 5/72 |
| Base Qwen2.5-7B-Instruct | Dev-72 (T=0,7) | 34,78% |
| RFT (rft-2) | Dev-72 (T=0,7) | 39,67% |
| RFT (rft-2) | Dev-72 (greedy) | 7/72 |
| DAPO (dapo-1) | TACO100-medium-v1 | 19/100 (35,44) |
| DAPO (dapo-1) | Dev-72 | 11/72 (40,59%) |
| CAPS Code (polish-2) | Codigo | 22,0% |

Se mencionan diez iteraciones previas de SFT off-policy (V1-V9) en las que el modelo de base degradaba de 16/100 a 3-7/100 en TACO100-medium-v1 y de 8/72 a 1-5/72 en Dev-72. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos (7,615.616.512 parametros en 15,2 GB de safetensors), mas KV cache; se necesita una GPU de 24 GB o superior para caber sin comprimir.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para produccion; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 si el contexto es moderado, y una RTX 3090 (24 GB) ofrece margen menor.
- Consumer GPU: cabe en GPUs de 24 GB en BF16; con cuantizacion de 8 bits o 4 bits cabria en GPUs de 16 GB o 12 GB, aunque la informacion proporcionada no publica checkpoints cuantizados.
- Opciones de despliegue: Transformers (libreria indicada), text-generation-inference (tag de TGI) y endpoints compatibles con la API de Hugging Face; la model card no menciona vLLM, llama.cpp ni Ollama, aunque no hay obstaculo conocido para convertirlo a GGUF por ser una arquitectura Qwen2 estandar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo (CAPS) | Licencia | Notas |
|---|---|---:|---:|---|---|
| InfronAI/Qwen2.5-7B-Instruct-Code | 7,6B denso | No disponible | 22,0% pass@1 | Apache 2.0 | Checkpoint de esta ficha |
| Qwen/Qwen2.5-7B-Instruct | 7,6B denso | No disponible en esta ficha | 16,0% pass@1 | Apache 2.0 | Modelo base; mismo formato BF16 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de referencias en la informacion proporcionada |

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se realizo sobre 648 problemas de TACO en Python; no hay evidencia en la informacion disponible de que generalice a otros lenguajes u otros estilos de prompt.
- Formato de salida: el entrenamiento uso prompts "cleaned_user" alineados a un unico bloque de codigo; las respuestas con texto extra reciben recompensa reducida (0,95 en lugar de 1,00), lo que puede limitar la verbosidad explicativa.
- Fragilidad frente a SFT off-policy: la propia model card documenta que 10 iteraciones de SFT degradaron el rendimiento de codigo de 16/100 a 3-7/100; cualquier nuevo ajuste fino debe validarse con pruebas de ejecucion.
- Tamano de datos: con 648 problemas de entrenamiento y un maximo de 325/648 resueltos por el modelo, el techo medido es bajo en terminos absolutos (22,0% pass@1); un 78% de los problemas de evaluacion no se resuelven.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de sesgo ni de alucinacion en la informacion proporcionada; como modelo de 7B entrenado en ingles y chino, el soporte de otros idiomas no esta garantizado.
- Idiomas: solo en y zh; no se documenta el rendimiento en castellano.
- Licencia: Apache 2.0, que permite uso comercial, pero el usuario debe asumir la responsabilidad de evaluar el modelo en su dominio; no se detallan restricciones adicionales.
- Reproducibilidad: el checkpoint corresponde a una etapa concreta (polish-2) de un pipeline experimental; las metricas reportadas provenientes de la model card pueden no reflejar el comportamiento en entornos reales sin sandbox ni verificacion.
- Bajo compromiso de la comunidad: el repositorio tiene 0 descargas y 1 me gusta en el momento de la consulta, lo que sugiere escasa validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de rendimiento (relativa al repositorio): ./figure_pass_at_1.png
- Figura vectorial (relativa al repositorio): ./figure_pass_at_1.pdf
