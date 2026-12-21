# asenasenn/turkce-hikaye-gpt2-medium

## Resumen

turkce-hikaye-gpt2-medium es un modelo de generacion de texto en turco obtenido mediante fine-tuning de ytu-ce-cosmos/turkish-gpt2-medium (una variante de GPT-2 Medium) sobre un corpus especifico de cuentos e historias en turco. Lo desarrolla asenasenn (Asena Sen) en el marco de un proyecto de curso de procesamiento de lenguaje natural (YZM-A609), y su proposito es generar relatos breves coherentes en turco, cerrando cada historia con el token especial de fin de documento.

El modelo cuenta con 354.823.168 parametros (aproximadamente 355 millones) y una arquitectura transformer decoder-only clasica de GPT-2 Medium, con contexto de 1024 tokens heredado del modelo base. Su relevancia es limitada pero concreta: demuestra el fine-tuning de un modelo turco de tamano medio para una tarea creativa especifica con un dataset pequeno (unos 4,5 millones de tokens por epoca durante 2 epocas), logrando una perplejidad de 7,36 en el conjunto de prueba de historias traducidas.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigacion y experimentacion educativa mas que a produccion. La licencia es "other" y el autor restringe explicitamente su uso a fines de formacion e investigacion debido a la licencia no especificada del dataset TinyStories-tr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Medium) |
| Parametros totales | 354.823.168 (~355M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (heredada del modelo base GPT-2 Medium; no confirmada explicitamente en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de GPT-2 via llama.cpp/GGUF, no documentada por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | other (uso restringido a formacion e investigacion segun el autor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de ytu-ce-cosmos/turkish-gpt2-medium, que a su vez es una adaptacion al turco de la arquitectura GPT-2 Medium: transformer decoder-only con atencion causal, normalizacion LayerNorm pre-activacion, embeddings posicionales aprendidos y 24 capas con 16 cabezas de atencion (configuracion estandar de GPT-2 Medium). No incorpora innovaciones arquitectonicas propias: es un ajuste supervisado clasico de modelado de lenguaje autorregresivo.

El entrenamiento se realizo sobre dos fuentes: 20.000 historias traducidas del dataset TinyStories-tr y 64 cuentos de Omer Seyfettin junto con cuentos populares extraidos de Vikikaynak. Cada documento termina con el token `<|endoftext|>`, lo que permite al modelo aprender a cerrar las historias de forma autonoma. El volumen total es de aproximadamente 4,5 millones de tokens por epoca durante 2 epocas. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es puramente de modelado de lenguaje.

## Capacidades

- Generacion de texto en turco, orientada especificamente a la generacion de cuentos e historias breves.
- Cierre autonomo de historias gracias al aprendizaje del token de fin de documento.
- Generacion autoregresiva con control de muestreo (temperatura, top-k, top-p, penalizacion por repeticion).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision, audio ni otras modalidades.
- Capacidad multilingue limitada: entrenado y evaluado exclusivamente en turco; no se documenta rendimiento en otros idiomas.
- No se documenta soporte de ventanas de contexto extendidas ni atencion lineal.

## Casos de uso

- Generacion de cuentos infantiles en turco: el modelo produce relatos breves a partir de un prompt inicial y los cierra de forma autonoma gracias al token de fin de documento, lo que lo hace adecuado para prototipos de aplicaciones educativas de escritura creativa.
- Experimentacion academica en fine-tuning: sirve como caso de estudio reproducible de ajuste de un modelo GPT-2 turco con un dataset pequeno (4,5 millones de tokens por epoca) y metricas de perplejidad publicadas (7,36).
- Generacion de texto de relleno o borradores narrativos: util para generar borradores rapidos de historias que luego un humano edita, dado su bajo coste computacional (355M parametros).
- Investigacion sobre estilos narrativos: permite comparar el estilo de cuentos populares turcos (Vikikaynak, Omer Seyfettin) frente a historias traducidas, aunque el autor advierte que el estilo de cuento popular es debil.
- Prototipado de pipelines de generacion de texto en turco: por su tamano reducido puede ejecutarse en hardware modesto para pruebas de integracion antes de escalar a modelos mayores.
- Docencia y formacion en NLP: adecuado para demostrar el ciclo completo de fine-tuning, evaluacion con perplejidad y despliegue de un modelo de lenguaje en turco.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Perplejidad | 7,36 | Historias traducidas (test) |
| Bits por caracter | 0,640 | Historias traducidas (test) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perplejidad y bits por caracter sobre el conjunto de prueba de historias traducidas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB de pesos mas overhead de activaciones y cache KV (el tamano del repo es 1,4 GB en safetensors).
- En fp16/bf16: aproximadamente 0,7 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- En cuantizacion de 8 bits: aproximadamente 0,35 GB; en 4 bits, aproximadamente 0,18 GB, aunque el autor no documenta cuantizaciones especificas.
- GPU recomendadas: no requiere GPU de datacenter; cualquier GPU consumer moderna es suficiente. Para lotes grandes o baja latencia se podria usar una RTX 4090 o A100, pero es sobredimensionado para 355M parametros.
- Opciones de despliegue: al ser un GPT-2 estandar en safetensors, es compatible con transformers (PyTorch), y potencialmente con llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor), y con TGI o vLLM (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (355M) se espera generacion en tiempo real en CPU moderna y muy rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asenasenn/turkce-hikaye-gpt2-medium | 355M | 1024 (heredado) | Turco | other (solo formacion/investigacion) | Hugging Face, 0 descargas |
| ytu-ce-cosmos/turkish-gpt2-medium (modelo base) | 355M | 1024 | Turco | No disponible en la informacion | Hugging Face (modelo base) |
| GPT-2 Medium original (OpenAI) | 355M | 1024 | Ingles | MIT (segun publicacion original) | Hugging Face / OpenAI |
| TinyStories (modelos de ~1M-33M) | 1M-33M | 512-1024 | Ingles | No disponible | Hugging Face |

El modelo se compara principalmente con su base turkish-gpt2-medium, del que hereda arquitectura y tamano pero al que anade especializacion en generacion de historias en turco. Frente a GPT-2 Medium original, comparte arquitectura pero cambia el idioma objetivo. Frente a los modelos de TinyStories, es mucho mayor (355M frente a decenas de millones) pero esta especializado en turco y entrenado con un subconjunto traducido de ese dataset.

## Limitaciones y advertencias

- El dataset de entrenamiento esta compuesto en gran medida por historias infantiles sinteticas traducidas automaticamente: pueden aparecer nombres en ingles (Lily, Tom) y errores de traduccion.
- El estilo de cuento popular turco (sufijo "-mis") es debil segun el propio autor.
- El contenido generado no esta moderado ni supervisado; el autor advierte que no debe presentarse a ninos sin supervision adulta.
- La licencia del dataset TinyStories-tr no esta especificada, por lo que el modelo se comparte solo para fines de formacion e investigacion; el uso comercial no esta autorizado explicitamente y la licencia "other" no detalla condiciones.
- Riesgo de alucinacion y de generar contenido incoherente o inapropiado, dado el entrenamiento con datos sinteticos y sin alineacion (no hay RLHF/DPO documentado).
- Contexto limitado a 1024 tokens (heredado de GPT-2 Medium), insuficiente para historias largas o conversaciones multi-turno extensas.
- Capacidad multilingue practicamente nula: el modelo esta entrenado solo en turco y no se documenta rendimiento en otros idiomas.
- Cero descargas y cero likes en el Hub en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Sesgos conocidos: no documentados por el autor, pero plausibles sesgos derivados de los cuentos infantiles traducidos y del corpus de cuentos populares turcos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asenasenn/turkce-hikaye-gpt2-medium
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-medium
- Dataset TinyStories-tr: no disponible en la informacion proporcionada (referenciado por el autor sin enlace)
- Vikikaynak (fuente de cuentos populares): no disponible en la informacion proporcionada (referenciado por el autor sin enlace)
