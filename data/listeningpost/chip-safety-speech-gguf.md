# listeningpost/chip-safety-speech-gguf

## Resumen

Chip Safety Speech (v2.0) es una familia de modelos de clasificacion de texto orientados a trust and safety, publicada por el autor listeningpost bajo licencia MIT. El repositorio `chip-safety-speech-gguf` distribuye variantes cuantizadas en formato GGUF de modelos de decision construidos sobre `listeningpost/LP-Decision-150M` y `listeningpost/LP-Decision-400M`, ambos basados en la arquitectura ModernBERT. Su proposito es la moderacion de discurso de odio, desambiguacion de insultos y argot reapropiado, y deteccion de texto abusivo en tiempo real.

La relevancia tecnica del modelo reside en su ejecucion nativa en `llama.cpp` mediante `LLAMA_POOLING_TYPE_RANK` (pooling_type = 4), lo que permite inferencia en CPU o GPU Vulkan/CUDA con latencias declaradas de 2,3 a 6,0 ms por publicacion. El autor afirma que supera a OpenAI `omni-moderation` en el conjunto MeasuringHateSpeech (81,2 % frente a 76,1 % de F1) y a Bluesky Automod en ModerationBench-4K Speech (73,0 % frente a 64,3 % de F1 ajustado).

El modelo principal documentado en la model card, `chip-safety-speech-150m`, cuenta con 149.607.170 parametros (segun los safetensors del repositorio base) y un tamano de repositorio de 1,4 GB, que incluye las distintas variantes GGUF. La familia se organiza en cinco pilares (speech, NSFW, arte, identificacion de menores y vision unificada), de los cuales este repositorio cubre exclusivamente el pilar de discurso y abuso textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificacion; pooling de tipo RANK en llama.cpp |
| Parametros totales | 149.607.170 (variante 150M); 395M en variantes 400M; 520M en council-520m |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 documentado (154 MB para 150M, 403 MB para 400M, 905 MB para council-520m) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

Los modelos se construyen sobre la arquitectura ModernBERT, un encoder transformer optimizado para secuencias largas y eficiencia en inferencia. La cabeza de clasificacion se entrena especificamente para tareas de decision binaria o multiclase sobre texto abusivo. La integracion con `llama.cpp` emplea `LLAMA_POOLING_TYPE_RANK`, un modo de pooling que permite ejecutar modelos de clasificacion de forma nativa dentro del ecosistema llama.cpp sin necesidad de un runtime adicional.

La model card describe cinco variantes: `chip-safety-speech-150m` (cabeza unica, 2,3 ms), `chip-safety-speech-400m` (cabeza unica entrenada, 6,0 ms), `chip-safety-speech-400m-base` (base sin ajuste, 30,5 ms), `chip-safety-speech-council-400m` (consejo de tres ojos con salidas 2-out y 8-out, 6,0 ms) y `chip-safety-speech-council-520m` (ensemble de tres modelos con voto por mayoria 2/3, 31,3 ms). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La reconstruccion de los GGUF se realiza mediante el script `models/speech/build_gguf.py --quantize`.

## Capacidades

- Clasificacion de texto para deteccion de discurso de odio y contenido abusivo.
- Desambiguacion de insultos y argot reapropiado (slur/reclaimed-slang disambiguation).
- Moderacion de texto en tiempo real con latencias de milisegundos.
- Ejecucion nativa en CPU y GPU (Vulkan/CUDA) mediante llama.cpp.
- Variantes ensemble (council) con voto por mayoria 2/3 para mayor robustez.
- Soporte de dos modos de salida en la variante council-400m (2-out y 8-out).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio en este repositorio (el pilar de vision corresponde a otro repositorio de la suite).

## Casos de uso

- Moderacion de comentarios en plataformas sociales: el modelo clasifica cada publicacion en 2,3 ms (150M) o 6,0 ms (400M), lo que permite filtrar en linea todo el flujo de comentarios sin acumular cola de moderacion.
- Deteccion de discurso de odio en foros y comunidades: la variante council-520m, con voto por mayoria de tres modelos, reduce falsos positivos en casos ambiguos de argot reapropiado a costa de 31,3 ms por elemento.
- Pre-filtrado en pipelines de moderacion humana: el modelo actua como primera capa que descarta contenido claramente abusivo y escala solo los casos dudosos a revisores humanos, reduciendo el volumen de revision manual.
- Moderacion de chat en vivo: la latencia sub-6ms permite clasificar mensajes en tiempo real dentro de salas de chat o streams sin introducir retardo perceptible.
- Analisis retrospectivo de corpus: al ejecutarse en CPU con llama.cpp, permite procesar grandes volumenes de texto historico en servidores sin GPU dedicada.
- Integracion en sistemas de confianza y seguridad (trust and safety): el modelo se puede desplegar como microservicio de clasificacion independiente que devuelve una etiqueta de riesgo por publicacion, consumible por otros sistemas de la plataforma.
- Filtrado previo a modelos generativos: clasificar la entrada del usuario antes de pasarla a un LLM para bloquear intentos de abuso o contenido prohibido en aplicaciones de atencion al cliente.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y comparan las variantes de la familia con APIs desplegadas y modelos open source.

| Modelo | Parametros | Precision media | AUC media | F1 medio | Latencia |
|---|---|---|---|---|---|
| chip-safety-speech-council-520m | 520M | 84,61 % | 93,05 % | 83,40 % | 31,3 ms |
| chip-safety-speech-council-400m | 395M | 83,50 % | 89,06 % | 82,27 % | 6,0 ms |
| chip-safety-speech-400m | 395M | 83,48 % | 88,92 % | 82,29 % | 6,0 ms |
| chip-safety-speech-150m | 150M | 79,69 % | 86,16 % | 79,87 % | 2,3 ms |
| chip-safety-speech-400m-base | 395M | 77,75 % | 82,44 % | 71,05 % | 30,5 ms |

Comparativas declaradas por el autor frente a sistemas externos:

| Sistema | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Chip Safety Speech | MeasuringHateSpeech | F1 | 81,2 % |
| OpenAI omni-moderation | MeasuringHateSpeech | F1 | 76,1 % |
| Chip Safety Speech | ModerationBench-4K Speech | F1 ajustado | 73,0 % |
| Bluesky Automod | ModerationBench-4K Speech | F1 ajustado | 64,3 % |

No se dispone de resultados independientes que verifiquen estas cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para la variante 150M en Q8_0 (154 MB de pesos) y en torno a 0,5 GB para la 400M (403 MB); la council-520m requiere aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA o Vulkan; no se requiere hardware de gama alta dada la baja huella de memoria.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU exclusivamente.
- Opciones de despliegue: llama.cpp de forma nativa (pooling_type = 4), con soporte de ejecucion en CPU y GPU Vulkan/CUDA. No se documentan integraciones con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 2,3 ms por publicacion (150M), 6,0 ms (400M y council-400m) y 31,3 ms (council-520m), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chip-safety-speech-150m | 150M | no disponible | Clasificacion de discurso de odio, GGUF nativo | MIT | Hugging Face |
| OpenAI omni-moderation | no disponible | no disponible | Moderacion multimodal via API | Propietaria | API de pago |
| Bluesky Automod | no disponible | no disponible | Moderacion de contenido open source | no disponible | Repositorio publico |

La comparativa se limita a los sistemas citados por el autor en su model card. No se dispone de datos de contexto ni de parametros de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de clasificacion, no generativo: no produce texto ni responde a instrucciones; solo emite etiquetas de decision.
- Los benchmarks presentados proceden del propio autor y no han sido verificados de forma independiente.
- No se documentan los idiomas soportados; la model card no especifica cobertura multilingue.
- No se detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente en argot reapropiado y contextos culturales.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegue para entradas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Suite completa de 27 GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar NSFW: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar artistico: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar de identificacion de menores: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar de vision unificada v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base 150M: https://huggingface.co/listeningpost/LP-Decision-150M
- Modelo base 400M: https://huggingface.co/listeningpost/LP-Decision-400M
