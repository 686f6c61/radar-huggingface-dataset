# capacit-ai/saga-2-m

## Resumen

Saga-2-m es un modelo de reconocimiento automatico del habla (ASR) especializado en danes, desarrollado por capacit-ai. Se trata de un sistema de transcripcion de audio a texto construido sobre una arquitectura hibrida que combina un codificador de audio de tipo Whisper con un decodificador basado en Qwen3 (el tag `wqwen` del repositorio asi lo indica). Con aproximadamente 1.240 millones de parametros, el modelo esta disenado para ofrecer transcripciones de alta calidad en danes tanto en habla leida como en conversacion espontanea.

El modelo resuelve un problema concreto: la escasez de sistemas ASR de calidad para lenguas de menor representacion como el danes. Frente a los modelos multilingues generalistas, Saga-2-m se ha ajustado especificamente sobre corpus daneses como FTSpeech, CoRal, FLEURS y Common Voice, lo que se traduce en tasas de error significativamente menores en dominios conversacionales y de lectura en voz alta.

Es relevante ahora porque los resultados declarados por el autor muestran un WER de 6,08 en FTSpeech y de 7,14 en Common Voice Danish, cifras competitivas para un modelo de este tamano. No obstante, su licencia CC BY-NC 4.0 restringe el uso comercial y el acceso esta limitado (gated), lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida encoder-decoder: codificador de audio tipo Whisper con decodificador basado en Qwen3 (tag `wqwen`) |
| Parametros totales | 1.238.266.880 (aprox. 1,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Danes (da) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | Safetensors |
| Pipeline | Automatic speech recognition |
| Tamano del repositorio | 2,5 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de audio de inspiracion Whisper, encargado de transformar la senal acustica en representaciones latentes, con un decodificador de lenguaje basado en Qwen3, que genera la transcripcion textual. El tag `wqwen` apunta a este emparejamiento Whisper-Qwen, un patron cada vez mas habitual para aprovechar la capacidad linguistica de los LLM en tareas de reconocimiento de voz. El modelo cuenta con aproximadamente 1.240 millones de parametros y se distribuye unicamente en formato safetensors.

El ajuste se ha realizado sobre un conjunto de corpus daneses: FTSpeech, CoRal (en sus variantes de conversacion y lectura en voz alta), FLEURS (subconjunto da_dk) y Common Voice 17.0. No se dispone de informacion publica sobre el numero exacto de horas de audio empleadas, la composicion precisa del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado convencional. Tampoco hay datos disponibles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de audio a texto en danes, tanto en habla leida como en conversacion espontanea.
- Reconocimiento de habla en dominios especificos: conversaciones telefonicas o de reunion (CoRal), lectura en voz alta (CoRal read-aloud) y corpus de dominio general (FTSpeech, Common Voice).
- Evaluacion sobre audio de dominio abierto mediante FLEURS, lo que sugiere cierta robustez ante condiciones acusticas variadas.
- Salida de transcripcion con metricas de calidad medidas en WER y CER sobre cinco conjuntos de evaluacion distintos.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado exclusivamente en danes.
- Soporte de tool calling / function calling: no aplicable a un modelo ASR.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio de entrada adicional: no disponible.

## Casos de uso

- Transcripcion de reuniones y conversaciones en empresas danesas: el modelo esta evaluado especificamente sobre CoRal (conversation) con un WER de 18,38, lo que lo hace adecuado para actas automaticas y busqueda en transcripciones de reuniones, aunque con revision humana recomendada dado el error en habla espontanea.
- Subtitulado de contenido audiovisual en danes: con un WER de 6,08 en FTSpeech y 7,14 en Common Voice, puede generar subtitulos para videos, podcasts y material formativo con una calidad aceptable para publicacion tras revision.
- Atencion al cliente y analitica de llamadas: la transcripcion de llamadas telefonicas en danes permite alimentar sistemas de analisis de sentimiento, extraccion de motivos de contacto y control de calidad, usando el modelo como primer paso de un pipeline ASR.
- Documentacion clinica o legal dictada: para habla leida en voz alta, el WER de 11,1 en CoRal (read-aloud) y el CER de 4,54 lo hacen util en flujos de dictado con correccion posterior.
- Investigacion linguistica y creacion de corpus: investigadores que necesiten transcribir grandes volumenes de audio danes para estudios sociolinguisticos o de analisis del discurso pueden usar el modelo como herramienta de anotacion semiautomatica.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en contenidos daneses, aprovechando su rendimiento en audio de dominio general (FLEURS, Common Voice).
- Prototipado de asistentes de voz en danes: el modelo puede actuar como componente ASR en un pipeline de asistente conversacional, aunque su licencia no comercial limita el despliegue en productos comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Split | WER (%) | CER (%) |
|---|---|---|---|
| CoRal (conversation) | test | 18,38 | 10,67 |
| CoRal (read-aloud) | test | 11,10 | 4,54 |
| FTSpeech | test | 6,08 | 3,34 |
| FLEURS (da_dk) | test | 8,07 | 3,41 |
| Common Voice Danish | test | 7,14 | No disponible en la informacion proporcionada |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR para danes, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,24 mil millones de parametros en precision FP16, el modelo requiere aproximadamente 2,5 GB solo para los pesos, mas el espacio para activaciones y cache, por lo que se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo en FP16. Para procesamiento por lotes de audio largo, se recomienda una RTX 4090, A10G, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM, e incluso en CPU con cuantizacion (aunque no se documentan formatos GGUF).
- Opciones de despliegue: al ser un modelo safetensors con pipeline de ASR, puede servirse con Transformers, vLLM (si soporta la arquitectura hibrida Whisper-Qwen), TGI o soluciones especificas de ASR como WhisperX o faster-whisper si se exporta adecuadamente. No se dispone de informacion sobre soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como Whisper large-v3, NB-Whisper (desarrollado por el NB AI Lab noruego para lenguas nordicas) o modelos ASR multilingues de Meta. Se indica "no disponible" por falta de datos verificables.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa; esto limita su integracion en productos o servicios de pago.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la adopcion.
- Rendimiento en conversacion espontanea notablemente inferior al de habla leida: el WER de 18,38 en CoRal (conversation) frente al 11,10 en read-aloud indica mayor dificultad ante solapamientos, ruido y habla natural.
- Especializado exclusivamente en danes: no soporta otros idiomas, por lo que no es adecuado para entornos multilingues sin un modelo complementario.
- Riesgo de alucinacion en transcripciones: como todo modelo generativo, puede producir texto no presente en el audio, especialmente en segmentos con ruido o silencios.
- Sesgos potenciales derivados de los corpus de entrenamiento (FTSpeech, CoRal, Common Voice): la representacion de acentos, edades y registros puede no ser equilibrada.
- Resultados de benchmarks no verificados (`verified: false`): las cifras proceden del autor y no han sido confirmadas de forma independiente.
- No se documentan tecnicas de mitigacion de alucinaciones ni limites de longitud de audio soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capacit-ai/saga-2-m
- Dataset CoRal: https://huggingface.co/datasets/alexandrainst/coral
- Dataset FTSpeech: https://huggingface.co/datasets/alexandrainst/ftspeech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
