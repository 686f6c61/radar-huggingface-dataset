# arvedo/librememo-v2-tokenizer

## Resumen

LibreMemo V2 Tokenizer es un tokenizador ByteLevel BPE de vocabulario compacto (65.536 tokens) publicado por el usuario arvedo bajo licencia Apache-2.0. No es un modelo generativo, sino el componente de tokenizacion disenado especificamente para la familia de modelos LibreMemo V2, en concreto para la arquitectura denominada `DDPLQwen4ExpForCausalLM` (un transformer de 12 capas con bucle adaptativo y tablas de embeddings por capa, PLE). El tokenizador esta pensado para comprimir al maximo las estructuras de memoria explicita, llamadas a herramientas y esquemas JSON que estos modelos emiten de forma recurrente.

La relevancia tecnica del artefacto esta en su construccion hibrida: un 85% del vocabulario es BPE propio entrenado sobre un corpus de dominio y multilingue (1.150 millones de caracteres), un 10% son tokens donados de tokenizadores Apache-2.0 de terceros (Qwen4-35B-A3B, gpt-oss-20b y Mistral-Nemo-Base-2407) para cubrir scripts no latinos, codigo y matematicas sin inflar las tablas de embeddings, y un 5% es una cola reservada de 3.328 slots libres para que futuros fine-tunes anadan tokens sin redimensionar la matriz de embeddings.

El resultado declarado por el autor es una reduccion del 25,7% en el conteo de tokens sobre su conjunto de evaluacion especializado, y una contraccion del 83,2% en un turno de memoria explicita completo (de 804 a 135 tokens). El vocabulario de 65.536 tokens esta alineado a 128 y es compatible con `uint16`, lo que facilita su uso en tensor cores de arquitecturas Blackwell y Hopper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByteLevel BPE (tokenizador, no modelo generativo) |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (artefacto de tokenizacion) |
| Idiomas soportados | multilingue (24 idiomas declarados en el suite de evaluacion, mas codigo y LaTeX) |
| Licencia | Apache-2.0 |
| Formato de pesos | ficheros de tokenizador de Hugging Face (`tokenizer.json`, `tokenizer_config.json`, vocabulario) |

## Arquitectura y entrenamiento

El tokenizador es un ByteLevel BPE con un vocabulario total de 65.536 slots distribuidos en cinco rangos: 8 tokens especiales nucleares (pad=0, bos=1, eos=7, ChatML, FIM), 8 etiquetas estructurales (incluidas las etiquetas think, tool_call y tools), 53.464 tokens de BPE base entrenados sobre 1.150 millones de caracteres (53,2% corpus especialista, 46,8% corpus `nate-base-v2`), 6.528 tokens donados de tokenizadores Apache-2.0 de terceros y 2.200 super-tokens multipalabra y de JSON/herramientas (182 anclas de protocolo y 2.018 spans minados). Los 3.328 slots finales quedan reservados.

La innovacion principal son los 2.200 super-tokens, que colapsan scaffolding JSON repetitivo y firmas de herramientas en pasos de decodificacion unicos: la llamada `set_memory` pasa de 43 a 13 tokens y el JSON de titulo estructurado de 18 a 8. Para evitar comportamiento fragil cuando el usuario varia ligeramente los prompts, el autor aplica un dropout de macro-tokens del orden del 10% durante el pretraining, de modo que el modelo ve tanto los super-tokens comprimidos como las grafias subword crudas de los mismos esquemas. Los tokens donados provienen estrictamente de tokenizadores Apache-2.0, con linaje token a token publicado en ficheros de procedencia.

## Capacidades

- Tokenizacion ByteLevel BPE multilingue con cobertura de 24 idiomas, codigo y matematicas.
- Compresion agresiva de estructuras de memoria explicita y llamadas a herramientas mediante super-tokens dedicados.
- Soporte de plantilla de chat (`apply_chat_template`) con parametro `reasoning_effort` (por ejemplo, `"low"`).
- Tokens estructurales para etiquetas think, tool_call y tools, integrables en flujos de razonamiento y function calling del modelo asociado.
- Tokens especiales de FIM (fill-in-the-middle) para tareas de completado de codigo.
- Cola reservada de 3.328 tokens libres para extension del vocabulario sin redimensionar embeddings.
- Alineacion a 128 y compatibilidad con `uint16`, optima para tensor cores Blackwell/Hopper.
- No es un modelo generativo: no produce texto, razonamiento ni vision por si mismo.

## Casos de uso

- Tokenizacion de pipelines de agentes con memoria: el tokenizador reduce un turno de memoria explicita de 804 a 135 tokens, lo que abarata y acelera la gestion de memoria conversacional en produccion.
- Function calling y tool use: los super-tokens colapsan firmas de herramientas y esquemas JSON, reduciendo el coste por llamada en sistemas que emiten `set_memory`, `delete_memory` u otras herramientas estructuradas.
- Fine-tuning sobre LibreMemo V2: la cola reservada permite anadir tokens de dominio sin tocar la matriz de embeddings, util para adaptaciones verticales.
- Procesamiento multilingue de bajo coste: la mejora en scripts no latinos (hebreo de 171 a 57 tokens, thai de 268 a 76) lo hace adecuado para aplicaciones con cobertura amplia de idiomas.
- Completado de codigo con FIM: los tokens de fill-in-the-middle permiten integrarlo en asistentes de codigo que requieren contexto bidireccional.
- Investigacion sobre tokenizacion y compresion: el artefacto publica metricas crudas y linaje de tokens, util para estudiar el impacto de vocabularios hibridos y super-tokens en la eficiencia de decodificacion.
- Despliegue en hardware con memoria limitada: el vocabulario compacto y compatible con `uint16` reduce el peso de `lm_head` y de las tablas PLE offloaded a RAM/NVMe.

## Benchmarks y rendimiento

| Benchmark | Baseline (V1 65k LFM2.5) | LibreMemo V2 Tokenizer | Cambio |
|---|---:|---:|---:|
| Eval especialista (325 docs) | 552.735 tok | 410.552 tok | -25,72% |
| Turno de memoria canonico | 804 tok | 135 tok | -83,21% |
| Llamada `set_memory` individual | 43 tok | 13 tok | -69,77% |
| JSON de titulo estructurado | 18 tok | 8 tok | -55,56% |
| Muestra general 65 idiomas (`nate-base-v2`) | 737.456 tok | 650.672 tok | -11,77% |

En el suite de 24 idiomas + codigo + LaTeX, los 6.528 tokens donados reducen el total de 1.441 a 1.126 tokens (-21,86%), con mejoras notables en hebreo (171 a 57) y thai (268 a 76), quedando cerca de vocabularios del doble de tamano (V1 65k: 1.648; Nemotron-3 131k: 1.062; gpt-oss 200k: 982). Las metricas crudas completas se publican en `BENCHMARK_REPORT.json`.

## Requisitos de hardware

- No aplica VRAM para el tokenizador en si: es un artefacto ligero de CPU.
- El coste de memoria relevante recae en el modelo asociado (LibreMemo V2), que segun el autor mantiene unos 332M pesos unicos activos en VRAM y offloada ~1,47B parametros de tablas PLE a RAM/NVMe.
- GPU recomendadas para el modelo asociado: arquitecturas Blackwell y Hopper (por la alineacion a 128 y compatibilidad `uint16` en tensor cores); para el tokenizador, cualquier CPU.
- Cabe en GPU consumer en la medida en que el modelo asociado lo permita; el tokenizador no impone requisitos.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), integrable en pipelines de vLLM, TGI o llama.cpp segun el soporte del modelo asociado; no disponible confirmacion de soporte en cada runtime.
- Latencia y throughput del tokenizador: no disponibles de forma aislada; las metricas publicadas son de compresion de tokens, no de velocidad.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Licencia | Cobertura | Notas |
|---|---:|---|---|---|
| LibreMemo V2 Tokenizer | 65.536 | Apache-2.0 | 24 idiomas + codigo + LaTeX | Super-tokens de memoria/tool y cola reservada de 3.328 |
| V1 65k (LFM2.5) | 65.536 | no disponible | general | Baseline de comparacion del autor |
| Nemotron-3 | 131.072 | no disponible | general | Mayor vocabulario, 1.062 tok en suite de 24 idiomas |
| gpt-oss | 200.000 | Apache-2.0 (tokenizador donante) | general | Mayor vocabulario, 982 tok en la misma suite |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, razonar ni procesar vision; solo tokeniza.
- Las metricas de compresion provienen del autor y de su propio conjunto de evaluacion; no hay validacion independiente publicada.
- El rendimiento en idiomas fuera de los 24 evaluados no esta documentado.
- La calidad de la tokenizacion depende del corpus especialista (53,2% del BPE base); dominios muy alejados pueden no beneficiarse de los super-tokens.
- Los super-tokens de memoria y herramientas estan acoplados a los esquemas concretos de LibreMemo; su reutilizacion en otros modelos requiere verificar compatibilidad.
- El dropout de macro-tokens del 10% durante pretraining mitiga, pero no elimina, el riesgo de comportamiento fragil ante variaciones de prompt.
- Licencia Apache-2.0 permite uso comercial, pero los tokens donados arrastran atribuciones de terceros que deben respetarse segun los ficheros `NOTICE` y de procedencia.
- Fecha de creacion del repositorio (2026-12-05) y actualizacion (2026-12-08) con cero descargas y cero likes: sin adopcion verificable en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Codigo, contenedores y documentacion: https://github.com/Arvedo/librememo
- Dataset de entrenamiento publico: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Factoría de datos sinteticos distribuida: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Corpus base multilingue/STEM: https://huggingface.co/datasets/arvedo/nate-base-v2
- Tokenizador donante Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tokenizador donante gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Tokenizador donante Mistral-Nemo-Base-2407: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
