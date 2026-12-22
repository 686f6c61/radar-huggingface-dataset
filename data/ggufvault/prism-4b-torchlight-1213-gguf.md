# ggufvault/Prism-4B-Torchlight-1213-GGUF

## Resumen

Prism-4B-Torchlight-1213-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Torchlight-1213, publicada por el usuario ggufvault. El modelo original fue desarrollado por saurabh4269 y deriva de la linea de Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura Qwen3ForCausalLM con 4.022.468.096 parametros (aproximadamente 4,02 mil millones).

La relevancia de esta ficha radica en que ofrece el modelo en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El contexto maximo declarado es de 262.144 tokens, y la licencia Apache 2.0 facilita su uso comercial.

El modelo esta orientado a generacion de texto conversacional, extraccion de informacion en JSON y llamadas a herramientas, con una plantilla de chat ChatML y un prompt de sistema especializado en extraccion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 20,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 4,02B parametros con ventana de contexto de 262.144 tokens. La plantilla de chat es ChatML (heredada de saurabh4269/Prism-4B-Torchlight-1213, con 33.920 caracteres y compatible con `--jinja`). Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre si el modelo original recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada en JSON, con un prompt de sistema por defecto que exige un unico objeto JSON compacto, claves en orden de esquema, normalizacion de fechas a YYYY-MM-DD y uso de `null` para valores ausentes.
- Soporte de tool calling / function calling mediante el formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Razonamiento de cadena de pensamiento (el corpus de calibracion incluye GSM8K y se menciona CoT).
- Generacion de codigo (la calibracion incluye instrucciones de codigo Python).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Extraccion de datos de facturas y documentos: el prompt de sistema por defecto del modelo esta disenado para devolver un unico objeto JSON con esquema fijo, normalizando fechas e importes; encaja en pipelines de extraccion de informacion donde se necesita salida determinista (`temperature=0.0`).
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno con ChatML y una ventana de 262.144 tokens, lo que permite mantener historiales largos de cliente sin truncar.
- Agentes con llamadas a herramientas: el formato `<tool_call>` permite integrar el modelo en flujos donde debe invocar funciones externas (consultas a bases de datos, APIs) y encadenar varios pasos.
- Asistente de codigo en local: al incluir instrucciones de codigo Python en la calibracion y soportar ChatML con `--jinja`, puede desplegarse en LM Studio u Ollama para autocompletado y explicacion de codigo sin salida a la nube.
- Generacion de respuestas JSON en servicios backend: con `temperature=0.0` y `top_p=1.0` por defecto, el modelo es adecuado para tareas de clasificacion o etiquetado donde se requiere formato estricto.
- Razonamiento matematico asistido: la inclusion de GSM8K en la calibracion sugiere capacidad para resolver problemas aritmeticos paso a paso, util en tutoria o validacion de calculos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 4B en GPU de consumo, habilitando prototipado local de aplicaciones de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 4,02B en Q4_K_M ocupa aproximadamente 2,5-3 GB de pesos, en Q5_K_M alrededor de 3 GB, en Q6_K cerca de 3,5 GB y en Q8_0 en torno a 4,5 GB, mas el coste de la cache KV segun la longitud de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas para cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere mas margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (mencionado en los tags).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF en Hub |
| Qwen/Qwen3-4B-Instruct-2507 (linea upstream) | ~4B | no disponible en esta ficha | no disponible en esta ficha | Hub |
| saurabh4269/Prism-4B-Torchlight-1213 (base sin cuantizar) | 4,02B | 262.144 | apache-2.0 | Hub |

No se dispone de datos de rendimiento comparativo ni de otros modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo de 4B, el riesgo de alucinacion en tareas factuales es relevante y debe mitigarse con verificacion.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero no se especifican idiomas soportados; el prompt de sistema por defecto esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y de la linea Qwen3.
- Caveats para produccion: la plantilla Jinja2 embebida es muy extensa (33.920 caracteres) e incluye logica de extraccion de facturas; puede comportarse de forma inesperada si se usa con prompts genericos. El modelo base es una cuantizacion, por lo que puede haber perdida de precision respecto al original. Los parametros de muestreo por defecto (`temperature=0.0`) favorecen respuestas deterministas pero reducen la diversidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Linea upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
