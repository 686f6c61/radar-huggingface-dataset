# cooler8/yejin-korean-8b-v4-instruct-GGUF

## Resumen

Yejin-Korean-8B-v4-Instruct-GGUF es la distribucion cuantizada en formato GGUF del modelo Yejin-Korean-8B-v4-Instruct, un modelo de lenguaje de ~7,24 mil millones de parametros especializado en coreano y desarrollado por el usuario cooler8. Se publica para su ejecucion local con llama.cpp, llama-server, Ollama, LM Studio y el cliente ZeliDesk zLM, e incluye dos cuantizaciones oficiales (Q4_K_M y Q8_0) generadas directamente desde los pesos maestros FP32 del modelo original.

El modelo hereda un enfoque de razonamiento nativo en coreano: genera de forma espontanea un bloque de razonamiento conciso delimitado por etiquetas think antes de la respuesta final, y termina limpiamente en el token especial de fin. La model card reporta metricas internas propias del autor (kai7_strict = 0,4426; kai7_mean4 = 0,4490; JellyDesk-12 = 10/12) y afirma una ventaja de +10,17 puntos porcentuales frente a Kanana en la metrica kai7_strict, aunque no se detalla la metodologia de dichas evaluaciones.

Su relevancia practica radica en que ofrece un modelo afinado para coreano con licencia Apache 2.0 y pesos GGUF listos para consumer GPU de 6–8 GB en cuantizacion Q4_K_M, con paridad exacta de tokenizer respecto al modelo Hugging Face original (tokenizer.ggml.pre = "exaone", BPE byte-level de 64K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; tokenizer BPE byte-level de 64K con pre-tokenizador "exaone") |
| Parametros totales | 7.241.740.288 (~7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantizacion | Q4_K_M (4.404.855.072 bytes) y Q8_0 (7.698.481.440 bytes); origen convertido a BF16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en BF16 en el repo cooler8/yejin-korean-8b-v4-instruct) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que se trata de un transformer de ~7,24 B de parametros con un tokenizer BPE byte-level de 64K vocabulario, cuyo pre-tokenizador se registra como "exaone" para garantizar paridad exacta de IDs de token con AutoTokenizer de Hugging Face (verificado 13/14 coincidencias exactas en tok_parity.py; solo difieren simbolos Unicode no decimales como ½ y Ⅻ). El modelo base del que derivan estos GGUF es cooler8/yejin-korean-8b-v4-instruct, y existe tambien una variante foundation (cooler8/yejin-korean-8b-v4-base).

La conversion a GGUF se realizo con convert_hf_to_gguf.py --outtype bf16 seguida de llama-quantize, partiendo de los pesos maestros FP32 del modelo Instruct (identificador interno l85_svdrlvr_r2_k15_s50). La model card menciona un 0,000 % de contaminacion 13-gram, lo que sugiere controles de decontaminacion del dataset de entrenamiento, pero no se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el modo de razonamiento nativo en coreano con etiquetas think, junto con la paridad de tokenizer para evitar derivas en coreano, codigo, numeros y URLs.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con plantilla de chat propia (roles user/assistant y token de fin).
- Razonamiento explicito en coreano: produce un bloque de razonamiento conciso delimitado por etiquetas think antes de la respuesta final.
- Razonamiento multi-paso y tareas de tipo instruct (el tag "reasoning" y la metrica "kothink" aparecen en los metadatos).
- Soporte de conversacion multi-turno mediante plantilla Jinja (--jinja en llama.cpp).
- Capacidades multilingues limitadas a coreano e ingles.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo puede gestionar dialogos multi-turno con la plantilla de chat incluida y respuestas con razonamiento previo, adecuado para soporte en coreano con despliegue local en GPU de 6–8 GB.
- Generacion de texto y redaccion en coreano: util para borradores, resumenes y reescritura en coreano con control de estilo mediante system prompt, aprovechando el razonamiento en coreano para coherencia gramatical y partículas.
- Ejecucion local en portatiles o estaciones de trabajo: la cuantizacion Q4_K_M (4,4 GB) permite inferencia en consumer GPU de 6–8 GB con llama.cpp, Ollama o LM Studio, sin dependencia de la nube.
- Integracion en aplicaciones de escritorio con ZeliDesk zLM: el paquete GGUF esta pensado para el cliente ZeliDesk zLM, lo que facilita su uso como asistente integrado en herramientas de escritorio.
- Procesamiento de texto en entornos con requisitos de privacidad: al ejecutarse en local con pesos abiertos Apache 2.0, es apto para datos sensibles que no deben salir del entorno.
- Evaluacion e investigacion en PLN coreana: sirve como base para experimentos de razonamiento en coreano (etiquetas think) y para comparar cuantizaciones Q4_K_M frente a Q8_0 en tareas de generacion.
- Servidor de inferencia ligero con llama-server: puede exponerse como API compatible con endpoints para prototipos internos, con contexto configurable (el ejemplo usa 4096 tokens).

## Benchmarks y rendimiento

La model card reporta metricas internas del autor, no benchmarks estandar publicos:

| Metrica | Valor reportado | Nota |
|---|---|---|
| kai7_strict | 0,4426 (44,26 %) | Metrica propia del autor |
| kai7_mean4 | 0,4490 | Metrica propia del autor |
| JellyDesk-12 | 10/12 | Metrica propia del autor |
| Comparativa Kanana (kai7_strict) | +10,17 puntos porcentuales | Segun la model card |
| Contaminacion 13-gram | 0,000 % | Control de decontaminacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6–8 GB para Q4_K_M (4,40 GB de pesos) y 12–16 GB o mas para Q8_0 (7,70 GB de pesos), segun la propia model card.
- GPU recomendadas: consumer GPU de 8 GB o mas (por ejemplo, RTX 3060 Ti/3070/4060 Ti 8 GB) para Q4_K_M; GPU de 16 GB o mas (RTX 4080/4090, A100, H100) para Q8_0 o mayor precision.
- Cabe en consumer GPU: si, en Q4_K_M con 6–8 GB de VRAM; Q8_0 requiere al menos 12–16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y ZeliDesk zLM. El ejemplo oficial usa llama-cli con -ngl 99 (offload completo a GPU), -c 4096, -n 1024, --temp 0.3, --top-p 0.9 y --repeat-penalty 1.05.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Yejin-Korean-8B-v4-Instruct-GGUF | ~7,24 B | No disponible | ko, en | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Razonamiento nativo en coreano con etiquetas think; metricas internas del autor |
| Kanana (referencia citada en la model card) | No disponible | No disponible | No disponible | No disponible | No disponible | Solo se cita como comparacion en kai7_strict (+10,17 pp) |
| Otros modelos coreanos de ~7-8 B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion concreta disponible es frente a Kanana en la metrica propia kai7_strict; no hay datos suficientes para una comparativa tecnica completa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en coreano, el rendimiento en ingles y otros idiomas puede ser inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad factual; como todo LLM de 7 B, puede generar contenido incorrecto, especialmente fuera del dominio coreano.
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; la longitud de contexto no esta documentada y el ejemplo oficial usa 4096 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detalladas.
- Caveat de produccion: la model card advierte de que penalizaciones de repeticion altas (>= 1,2) degradan particulas y terminaciones honorificas del coreano; se recomienda --repeat-penalty 1.05.
- Las metricas kai7_strict, kai7_mean4 y JellyDesk-12 son propias del autor y no equivalen a benchmarks estandar; no se ha publicado metodologia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct-GGUF
- Modelo Instruct (BF16): https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct
- Modelo Base Foundation: https://huggingface.co/cooler8/yejin-korean-8b-v4-base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
