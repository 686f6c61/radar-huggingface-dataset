# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF es un conjunto de cuantizaciones GGUF publicadas por el usuario mradermacher sobre el modelo ajustado feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel. Se presenta como una variante derivada de Qwen4 denominada 35B-A3B, con arquitectura MoE y tres mil millones de parametros activos segun la nomenclatura del nombre, orientada a escritura creativa, novela china y contenido sin filtro de moderacion. El autor del ajuste la describe con las etiquetas lora y sft.

Su interes practico es el habitual en los reempaquetados de mradermacher: hace accesible el modelo original en llama.cpp con una matriz amplia de cuantizaciones estaticas (Q2_K hasta Q8_0, mas IQ4_XS y ficheros mmproj multimodales), de modo que pueda ejecutarse en hardware local. El repo acumula 7177 descargas y un unico like, y ocupa 406,9 GB en total.

La ficha documenta unicamente los datos publicados en la informacion disponible; el autor original no proporciona detalles de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE segun etiquetas del modelo; detalle arquitectonico no disponible |
| Parametros totales | 35B segun nomenclatura (recuento sin verificar) |
| Parametros activos | 3B segun nomenclatura (no disponible como dato verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (estaticos); modelo base en transformers |

## Arquitectura y entrenamiento
El modelo del que deriva esta etiquetado como Qwen4, MoE, lora y sft, y ajustado sobre el modelo base feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel. La nomenclatura 35B-A3B sugiere una mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pero la model card no detalla dimensiones de capa, configuracion de expertos, atencion ni mecanismos adicionales.

No hay informacion sobre tokens de entrenamiento, composicion del dataset, proceso de RLHF/DPO ni sobre el mecanismo de "abliteration" o eliminacion de rechazos que sugiere el nombre. Tampoco se documenta el proceso de cuantizacion mas alla de la lista de ficheros publicados; las cuantizaciones ponderadas con imatrix se ofrecen en un repositorio aparte.

## Capacidades
- Escritura creativa y generacion narrativa larga, con enfasis declarado en novela china.
- Generacion de contenido sin filtros de moderacion ("uncensored"), por indicacion expresa del titular.
- Idiomas: chino (zh) e ingles (en); no se documenta soporte de castellano.
- Capacidad multimodal probable: el repo incluye ficheros mmproj-Q8_0 y mmproj-f16 como suplemento multimodal, aunque la model card no la detalla.
- Soporte de tool calling, razonamiento multi-paso y modo "thinking": no disponible en la informacion proporcionada.
- Etiquetas de conversacion ("conversational") y compatibilidad con endpoints.

## Casos de uso
-Generacion de novelas y ficcion serializada en chino o ingles: el modelo esta ajustado explicitamente para creative-writing y chinese-novel, por lo que encaja en pipelines de redaccion por capitulos.
- Escritura creativa para adultos sin moderacion: el ajuste se anuncia como uncensored, adecuado para autores que necesitan contenido que los modelos comerciales rechazan.
- Traduccion y adaptacion narrativa zh-en: el soporte bilingue permite reescribir textos entre ambos idiomas manteniendo estilo.
- Prototipado local en llama.cpp: al publicarse en GGUF y con cuantizaciones desde 25,3 GB, puede ejecutarse en estaciones de trabajo o servidores propios sin API externa.
- Experimentacion academica con modelos abliterados: sirve para estudiar efectos de la eliminacion de rechazos en modelos MoE.
- Generacion asistida en entornos sin conexion: un unico fichero GGUF permite desplegar el modelo en máquinas aisladas con hardware de 48-64 GB de VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada a partir de los tamanos de fichero publicados: Q2_K 25,3 GB; Q3_K_S 27,5 GB; Q4_K_S 34,8 GB; Q4_K_M 36,1 GB; Q5_K_M 40,9 GB; Q6_K 51,1 GB; Q8_0 59,5 GB. A ello hay que sumar unos 0,7-1,0 GB si se usa el fichero mmproj.
- Cabe en GPUs de consumo solo con cuantizaciones bajas y offload parcial: RTX 3090/4090 de 24 GB no puede cargar el modelo completo en un solo dispositivo; requieren reparto de capas en CPU/GPU o configuraciones multi-GPU.
- GPUs de centro de datos recomendadas para cargar completo: A6000 (48 GB) con Q4, H100/L40 de 80 GB con Q5-Q8, o pares de A100 40/80 GB.
- Opciones de despliegue: llama.cpp y Ollama (formato nativo GGUF), con soporte de endpoints compatibles; vLLM y TGI no son formatos nativos de este repo.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del reparto de capas y de la cuantizacion elegida.

## Comparativa con modelos similares
No disponible: no se documentan modelos comparables de la misma familia ni variantes oficiales con datos medibles.

## Limitaciones y advertencias
- Contenido potencialmente sensible: la model card incluye la etiqueta "not-for-all-adversaries" implicita en "not-for-all-audiences" y el nombre declara contenido NSFW; no apto para produccion orientada a publico general.
- El ajuste "abliterated" busca eliminar rechazos; los efectos colaterales de esta tecnica sobre calidad y coherencia no han sido documentados.
- Riesgo de alucinacion no cuantificado; al ser un ajuste de escritura creativa no orientado a tareas factuales, no es recomendable para QA o datos verificables sin revision.
- Cobertura linguistica limitada a zh y en; no se documenta castellano.
- Licencia apache-2.0 declarada en el repo, pero no se aclaran las condiciones del ajuste original ni de los datos de entrenamiento de la variante "uncensored".
- Parametros y arquitectura sin verificar: la advertencia del propio HF indica recuento no verificado; no debe usarse el nombre como fuente fiable de tamanos.
- Un unico like y pocas senales de validacion comunitaria; el modelo no cuenta con evidencia de evaluacion independiente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF
- Modelo base del ajuste: https://huggingface.co/feng-ai-1022/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-NSFW-Novel-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
