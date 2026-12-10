# cantonese-asr-lab/whisper-large-v2-cantonese-p2-lora

## Resumen

El modelo `whisper-large-v2-cantonese-p2-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `openai/whisper-large-v2` para la tarea de reconocimiento automatico del habla (ASR) en cantonés. Lo desarrolla el colectivo `cantonese-asr-lab`, un laboratorio centrado en el procesamiento del habla en esta lengua, y su objetivo es especializar un modelo Whisper multilingue de gran tamano en un idioma de bajos recursos como el cantonés, reduciendo el coste computacional de un ajuste fino completo.

El adaptador se distribuye como un modelo PEFT en formato safetensors y se apoya en la arquitectura encoder-decoder de Whisper large-v2, que cuenta con aproximadamente 1.550 millones de parametros y una ventana de audio de 30 segundos. Al ser un LoRA, los pesos del modelo base permanecen congelados y solo se entrenan las matrices de bajo rango, lo que permite obtener un checkpoint de muy poco tamano y facilita el despliegue combinado con el modelo base original.

Su relevancia radica en que el cantonés, a pesar de tener decenas de millones de hablantes, esta escasamente cubierto por los sistemas ASR comerciales y por el propio Whisper, cuyo rendimiento en esta variedad linguistica es sensiblemente inferior al de mandarin. Este adaptador busca cerrar esa brecha sin necesidad de reentrenar el modelo completo, y su licencia MIT permite su uso comercial siempre que se respeten las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) con adaptadores LoRA |
| Parametros totales | Aproximadamente 1.550 millones (modelo base); adaptador LoRA de bajo rango con tamano no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (Whisper large-v2) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Cantonés (yue) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aprovecha la arquitectura de Whisper large-v2, un transformer encoder-decoder entrenado por OpenAI sobre 680.000 horas de audio supervisado y 117.000 horas adicionales multilingues. El encoder procesa espectrogramas mel de 80 canales en ventanas de 30 segundos, y el decoder genera transcripciones autorregresivamente con tokens de idioma y tarea. Sobre esta base, el LoRA introduce matrices de descomposicion de bajo rango en las capas de atencion y proyeccion, lo que permite adaptar el modelo al cantonés manteniendo congelados los pesos originales.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o decodificacion especulativa. El sufijo `p2` en el nombre del checkpoint sugiere una segunda fase o iteracion de entrenamiento dentro del pipeline del laboratorio, pero no se especifica su significado exacto. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso estandar de PEFT.

## Capacidades

- Reconocimiento automatico del habla en cantonés, incluyendo transcripcion de audio a texto en caracteres chinos.
- Soporte secundario de chino (zh) segun los metadatos del modelo, aunque el foco principal es el cantonés.
- Funcionamiento como adaptador sobre Whisper large-v2, heredando las capacidades de transcripcion, deteccion de idioma y traduccion del modelo base.
- Procesamiento de audio en ventanas de 30 segundos, con posibilidad de segmentacion para audios mas largos mediante pipelines externos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, dado que es un modelo puramente ASR.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y entrevistas en cantonés: el adaptador puede integrarse en pipelines de ASR para convertir grabaciones de audio en texto, aprovechando la ventana de 30 segundos de Whisper y la segmentacion automatica para audios de mayor duracion.
- Subtitulado automatico de contenido audiovisual en cantonés: util para plataformas de video y creadores que necesitan generar subtitulos en esta variedad linguistica, donde los modelos genericos rinden peor.
- Atencion al cliente en centros de llamadas de habla cantonesa: permite transcribir conversaciones telefonicas para analisis de calidad, busqueda de texto completo o generacion de resumentes posteriores.
- Investigacion linguistica y sociolinguistica: facilita la creacion de corpus transcritos de cantonés para estudios de fonetica, lexico o variacion dialectal, con un coste computacional reducido al ser un adaptador.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de eventos, clases o conferencias impartidas en cantonés.
- Digitalizacion de archivos sonoros historicos: transcripcion de grabaciones en cantonés conservadas en archivos, bibliotecas o emisoras, donde el ajuste especifico del idioma mejora la precision frente al modelo base.
- Integracion en asistentes de voz locales: al ser un LoRA pequeno, puede combinarse con el modelo base en despliegues con recursos limitados para aplicaciones de dictado o comandos de voz en cantonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper large-v2 en precision fp16 requiere aproximadamente 3-4 GB de VRAM; el adaptador LoRA anade un consumo minimo adicional, por lo que el conjunto completo se mantiene en torno a 4-5 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A5000 para uso en produccion moderada.
- Cabe en GPUs de consumo: si, en tarjetas con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060 Ti o superiores, siempre que se cargue el modelo en fp16 o cuantizado.
- Opciones de despliegue: vLLM no soporta directamente Whisper; se recomienda usar Hugging Face Transformers con PEFT, el pipeline de `automatic-speech-recognition`, faster-whisper para inferencia optimizada, o servidores como TGI con soporte de audio y adaptadores. Ollama y llama.cpp no estan orientados a modelos ASR de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware, de la duracion del audio y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v2-cantonese-p2-lora | ~1.550 M (base) + LoRA | 30 s | yue, zh | MIT | Gated en Hugging Face |
| openai/whisper-large-v2 | ~1.550 M | 30 s | Multilingue (99 idiomas) | MIT | Abierto en Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s | Multilingue (99 idiomas) | MIT | Abierto en Hugging Face |
| whisper-small | ~244 M | 30 s | Multilingue | MIT | Abierto en Hugging Face |

La comparativa se limita a la familia Whisper, ya que no se dispone de informacion sobre adaptadores LoRA equivalentes para cantonés en los datos proporcionados. Frente a whisper-large-v2 sin ajustar, este adaptador deberia ofrecer mejor precision en cantonés a costa de un checkpoint adicional de pequeno tamano; frente a whisper-large-v3, este ultimo incorpora mejoras generales de entrenamiento y mayor cobertura linguistica, aunque no esta especializado en cantonés.

## Limitaciones y advertencias

- El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo, lo que puede limitar la automatizacion en pipelines de CI/CD.
- Al ser un adaptador LoRA, requiere cargar el modelo base `openai/whisper-large-v2` de forma conjunta; no es un modelo autonomo.
- La ventana de audio esta limitada a 30 segundos por inferencia, por lo que audios largos requieren segmentacion externa y pueden acumular errores en las fronteras.
- El rendimiento en chino (zh) es secundario y no esta cuantificado; no se recomienda su uso como modelo general de mandarin.
- No se documentan sesgos especificos, pero al entrenarse sobre datos de cantonés podria presentar sesgos dialectales o de registro segun la composicion del corpus, que no se detalla.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos con ruido, silencios o audio musical, donde pueden generarse transcripciones inventadas.
- Aunque la licencia del adaptador es MIT, el uso comercial debe respetar tambien la licencia del modelo base y las condiciones de acceso del repositorio gated.
- No se dispone de informacion sobre el volumen ni la calidad de los datos de entrenamiento, lo que impide evaluar su robustez en dominios especificos como audio telefonico o habla con acento marcado.
- El numero de descargas (10) y de likes (0) es muy bajo, lo que sugiere poca validacion comunitaria y ausencia de pruebas independientes.

## Enlaces

- [Hugging Face: cantonese-asr-lab/whisper-large-v2-cantonese-p2-lora](https://huggingface.co/cantonese-asr-lab/whisper-large-v2-cantonese-p2-lora)
- [Modelo base: openai/whisper-large-v2](https://huggingface.co/openai/whisper-large-v2)
- [Paper de Whisper (Radford et al., 2022)](https://arxiv.org/abs/2212.04356)
- [Repositorio de PEFT](https://github.com/huggingface/peft)
- [Documentacion de Whisper en Transformers](https://huggingface.co/docs/transformers/model_doc/whisper)
