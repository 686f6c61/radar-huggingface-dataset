# hledwards33/Pant-4B

## Resumen

Pant-4B es un modelo de lenguaje de 4.205.751.296 parametros (4,21B) especializado en lengua galesa (cymraeg) y en traduccion ingles-gales, desarrollado por el autor independiente hledwards33. Se construye sobre `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-4B-Base` mediante un pipeline de tres etapas que combina adaptacion de tokenizer, preentrenamiento continuado, ajuste supervisado con regularizacion KL y calibracion de preferencias con DPO. El objetivo declarado del proyecto es disponer de un modelo ligero ejecutable localmente en telefonos moviles que sirva como motor principal para el aprendizaje y uso del gales.

El modelo aborda un problema concreto: los modelos generalistas multilingues rinden de forma notablemente inferior en gales, un idioma de bajos recursos con ortografia propia (digrafos y vocales con circunflejo y dieresis). Pant-4B anade los dos caracteres que Qwen tokenizaba de forma ineficiente (la w y la y con circunflejo minusculas) y entrena sobre corpus publicos galeses y bilingues del sector publico, logrando una mejora medible sobre el modelo base en la suite oficial BangorAI/cymraeg-bench.

La relevancia actual reside en su enfoque de eficiencia: todo el entrenamiento, experimentacion y evaluacion se ejecuto en GPUs NVIDIA H100, L40S y L4 (via Modal) con un coste total declarado de 70 libras. Se distribuye con licencia Apache 2.0, en formatos safetensors, GGUF y litert-lm, lo que facilita su despliegue tanto en servidor como en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF), Q4_K_M (GGUF); formato litert-lm |
| Idiomas soportados | Gales (cy), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, litert-lm |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3.5-4B. El entrenamiento se estructuro en tres etapas. En la primera se adapto el tokenizer de `Qwen/Qwen3.5-4B-Base` anadiendo los caracteres galeses minusculos w y y con circunflejo (dos tokens nuevos sobre los 243 slots de embedding libres del vocabulario nativo de 248.077 tokens), se entrenaron solo esos embeddings nuevos con el resto congelado y despues se desbloquearon adaptadores rsLoRA para un preentrenamiento continuado conjunto sobre 400M tokens de corpus galeses y bilingues del sector publico. El delta de pesos resultante se integro en el modelo Instruct con un factor alpha de 0,625 (chat vector merge).

La segunda etapa consistio en ajuste supervisado con regularizacion por divergencia KL respecto al modelo de la etapa 1 y replay del preentrenamiento continuado, para ensenar registro gales, respuestas si/no por eco de verbo, parsing de intenciones y traduccion sin degradar el razonamiento. Se entrenaron por separado un especialista en gales practico (4.000 ejemplos) y un especialista en traduccion (16.000 ejemplos), cuyos pesos se interpolaron linealmente al 60/40, produciendo una curva superaditiva que supero a ambos modelos padres. La tercera etapa aplico DPO con rsLoRA regularizado por KL y un ancla NLL estilo RPO sobre pares de clasificacion de toxicidad traducidos al gales, ejemplos de registro y traduccion, seguido de una segunda pasada DPO sobre 600 pares de preferencia de paradigmas de eco de verbo y ejemplos del lexico gales; los dos checkpoints DPO se promediaron linealmente al 50/50.

Todas las etapas de entrenamiento se filtraron contra los 33.657 items publicos de CymraegBench mediante SHA-256 normalizado exacto y por frase, coincidencia exacta de ventana deslizante de 13-gramas y MinHash LSH de 13-gramas con Jaccard >= 0,5, con cero solapamientos declarados.

## Capacidades

- Generacion de texto y razonamiento en gales e ingles, con modo de pensamiento desactivable (etiquetas think).
- Traduccion ingles-gales y gales-ingles, con BLEU de 46,93 en CymraegBench.
- Gales practico: registro, respuestas afirmativas y negativas por eco de verbo y parsing de intenciones.
- Clasificacion de toxicidad en gales (usada durante el entrenamiento con DPO).
- Conversacion multi-turno (pipeline conversational declarado en Hugging Face).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Ejecucion local en dispositivos moviles mediante el formato litert-lm.

## Casos de uso

- Ensenanza del gales en aplicaciones moviles: el modelo esta pensado como motor principal de un profesor de idiomas (Google CR Language Teacher), ejecutable localmente en telefono gracias a los formatos litert-lm y GGUF Q4_K_M, lo que permite practicar sin conexion.
- Traduccion de documentacion publica: util para traducir textos administrativos y legislativos ingles-gales, ya que el corpus de entrenamiento incluye legislation-gov-uk y llyw-cymru; el BLEU de 46,93 lo hace adecuado para borradores que un revisor humano pule.
- Atencion al cliente bilingue en Gales: conversaciones multi-turno en gales e ingles con respuestas por eco de verbo, un rasgo gramatical que el modelo fue entrenado especificamente para manejar.
- Normalizacion y enriquecimiento de textos galeses: la tokenizacion corregida de w y y con circunflejo reduce la fragmentacion en palabras galesas, lo que mejora el procesamiento de corpus y la busqueda lexica.
- Clasificacion de contenido toxico en gales: el modelo fue calibrado con DPO sobre pares de toxicidad traducidos, por lo que puede usarse como filtro de moderacion en comunidades galesas.
- Prototipado de bajo coste en investigacion: con 4,21B de parametros y cuantizacion Q4_K_M, cabe en GPUs de consumo y permite iterar en experimentos de NLP para lenguas de bajos recursos con presupuesto reducido.
- Asistentes de escritura para medios galeses: generacion y revision de texto en registro formal gales, apoyandose en el ajuste supervisado de registro.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la suite oficial BangorAI/cymraeg-bench v0.1 (2.053 casos emparejados en 26 suites, `--max-cases 100 --seed 1`, BF16, vLLM, temperature=0, thinking desactivado). Los valores no estan verificados de forma independiente.

| Modelo | Parametros | Overall | Razonamiento (Rhesymu) | Gales practico (Ymarferol) | BLEU traduccion | Rechazos | Invalidos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B | 4,21B | 52,52 | 49,14 | 55,89 | 29,81 | 0,00% | 0,10% (2) |
| Pant-4B | 4,21B | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |

Rendimiento por formato y runtime en el mismo harness:

| Formato y runtime | Overall | Rhesymu | Ymarferol | BLEU | Rechazos | Invalidos |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (vLLM) | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |
| Pant-4B-Q8_0.gguf (llama.cpp) | 57,65 | 53,07 | 62,22 | 46,92 | 0,00% | 0,05% (1) |
| Pant-4B-Q4_K_M.gguf (llama.cpp) | 54,82 | 51,86 | 57,78 | 44,17 | 0,00% | 0,15% (3) |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8,4 GB solo para pesos (2 bytes por parametro); con Q8_0, en torno a 4,5 GB; con Q4_K_M, alrededor de 2,5-3 GB mas overhead de contexto.
- GPU recomendadas: H100 y L40S para entrenamiento y evaluacion (usadas por el autor); L4 valida para inferencia. Para servicio en produccion, A100 o H100 permiten mayor throughput con vLLM.
- GPU de consumo: el modelo cabe en tarjetas con 8 GB o mas en Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070) y en 12-16 GB en Q8_0 o BF16.
- Opciones de despliegue: vLLM (verificado en BF16), llama.cpp y llama-server (verificado con Q8_0 y Q4_K_M), Ollama mediante GGUF, y litert-lm para movil.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cymraeg-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pant-4B | 4,21B | no disponible | 57,84 overall; BLEU 46,93 | Apache 2.0 | Hugging Face (safetensors, GGUF, litert-lm) |
| Qwen/Qwen3.5-4B | 4,21B | no disponible | 52,52 overall; BLEU 29,81 | no disponible en la informacion | Hugging Face |
| Otros modelos especializados en gales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables es contra el modelo base Qwen3.5-4B, sobre el que Pant-4B mejora 5,32 puntos en la puntuacion global y 17,12 puntos de BLEU en traduccion, a igualdad de parametros.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus incluye google/civil_comments y datos del sector publico; los sesgos de esas fuentes pueden propagarse al modelo. No se documenta una evaluacion de sesgos independiente.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas; como modelo de 4,21B, el riesgo en tareas de conocimiento factual es relevante y requiere verificacion.
- Limitaciones de idioma: el modelo esta disenado para gales e ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Longitud de contexto: no se especifica en la informacion disponible, lo que impide garantizar casos de uso con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (algunos del sector publico y de Techiaith) antes de redistribuir derivados.
- Resultados no verificados: las puntuaciones de benchmark son declaradas por el autor (`verified: false`) y no han pasado una revision independiente.
- Dependencia del harness: la evaluacion usa `--max-cases 100 --seed 1`, un subconjunto de los 2.053 casos, por lo que la varianza estadistica puede ser apreciable.
- Modelo de nicho: fuera del dominio gales-ingles, su utilidad frente a alternativas generalistas es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hledwards33/Pant-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (Base): https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Harness de evaluacion: https://huggingface.co/datasets/BangorAI/cymraeg-bench
- Dataset cofnodycynulliad_en-cy: https://huggingface.co/datasets/techiaith/cofnodycynulliad_en-cy
- Dataset llyw-cymru-en-cy-ogl: https://huggingface.co/datasets/techiaith/llyw-cymru-en-cy-ogl
- Dataset legislation-gov-uk_en-cy: https://huggingface.co/datasets/techiaith/legislation-gov-uk_en-cy
- Dataset bydtermcymru-tm-en-cy: https://huggingface.co/datasets/techiaith/bydtermcymru-tm-en-cy
- Dataset cardiff-university-tm-en-cy: https://huggingface.co/datasets/techiaith/cardiff-university-tm-en-cy
- Dataset banc-trawsgrifiadau-bangor: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
- Dataset macsen_intent_parsing: https://huggingface.co/datasets/techiaith/macsen_intent_parsing
- Dataset wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HPLT2.0_cleaned: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset civil_comments: https://huggingface.co/datasets/google/civil_comments
