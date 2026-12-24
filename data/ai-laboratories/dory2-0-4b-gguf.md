# ai-laboratories/Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B GGUF es la distribucion cuantizada en formato GGUF del modelo Dory2.0 4B de NVIDIA (Nemotron Labs), publicada por AI Laboratories. Se trata de un modelo denso hibrido de 4.116.202.816 parametros que combina capas de atencion, capas Gated DeltaProduct y capas MLP, con un mecanismo original de "loops": las 24 capas recurrentes pueden ejecutarse entre 1 y 4 veces por token en tiempo de inferencia, lo que permite ajustar el coste computacional frente a la calidad de respuesta. Recomienda NVIDIA 2 loops como valor por defecto.

El modelo cubre 262.144 tokens de contexto, emplea un vocabulario de 131.072 entradas y trabaja principalmente en ingles y codigo, con razonamiento activado por defecto mediante la plantilla de chat y soporte de tool calling en formato de Qwen3-Coder. La relevancia de esta publicacion esta en que acerca el modelo a inferencia local en llama.cpp y AIGearbox con dos unicas cuantizaciones (Q4_K_M y Q8_0), obtenidas directamente del BF16 oficial de NVIDIA sin matriz de importancia. La licencia OpenMDW 1.1 permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denso hibrido: 23 capas Gated DeltaProduct (3 pasos Householder por token), 6 capas de atencion y 23 capas MLP con ReLU al cuadrado; 52 capas en total |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (2,69 GB) y Q8_0 (4,39 GB); el modelo base BF16 tambien esta disponible en NVIDIA |
| Idiomas soportados | Ingles y codigo |
| Licencia | OpenMDW License Agreement v1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | GGUF; modelo base en BF16 |

Otros datos tecnicos: tamano oculto 3.072, vocabulario de 131.072 tokens, 1 a 4 loops por token configurables en inferencia (2 por defecto).

## Arquitectura y entrenamiento

Dory2.0 4B es un transformer hibrido denso de 52 capas. En cada token se ejecutan las 14 capas de entrada y las 14 capas de salida una sola vez, mientras que las 24 capas recurrentes se repiten entre 1 y 4 veces; el numero de loops se elige en tiempo de inferencia. Del total de 52 capas, 23 son Gated DeltaProduct con 3 pasos Householder por token, 6 son capas de atencion propiamente dichas y 23 son capas MLP con activacion ReLU al cuadrado. El estado recurrente se puede cachear por loop mediante el parametro `dory2.recurrent_kv_cache_mode`, que llama.cpp debe recibir como `per_loop`.

Destaca el mecanismo de loops como herramienta para escalar capacidad de razonamiento sin cambiar los pesos: NVIDIA reporta en AIME25 resultados de 74,8 con 1 loop, 91,4 con 2, 93,2 con 3 y 94,6 con 4, a cambio de mayor latencia. La model card no detalla el corpus de entrenamiento, el volumen de tokens ni si hubo etapas de RLHF o DPO, por lo que esos datos figuran como no disponibles. Las cuantizaciones se generaron con `aigearbox quantize` a partir del BF16 GGUF oficial de NVIDIA y son identicas byte a byte a las que produce `llama-quantize` en el commit `c7a20095` (pull request #32766 de llama.cpp).

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento activado por defecto mediante `enable_thinking` en la plantilla de chat.
- Razonamiento de tipo matematico con calidad escalable segun el numero de loops (referencia AIME25: 74,8 a 1 loop y 94,6 a 4 loops).
- Generacion, explicacion y depuracion de codigo.
- Tool calling y function calling en el formato de Qwen3-Coder.
- Flujos de agente y razonamiento multi-paso apoyados en el modo de pensamiento y en el contexto de 262.144 tokens.
- Capacidad multilingue limitada: la model card declara solo ingles (y codigo), sin listado de otros idiomas.
- Cache recurrente configurable por loop para gestionar memoria en conversaciones largas.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion en local: con Q4_K_M (2,69 GB) el modelo cabe en GPU de consumo y ofrece tool calling en formato Qwen3-Coder, lo que permite integrarlo en editores y CLIs que ya hablan ese protocolo.
- Automatizacion de agentes con contexto largo: los 262.144 tokens permiten mantener repositorios completos o transcripciones extensas en una sola sesion, con el cache recurrente por loop para controlar el consumo de memoria.
- Resolucion de problemas matematicos en pipelines de evaluacion: ajustar los loops de 2 a 4 mejora el resultado en AIME25 (91,4 a 94,6) a cambio de reducir el throughput de 37,7 a 22,9 tokens/s en una RTX 3060 12 GB, una relacion calidad-coste controlable por carga de trabajo.
- Generacion de codigo en produccion con despliegue en llama.cpp: `llama-server` con `--jinja` y `-fa on` expone el modelo como endpoint compatible con clientes de chat, sin necesidad de GPU de datacenter.
- Analisis de documentos tecnicos extensos en ingles: el contexto de 262.144 tokens y las 23 capas Gated DeltaProduct con 3 pasos Householder estan disenados para secuencias largas, adecuado para revisiones de especificaciones y registros de incidentes.
- Entornos con restriccion de conectividad o datos sensibles: la cuantizacion Q4_K_M ocupa 2,69 GB y funciona en AIGearbox o llama.cpp sin salida a red, con licencia OpenMDW 1.1 que habilita uso comercial.
- Comparativas de investigacion sobre modelos con loops: permite reproducir exactamente los resultados de NVIDIA a 1, 2 y 4 loops, util para medir el efecto del numero de iteraciones en tareas de razonamiento.

## Benchmarks y rendimiento

La model card de la cuantizacion solo publica los resultados de AIME25 reportados por NVIDIA para Dory2.0 4B segun el numero de loops:

| Loops | AIME25 |
|---|---|
| 1 | 74,8 |
| 2 | 91,4 |
| 3 | 93,2 |
| 4 | 94,6 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks para esta cuantizacion, ni comparativas con modelos de la misma categoria.

Rendimiento de inferencia medido por el autor en una RTX 3060 12 GB con Q4_K_M, cache KV de 8 bits, lectura de 65.536 tokens completos y escritura de 128 token (AIGearbox):

| Loops | Prompt (tokens/s) | Generacion (tokens/s) | VRAM |
|---|---|---|---|
| 2 | 1.222 | 37,7 | 3,5 GiB |
| 3 | 932 | 28,5 | 4,0 GiB |
| 4 | 753 | 22,9 | 4,4 GiB |

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 3,5 GiB con 2 loops, 4,0 GiB con 3 y 4,4 GiB con 4 (medido en RTX 3060 12 GB con cache KV de 8 bits y lectura de 65.536 tokens).
- VRAM estimada para Q8_0: aproximadamente 4,4 GB solo de pesos mas cache KV; no hay mediciones publicadas de VRAM total para esta variante.
- GPU de consumo: cabe comodamente en RTX 3060 12 GB (medido), y por tamano de pesos y VRAM medida tambien entra en GPUs consumer con 6 a 8 GB para Q4_K_M; no hay datos publicados para modelos concretos distintos de la RTX 3060.
- GPU de datacenter: no disponibles requisitos especificos para A100, H100 o L40S en la informacion proporcionada; el modelo base BF16 de NVIDIA es la referencia para ese tipo de despliegue.
- Opciones de despliegue: llama.cpp (servidor con `--jinja -fa on --override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"`), AIGearbox (comandos `pull`, `licence accept` y `run`) y pesos BF16 GGUF oficiales de NVIDIA. Requiere la rama del pull request #32766 de llama.cpp hasta que se integre.
- Ajuste del coste: los loops se configuran como ajuste de carga (`"loops": 1` a `4`, 2 por defecto); a 1 loop el coste equivale al de un modelo de 4B.
- Throughput de referencia: 37,7 tokens/s a 2 loops y 22,9 tokens/s a 4 loops en RTX 3060 12 GB.

## Comparativa con modelos similares

No se ha publicado en la informacion disponible una comparativa con modelos de la misma categoria (densos de 4B con contexto largo y razonamiento). Los unicos datos comparativos disponibles son internos al propio modelo: el coste a 1 loop equivale al de un modelo de 4B, y la calidad en AIME25 escala de 74,8 a 94,6 al pasar de 1 a 4 loops. Como referencia de exactitud de pesos, las cuantizaciones coinciden byte a byte con las que genera `llama-quantize` sobre el mismo BF16.

## Limitaciones y advertencias

- Cobertura limitada de idiomas: la model card declara solo ingles y codigo; no hay datos sobre calidad en castellano u otros idiomas.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni tasas de alucinacion; como modelo con razonamiento activado por defecto, sus trazas de pensamiento no deben tratarse como verificacion factual.
- Modo de razonamiento activado por defecto (`enable_thinking`): incrementa latencia y consumo de tokens de salida; en entornos de baja latencia conviene desactivarlo si el caso de uso no lo requiere.
- La cuantizacion se ha generado sin matriz de importancia, por lo que puede haber una perdida de calidad mayor que en cuantizaciones con imatrix, especialmente en Q4_K_M; no se publican mediciones de degradacion.
- Compatibilidad de software: requiere la rama del pull request #32766 de llama.cpp (commit `c7a20095`) o AIGearbox; el parametro `dory2.recurrent_kv_cache_mode` debe fijarse a `per_loop`, y sin el la inferencia puede no coincidir token a token con la referencia de NVIDIA.
- Rendimiento dependiente de los loops: los datos de velocidad se han medido con un unico contexto de 65.536 tokens de entrada; el throughput a contextos cercanos a 262.144 tokens no esta reportado.
- Licencia: OpenMDW License Agreement v1.1 permite uso comercial y no comercial, pero conviene revisar el archivo LICENSE y los avisos NOTICE de NVIDIA incluidos en el repositorio para obligaciones de atribucion.
- Repositorio recien creado (24 de diciembre de 2026) sin descargas ni likes registrados: no hay validacion de la comunidad ni incidencias documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-laboratories/Dory2.0-4B-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF BF16 oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- AI Laboratories: https://ailaboratories.ai
- Repositorio AIGearbox: https://github.com/ai-laboratories/aigearbox
- Pull request de llama.cpp: #32766 (commit `c7a20095`)
