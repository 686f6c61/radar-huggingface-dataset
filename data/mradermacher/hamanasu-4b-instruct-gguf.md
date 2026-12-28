# mradermacher/Hamanasu-4B-Instruct-GGUF

## Resumen

Hamanasu-4B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Delta-Vector/Hamanasu-4B-Instruct, un fine-tune de 4.512.746.560 parametros orientado a roleplay, escritura creativa e instrucciones generales. La cuantizacion la publica mradermacher, que distribuye tanto cuantizaciones estaticas (este repositorio) como cuantizaciones con imatrix (en un repositorio separado), listas para usarse en llama.cpp, Ollama y otros motores que consumen GGUF.

El modelo es relevante porque permite ejecutar un LLM de 4B con capacidad conversacional y de roleplay en hardware de consumo, con tamanos que van desde 1,9 GB en Q2_K hasta 9,1 GB en f16. La informacion disponible no detalla la arquitectura interna ni la longitud de contexto del modelo base, por lo que estos datos se marcan como no disponibles.

Este fichero documenta exclusivamente la version cuantizada; para detalles de entrenamiento y del modelo original conviene consultar la model card de Delta-Vector/Hamanasu-4B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del tag `qwen` y la libreria `transformers`; no detallada en la informacion disponible) |
| Parametros totales | 4.512.746.560 (~4,5B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas variantes imatrix en repositorio separado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado con `convert_type: hf` y cuantizacion v2) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base mas alla de inferir, por los tags (`qwen`) y la libreria (`transformers`), que se trata de un modelo de familia Qwen con aproximadamente 4,5B de parametros. No se indica si utiliza atencion lineal, GQA, decodificacion especulativa ni otras innovaciones tecnicas concretas.

Los datasets listados en la model card sugieren un pipeline de fine-tuning sobre instrucciones, roleplay, razonamiento y matematicas: Helpsteer-3-Filtered, GSM8K-R1-filtered, Hydrus-R1-Thinking-Sharegpt, Hydrus-SonnetOrca, Hydrus-HelpSteer2, Claude-Instruct-5K, Dans-MemoryCore-CoreCurriculum-Small, ARES-ShareGPT, Hydrus-Instruct-SmolTalk, Hydrus-Chat_error-Pure-Dove-sharegpt, Claude-Instruct-2.7K y Assistantmaxx-Tulu3-IF. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a conversacion y asistencia.
- Roleplay y escritura creativa (tags explicitos `roleplay` y `storywriting`).
- Respuesta a instrucciones generales, apoyada en datasets como Tulu3-IF y HelpSteer2.
- Razonamiento matematico, sugerido por la inclusion de GSM8K-R1-filtered y Hydrus-R1-Thinking-Sharegpt; no se detalla si se trata de un modo de razonamiento explicito con etiquetas think o de datos de entrenamiento.
- Gestion de memoria conversacional y contexto prolongado, sugerida por el dataset Dans-MemoryCore-CoreCurriculum-Small; la longitud de contexto exacta no esta disponible.
- Soporte multi-turno conversacional, segun la naturaleza ShareGPT de varios datasets.
- Capacidad multilingue: limitada al ingles segun el campo `language`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso extensivo: no se documenta.
- Vision o audio: no disponibles.

## Casos de uso

- Chatbots de compania y roleplay: el modelo esta afinado con datos especificos de roleplay y escritura creativa, lo que lo hace adecuado para personajes con estilo y voz consistentes en aplicaciones de entretenimiento o ficcion interactiva.
- Escritura asistida de narrativa: con 4,5B de parametros y cuantizacion Q4_K_M de 2,9 GB, puede ejecutarse localmente para generar borradores de historias, dialogos y continuaciones en tiempo real.
- Asistente personal en ingles sobre hardware modesto: su tamano permite ejecutarlo en portatiles con CPU o GPU con 4-6 GB de VRAM, sirviendo como asistente conversacional sin dependencia de la nube.
- Generacion de respuestas en aplicaciones de productividad: datasets como Tulu3-IF y Claude-Instruct-5K sugieren capacidad de seguir instrucciones, util en flujos de resumen o reescritura, aunque el idioma soportado es solo ingles.
- Experimentacion con modelos cuantizados: el repositorio permite comparar 12 niveles de cuantizacion (desde Q2_K hasta f16) en el mismo modelo, util para investigar el impacto de la cuantizacion en la calidad percibida.
- Prototipado de aplicaciones conversacionales con memoria: la inclusion de Curriculo de MemoryCore sugiere tolerancia a contextos conversacionales largos, adecuada para prototipos de asistentes con historial extenso, aunque la ventana exacta no esta disponible.
- Educacion e investigacion sobre fine-tuning: documentar dataset por dataset los datos usados permite reproducir o iterar sobre el proceso de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en funcion de la cuantizacion (pesos en disco, mas overhead de contexto y KV cache):
  - Q2_K: 1,9 GB.
  - Q3_K_M / Q3_K_L: 2,4 - 2,6 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 2,7 - 2,9 GB (el propio autor recomienda Q4_K_S y Q4_K_M como "fast, recommended").
  - Q5_K_S / Q5_K_M: 3,3 GB.
  - Q6_K: 3,8 GB ("very good quality").
  - Q8_0: 4,9 GB ("fast, best quality").
  - f16: 9,1 GB ("16 bpw, overkill").
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares en cualquiera de las cuantizaciones. En GPUs de datacenter (A100, H100) funcionaria sobradamente, aunque no aporta ventaja frente a GPUs de consumo para este tamano. Tambien cabe en GPUs con 6-8 GB usando Q4_K_M o Q5_K_M.
- Tambien es viable en CPU al ser GGUF, arrancando desde quantizaciones Q3 o Q4.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (por ejemplo, LM Studio, llama-cpp-python). El autor recomienda usar los README de TheBloke para instrucciones de carga y concatenacion de ficheros multiparte.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se proporcionan datos de otros modelos en la informacion disponible. A nivel estructural, los comparables mas directos serian otros fine-tunes de 4B en formato GGUF orientados a roleplay (de familias Qwen o Llama), pero no se ha facilitado informacion verificada para realizar una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamanasu-4B-Instruct-GGUF | 4,5B | No disponible | GGUF | No disponible | Hugging Face (este repo) |
| Otros 4B GGUF de roleplay | No disponible | No disponible | GGUF | No disponible | No disponible |
| Modelo base Delta-Vector/Hamanasu-4B-Instruct | ~4,5B | No disponible | safetensors (inferido) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan; al estar entrenado principalmente con dataset en ingles, es esperable un sesgo linguistico anglosajon.
- Riesgo de alucinacion: como cualquier LLM de 4,5B, puede inventar hechos; no hay evaluacion publica que mida este riesgo.
- Idioma: soporta unicamente ingles; no esta verificado su comportamiento en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta disponible, lo que limita planificar aplicaciones dependientes de ventana larga.
- Licencia: no disponible; antes de usarlo en produccion comercial es imprescindible consultar la model card del modelo base (Delta-Vector/Hamanasu-4B-Instruct) para conocer los terminos (p. ej. si hereda la licencia Apache 2.0 de Qwen).
- La cuantizacion Q2_K y Q3_K_M reducen la calidad; el autor advierte explicitamente "lower quality" para Q3_K_M y recomienda Q4_K_S o Q4_K_M para un equilibrio razonable.
- Es una cuantizacion de terceros (mradermacher), no la version oficial del autor del modelo; para aplicaciones criticas conviene contrastar frente al modelo original.
- El repositorio ocupa 40,6 GB en total; la descarga y el almacenamiento de todos los cuantos requieren espacio significativo.
- No esta documentado si el modelo dispone de tool calling o soporte de agentes; no asumir estas capacidades sin probarlas.
- El campo Pipeline del Hub figura como no disponible, lo que indica que la integracion automatica de la libreria no se ha configurado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hamanasu-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Hamanasu-4B-Instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Hamanasu-4B-Instruct-i1-GGUF
- Guia sobre uso de GGUF (referencia citada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ sobre peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (referencia): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (referencia): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina del proveedor de la cuantizacion: https://www.nethype.de/
