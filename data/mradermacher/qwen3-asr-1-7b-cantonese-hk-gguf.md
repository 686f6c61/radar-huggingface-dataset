# mradermacher/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-GGUF es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla koelony/Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino de la familia Qwen3-ASR orientado al cantonés de Hong Kong (yue-HK) con soporte de cambio de codigo entre cantonés, mandarin y ingles. La cuantizacion corre a cargo de mradermacher y se publica bajo la misma licencia Apache 2.0 del modelo base.

El modelo resuelve el problema de la transcripcion de voz en una variante linguistica poco cubierta por los sistemas ASR generalistas: el cantonés hablado en Hong Kong, con abundante mezcla de terminos en ingles y mandarin, que degrada de forma notable la precision de los modelos entrenados principalmente en ingles o mandarin estandar. Con 1.720.574.976 parametros, el tamano es manejable en equipos de consumo una vez cuantizado.

La relevancia practica de esta publicacion radica en que permite desplegar el modelo con llama.cpp, Ollama o cualquier runtime compatible con GGUF sin GPU de gran formato, y que la comunidad dispone de cuantizaciones desde Q2_K (0,9 GB) hasta f16 (3,5 GB), ademas de los ficheros mmproj necesarios para el procesamiento multimodal del audio. La pagina del repositorio registra 472 descargas y fue creada el 11 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3-ASR, audio a texto) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | yue (cantonés), zh (mandarin), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers como biblioteca declarada) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Por el identificador de la familia (Qwen3-ASR) y por la presencia de ficheros mmproj se deduce que se trata de un modelo de reconocimiento del habla multimodal que recibe audio y emite texto, pero no se especifican detalles de la torre de audio, el codificador de texto ni la ventana de contexto efectiva.

No hay informacion sobre el numero de tokens de audio o texto empleados en el entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni las tecnicas de ajuste aplicadas para el dominio yue-HK. La unica informacion sobre la cuantizacion indica que las conversiones son estaticas (convert_type: hf) y que no habia cuantizaciones con imatrix o ponderadas disponibles en el momento de la publicacion. La model card sugiere consultar la documentacion de TheBloke sobre GGUF para el manejo de ficheros multiparte, aunque en este caso todos los quants son de un solo fichero segun la tabla.

## Capacidades

- Transcripcion de voz a texto en cantonés de Hong Kong (yue-HK), con tratamiento especifico del code-switching con mandarin e ingles.
- Reconocimiento de habla multilingue limitado a los tres idiomas declarados (yue, zh, en).
- Entrada multimodal de audio gestionada mediante los ficheros mmproj (multi-modal supplement) en cuantizacion Q8_0 o f16.
- Integracion declarada con ComfyUI (tag comfyui) y con endpoints compatibles (tag endpoints_compatible).
- No hay evidencia en la informacion disponible de soporte de tool calling, razonamiento multi-paso, capacidades de agente, vision ni otros modos especiales.

## Casos de uso

- Transcripcion de reuniones y llamadas en Hong Kong: el modelo trata de forma nativa el cantonés con inserciones frecuentes de vocabulario profesional en ingles (terminologia financiera, juridica y tecnica), un patron habitual en entornos corporativos de la region que otros ASR confunden o deletrean mal.
- Subtitulado y archivado de contenido audiovisual: series, podcasts y videos en cantonés pueden transcribirse en local con cuantizaciones Q4_K_M (1,2 GB), lo que permite procesar lotes grandes en una sola maquina sin coste por minuto de API.
- Atencion al cliente y centros de contacto: la transcripcion de grabaciones de llamadas con mezcla de cantonés, mandarin e ingles se vuelve viable en infraestructura propia, sin enviar audio de clientes a servicios en la nube.
- Sistemas de voz a texto para asistentes en entornos ComfyUI: el tag comfyui indica que el modelo se puede integrar en flujos de generacion audiovisual para alimentar prompts de texto a partir de narracion hablada.
- Evaluacion de calidad de grabaciones y analisis de encuestas de voz: transcripcion por lotes para extraer respuestas abiertas de entrevistas telefonicas, con la ventaja de que el modelo admite el registro oral del cantonés.
- Aplicaciones de accesibilidad: generacion de subtitulos en tiempo casi real en dispositivos sin GPU dedicada, usando cuantizaciones Q4_K_S o Q4_K_M y ejecucion en CPU mediante llama.cpp u Ollama.
- Exploracion e investigacion en ASR: el modelo sirve como punto de partida para experimentos de dominio sobre variantes locales de chino, al ser un ajuste fino sobre la familia Qwen3-ASR con cuantizaciones de amplia cobertura de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card tan solo incluye referencias generales sobre la perdida de calidad entre tipos de cuantizacion (grafica de ikawrakow y nota de Artefact2), sin metricas de WER, MMLU ni de reconocimiento de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB con Q2_K, 1,2 GB con Q4_K_M, 1,9 GB con Q8_0 y 3,5 GB con f16, a los que se suma el fichero mmproj (0,5 GB en Q8_0, 0,7 GB en f16). En la practica, el consumo total ronda los 1,5 a 4,5 GB segun la configuracion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con margen. Una RTX 4090 o A100 permite f16 con holgura y varios flujos concurrentes.
- Cabe en GPU de consumo: si, en modelos desde 4 GB de VRAM con cuantizaciones Q4_K_M o inferiores; tambien en CPU con llama.cpp, donde la latencia dependera del tipo de procesador y del tamanio del audio.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime que cargue GGUF con soporte de mmproj; la biblioteca declarada en los metadatos es transformers, por lo que el modelo base original puede cargarse tambien con ella.
- Latencia y throughput estimados: no disponible. La model card no aporta tiempos de inferencia ni mediciones de velocidad por token o por minuto de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF (este) | 1,72 mil millones | no disponible | yue, zh, en | apache-2.0 | GGUF | Cuantizado por mradermacher; 472 descargas |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK (base) | 1,72 mil millones | no disponible | yue, zh, en | apache-2.0 | safetensors (presumiblemente) | Modelo original en transformers |
| Whisper large-v3 | 1,55 mil millones | no aplica | multilingue (sin cantonés especializado) | MIT | safetensors / GGUF via terceros | Referencia general para ASR, sin ajuste especifico a yue-HK |
| Whisper small | 244 millones | no aplica | multilingue | MIT | safetensors / GGUF via terceros | Mucho mas ligero, pero cobertura limitada del cantonés |

La comparativa con Whisper se ofrece como referencia de categoria (ASR), no como evaluacion de rendimiento: no hay datos de WER en la informacion proporcionada para establecer una comparacion cuantitativa. Otras alternativas especificas para cantonés no aparecen en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni el comportamiento del modelo ante habla con ruido, acentos regionales distintos del cantonés de Hong Kong o dialectos del area del delta del rio de las Perlas.
- No hay datos de tasa de alucinacion ni de errores en segmentos con silencio o musica; en ASR cuantizado a Q2_K o Q3 es esperable una degradacion apreciable de la calidad.
- La longitud de contexto y la duracion maxima de audio procesable no se indican, lo que obliga a validar el comportamiento con archivos largos antes de usar el modelo en produccion.
- Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el propio autor como de menor calidad; para produccion se recomienda Q4_K_M o superiores.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones relevantes, pero debe verificarse el aviso de licencia del modelo base koelony/Qwen3-ASR-1.7B-Cantonese-HK.
- No se dispone de cuantizaciones con imatrix o ponderadas para este modelo, lo que puede afectar la calidad relativa frente a otras familias con esos quants disponibles.
- El ajuste esta orientado al cantonés de Hong Kong: el rendimiento en cantonés de otras regiones (Guangdong, Macao) o en chino estandar no esta documentado.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Modelo base: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Pagina de descargas y vision general de quants: https://hf.tst.eu/model#Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Guia de uso de GGUF (TheBloke, referencia para concatenar ficheros multiparte): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Relacion de solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Nota de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del patrocinador del autor: https://www.nethype.de/
