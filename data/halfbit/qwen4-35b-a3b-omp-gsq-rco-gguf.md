# halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF

## Resumen

halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF es una compilacion GGUF cuantizada del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales, 3B activos) a la que se ha fusionado la LoRA omp-v3 de wolfiesch, orientada a agentes de programacion. La publica el usuario halfbit sobre la base GSQ-RCO de ISTA-DASLab, e incorpora una tabla n-gram externa (parte 2 del repo) necesaria para la decodificacion especulativa con la capa MTP (multi-token prediction) integrada en el propio modelo.

El objetivo es reducir la verbosidad de las respuestas en tareas de codigo: segun la model card, escribe entre un 17 % y un 36 % menos de tokens por respuesta, lo que se traduce en respuestas entre un 13 % y un 41 % mas rapidas, manteniendo tasas de acierto dentro del ruido estadistico en HumanEval+ y MBPP+. La contrapartida es una menor cobertura de casos limite en especificaciones estrictas con tests ocultos.

Es relevante porque demuestra un patron practico: fusionar una LoRA de comportamiento (verbosidad controlada) directamente en los pesos cuantizados, de modo que la mejora se aplica incluso en aplicaciones que no soportan LoRA en tiempo de inferencia, y combinarla con decodificacion especulativa MTP para acelerar agentes de codigo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con capa MTP integrada para decodificacion especulativa |
| Parametros totales | 35B (denominacion del modelo) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 65 536 tokens en el ejemplo de llama-server; 128K con Splash (`--max-context 128K`) |
| Tipos de cuantizacion | IQ3_XXS (pesos principales, 16,09 GB); tabla n-gram en BF16 (40,96 GB) o Q8_0 (21,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos partes: pesos + tabla n-gram) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, en la variante GSQ-RCO de ISTA-DASLab, que combina cuantizacion IQ3_XXS con una tabla n-gram compartida entre todas las compilaciones GSQ-RCO para la decodificacion especulativa. Sobre esos pesos se ha fusionado la LoRA omp-v3 de wolfiesch, entrenada para reducir la longitud de las respuestas en tareas de codigo (comportamiento de agente de programacion conciso).

El resultado se distribuye en dos ficheros: los pesos cuantizados (parte 1, en este repo) y la tabla n-gram (parte 2, en el repo de ISTA-DASLab). La inferencia recomendada usa llama.cpp con soporte para Qwen4 (PR #33626), `-ngl 99`, `-fa on`, `--jinja`, contexto de 65 536 y decodificacion especulativa `--spec-type draft-mtp --spec-draft-n-max 3`, aprovechando la capa MTP del propio modelo como drafter. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y codigo en el marco de agentes de programacion (pipeline `text-generation`).
- Respuestas mas concisas: 17-36 % menos tokens por respuesta que la compilacion base.
- Mayor velocidad efectiva: 13-41 % menos tiempo por respuesta, sin cambio en tokens por segundo.
- Decodificacion especulativa MTP integrada (drafter interno, hasta 3 tokens de borrador).
- Compatibilidad con API OpenAI (`/v1`) via llama-server, Splash o LM Studio.
- Capacidad de fusion de LoRA en pesos: funciona en aplicaciones que no aplican LoRA en tiempo de ejecucion.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo genera parches y respuestas mas cortas (17-36 % menos tokens), lo que reduce el coste por tarea y el tiempo de espera en bucles de agente multi-paso.
- Autocompletado y generacion en IDE: con decodificacion especulativa MTP y contexto de 65 536 tokens, encaja en asistentes que necesitan latencia baja sobre ficheros grandes.
- Pipelines de CI/CD con tests: util para generar correcciones iterativas donde la velocidad importa; conviene reservar el build base para tareas con especificaciones estrictas.
- Servidores locales en hardware de consumo: el fichero IQ3_XXS de 16,09 GB permite ejecucion local con llama.cpp y API compatible con OpenAI.
- Prototipado de agentes con tool calling: al exponer `/v1`, se integra con cualquier cliente compatible con OpenAI (frameworks de agentes, orquestadores).
- Evaluacion comparativa de tecnicas de fusion LoRA: sirve como referencia para medir el efecto de fusionar una LoRA de comportamiento en pesos cuantizados frente a aplicarla en tiempo de inferencia.
- Despliegue en aplicaciones sin soporte de LoRA: al estar la LoRA en los pesos, LM Studio y apps similares se benefician del comportamiento sin configuracion adicional.

## Benchmarks y rendimiento

| Build | HumanEval+ | MBPP+ | Tareas estrictas | Segundos/respuesta (HE+ / MBPP+) |
|---|---|---|---|---|
| Base IQ3_XXS (ISTA-DASLab, 15,54 GB) | 86,6 % | 72,0 % | 83,3 % (80/96) | 5,8 / 6,4 |
| omp (este repo, 16,09 GB) | 91,5 % | 69,3 % | 71,9 % (69/96) | 3,4 / 5,6 |
| abliterated + omp (halfbit, 16,09 GB) | 88,4 % | 70,1 % | 76,0 % | 4,1 / 5,2 |

Diferencias pareadas frente a la base: HumanEval+ +4,9 ± 2,6 puntos; MBPP+ −2,6 ± 1,8; tareas estrictas −11,5 ± 5,5 puntos. Tiempo por respuesta: −41 % en HumanEval+, −13 % en MBPP+ y −31 % en tareas estrictas.

Metricas de distancia respecto a la base: KLD 0,051 en WikiText-2 y 0,075 en el codigo fuente de llama.cpp (24 × 512 tokens); mismo token top en el 91,3 % y 93,6 % de los casos; perplejidad 0,94× y 0,92× de la base.

## Requisitos de hardware

- VRAM/RAM: los pesos IQ3_XXS ocupan 16,09 GB; la tabla n-gram BF16 anade 40,96 GB (o 21,76 GB en Q8_0). En total, aproximadamente 57 GB con la tabla BF16 y los pesos.
- GPU recomendadas: no disponible de forma explicita; por tamano, una GPU de 24 GB (RTX 4090, A10G) puede alojar los pesos, pero la tabla n-gram exige memoria adicional o descarga desde disco.
- Cabe en GPU de consumo: si, los pesos en IQ3_XXS caben en GPUs de 24 GB; el conjunto completo con tabla BF16 no cabe en consumer.
- Despliegue: llama.cpp (con soporte Qwen4, PR #33626), llama-server con `--spec-type draft-mtp`, Splash (`splash serve --max-context 128K`), LM Studio y apps compatibles con GGUF; opcion `--ple` para pasar la tabla n-gram directamente.
- Latencia/throughput: sin cambio en tokens por segundo; la mejora viene de respuestas mas cortas (3,4 s frente a 5,8 s por respuesta en HumanEval+).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (omp) | 35B totales / 3B activos | 65K-128K | 91,5 % | 69,3 % | apache-2.0 | GGUF, 16,09 GB |
| Base IQ3_XXS (ISTA-DASLab) | 35B / 3B | no disponible | 86,6 % | 72,0 % | apache-2.0 | GGUF, 15,54 GB |
| abliterated + omp (halfbit) | 35B / 3B | no disponible | 88,4 % | 70,1 % | apache-2.0 | GGUF, 16,09 GB |

No se dispone de comparacion con otros modelos de la misma categoria fuera de las variantes del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- Menor conformidad con especificaciones estrictas: 69/96 frente a 80/96 en tests ocultos; los fallos se concentran en glob matching, rutas JSON, calculadora y parseo de duraciones.
- Requiere dos ficheros: los pesos y la tabla n-gram; sin la segunda parte el modelo no funciona como se describe.
- La tabla n-gram BF16 anade 40,96 GB de disco; la Q8_0 (21,76 GB) no fue probada por el autor.
- Requiere una build de llama.cpp con soporte Qwen4; versiones sin ese soporte no cargaran el modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican los sesgos del modelo base.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base y de la LoRA fusionada.
- El corpus de codigo usado para medir KLD puede solaparse con repos publicos del entrenamiento de la LoRA, lo que infla la similitud reportada.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes): sin validacion externa de la comunidad.

## Enlaces

- [Hugging Face: halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF](https://huggingface.co/halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF)
- [Modelo base: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [LoRA: wolfiesch/Qwen4-35B-A3B-omp-v3-lora](https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora)
- [Variante abliterated: halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF](https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF)
- [PR de soporte Qwen4 en llama.cpp (#33626)](https://github.com/ggml-org/llama.cpp/pull/33626)
- Paper referenciado en tags: arxiv:2604.18556 (no disponible el titulo)
- Paper referenciado en tags: arxiv:2605.00649 (no disponible el titulo)
