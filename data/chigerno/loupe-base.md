# chigerno/loupe-base

## Resumen

Loupe base es un modelo de lenguaje de 1.010 millones de parametros (1,51 mil millones en el repositorio, con el bucle desenrollado) desarrollado por el equipo ChiGerNo (Tian Xia, Nils Görtler y Jannik Rombach) en el marco del curso IN5640 Developing LLMs de la Universidad de Oslo. Se trata de un Transformer con bucles (looped Transformer) preentrenado desde cero sobre 135.000 millones de tokens de texto web en ingles, y constituye la base del asistente de documentos privados chigerno/loupe, que funciona sin conexion en un portatil.

La innovacion principal es la arquitectura con bucles: almacena 18 capas pero ejecuta 28 (las 4 primeras una vez, las 10 siguientes dos veces y las 4 ultimas una vez). Esto reduce el numero de parametros en un tercio (1.010 millones frente a 1.510 millones del modelo denso equivalente) manteniendo el mismo coste computacional por token. En las ablaciones realizadas por los autores a tres escalas, la brecha de perdida frente al modelo denso se reduce de 0,025 (escala S) a 0,001 (escala L).

El modelo es relevante por dos motivos: demuestra que el bucle de capas es una tecnica viable para reducir parametros sin penalizacion significativa de rendimiento, y ofrece un punto de partida abierto (licencia Apache-2.0) para experimentacion en entornos academicos con recursos limitados. Es un modelo base: continua texto y no sigue instrucciones, solo en ingles y sin ajuste de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped Transformer); 18 capas almacenadas, 28 ejecutadas |
| Parametros totales | 1.510.073.344 (repositorio, bucle desenrollado); 1,01B en el modelo con bucle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | bf16 en el repositorio; no se documentan otras cuantizaciones para este modelo base (existe GGUF para el modelo ajustado chigerno/loupe-GGUF) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Loupe base es un Transformer con bucles: la red almacena 18 capas y ejecuta 28 pasadas. Las 4 primeras capas se ejecutan una vez, las 10 siguientes se ejecutan dos veces y las 4 ultimas una vez. En el repositorio, el bucle se ha desenrollado a un modelo Qwen3 estandar de 28 capas en bf16 con contexto de 8.192 tokens, de modo que puede cargarse con transformers 5. El tokenizador es un BPE a nivel de byte propio con 49.152 entradas.

El preentrenamiento se realizo con Megatron-LM sobre 135.000 millones de tokens, empleando 16 GPU GH200 durante aproximadamente 1.170 horas de GPU. La tasa de aprendizaje fue constante con un cooldown durante el ultimo 20% del entrenamiento. Los datos proceden de FineWeb-Edu y DCLM en proporcion 60/40, y durante el cooldown se anaden texto web de alta calidad y FineMath-4+. La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones, coherente con su naturaleza de modelo base.

## Capacidades

- Generacion de texto en ingles: continuacion de texto libre, sin capacidad de seguir instrucciones.
- Razonamiento basico y conocimiento general, con rendimiento inferior a modelos como Qwen3 y SmolLM2 en conocimiento y matematicas segun la propia model card.
- Capacidad de bucle de capas que reduce parametros manteniendo el coste computacional por token.
- Contexto de 8.192 tokens, adecuado para documentos de longitud media.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (requiere ajuste posterior).
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion academica sobre arquitecturas con bucles: Loupe base sirve como referencia reproducible para estudiar el compromiso entre parametros almacenados y capas ejecutadas, con pesos, tokenizador y datos documentados.
- Base para ajuste fino supervisado en dominios concretos: al ser un modelo base Apache-2.0 de 1B, puede ajustarse con datasets propios en una sola GPU para tareas de generacion de texto especializada.
- Asistente de documentos privados sin conexion: es la base de chigerno/loupe, que procesa documentos localmente en un portatil; el contexto de 8.192 tokens permite manejar fragmentos de documentos de longitud media.
- Generacion de texto y continuacion en ingles para prototipos: util en pipelines de generacion de contenido donde no se requiera seguimiento de instrucciones.
- Experimentacion con decodificacion y evaluacion: su tamano permite ejecutar barridos de hiperparametros y evaluaciones completas en hardware modesto.
- Educacion y docencia: ejemplo completo de preentrenamiento desde cero (tokenizador propio, Megatron-LM, ablaciones a tres escalas) para cursos de LLMs.
- Destilacion o inicializacion de modelos mayores: su arquitectura con bucles puede servir como punto de partida para estudiar tecnicas de eficiencia en parametros.

## Benchmarks y rendimiento

La model card reporta que Loupe base supera a Pythia-1.4B (con aproximadamente el doble de computo) en todos los benchmarks excepto LAMBADA, y que queda por detras de Qwen3 y SmolLM2, especialmente en conocimiento y matematicas. Los unicos valores numericos publicados son los siguientes:

| Benchmark | Loupe base | Pythia-1.4B |
|---|---|---|
| ARC-Challenge | 42% | 28% |
| HellaSwag | 64% | 52% |
| LAMBADA | inferior a Pythia-1.4B | superior |

No se han publicado en la informacion disponible resultados numericos para MMLU, HumanEval, GSM8K ni otros benchmarks, ni comparaciones cifradas con Qwen3 o SmolLM2.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3 GB para los pesos (1,51B parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contexto completo de 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el preentrenamiento uso 16 GH200, pero la inferencia es viable en hardware mucho menor.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras.
- Opciones de despliegue: transformers 5 (requisito indicado en la model card), text-generation-inference (tag endpoints_compatible) y llama.cpp/Ollama mediante conversion a GGUF, aunque no se distribuye GGUF oficial para este modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Loupe base | 1,01B (1,51B desenrollado) | 8.192 | Apache-2.0 | Transformer con bucles; solo ingles; base sin ajuste |
| Pythia-1.4B | 1,4B | 2.048 | Apache-2.0 | Modelo denso de EleutherAI; Loupe lo supera en ARC-Challenge y HellaSwag |
| Qwen3 (variante ~1B) | no disponible | no disponible | no disponible | Segun la model card, Loupe queda por detras, sobre todo en conocimiento y matematicas |
| SmolLM2 (variante ~1B) | no disponible | no disponible | no disponible | Segun la model card, Loupe queda por detras |

Los datos de contexto, licencia y parametros de Qwen3 y SmolLM2 no se detallan en la informacion proporcionada; la comparacion se limita a la afirmacion cualitativa de la model card.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene dialogos; para uso conversacional requiere ajuste posterior (como el modelo chigerno/loupe).
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Sin ajuste de seguridad: no se ha aplicado RLHF ni filtros de contenido; puede generar texto sesgado, ofensivo o inseguro.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede producir afirmaciones factualmente incorrectas, especialmente en conocimiento y matematicas, donde queda por detras de Qwen3 y SmolLM2.
- Contexto limitado a 8.192 tokens: no apto para documentos o conversaciones muy largas sin estrategias de troceado.
- Rendimiento inferior a modelos contemporaneos del mismo tamano en conocimiento y matematicas, segun la propia model card.
- Licencia Apache-2.0 permisiva para uso comercial, pero los datos de entrenamiento tienen licencias ODC-By 1.0 (FineWeb-Edu, FineMath) y CC-BY-4.0 (DCLM), lo que conviene revisar antes de un despliegue comercial.
- Requiere transformers 5 para cargar el modelo segun la model card.
- El repositorio de codigo y evaluaciones apunta a un dominio institucional (github.uio.no), lo que puede limitar el acceso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chigerno/loupe-base
- Modelo asistente ajustado: https://huggingface.co/chigerno/loupe
- Version GGUF del asistente: https://huggingface.co/chigerno/loupe-GGUF
- Codigo, informe y evaluaciones: https://github.uio.no/ChiGerNo/ChiGerNoLLM
