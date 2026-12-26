# mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF

## Resumen

Qwen3.5-4B-HomeVoice-v1-GGUF es la version cuantizada en formato GGUF del modelo dinadur/Qwen3.5-4B-HomeVoice-v1, un ajuste fino (LoRA) orientado a asistencia por voz para domotica, con enfasis en Home Assistant, function calling y tool calling. El modelo base es Qwen3.5 de 4.000 millones de parametros, y la publicacion de las cuantizaciones corre a cargo de mradermacher, que genera versiones estaticas y ponderadas con imatrix.

El modelo esta pensado para desplegar asistentes de voz locales que convierten instrucciones habladas en llamadas a herramientas del hogar (encender luces, regular termostatos, activar escenas) y que pueden encadenarse con Kokoro TTS para la respuesta hablada. Con un peso en disco que va desde 2,1 GB en Q2_K hasta 8,8 GB en f16, es viable en equipos de consumo y en mini-PC o Raspberry Pi con GPU integrada.

Su relevancia actual reside en la combinacion de tres factores: licencia Apache 2.0 sin restricciones comerciales, soporte nativo de function calling en un tamano de 4B y disponibilidad de cuantizaciones en un rango amplio que permite ajustar calidad y memoria. La ficha describe la version GGUF; los datos de arquitectura y entrenamiento del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5, ajuste fino mediante LoRA (no se detalla si es MoE) |
| Parametros totales | 4.000 millones (segun denominacion del modelo; no verificado por recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; versiones i1/weighted en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); base original en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre dinadur/Qwen3.5-4B-HomeVoice-v1, que a su vez parte de Qwen3.5-4B. La model card de la version GGUF no aporta detalles sobre el numero de capas, dimensiones, atencion o mecanismos de atencion lineal; la arquitectura descrita es un transformer de la familia Qwen3.5. No se indica si el modelo base emplea mezcla de expertos, por lo que los parametros activos figuran como no disponibles.

Tampoco se detallan el volumen de tokens de entrenamiento ni la composicion del dataset. Los tags confirman que el ajuste emplea LoRA, que el objetivo es voice-assistant/home-assistant con function calling y que se integra con Kokoro TTS. No hay informacion sobre RLHF, DPO ni fases de alineacion en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con rol conversacional.
- Function calling y tool calling para disparar acciones del hogar.
- Encadenamiento de llamadas multi-paso orientado a agentes de domotica.
- Integracion con Home Assistant como backend de herramientas.
- Compatibilidad con Kokoro TTS para respuestas sintetizadas.
- Conversaciones multi-turno de asistente de voz.
- No se documentan capacidades de vision, audio nativo, codigo o matematicas avanzadas.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistente de voz local en Home Assistant: el modelo recibe la transcripcion de STT y emite llamadas a servicios (light.turn_on, climate.set_temperature) gracias a su soporte de tool calling, sin depender de la nube.
- Control por voz de luces y escenas: con un prompt de sistema que liste entidades y servicios, el modelo traduce ordenes como "apaga las luces del salon" a una llamada estructurada verificable.
- Termostatos y clima: el modelo puede encadenar consultas de estado y ajustes en varios pasos, util para rutinas de temperatura diaria.
- Automatizaciones por interfaz conversacional: permite crear o disparar automatizaciones desde voz combinando function calling con el contexto del usuario.
- Integracion con Kokoro TTS en un pipeline STT (Whisper) -> LLM 4B -> Kokoro TTS para un asistente completamente local en mini-PC o Raspberry Pi 5 con GPU integrada.
- Prototipado en escritorio con llama.cpp u Ollama: las cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB) permiten pruebas rapidas en portatiles sin GPU dedicada.
- Aplicaciones conversacionales de voz en ingles en entornos residenciales, con latencia baja al ejecutarse en CPU o GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: aproximadamente 2,1 GB (Q2_K) hasta 8,8 GB (f16); Q4_K_M en torno a 2,9 GB y Q8_0 en torno a 4,7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; en servidor A100 o H100 sobran para todas las cuantizaciones.
- Compatibilidad con GPU de consumo: si cabe en cualquier GPU con 4 GB o mas en Q4_K_M; en CPU se ejecutan bien Q4_K_S y Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y vLLM o TGI para la version base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen del backend y del hardware.
- Versiones i1/weighted (imatrix) disponibles en un repositorio separado para mayor calidad con el mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-HomeVoice-v1-GGUF | 4B (no verificado) | no disponible | Apache 2.0 | GGUF | Ajuste fino para domotica y voz |
| dinadur/Qwen3.5-4B-HomeVoice-v1 | 4B | no disponible | Apache 2.0 | safetensors | Modelo base original |
| Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste |
| Alternativas de 4B para function calling | variable | variable | variable | variable | no disponible en la informacion proporcionada |

No se dispone de alternativas concretas evaluadas en la informacion proporcionada; la comparativa con otros modelos de la misma categoria figura como no disponible.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado solo para ingles (en); el rendimiento en castellano u otros idiomas no esta documentado.
- Es un ajuste fino especifico de domotica; puede degradar en tareas generales frente al Qwen3.5-4B original.
- No se han publicado resultados de benchmarks; el rendimiento debe validarse en el dominio objetivo antes de produccion.
- La cuantizacion Q2_K y Q3_K_M reducen la calidad; para produccion se recomienda Q4_K_M o superior.
- No se detalla el prompt de sistema ni el formato exacto de function calling esperado; sera necesario revisar la model card del modelo base.
- Riesgo de alucinacion en llamadas a herramientas: conviene validar los argumentos antes de ejecutar servicios de Home Assistant.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo base y el ajuste LoRA intermedios deben verificarse.
- El tamano de 40,3 GB del repositorio corresponde a la suma de todas las cuantizaciones, no al modelo en memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-GGUF
- Modelo base original: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Cuantizaciones i1/weighted: https://huggingface.co/mradermacher/Qwen3.5-4B-HomeVoice-v1-i1-GGUF
- Pagina de descarga: https://hf.tst.eu/model#Qwen3.5-4B-HomeVoice-v1-GGUF
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
