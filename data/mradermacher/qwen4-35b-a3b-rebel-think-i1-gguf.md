# mradermacher/Qwen4-35B-A3B-Rebel-Think-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think-i1-GGUF es una cuantizacion GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Think, un derivado "abliterated" (sin censura) del modelo base Qwen4-35B-A3B de Alibaba. La variante aqui documentada la publica mradermacher, conocido en el ecosistema por generar cuantizaciones con imatrix para llama.cpp. El modelo conserva la arquitectura MoE del original, con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi el sufijo A3B), lo que permite una inferencia mucho mas barata que un denso de tamano equivalente.

El interes de esta ficha esta en dos frentes. Por un lado, la cuantizacion i1 con imatrix ofrece una calidad por bit superior a las cuantizaciones estaticas, con ficheros desde 25,7 GB (i1-Q2_K) hasta 51,8 GB (i1-Q6_K), lo que la hace desplegable en estaciones de trabajo con una o dos GPU de consumo. Por otro, el proceso de abliteration aplicado por richardyoung elimina los rechazos de seguridad del modelo original, orientandolo a investigacion sobre alineamiento y a casos donde se necesita una respuesta sin filtros editoriales.

Es relevante ahora porque combina tres tendencias del momento: modelos MoE eficientes en inferencia, el auge de los derivados "uncensored" para investigacion y la madurez del ecosistema GGUF/llama.cpp para servir modelos grandes en hardware asequible. Conviene subrayar que la model card del cuantizador es puramente tecnica (tabla de quants) y no documenta capacidades, datos de entrenamiento ni benchmarks; esta ficha refleja solo lo verificable en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S/M/L, IQ3_S/M, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S/M, Q6_K; versiones estaticas en el repo hermano |
| Idiomas soportados | no disponible (la model card del cuantizador no lo detalla; el tag de idioma es "en") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos de la familia Qwen4, con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Esa relacion de activacion (en torno al 5 %) es la que explica que un modelo de este tamano pueda correr con latencias propias de un modelo denso de 3B, siempre que la VRAM alcance para mantener los pesos completos en memoria. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Sobre el original, richardyoung aplico un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) que da lugar a la variante Rebel-Think. La model card menciona capacidades de razonamiento con etiquetas think, coherentes con el sufijo Think del nombre. mradermacher, por su parte, ha generado cuantizaciones i1 usando un fichero imatrix propio (0,5 GB) que pondera la importancia de cada tensor durante la cuantizacion, lo que segun el autor mejora la perplejidad frente a cuantizaciones estaticas del mismo tamano. Los pesos se han convertido desde el formato Hugging Face original.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Razonamiento explicito mediante etiquetas think, heredado del modelo base Think.
- Procesamiento de vision: la model card del cuantizador indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico hermano.
- Comportamiento sin censura editorial (tags heretic, uncensored, decensored, abliterated), orientado a investigacion sobre alineamiento y robustez.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el unico idioma declarado es "en".
- Modo thinking: si, por el sufijo Think y las etiquetas think del modelo base.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un LLM sin las capas de rechazo del original, comparando sus salidas con las del Qwen4-35B-A3B sin abliterar para analizar sesgos y comportamientos emergentes.
- Analisis de contenido sensible en entornos controlados: equipos de moderacion o periodismo de datos pueden usar el modelo para procesar textos que el original rechazaria, siempre con supervision humana y dentro de un marco legal.
- Despliegue en estaciones de trabajo con una sola GPU: la cuantizacion i1-Q4_K_M (36,7 GB) cabe en una RTX 6000 Ada o en dos RTX 4090, y la i1-IQ3_M (28,2 GB) entra en una unica RTX 5090 de 32 GB, lo que permite servir un MoE de 56B en hardware de gama alta de consumo.
- Prototipado rapido de asistentes conversacionales: con llama.cpp u Ollama se puede levantar un endpoint compatible con la API de OpenAI en minutos, util para validar ideas antes de invertir en infraestructura.
- Generacion de codigo y tareas tecnicas con razonamiento: el modo think del modelo base resulta adecuado para depuracion paso a paso y explicacion de errores, aunque la model card no documenta rendimiento especifico en HumanEval ni similares.
- Experimentacion con modelos de vision: si se descargan los mmproj del repositorio estatico, se puede probar el pipeline multimodal en llama.cpp para tareas de descripcion de imagenes o extraccion de informacion de documentos.
- Fine-tuning ligero sobre la variante abliterated: al estar en Apache 2.0, es posible partir de estos pesos para adaptaciones con LoRA en dominios especializados sin las restricciones de uso del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador solo incluye la tabla de tamanos de cada cuantizacion y una referencia grafica a la perplejidad relativa de los tipos de quant, sin cifras absolutas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos completos en memoria, mas overhead de contexto y cache KV):
  - i1-Q2_K: 25,7 GB.
  - i1-IQ3_M: 28,2 GB.
  - i1-Q4_K_M: 36,7 GB.
  - i1-Q5_K_M: 41,6 GB.
  - i1-Q6_K: 51,8 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas con contexto largo; RTX 6000 Ada (48 GB) para Q4_K_M y Q5_K_M; RTX 5090 (32 GB) para IQ3_M e IQ4_XS; dos RTX 4090 (24 GB cada una) en paralelo para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/5090 con cuantizaciones Q3 e IQ4, y en configuraciones multi-GPU para Q4 y superiores. En GPUs de 16 GB o menos no cabe ninguna cuantizacion completa.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de OpenAI que acepten backend llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion previa a safetensors.
- Latencia y throughput estimados: no disponible. Al ser un MoE con aproximadamente 3B activos, se espera un throughput notablemente superior al de un denso de 56B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Think-i1-GGUF (este) | 56,4B | ~3B | no disponible | Apache 2.0 | GGUF | Variante abliterated cuantizada con imatrix |
| richardyoung/Qwen4-35B-A3B-Rebel-Think | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/Qwen4-35B-A3B-Rebel-Think-GGUF | 56,4B | ~3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas (sin imatrix) del mismo modelo |
| Qwen4-35B-A3B (original) | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo sin abliterar; rechaza contenido sensible |

La comparativa se limita a variantes del mismo modelo porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad del modelo original: puede generar contenido toxico, ilegal o danino sin filtros. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion, como en cualquier LLM; la ausencia de benchmarks publicados impide cuantificarlo.
- La model card no documenta la longitud de contexto soportada, lo que obliga a probarla empiricamente antes de disenar aplicaciones con ventanas largas.
- Solo se declara el idioma ingles; el rendimiento en castellano no esta verificado y podria degradarse notablemente.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo derivado no ofrece garantias sobre el cumplimiento legal del contenido generado; la responsabilidad recae en el desplegador.
- El repositorio ocupa 475,9 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- La fecha de creacion (2026-12-08) es posterior a la del conocimiento de referencia, por lo que no hay validacion independiente de la calidad de esta cuantizacion concreta.
- Los ficheros mmproj para vision no estan en este repositorio sino en el estatico; hay que descargarlos aparte para usar el modo multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Think-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Think-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Think-i1-GGUF
- Modelo Qwen4-35B-A3B original (licencia): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de quant de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
