# AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF del checkpoint BF16 AtomicChat/Qwen4-35B-A3B-Uncensored-BF16, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35B de parametros nominales y 3B activos por token. AtomicChat publica estas versiones orientadas a ejecucion local con llama.cpp, incorporando dos variantes experimentales de asignacion de bits: RCO (layout control) y GSQ (redondeo selectivo de filas de la capa de salida). El objetivo es reducir el tamano del archivo manteniendo la calidad respecto a la cuantizacion estandar.

La ficha se centra en la variante IQ3_S compacta de 28,13 GB, que segun la model card ahorra 2,95 GB frente a la cuantizacion stock equivalente (31,09 GB) y obtiene 145/200 en el subconjunto MMLU del autor, frente a 142/200 de la version stock. El modelo deriva de Qwen4 y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual reside en la tecnica de cuantizacion: los autores comparan sistematicamente RCO y GSQ con metricas de divergencia KL y acuerdo top-1 sobre ventanas de texto reservadas, y publican los JSON de medicion. Es un caso practico de evaluacion de cuantizacion para modelos MoE de gran tamano en hardware de una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repo |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); 35B nominales en el nombre del modelo |
| Parametros activos | 3B (denominacion A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (variantes RCO y GSQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parametros nominales y 3B activos por token, segun la nomenclatura A3B. El checkpoint subyacente es AtomicChat/Qwen4-35B-A3B-Uncensored-BF16, un ajuste "uncensored" de Qwen4-35B-A3B, del que no se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

La innovacion tecnica de este repositorio es la cuantizacion. Se parte del checkpoint BF16 fusionado y se aplica la asignacion ISTA IQ3_S mediante llama.cpp. La variante RCO modifica donde se concentran los bits (layout control) y la variante GSQ aplica redondeo selectivo sobre 3.317 filas de la capa de salida. La model card reporta que GSQ incrementa ligeramente la divergencia KL en todos los pares medidos y que el mayor cambio observado en acuerdo top-1 es de aproximadamente 0,03 puntos porcentuales, por lo que el efecto practico es marginal. Las mediciones se realizaron en una A100 sobre 21 ventanas de texto reservadas, salvo IQ3_S, medida en una H100.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, segun el uso previsto de la familia Qwen4.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Decodificacion especulativa mediante MTP (multi-token prediction), con ganancias de velocidad reportadas (por ejemplo, 130,1 a 136,4 tokens/s en IQ3_S RCO con MTP activado).
- Variante "uncensored": el ajuste elimina parte de las restricciones de rechazo del modelo base, con las implicaciones eticas que ello conlleva.

## Casos de uso

- Despliegue local en una sola GPU: la variante IQ3_S de 28,13 GB cabe en GPUs de 32 GB o superiores (A100 40 GB, RTX 5090 si dispone de 32 GB) y permite servir el modelo con llama.cpp sin infraestructura multi-GPU.
- Evaluacion de tecnicas de cuantizacion: los JSON de medicion (KLD, top-1, MMLU por asignatura) sirven para reproducir y comparar estrategias RCO frente a GSQ en modelos MoE.
- Prototipado de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en local, util para entornos con requisitos de privacidad donde no se permite enviar datos a la nube.
- Generacion de texto creativo sin filtros: la variante uncensored es adecuada para escritura de ficcion o guiones donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad editorial.
- Investigacion sobre alineacion y censura: comparar el comportamiento del checkpoint uncensored frente al Qwen4 original permite estudiar el efecto del ajuste en las respuestas.
- Integracion en herramientas de escritorio: el ecosistema Atomic Chat y llama.cpp permite embeber el GGUF en aplicaciones de escritorio o CLI con requisitos de memoria moderados.
- Fine-tuning posterior sobre GGUF: no recomendado directamente; para reentrenar conviene partir del BF16 base.

## Benchmarks y rendimiento

Resultados publicados por el autor. MMLU sobre subconjunto propio; KLD y top-1 sobre ventanas de texto reservadas.

| Metrica | IQ1_S | IQ2_S | Q2_K_XL | IQ3_XXS | IQ3_S |
|---|---:|---:|---:|---:|---:|
| Top-1 RCO (%) | 64,664 | 78,607 | 80,575 | 82,460 | 83,97 |
| Top-1 GSQ (%) | 64,652 | 78,591 | 80,576 | 82,476 | 83,94 |
| KLD RCO | 0,94056 | 0,36221 | 0,29754 | 0,24115 | 0,20649 |
| KLD GSQ | 0,94074 | 0,36240 | 0,29766 | 0,24122 | 0,20659 |
| MMLU RCO / 400 | 214 | 278 | 257 | 286 | 289 |
| MMLU GSQ / 400 | 213 | 281 | 257 | 286 | 289 |

Comparativa de builds IQ3_S (H100 PCIe):

| Build | Tamano | MMLU / 200 | MTP off (tok/s) | MTP on (tok/s) |
|---|---:|---:|---:|---:|
| Stock | 31,09 GB | 142 | 123,9 | 126,6 |
| RCO layout | 28,13 GB | 145 | 130,1 | 136,4 |
| GSQ head pilot | 28,13 GB | 145 | 125,8 | 135,1 |

Las tres respuestas correctas adicionales de los builds compactos caen dentro de la incertidumbre de muestreo segun el autor.

## Requisitos de hardware

- VRAM estimada: IQ3_S requiere aproximadamente 28,13 GB de pesos mas overhead de contexto y cache KV; presupuestar 30-32 GB. IQ1_S e IQ2_S reducen el requisito por debajo de 20 GB segun el tamano del archivo.
- GPU recomendadas: A100 40 GB o H100 para las mediciones publicadas; RTX 5090 (32 GB) o RTX 4090 (24 GB, solo con cuantizaciones IQ1/IQ2) para uso consumer.
- Cabe en GPU consumer: si para IQ1_S e IQ2_S; IQ3_S queda al limite en tarjetas de 24 GB y requiere offload parcial a RAM.
- Despliegue: llama.cpp (libreria nativa del repo), con soporte de MTP; Ollama y otros frontends basados en llama.cpp son compatibles de forma generica, aunque no se confirman en la model card.
- Rendimiento: 123,9-136,4 tokens/s de decodificacion en H100 PCIe segun build y MTP; no se publican datos de throughput en lote ni latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (IQ3_S RCO) | 35B nominales / 3B activos | no disponible | 145/200 (subconjunto propio) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Uncensored stock | 35B nominales / 3B activos | no disponible | 142/200 (subconjunto propio) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Uncensored BF16 | 35B nominales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO | 35B nominales / 3B activos | no disponible | no disponible | no disponible | GGUF |

No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- MMLU medido sobre subconjuntos propios de 200 y 400 preguntas; no es comparable directamente con resultados MMLU completos de otros modelos.
- La variante uncensored elimina filtros de rechazo: puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa en produccion.
- GSQ no mejora la calidad respecto a RCO en las metricas publicadas; el incremento de KLD es consistente aunque pequeno.
- No se documentan sesgos, composicion del dataset de entrenamiento ni idiomas soportados.
- Contexto maximo no disponible: no se puede planificar el uso en tareas de contexto largo.
- El repo ocupa 346,3 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- Solo 8 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.
- El tag endpoints_compatible sugiere compatibilidad con endpoints, pero no se detalla en la model card.
- Para uso comercial, verificar la licencia Apache 2.0 del modelo base Qwen4 y las condiciones del ajuste uncensored.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-BF16
- GGUFs stock: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Asignacion ISTA IQ3_S: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- Mediciones A100: benchmarks/uncensored-ladder.json (en el repo)
- Mediciones IQ3_S: benchmarks/metrics.json (en el repo)
- Resultados MMLU por asignatura: benchmarks/mmlu-400.json (en el repo)
- Papers referenciados: arxiv:2604.18556, arxiv:2605.00649
