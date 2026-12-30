# MaskYuan/Moire-EXL3-80B-122B

## Resumen

Moire-EXL3-80B-122B es un repositorio de modelos cuantizados con EXL3 y orientados al motor ExLlamaV3, publicado por el usuario MaskYuan el 16 de diciembre de 2026 y actualizado el 29 de diciembre del mismo año. Agrupa variantes derivadas de tres modelos base de Qwen: Qwen3-Next-80B-A3B-Instruct, Qwen3-Next-80B-A3B-Thinking y Qwen3.5-122B-A10B, todos ellos arquitecturas de mezcla de expertos (MoE). El repositorio ocupa 121,3 GB y se distribuye bajo licencia Apache 2.0.

La propuesta tecnica consiste en mantener todos los expertos enrutados residentes en una unica GPU mediante codificacion en trellis EXL3, lo que reduce el almacenamiento de los expertos de 154,62 GB en bfloat16 a 19,71 GB en la variante Q80 y a 20,51 GB en Q80T. Las variantes orientadas a contexto largo (Q80 y Q122) combinan caches KV de dos o tres bits con escalado YaRN sobre una ventana base de 262.144 tokens, mientras que las variantes T (Q80T y Q122T) incorporan modo thinking con cache KV de cuatro bits.

Es relevante porque ataca uno de los cuellos de botella practicos del despliegue local de MoE grandes: el coste de memoria de los expertos enrutados y de las caches KV en ventanas de contexto muy extensas. El autor reporta recuperacion de un objetivo concreto a 851.944 tokens de entrada (Q80) y a 1.572.352 tokens (Q122), asi como puntuaciones de 75,92% y 84,11% en las variantes T con limite de salida de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, cuantizada con EXL3 (trellis) para ExLlamaV3 |
| Parametros totales | 80B (Q80, Q80T) y 122B (Q122, Q122T) |
| Parametros activos | 3B en Qwen3-Next-80B-A3B; 10B en Qwen3.5-122B-A10B (segun el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens en las variantes Thinking (Q80T, Q122T); en Q80 y Q122 se parte de la ventana base de 262.144 tokens con escalado YaRN de 3,25x y 6x respectivamente |
| Tipos de cuantizacion | EXL3: 2 bits por peso enrutado en Q80; 4 bits en la primera capa y 3 bits en las tres siguientes en Q122, 2 bits en el resto; 2,5 bits en primeras y ultimas cuatro capas y 2 bits en las 40 centrales en Q80T; 2,5 bits uniformes en Q122T. Caches KV de 2 o 3 bits en Q80/Q122 y de 4 bits en Q80T/Q122T |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codificacion EXL3; Q122T distribuido en seis shards; Q80T requiere un adaptador de salida rank-16 en el directorio `head/` |

## Arquitectura y entrenamiento

Las variantes Q80 y Q80T derivan de Qwen3-Next-80B-A3B (Instruct y Thinking respectivamente), con 512 expertos enrutados por capa de los que cada token utiliza diez, a lo largo de 48 capas. Las variantes Q122 y Q122T derivan de Qwen3.5-122B-A10B. Todas son modelos MoE cuantizados puramente para inferencia: no se describe en la informacion disponible ningun proceso adicional de entrenamiento, destilacion ni ajuste por refuerzo realizado por el autor del repositorio; se trata de una relacion `quantized` explicita respecto a los modelos base.

La innovacion tecnica declarada es el esquema QuantFirefly, que codifica las proyecciones gate, up y down de cada experto con codigos trellis EXL3 antes de la inferencia, de modo que la GPU lee los expertos seleccionados desde su propia memoria cuando cambia la ruta. Con tensores auxiliares, la relacion de compresion frente a BF16 por las mismas matrices se situa entre 6,35x y 7,85x. Las variantes de contexto largo aplican escalado YaRN (3,25x en Q80 y 6x en Q122) sobre ventana base de 262.144 tokens y reducen la cache KV a dos o tres bits; las variantes Thinking usan cache KV de cuatro bits y un adaptador de salida rank-16 (requerido en `head/` para Q80T y ya fusionado en los seis shards de Q122T).

## Capacidades

- Generacion de texto en modo autorregresivo, con perfiles diferenciados: variantes base para contexto largo y variantes T para razonamiento con modo thinking.
- Razonamiento extendido en Q80T y Q122T, con limite de salida probado de 32K tokens.
- Recuperacion de informacion en ventanas muy extensas: 851.944 tokens de entrada (Q80) y 1.572.352 tokens (Q122) en las pruebas de sonda del autor.
- Capacidad multilingue: el material del repositorio esta publicado en ingles y chino, pero no se detalla la cobertura de idiomas del modelo.
- No hay informacion disponible sobre tool calling, function calling, uso como agente, vision o audio.
- Compatible con el motor de inferencia ExLlamaV3 y con el runtime QuantAll del autor.

## Casos de uso

- Analisis de repositorios de codigo completos: con ventanas documentadas de 851.944 y 1.572.352 tokens, el modelo puede ingerir arboles de codigo enteros y responder preguntas sobre simbolos y dependencias sin trocear el contexto.
- Busqueda semantica sobre colecciones documentales enormes: la capacidad de recuperar un objetivo a mas de 1,5 millones de tokens permite pruebas de aguja en pajar sobre normativa o expedientes indexados como un unico prompt.
- Razones y resolucion de incidencias tecnicas con cadena de pensamiento: las variantes Q80T y Q122T, con salida de hasta 32K tokens, encajan en tareas de diagnostico que requieren enumerar hipotesis y verificar pasos.
- Asistentes de codigo en entornos locales con GPU unica: al mantener los 512 expertos enrutados en una sola GPU con 19,71 GB para Q80, es viable servir generacion de codigo sin paralelismo entre nodos.
- Generacion de documentacion tecnica a partir de especificaciones largas: la combinacion de cache KV de bits bajos y YaRN reduce el coste de mantener conversaciones o prompts de cientos de miles de tokens.
- Evaluacion de la propia tecnica de cuantizacion: el repositorio incluye escripts de demo (`release/demo.py`) y puede usarse como base para comparar fidelidad entre perfiles de 2, 2,5 y 4 bits por peso.

## Benchmarks y rendimiento

| Prueba | Modelo | Resultado |
|---|---|---|
| Recuperacion de objetivo en contexto largo | Q80 | Objetivo recuperado a 851.944 tokens de entrada (sobre RTX 4090 con memoria limitada) |
| Recuperacion de objetivo en contexto largo | Q122 | Objetivo recuperado a 1.572.352 tokens de entrada (sobre L40S) |
| Evaluacion tipo Thinking con limite de 32K tokens de salida | Q80T | 75,92% |
| Evaluacion tipo Thinking con limite de 32K tokens de salida | Q122T | 84,11% |
| Tiempo hasta primer token con cache en RAM (Q30S, base Muse-Glimmer-1.5-30B, RTX 5090) | Q30S | 46,25 ms de mediana; 32,851 s al reprocesar la entrada en 16 sesiones de 128K |

La model card menciona que las sondas de contexto largo miden unicamente la recuperacion en longitudes concretas y que se realizaron 13 evaluaciones RULER; el texto proporcionado se corta antes de detallar esos resultados, por lo que no estan disponibles. No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que Q80 reduce el almacenamiento de expertos enrutados a 19,71 GB y Q80T a 20,51 GB, frente a 154,62 GB en BF16. Sobre esa base debe sumarse la cache KV (2 o 3 bits en Q80/Q122; 4 bits en las variantes T) y los tensores densos.
- GPU citadas en el material: RTX 4090 (24 GB) para Q80 con contexto muy largo y L40S para Q122. El autor recomienda para chat local en RTX 4090 el runtime QuantAll con la variante compacta Q30S (Muse-Glimmer-1.5-30B).
- Consumer GPU: Q80 cabe en RTX 4090 de 24 GB segun los experimentos del autor; no hay datos sobre memoria total requerida para Q122 en consumer.
- Opciones de despliegue: ExLlamaV3 (motor de referencia para las variantes de 80B y 122B) y QuantAll Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para Q80 y Q122; el unico dato de latencia reportado corresponde a Q30S (46,25 ms de mediana hasta primer token con acierto de cache en RAM, 32,851 s sin acierto), en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moire-EXL3-80B-122B (Q80/Q80T) | 80B, 3B activos | 262.144 base con YaRN 3,25x en Q80; 262.144 en Q80T | EXL3, 2 a 2,5 bits por peso enrutado | Apache 2.0 | Hugging Face (0 descargas, 0 likes al consultar) |
| Moire-EXL3-80B-122B (Q122/Q122T) | 122B, 10B activos | 262.144 base con YaRN 6x en Q122; 262.144 en Q122T | EXL3, 2 a 4 bits por peso enrutado | Apache 2.0 | Hugging Face (mismo repo) |
| Qwen3-Next-80B-A3B-Instruct (modelo base) | 80B, 3B activos | no disponible | BF16 en el original | Apache 2.0 | Hugging Face |
| Qwen3.5-122B-A10B (modelo base) | 122B, 10B activos | no disponible | BF16 en el original | no disponible | Hugging Face |
| QuantFirefly Q30S / Q30 (Muse-Glimmer-1.5-30B) | 30B | no disponible para Q30S mas alla de las sesiones de 128K probadas | EXL3, 4,00 y 4,50 bits con eb6 | no disponible | Hugging Face (IntrinsicBitsResearch) |

## Limitaciones y advertencias

- Los modelos son cuantizaciones de terceros sin datos publicados sobre degradacion de calidad frente al modelo base, salvo las pruebas de contexto largo y las dos puntuaciones de las variantes T.
- No se informa sobre idiomas soportados en la ficha de Hugging Face, aunque la documentacion del autor esta en ingles y chino.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en contenido sensible.
- Las pruebas de contexto largo documentadas son sondas de recuperacion de un objetivo, no evaluaciones completas de razonamiento sobre contexto extenso; su generalizacion es limitada.
- La licencia Apache 2.0 se declara en la ficha, pero conviene verificar las condiciones de Qwen3.5-122B-A10B, cuya licencia no aparece en la informacion disponible.
- Requiere ExLlamaV3 o QuantAll Runtime: no es cargable directamente en vLLM, llama.cpp ni herramientas basadas en GGUF.
- Q80T necesita el adaptador rank-16 de `head/`; omitirlo produce una salida incorrecta.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria del artefacto.
- El repositorio de 121,3 GB incluye varias variantes; no se documenta el espacio en disco necesario por variante.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B
- Web del proyecto QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe tecnico: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- Informe tecnico actualizado (2026-12-29): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf?v=20261229
- Runtime QuantAll: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Documentacion EXL3: https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Q80: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000
- Q80T: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083
- Q122: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104
- Q122T: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500
- Q30S: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Q30: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Modelo base Qwen3-Next-80B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Modelo base Qwen3-Next-80B-A3B-Thinking: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
