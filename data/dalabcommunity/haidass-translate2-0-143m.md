# DALabCommunity/Haidass-Translate2.0-143M

## Resumen

Haidass-Translate2.0-143M es un modelo de traduccion automatica bidireccional entre ingles y chino simplificado desarrollado por DALabCommunity. Con 146.420.938 parametros almacenados y una longitud de contexto nativa de 2.048 tokens, se posiciona como un modelo pequeno especializado en una unica tarea, lo que le permite competir con modelos de proposito general mucho mas grandes en su dominio concreto.

La version 2.0 mejora sobre la 1.0 en +3,37 BLEU (en→zh) y +5,19 BLEU (zh→en) sobre FLORES+ devtest, superando a Qwen3-0.6B (4 veces mas grande) en ambas direcciones y a HY-MT1.5-1.8B (12 veces mas grande) en la direccion zh→en segun los datos de la model card. El modelo emplea una arquitectura propia denominada "Haidass" con codigo personalizado (`trust_remote_code=True`) y se distribuye bajo licencia Apache 2.0.

Su relevancia practica radica en la relacion tamano/rendimiento: con solo 146M de parametros ofrece calidad de traduccion en el par en-zh que rivaliza con LLMs de cientos de millones de parametros, y dispone de variantes cuantizadas INT8 (145 MiB) e INT4 (94 MiB) para inferencia directa con `transformers` sin dependencias adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (transformer causal con codigo personalizado, `custom_code`) |
| Parametros totales | 146.420.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (original), INT8, INT4 (variantes publicadas) |
| Idiomas soportados | Ingles (en), chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se etiqueta internamente como arquitectura "Haidass" y se carga como `AutoModelForCausalLM`, es decir, un modelo causal de generacion de texto con cabecera de lenguaje, no un encoder-decoder seq2seq clasico como M2M-100 o NLLB. Requiere `trust_remote_code=True`, lo que implica que la implementacion de la arquitectura viaja en el repositorio. La model card menciona un modelo de control ("Drafter-143M") con identica configuracion, datos y receta de entrenamiento pero inicializado desde cero, lo que sugiere que el modelo parte de un modelo base preentrenado (la comparacion cuantifica la contribucion del preentrenamiento: 33,69 frente a 10,93 BLEU en en→zh). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion greedy pura (`do_sample=False`, `num_beams=1`), sin busqueda por haces.

## Capacidades

- Traduccion bidireccional en→zh y zh→en mediante prompts de chat con `apply_chat_template`.
- Generacion de texto causal condicionada por instrucciones de traduccion en ingles o chino.
- Formato conversacional (etiqueta `conversational` en los tags) con plantilla de chat propia.
- Soporte de decodificacion greedy determinista, adecuada para traduccion reproducible.
- Variantes cuantizadas INT8 e INT4 con inferencia directa en `transformers` (sin dependencias extra).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica en→zh: el modelo traduce parrafos de manuales y READMEs manteniendo terminologia, con un contexto de 2.048 tokens suficiente para secciones completas y decodificacion greedy que garantiza salidas reproducibles en pipelines de CI.
- Localizacion de interfaces y cadenas cortas: su tamano de 146M permite desplegarlo en CPU o GPUs de gama baja para traducir miles de cadenas de UI de forma masiva y economica, con la variante INT4 (94 MiB) como opcion para entornos con memoria muy limitada.
- Traduccion zh→en de contenidos web y foros: los resultados en WMT23 (COMET 78,10, BLEU 15,55 sobre 1.976 filas) lo hacen util para traducir texto informal y documentos escaneados con calidad razonable.
- Pretraduccion asistida por humano (MT post-editing): al ser determinista y rapido, encaja como primera pasada en flujos CAT donde un traductor revisa la salida, reduciendo coste frente a LLMs grandes.
- Servicio de traduccion embebido en aplicaciones moviles o edge: las variantes INT8/INT4 con inferencia estandar en `transformers` permiten integrarlo en backends ligeros sin infraestructura GPU dedicada.
- Generacion de datos sinteticos bilingues: puede producir pares en-zh para aumentar corpus de entrenamiento de otros sistemas, con la cautela de filtrar por calidad.
- Traduccion de subtitulos y transcripciones: aunque la model card reporta un 62,90% de truncamiento en el benchmark WMT25 speech, para segmentos cortos alineados con el limite de contexto puede ser viable.

## Benchmarks y rendimiento

Resultados de la model card sobre FLORES+ devtest (1.012 filas por direccion, greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---:|---:|---:|---:|
| HY-MT1.5-1.8B | 1800M | 37,36 | 26,08 | 20,33 | 51,48 |
| Haidass-Translate2.0-143M-INT8 | 146M | 33,83 | 24,19 | 21,10 | 50,47 |
| Haidass-Translate2.0-143M | 146M | 33,69 | 24,10 | 21,21 | 50,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | 33,18 | 23,74 | 19,89 | 49,55 |
| Qwen3-0.6B | 600M | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | 23,07 | 16,94 | 24,30 | 51,48 |

Evaluacion completa del checkpoint final (extracto):

| Benchmark | Direccion | Filas | COMET ×100 | BLEU | chrF++ | Truncado |
|---|---|---:|---:|---:|---:|---:|
| FLORES+ devtest | en-zh | 1012 | 87,00 | 33,69 | 24,10 | 0,00% |
| FLORES+ devtest | zh-en | 1012 | 85,12 | 21,21 | 50,55 | 0,00% |
| WMT24++ | en-zh | 960 | 80,55 | 22,97 | 22,03 | 1,56% |
| WMT25 total | en-zh | 332 | 67,87 | 8,11 | 8,64 | 18,67% |
| WMT23 total | zh-en | 1976 | 78,10 | 15,55 | 42,79 | 0,35% |
| LTBv1 | en-zh | 25 | 70,57 | 19,53 | 11,59 | 0,00% |
| LTBv1 | zh-en | 169 | 61,75 | 11,00 | 32,09 | 0,00% |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,6 GB; en BF16 la inferencia cabe en aproximadamente 0,5-1 GB de memoria. La variante INT8 ocupa 145 MiB y la INT4 94 MiB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, T4, RTX 3060 en adelante); tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en dispositivos integrados con la variante INT4.
- Opciones de despliegue: `transformers` (verificado con 4.57+ y 5.2+) con `trust_remote_code=True`; las variantes INT8/INT4 no requieren dependencias extra. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de uso desactiva la cache (`use_cache=False`) por compatibilidad, lo que penaliza la velocidad; la evaluacion offline usa `use_cache=True`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (FLORES+) | zh→en BLEU (FLORES+) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Haidass-Translate2.0-143M | 146M | 2.048 | 33,69 | 21,21 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible | 31,76 | 19,66 | no disponible | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,29 | 19,52 | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 23,07 | 24,30 | no disponible | Hugging Face |
| HY-MT1.5-1.8B | 1800M | no disponible | 37,36 | 20,33 | no disponible | Hugging Face |

Haidass 2.0 gana en en→zh a todos los modelos de menos de 600M comparados y en zh→en supera a Qwen3-0.6B, Qwen2.5-0.5B y M2M-100-418M, quedando por debajo de NLLB-200-distilled-600M en zh→en BLEU pero por encima en en→zh. Frente a HY-MT1.5-1.8B pierde en en→zh pero gana en zh→en con 12 veces menos parametros.

## Limitaciones y advertencias

- Solo cubre el par ingles-chino simplificado; no soporta otros idiomas ni chino tradicional de forma declarada.
- Contexto limitado a 2.048 tokens: textos largos requieren segmentacion previa. En WMT25 speech se trunco el 62,90% de las filas y en WMT25 total el 18,67%.
- Rendimiento degradado en dominios alejados del texto plano: WMT25 pure text cae a BLEU 10,60 y COMET 69,61 frente a 33,69/87,00 en FLORES+ devtest.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- Riesgo de alucinacion y omisiones en entradas largas o ruidosas, especialmente con transcripciones de audio; no se documentan tasas de error especificas.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad en la informacion disponible.
- La model card esta truncada en la seccion "Known Limitations", por lo que puede haber advertencias adicionales del autor no recogidas aqui.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias de calidad para dominios especializados (legal, medico) sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Variante INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Variante INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Version 1.0: https://huggingface.co/DALabCommunity/Haidass-Translate-143M
