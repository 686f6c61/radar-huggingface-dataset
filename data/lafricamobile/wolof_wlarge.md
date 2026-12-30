# LAfricaMobile/wolof_wlarge

## Resumen

`LAfricaMobile/wolof_wlarge` es un modelo de reconocimiento automático del habla (ASR) publicado por LAfricaMobile en Hugging Face, orientado a la transcripcion de audio en wolof. Se distribuye en formato `transformers` con pesos `safetensors` y una arquitectura basada en Whisper, segun indican las etiquetas del repositorio (`whisper`, `automatic-speech-recognition`). El nombre del checkpoint sugiere una variante "large" ajustada al wolof, aunque la model card no detalla el proceso de entrenamiento ni el dataset empleado.

El modelo cuenta con aproximadamente 1.543 millones de parametros totales segun los metadatos del Hub y un repositorio de 6,2 GB, coherente con pesos en precision de 16 bits no cuantizados. Es relevante porque el wolof es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales generales, y este tipo de checkpoints facilitan el desarrollo de aplicaciones de voz en Africa Occidental. El acceso esta restringido (gated): es necesario aceptar las condiciones en la pagina del repositorio antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR, segun etiquetas del Hub) |
| Parametros totales | 1.543.310.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper usa ventanas de audio de 30 s como maximo) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors de precision completa/sin cuantizar en el repo) |
| Idiomas soportados | no disponible (orientado a wolof por ID y nombre del modelo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper, la familia de modelos encoder-decoder de OpenAI para reconocimiento de voz, tal como reflejan las etiquetas `whisper` y la referencia al paper del propio Whisper (arXiv:1910.09700) incluida en el repositorio. Whisper procesa audio de hasta 30 segundos convertido en espectrogramas mel, los codifica con un encoder transformer y genera tokens de transcripcion de forma autoregresiva en un decoder. Con 1.543 millones de parametros, el tamano encaja con la configuracion "large" de la familia Whisper.

No hay informacion disponible sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, si se partio de un checkpoint preentrenado multilingual de Whisper o si se realizo ajuste fino supervisado o con datos sinteticos. Tampoco se documenta el uso de tecnicas de alineacion como RLHF/DPO ni innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Transcripcion de audio a texto en wolof (ASR), segun el nombre del checkpoint y el pipeline declarado del Hub.
- Posible soporte de traduccion de audio a texto si el checkpoint deriva de Whisper multilingual y conserva tareas de traduccion (no confirmado en la informacion disponible).
- Integracion directa con la libreria `transformers` y compatibilidad con `endpoints_compatible`, lo que permite desplegarlo con el pipeline `automatic-speech-recognition`.
- Capacidades de razonamiento, tool calling, function calling, agentes o vision: no disponibles; es un modelo dedicado a ASR.
- Soporte multilingue: no disponible; el modelo esta orientado al wolof.
- Modo thinking o procesamiento de audio largo por chunk: no disponible en la documentacion del repositorio.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en wolof: integrando el modelo en un pipeline de `transformers` como servicio sobre grabaciones telefonicas, se pueden generar transcripciones que despues alimentan analisis de calidad o busqueda.
- Generacion de subtitulos para contenido de radio y television en wolof: el modelo acepta audio de hasta 30 segundos por ventana, que se repiten solapadas para cubrir programas largos.
- Voz a texto en aplicaciones moviles para usuarios wolof: combina un endpoint de inferencia ASR (compatible con los servicios `endpoints_compatible` del Hub) con una interfaz de dictado.
- Documentacion clinica dictada por personal sanitario: transcripcion de notas habladas para reducir la carga administrativa, con revision humana posterior.
- Accesibilidad para personas con discapacidad auditiva: generacion automatica de subtitulos en wolof para webinarios y videollamadas alojadas en servidores propios.
- Investigacion en linguistica y recursos de bajos recursos: produccion de transcripciones etiquetadas para construir corpus en wolof y evaluar el propio modelo en dominios especificos.
- Procesamiento de encuestas telefonicas en zonas donde el wolof es el idioma vehicular: convertir respuestas de audio en texto estructurado para analisis estadistico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay tasas de error de palabra (WER) ni comparaciones publicadas en la model card o en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.543 millones de parametros, aproximadamente 3-3,5 GB en fp16 (pesos mas activaciones y cache del decoder). Los pesos en el repo ocupan 6,2 GB, lo que sugiere un almacenamiento en fp32 o fp16 con archivos adicionales.
- GPU recomendadas: A100 40 GB o H100 para inferencia por lotes de alto rendimiento; L4, A10G o T4 (16 GB) son suficientes para inferencia en fp16.
- GPU de consumo: cabe en cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4070, RTX 4090) en fp16 o int8, y tambien en tarjetas con 4-6 GB mediante cuantizacion a int8 o int4 si se generan versiones GGUF.
- Opciones de despliegue: `transformers` con el pipeline `automatic-speech-recognition`, TGI (Text Generation Inference) en versiones con soporte de audio, vLLM para modelos con capa de audio, o llama.cpp/Faster-Whisper si se convierten los pesos a formatos compatibles. El tag `endpoints_compatible` permite desplegarlo directamente en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles. En una GPU moderna se puede esperar la escala habitual de Whisper large (varios segundos por cada 30 s de audio, RTF < 1), pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| LAfricaMobile/wolof_wlarge | 1.543 M | ventana estandar de Whisper (no confirmada) | no disponible | gated en Hugging Face |
| openai/whisper-large-v3 | 1.550 M | audio de hasta 30 s por ventana | no disponible (MIT en codigo) | publico |
| openai/whisper-large-v2 | 1.550 M | audio de hasta 30 s por ventana | no disponible (MIT en codigo) | publico |
| Modelos ASR especificos para wolof de otros autores | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con Whisper large-v2/v3 es la mas natural por arquitectura y tamano; la diferencia principal radica en que `wolof_wlarge` es un ajuste o entrenamiento dedicado al wolof, pero no hay datos publicados que permitan comparar rendimiento en ese idioma.

## Limitaciones y advertencias

- No hay licencia especificada en el repositorio; no debe asumirse uso comercial libre hasta que el autor la concrete o se consulten las condiciones del acceso gated.
- El acceso restringido obliga a aceptar condiciones en Hugging Face antes de cualquier uso, incluso de investigacion.
- No existe documentacion sobre sesgos, calidad en dialectos del wolof, ruido de fondo o codigo mezclado con frances o arabe, habituales en contextos reales de Africa Occidental.
- No hay benchmarks publicados: el riesgo de alucinacion en transcripciones (texto generado que no corresponde al audio) y la tasa de error real son desconocidos.
- La cardinalidad de idiomas no esta documentada; no se puede asumir que el modelo degrade de forma controlada si recibe audio en otro idioma.
- El modelo esta orientado a ASR; no debe usarse para tareas de generacion, agentes o razonamiento.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha, por lo que no existe evidencia de comunidad ni validacion independiente.
- No se documenta el procedimiento de chunking para audio de mas de 30 segundos; habra que implementarlo (ventanas solapadas) para casos de uso con audio largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/wolof_wlarge
- Paper de Whisper (referencia incluida en el repositorio): https://arxiv.org/abs/1910.09700
- Repositorio de LAfricaMobile en Hugging Face (organizacion): https://huggingface.co/LAfricaMobile
