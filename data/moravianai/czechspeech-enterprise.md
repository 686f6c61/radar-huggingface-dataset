# moravianai/CzechSpeech-Enterprise

## Resumen

CzechSpeech-Enterprise es un modelo de reconocimiento automatico del habla (ASR) desarrollado por moravianai, un finetune del modelo base CzechSpeech orientado a entornos corporativos. Esta especializado en transcripcion de checo, eslovaco e ingles, y se distribuye en formato GGUF para su ejecucion con whisper.cpp y ggml, lo que permite inferencia en dispositivo (on-device) sin depender de servicios en la nube. Con aproximadamente 124 millones de parametros, se situa en la gama de modelos ASR ligeros tipo Whisper small/tiny, adecuado para despliegues con recursos limitados.

El modelo resuelve el problema de la transcripcion multilingue centrada en lenguas eslavas occidentales (checo y eslovaco), un par de idiomas historicamente infrarrepresentados en los modelos ASR generalistas. Su empaquetado en GGUF y su compatibilidad con whisper.cpp lo hacen especialmente atractivo para dictado en local, subtitulado y pipelines de transcripcion con requisitos de privacidad, ya que los datos de audio no salen del dispositivo.

Es relevante ahora porque combina un modelo afinado sobre corpus especificos del dominio (ParCzech4Speech, SloPalSpeech, YODAS, FLEURS, VoxPopuli, LibriSpeech) con un formato de despliegue eficiente y una licencia comercial propia. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), empaquetado en GGUF/ggml |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper; no se especifica en la informacion) |
| Tipos de cuantizacion | GGUF (variantes de cuantizacion ggml; niveles concretos no disponibles) |
| Idiomas soportados | checo (cs), eslovaco (sk), ingles (en) |
| Licencia | moravian-ai-commercial (licencia propia; acceso gated) |
| Formato de pesos | GGUF (orientado a whisper.cpp / ggml) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper, un transformer encoder-decoder disenado para reconocimiento automatico del habla, con aproximadamente 124 millones de parametros, lo que lo situa en el rango de los modelos Whisper de tamano pequeno. Se distribuye exclusivamente en formato GGUF para su ejecucion con whisper.cpp, lo que implica una conversion desde los pesos originales del modelo base CzechSpeech.

El entrenamiento parte de moravianai/CzechSpeech como modelo base (finetune) y utiliza una composicion de corpus que incluye ParCzech4Speech (checo parlamentario), SloPalSpeech (eslovaco), YODAS y YODAS-granary (datos multilingues de YouTube), FLEURS, VoxPopuli y LibriSpeech. Esta mezcla combina dominio parlamentario, habla espontanea y corpus de referencia multilingue, lo que sugiere un enfasis en robustez ante distintos registros. No se especifican en la informacion disponible el numero exacto de horas de audio, la composicion porcentual del dataset ni si se aplicaron tecnicas de RLHF o DPO (no habituales en ASR). Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio pipeline de cuantizacion a GGUF.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en checo, eslovaco e ingles.
- Dictado on-device: pensado para ejecucion local con whisper.cpp, sin envio de audio a servidores externos.
- Transcripcion de habla espontanea y de dominio parlamentario, gracias a los corpus ParCzech4Speech y SloPalSpeech.
- Manejo de habla multilingue con cambio de idioma dentro del conjunto cs/sk/en (segun los idiomas declarados).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con infraestructura de inferencia estandar.
- Formato GGUF optimizado para CPU y GPU de gama baja mediante ggml.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio generativo (el modelo es exclusivamente ASR).

## Casos de uso

- Dictado en local para profesionales checos y eslovacos: el modelo transcribe voz a texto en el dispositivo mediante whisper.cpp, sin enviar audio a la nube, lo que encaja en entornos con requisitos de privacidad (bufetes, sanidad, administracion).
- Transcripcion de sesiones parlamentarias y actas oficiales: el entrenamiento sobre ParCzech4Speech lo hace adecuado para procesar discurso formal checo de larga duracion y generar actas o subtitulos.
- Subtitulado automatico de contenido audiovisual en checo y eslovaco: al soportar ambos idiomas, puede generar subtitulos para videos de YouTube u otras plataformas, incluido contenido con habla espontanea (corpus YODAS).
- Atencion al cliente en centros de contacto centroeuropeos: transcripcion de llamadas en checo/eslovaco para analitica de calidad, con despliegue on-premise que evita exponer grabaciones a terceros.
- Investigacion linguistica y creacion de corpus: util para anotar y transcribir grandes volumenes de audio en lenguas eslavas occidentales, donde los modelos generalistas rinden peor.
- Integracion en aplicaciones de escritorio o moviles con recursos limitados: el tamano de 124 M de parametros y el formato GGUF permiten ejecutar la transcripcion en CPU o en GPU de consumo, sin infraestructura dedicada.
- Pipelines de accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en contextos checo/eslovaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~124 M de parametros en GGUF, la huella es reducida; con cuantizacion de 8 bits o inferior cabe holgadamente en menos de 1 GB de memoria. Los valores exactos por nivel de cuantizacion no estan disponibles.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; las GPU de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (por ejemplo, GTX 1060 en adelante, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: whisper.cpp (formato nativo GGUF), ggml; compatible con endpoints segun el tag endpoints_compatible. No se confirma soporte de vLLM, TGI ni Ollama en la informacion disponible (Ollama puede cargar GGUF de Whisper en algunas versiones, pero no se documenta aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CzechSpeech-Enterprise (este) | ~124 M | cs, sk, en | GGUF | moravian-ai-commercial (gated) | Finetune especializado en checo/eslovaco, on-device |
| Whisper small (OpenAI) | ~244 M | multilingue (99) | safetensors, GGUF via conversion | MIT | Referencia generalista; menor especializacion en eslavo |
| Whisper tiny (OpenAI) | ~39 M | multilingue (99) | safetensors, GGUF via conversion | MIT | Mas ligero pero menor precision; no especializado en cs/sk |
| moravianai/CzechSpeech (base) | no disponible | cs (principalmente) | no disponible | no disponible | Modelo base del que deriva este finetune |

La comparativa con alternativas especializadas en checo/eslovaco mas alla del modelo base no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia moravian-ai-commercial: no es una licencia open source estandar; es imprescindible revisar los terminos para uso comercial, redistribucion y despliegue en produccion.
- Cobertura limitada a tres idiomas (cs, sk, en); no se garantiza rendimiento en otras lenguas.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos marcados o solapamiento de hablantes, comun en modelos ASR de este tamano.
- Posibles sesgos derivados de los corpus de entrenamiento (dominio parlamentario y de YouTube), que pueden infrarepresentar determinados registros o variedades dialectales.
- No se documentan datos sobre robustez ante audio de baja calidad, diarizacion de hablantes ni marcas de tiempo.
- El modelo es exclusivamente ASR: no ofrece generacion de texto, razonamiento, codigo ni capacidades multimodales.
- Escasez de benchmarks publicos dificulta la evaluacion objetiva frente a alternativas; conviene validar con un conjunto propio antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/moravianai/CzechSpeech-Enterprise
- Modelo base: https://huggingface.co/moravianai/CzechSpeech
- Paper Whisper (referencia de arquitectura): https://arxiv.org/abs/2212.04356
- Paper YODAS: https://arxiv.org/abs/2509.06675
- Paper adicional citado: https://arxiv.org/abs/2509.19270
- Paper adicional citado: https://arxiv.org/abs/2205.12446
- Paper adicional citado: https://arxiv.org/abs/1510.08484
- Paper adicional citado: https://arxiv.org/abs/2010.00475
- whisper.cpp (repositorio de inferencia): https://github.com/ggerganov/whisper.cpp
- Dataset ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-unsegmented
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
