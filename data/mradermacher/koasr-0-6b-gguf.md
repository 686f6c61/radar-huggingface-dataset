# mradermacher/koasr-0.6b-GGUF

## Resumen

koasr-0.6b es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano con soporte de code-switching coreano-ingles, desarrollado originalmente por minpeter y cuantizado a formato GGUF por mradermacher. Con 596.049.920 parametros (aproximadamente 0,6 mil millones), se posiciona como una alternativa ligera y desplegable en hardware modesto para transcripcion de audio en entornos de produccion donde el coreano es el idioma principal y las mezclas con terminos en ingles son frecuentes.

El modelo se construye sobre la familia qwen3-asr, lo que sugiere una arquitectura derivada de los modelos Qwen3 con un codificador de audio acoplado, si bien la model card no detalla la arquitectura interna. Su interes principal radica en tres factores: el tamano reducido (menos de 1 GB en cuantizaciones de 4 bits), la licencia Apache 2.0 que permite uso comercial sin restricciones adicionales, y la etiqueta "commercial-safe" que el autor incluye explicitamente.

Esta ficha documenta la version GGUF publicada por mradermacher, que ofrece 12 variantes de cuantizacion estatica (desde Q2_K hasta f16) mas dos ficheros mmproj para el componente multimodal. El modelo base es minpeter/koasr-0.6b y el dataset de referencia es minpeter/koasr-wildbench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de qwen3-asr (transformer con codificador de audio); detalles internos no disponibles |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de la etiqueta qwen3-asr, que vincula el modelo a la familia Qwen3 de Alibaba. Esto implica presumiblemente un transformer decoder-only con un modulo de codificacion de audio para procesar espectrogramas o features acusticas, pero no se especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni el tipo de encoder de audio empleado.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico dato de entrenamiento disponible es la referencia al dataset minpeter/koasr-wildbench, que probablemente se uso para evaluacion mas que para entrenamiento, dado su nombre ("bench"). La etiqueta "code-switching" sugiere que el modelo fue entrenado especificamente para manejar utterances que mezclan coreano e ingles, un fenomeno comun en contextos tecnicos y academicos coreanos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano como idioma principal.
- Manejo de code-switching coreano-ingles: transcribe utterances que alternan entre ambos idiomas dentro de la misma frase.
- Procesamiento multimodal de audio: los ficheros mmproj indican que el modelo acepta entrada de audio ademas de texto.
- Etiquetado como "conversational", lo que sugiere capacidad de procesar audio conversacional (multi-turno, habla espontanea).
- Modelo ligero (menos de 1 GB en Q4_K_M) apto para despliegue en dispositivos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, vision, audio generation ni thinking mode.

## Casos de uso

- Transcripcion de reuniones tecnicas en coreano con terminologia en ingles: el modelo maneja code-switching de forma nativa, lo que lo hace adecuado para equipos de ingenieria coreanos que intercalan terminos como "deploy", "pipeline" o "commit" en conversaciones en coreano.
- Subtitulado automatico de contenido audiovisual coreano: con cuantizaciones Q4_K_M de aproximadamente 0,5 GB, puede ejecutarse en servidores modestos o incluso en dispositivos edge para generar subtitulos en tiempo casi real.
- Atencion al cliente por voz en coreano: el modelo puede transcribir llamadas de soporte tecnico donde los clientes mezclan coreano e ingles, alimentando posteriormente un pipeline de analisis o un LLM para generar respuestas.
- Investigacion linguistica sobre code-switching: permite transcribir corpus de habla espontanea coreano-ingles para estudios de sociolinguistica o para construir datasets de entrenamiento de modelos mayores.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo pequeno y con licencia Apache 2.0, puede ejecutarse on-premise sin enviar audio a servicios en la nube, cumpliendo requisitos de proteccion de datos.
- Prototipado rapido de aplicaciones de voz: su tamano reducido y la disponibilidad de GGUF permiten integrarlo en demos con llama.cpp u Ollama en cuestion de minutos, sin necesidad de GPU dedicada.
- Transcripcion de podcasts y entrevistas: la ventana de contexto no esta documentada, pero para clips de audio de duracion moderada el modelo puede procesar el audio y devolver la transcripcion con mezcla de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), comparaciones con otros modelos ASR ni resultados sobre el dataset minpeter/koasr-wildbench.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M, 0,7 GB en Q8_0, 1,3 GB en f16 (solo pesos; el codificador de audio y el contexto anaden overhead).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, GTX 1660 o superiores funcionan sin problema. Para despliegues de alta concurrencia, una A100 o H100 estaria sobredimensionada para un modelo de este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF que soporte modelos multimodales con mmproj. Para el modelo base en safetensors, transformers con la libreria correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano reducido, se espera una latencia baja en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| koasr-0.6b (este) | 596 M | No disponible | ko, en | Apache 2.0 | GGUF, safetensors |
| Whisper small | 244 M | 30 s audio | Multilingue (99) | MIT | safetensors, GGUF, etc. |
| Whisper medium | 769 M | 30 s audio | Multilingue (99) | MIT | safetensors, GGUF, etc. |
| Qwen3-ASR (familia base) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con Whisper es la mas natural por tamano y tarea. Whisper small (244 M) es mas pequeno pero no esta especializado en coreano ni en code-switching; Whisper medium (769 M) es ligeramente mayor y multilingue, pero su rendimiento en coreano con mezcla de ingles no esta optimizado especificamente. koasr-0.6b ofrece la ventaja de la especializacion linguistica y la licencia Apache 2.0 (frente a MIT de Whisper, ambas permisivas). No se dispone de datos de rendimiento comparativo para confirmar cual es superior en WER sobre coreano.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no es un modelo multilingue general y fallara o degradara su rendimiento con otros idiomas.
- No se documentan sesgos conocidos, pero al estar entrenado presumiblemente con datos de coreano e ingles, puede presentar sesgos hacia variantes dialectales estandar o hacia ciertos acentos.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR generativo, puede inventar texto en segmentos de audio ruidoso o silencioso.
- La longitud de contexto no esta documentada, lo que dificulta planificar la duracion maxima de audio por inferencia.
- La model card del cuantizador es generica y no aporta informacion sobre el entrenamiento, los datos ni las metricas del modelo base; se recomienda consultar la model card de minpeter/koasr-0.6b para mas detalles.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la etiqueta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; usarlo en produccion sin evaluacion propia conlleva riesgo.
- Las cuantizaciones Q2_K y Q3_K_S/M pueden degradar notablemente la calidad de transcripcion; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/koasr-0.6b-GGUF
- Modelo base: https://huggingface.co/minpeter/koasr-0.6b
- Dataset de referencia: https://huggingface.co/datasets/minpeter/koasr-wildbench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#koasr-0.6b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
