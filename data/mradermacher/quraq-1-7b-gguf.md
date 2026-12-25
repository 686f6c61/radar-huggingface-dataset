# mradermacher/quraq-1.7b-GGUF

## Resumen
`mradermacher/quraq-1.7b-GGUF` es la distribucion cuantizada en formato GGUF del modelo `unbatch/quraq-1.7b`, un modelo orientado a reconocimiento de voz (speech-to-text) con soporte especifico para code-switching entre kazajo, ruso e ingles. Lo publica `mradermacher`, un cuantizador independiente conocido por generar versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos similares.

El modelo base cuenta con aproximadamente 1.720 millones de parametros y esta pensado para transcripcion de audio en escenarios multilingues donde los hablantes alternan entre idiomas dentro de una misma frase, algo habitual en Kazajistan y en comunidades bilingues kazajo-ruso. Los archivos GGUF permiten ejecutar el modelo en hardware de consumo sin necesidad de GPUs de datacenter.

Su relevancia radica en cubrir un nicho poco atendido (STT kazajo con code-switching) con licencia Apache 2.0 y pesos abiertos, lo que facilita su integracion en pipelines propios y su uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformers; familia indicada como quraq) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (mas mmproj en f16 y Q8_0) |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base `unbatch/quraq-1.7b`; se indica unicamente que la libreria de referencia es `transformers` y que el modelo esta orientado a speech-to-text y code-switching. La presencia de archivos `mmproj` (multi-modal supplement) sugiere una arquitectura multimodal con un proyector para entrada de audio, compatible con el formato GGUF de llama.cpp.

Respecto a los datos de entrenamiento, la model card lista los conjuntos de datos utilizados: `govnejri/kazakh_speech_mfa_punctuation`, `espnet/yodas-granary`, `farabi-lab/kazakh-stt`, `Vikhrmodels/ToneBooks` y `bond005/sova_rudevices`. No se especifica el numero total de horas de audio, la composicion exacta por idioma ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades
- Reconocimiento de voz (speech-to-text) en kazajo, ruso e ingles.
- Manejo de code-switching, es decir, cambios de idioma dentro de una misma intervencion, con especial foco en la combinacion kazajo-ruso.
- Transcripcion con puntuacion, segun se deduce del dataset `kazakh_speech_mfa_punctuation`.
- Pipeline de modalidad multimodal con proyector `mmproj` en GGUF, que permite el procesamiento de audio en llama.cpp.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de codigo.
- No se documenta soporte de thinking mode ni de salida de audio.

## Casos de uso
- Transcripcion de reuniones bilingues kazajo-ruso: el modelo puede procesar grabaciones donde los participantes alternan idiomas, aprovechando su entrenamiento especifico en code-switching.
- Subtitulado de contenido audiovisual en kazajo: adecuado para canales o plataformas locales que necesitan transcribir vídeos con terminologia en ruso e ingles.
- Atencion al cliente en call centers de Kazajistan: permite transcribir llamadas donde el cliente mezcla kazajo y ruso, con salidas que alimentan sistemas de analitica o busqueda.
- Archivado de entrevistas y documentos orales: transcripcion de material historico o periodistico en kazajo, ruso o ingles con un modelo ejecutable en local.
- Sistemas de accesibilidad en tiempo real: despliegue en edge con cuantizaciones Q4_K_M o Q5_K_M para generar subtitulos en dispositivos con recursos limitados.
- Investigacion linguistica sobre code-switching: permite anotar corpus orales y estudiar patrones de alternancia kazajo-ruso con un modelo abierto y licencia permisiva.
- Prototipado rapido de asistentes de voz: la integracion en llama.cpp o Ollama facilita pruebas de concepto sin infraestructura GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 3,5 GB (f16); las cuantizaciones recomendadas Q4_K_M y Q4_K_S ocupan ~1,2 GB, mas los 0,5-0,7 GB adicionales del proyector `mmproj`.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100); con cuantizaciones bajas cabe en GPU integradas o incluso CPU.
- Cabe en GPU de consumo: si, con amplio margen, dado que la huella es inferior a 2 GB en Q4_K_M y proyector Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF que soporten `mmproj` para audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mradermacher/quraq-1.7b-GGUF | ~1,72 B | no disponible | kk, ru, en | Apache 2.0 | GGUF | Cuantizacion del modelo base; foco en code-switching |
| unbatch/quraq-1.7b | ~1,72 B | no disponible | kk, ru, en | Apache 2.0 | transformers | Modelo fuente en precision original |
| Whisper large-v3 | ~1,55 B | no aplica (chunks de 30 s) | ~99 idiomas | MIT | safetensors, GGUF | Cobertura multilingue amplia, pero sin foco especifico en code-switching kazajo |
| Whisper small | ~244 M | no aplica | ~99 idiomas | MIT | safetensors, GGUF | Mas ligero, menor precision en idiomas de bajos recursos |

No se dispone de datos adicionales de modelos comparables especificos para STT kazajo con code-switching en la informacion proporcionada.

## Limitaciones y advertencias
- No se documentan datos de evaluacion (WER) que permitan estimar la precision real del modelo.
- La arquitectura y el contexto maximo soportado no estan publicados; esto limita el dimensionamiento de ventanas de audio largas.
- El modelo esta optimizado para kazajo, ruso e ingles; su rendimiento en otros idiomas no esta caracterizado.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de transcripcion; mradermacher marca algunas como "lower quality" en su tabla.
- La documentacion indica que los cuants con imatrix o ponderados no estaban disponibles en el momento de la publicacion, lo que puede afectar a la calidad de las cuantizaciones de baja precision.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero el modelo base (unbatch/quraq-1.7b) debe verificarse igualmente para confirmar compatibilidad legal en productos derivados.
- No se comprueba en la informacion disponible si el modelo maneja sesgos conocidos, alucinacion interpretativa ni robustez ante ruido de fondo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/quraq-1.7b-GGUF
- Modelo base: https://huggingface.co/unbatch/quraq-1.7b
- Pagina de vista rapida de cuantizaciones: https://hf.tst.eu/model#quraq-1.7b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafos comparativos de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png y https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datos de entrenamiento citados: https://huggingface.co/datasets/govnejri/kazakh_speech_mfa_punctuation, https://huggingface.co/datasets/espnet/yodas-granary, https://huggingface.co/datasets/farabi-lab/kazakh-stt, https://huggingface.co/datasets/Vikhrmodels/ToneBooks, https://huggingface.co/datasets/bond005/sova_rudevices
