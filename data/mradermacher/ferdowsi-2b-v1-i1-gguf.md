# mradermacher/ferdowsi-2b-v1-i1-GGUF

## Resumen

`mradermacher/ferdowsi-2b-v1-i1-GGUF` es la version cuantizada en formato GGUF con metodos imatrix (I-quants) del modelo `ClueyLabs/ferdowsi-2b-v1`, un modelo bilingue persa-ingles de aproximadamente 2.000 millones de parametros desarrollado por ClueyLabs y etiquetado como "research-preview". La ficha de Hugging Face lo asocia a la familia Qwen3.5 y declara soporte de tool calling y etiquetas think, lo que apunta a un modelo compacto orientado a razonamiento y uso como agente.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia local en entornos con recursos limitados, incluyendo despliegue con llama.cpp, Ollama o vLLM (la model card enlaza a documentacion de vLLM y al tag `safetensors` del modelo base). El repositorio aqui descrito no contiene pesos completos ni el modelo base: unicamente los ficheros GGUF generados a partir de la version original.

Su relevancia actual es limitada pero concreta: llena el hueco de modelos pequenos con competencia solida en farsi, un idioma poco cubierto por los lanzamientos mainstream, y permite ejecucion en GPU de consumo. El repositorio es muy reciente (creado el 24 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card lo asocia a la familia qwen3.5; no se detalla la arquitectura interna) |
| Parametros totales | 2B (aproximadamente; los metadatos del Hub reportan 858.118 como conteo parcial de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF I-quants con imatrix: Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL |
| Idiomas soportados | Persa (farsi, `fa`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (I-quants generados con imatrix); el modelo base se publica en safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de ajuste (RLHF, DPO u otras). Los metadatos de la ficha lo asocian a `qwen3.5` y lo etiquetan como `bilingual`, `tool-calling`, `thinking` y `research-preview`, lo que sugiere una arquitectura transformer densa de la familia Qwen con capacidades de razonamiento interno (etiquetas think) y de invocacion de herramientas, pero no se proporcionan detalles tecnicos concretos.

La model card de esta ficha corresponde a la cuantizacion realizada por mradermacher: cuantizacion ponderada con matriz de importancia (imatrix) del repositorio `ClueyLabs/ferdowsi-2b-v1`, etiquetada internamente como `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. Se ofrece tambien un fichero `imatrix.gguf` (0,1 GB) para que usuarios avanzados generen sus propias cuantizaciones. Los modelos estaticos (no imatrix) se publican en el repositorio hermano `mradermacher/ferdowsi-2b-v1-GGUF`. La model card indica que es un modelo de vision y que los ficheros `mmproj` (si existieran) residen en el repositorio estatico.

## Capacidades

- Generacion de texto bilingue persa (farsi) e ingles.
- Razonamiento con modo de pensamiento (etiquetas think), segun los tags de la model card.
- Tool calling / function calling, segun los tags de la model card.
- Capacidad multimodal potencial: la model card afirma que es un modelo de vision y remite a los ficheros `mmproj` del repositorio estatico, aunque no se proporcionan detalles ni ejemplos.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue mediante vLLM y llama.cpp.
- No se documentan capacidades de codigo, matematicas, audio ni otras tareas especificas.

## Casos de uso

- Atencion al cliente en farsi: un modelo bilingue de 2B permite desplegar un asistente de primera linea para usuarios iranies con latencia baja en GPU de consumo, gestionando preguntas frecuentes y escalando a modos mas potentes cuando haga falta.
- Traduccion persa-ingles de baja latencia: util en sistemas de mensajeria, foros o pipelines de preprocesado donde el volumen es alto y no se justifica un modelo grande.
- Extraccion de informacion estructurada con tool calling: llamada a funciones JSON en aplicaciones de back-office en farsi, aprovechando el soporte declarado de function calling.
- Asistente local de escritorio para usuarios iranies: ejecucion en portatil con GPU de 8-12 GB mediante Ollama o llama.cpp, sin dependencia de la nube.
- Razonamiento encadenado ligero (etiquetas think) para tareas de clasificacion y toma de decisiones en pipelines automatizados donde el modelo grande es demasiado caro.
- Onboarding de investigacion: modelo compacto para experimentos academicos sobre modelos bilingues de bajo coste y para evaluar el comportamiento de la familia Qwen3.5 en persa.
- Filtrado y moderacion de contenido en foros en farsi: clasificacion de mensajes con contexto moderado y despliegue en CPU/GPU mixto segun carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,0-1,5 GB para cuantizaciones Q2_K/IQ2 y Q3_K_S (2B parametros en 2-3 bits), 2,0-2,5 GB para Q4_K_M, 3,0-3,5 GB para Q5_K_M y Q6_K. Los Q2 necesitan menos de 1 GB de pesos, mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas puede ejecutar Q4/Q5 con comodidad. Una RTX 3060/4060 (8-12 GB), RTX 4070/4090 sobran para ejecutar el modelo a varias veces por encima de su capacidad. A100/H100 solo tienen sentido con alta concurrencia o cargas binballado.
- Tambien ejecuta en CPU pura en cuantizaciones Q4_0 o Q4_K_M con llama.cpp, aunque con throughput bajo (estimaciones tipicas de 5-20 tokens/s en CPU de escritorio, dependiendo del procesador y de la cuantizacion; no confirmado para este modelo).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio y vLLM (el modelo base usa safetensors; para vLLM se recomienda usar el repositorio original `ClueyLabs/ferdowsi-2b-v1`). TGI mediante la version safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mradermacher/ferdowsi-2b-v1-i1-GGUF` (este) | aprox. 2B | no disponible | fa, en | Apache 2.0 | GGUF (imatrix); base en safetensors |
| `ClueyLabs/ferdowsi-2b-v1` (modelo base) | aprox. 2B | no disponible | fa, en | Apache 2.0 | safetensors |
| Qwen2.5-1.5B / 3B | 1,5-3B | 32K (segun version) | multilingue amplio (incluye persa) | Apache 2.0 / Qwen Research | GGUF, safetensors, vLLM, Ollama |
| Llama 3.2 3B | 3B | 128K | multilingue (persa limitado) | Llama Community License (restringida) | GGUF, safetensors |

Nota: los datos de Qwen2.5 y Llama 3.2 se incluyen como referencia de categoria; no se han publicado comparativas directas con `ferdowsi-2b-v1` en la informacion disponible. No se dispone de resultados de benchmarks para este modelo.

## Limitaciones y advertencias

- Modelo etiquetado como `research-preview`: no hay garantia de estabilidad ni de soporte a largo plazo, y el repositorio lleva pocas horas publicado en el momento de la consulta.
- No se han publicado benchmarks, por lo que el rendimiento real (especialmente en persa y en tool calling) no esta validado de forma publica.
- Sesgos conocidos no documentados en la informacion disponible; al ser un modelo pequeno y entrenado en un corpus bilingue limitado, es probable que tenga sesgos hacia contenido persa irani y hacia las caracteristicas del dataset de entrenamiento, pero no hay confirmacion.
- Riesgo de alucinacion alto en tareas de conocimiento factual por el tamano (2B) y la ausencia de datos de entrenamiento publicados; no recomendado para tareas criticas sin validacion humana.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales por parte del cuantizador; sin embargo, el modelo base puede tener terminos propios que conviene verificar en el repositorio `ClueyLabs/ferdowsi-2b-v1` antes de produccion.
- La afirmacion de que es un modelo de vision procede de una nota generica del cuantizador; no hay confirmacion tecnica de capacidades multimodales en la informacion disponible. Los ficheros `mmproj`, si existen, solo estan en el repositorio estatico.
- No se especifica la longitud de contexto, por lo que no se puede garantizar su uso en tareas de contexto largo; asumir un limite conservador hasta validar.
- El conteo de parametros de los metadatos del Hub (858.118) no coincide con el nombre "2B" y es probablemente parcial o erroneo; conviene verificar en el modelo base.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/ferdowsi-2b-v1-i1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Repositorio de cuantizaciones estaticas (referenciado en la model card): https://huggingface.co/mradermacher/ferdowsi-2b-v1-GGUF
- Vista general y lista de descargas del cuantizador: https://hf.tst.eu/model#ferdowsi-2b-v1-i1-GGUF
- Consultas y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Repositorio de formatos GGUF/llama.cpp: https://github.com/ggerganov/llama.cpp (no citado en la model card; referencia general)
