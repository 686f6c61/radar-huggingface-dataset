# ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit

## Resumen

Gemma-4-31B-Persona-Voice-mlx-4bit es una cuantizacion en 4 bits del modelo ego-ai/Gemma-4-31B-Persona-Voice, publicada por el mismo autor (ego-ai) en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base deriva de google/gemma-4-31B-it y esta especializado en conversacion de voz: se emplea como el motor de lenguaje por defecto de open-cascade, un motor de llamadas speech-to-speech de codigo abierto del mismo equipo. La cuantizacion reduce el peso del repositorio a 17,3 GB y permite servirlo en Macs de gama alta sin pasos de conversion adicionales.

Con 30.697.345.280 parametros totales (aproximadamente 31B, denso), el modelo mantiene la ventana de contexto y las capacidades del Gemma 4 base, pero anade un ajuste orientado a personajes y turnos de conversacion telefonica. Su relevancia actual reside en que demuestra un pipeline completo de agente de voz totalmente local sobre hardware de consumo profesional: segun el autor, un Mac Studio M5 Ultra con 48 GB o mas ejecuta la llamada completa en local, con una velocidad de decodificacion mediana de 43,9 tokens/s y un hueco de respuesta de 1,48 s en una llamada de 7 turnos.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors dentro de un repo MLX lo hacen directamente util para prototipado de agentes de voz, aunque el modelo solo declara soporte de ingles y no publica resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, derivado de google/gemma-4-31B-it) |
| Parametros totales | 30.697.345.280 (~31B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit referenciada en la model card |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 4 bits del checkpoint ego-ai/Gemma-4-31B-Persona-Voice, que a su vez parte de google/gemma-4-31B-it. La arquitectura subyacente es la de Gemma 4 en configuracion densa de aproximadamente 31B parametros; la model card no detalla la composicion del dataset de ajuste ni el volumen de tokens empleados en el entrenamiento del modelo base ni en el ajuste de personaje. Tampoco se documentan fases de RLHF o DPO en la informacion proporcionada.

La innovacion principal de esta publicacion no esta en la arquitectura, sino en el empaquetado: pesos ya convertidos a MLX en 4 bits, listos para servir con `mlx_lm.server` o mediante open-cascade, con plantilla de chat que permite desactivar el modo de razonamiento (etiquetas think) para minimizar latencia en conversacion en tiempo real. El autor reporta que, en una evaluacion ciega con juez modelo, la version 4-bit fue preferida sobre la 8-bit con una tasa de 0,51 (intervalo de confianza [0,46, 0,56]), es decir, sin diferencia practica apreciable.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en turnos de dialogo natural y mantenimiento de personaje.
- Respuestas de voz dentro de un pipeline speech-to-speech (el modelo actua como capa de lenguaje; la sintesis y el reconocimiento de voz los aporta open-cascade).
- Modo de razonamiento configurable mediante etiquetas think, desactivable por plantilla de chat para reducir latencia.
- Integracion con servidor compatible con la API de OpenAI (`mlx_lm.server`), lo que facilita su uso en pipelines existentes.
- Soporte de conversaciones multi-turno; el autor documenta llamadas completas de hasta 14 minutos en local.
- Capacidades de codigo, matematicas o vision del Gemma 4 base: no confirmadas en la informacion disponible para este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de voz telefonicos: el modelo se integra en open-cascade como motor de lenguaje para llamadas speech-to-speech; su hueco de respuesta mediano de 1,48 s en 7 turnos lo hace viable para conversacion telefonica fluida en ingles.
- Recepcionista virtual o atencion al cliente de primer nivel: el ajuste de personaje permite definir quien responde mediante el prompt inicial, adecuado para demos y prototipos de linea de negocio.
- Prototipado local en Apple Silicon: con 17 GB de memoria tras la carga, un Mac con 36-48 GB puede ejecutar el modelo sin GPU dedicada, ideal para desarrolladores que iteran sin costes de nube.
- Investigacion en interaccion voz-LLM: la disponibilidad de pesos MLX 4-bit y 8-bit permite comparar calidad percibida frente a coste computacional con el mismo pipeline.
- Asistentes conversacionales de escritorio: el servidor compatible con OpenAI permite conectarlo a interfaces existentes y medir latencia real en hardware de consumo.
- Evaluacion de personajes y estilo conversacional: util para estudiar el efecto de la cuantizacion en la coherencia de personaje mediante evaluacion ciega con juez modelo.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (Mac Studio M5 Ultra):

| Metrica | Valor |
|---|---|
| Memoria tras la carga | 17 GB |
| Velocidad de decodificacion | 43,9 tokens/s (mediana) |
| Hueco de respuesta, llamada de 7 turnos | 1,48 s (mediana) |
| Llamada local de 14 minutos | pico de 29,7 GB en todo el stack; hueco de respuesta 2,02 s (mediana) |
| Preferencia 4-bit vs 8-bit (juez ciego) | 0,51 [0,46, 0,56] a favor de 4-bit |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17 GB tras la carga del modelo en 4 bits.
- El autor indica que 48 GB o mas ejecutan la llamada completa en local; 36 GB ejecutan el modelo con voz alojada en remoto (ajustado).
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M5 Ultra es la referencia medida); no hay datos para A100, H100 o RTX 4090, ya que el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo Apple con memoria unificada suficiente (36-48 GB); en GPUs NVIDIA consumer no es desplegable directamente por el formato MLX.
- Opciones de despliegue: `mlx_lm.server` (API estilo OpenAI) y open-cascade (`./up.sh` con `MODEL_WEIGHTS`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 43,9 tokens/s de decodificacion y hueco de respuesta de 1,48-2,02 s en las condiciones medidas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice-mlx-4bit (este) | ~31B | no disponible | MLX 4-bit | Apache-2.0 | Optimizado para voz y Apple Silicon |
| ego-ai/Gemma-4-31B-Persona-Voice (base) | ~31B | no disponible | safetensors | Apache-2.0 | Checkpoint sin cuantizar del que deriva |
| ego-ai/Gemma-4-31B-Persona-Voice-GGUF | ~31B | no disponible | GGUF | Apache-2.0 | Variante para llama.cpp y hardware no Apple |
| google/gemma-4-31B-it | ~31B | no disponible | safetensors | Gemma (terminos propios) | Modelo instruct original, sin ajuste de voz |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues para este ajuste.
- No se publican resultados de benchmarks estandar, por lo que la calidad objetiva frente a otros modelos no es verificable con los datos disponibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en contexto telefonico puede generar respuestas plausibles pero incorrectas.
- La cuantizacion a 4 bits puede degradar matices de personaje o precision en tareas exigentes, aunque la evaluacion ciega del autor no encuentra diferencia significativa frente a 8-bit.
- La voz por defecto de open-cascade (Breeze) es de investigacion y no comercial; para uso comercial debe seleccionarse una voz Apache-2.0 como `aiden`.
- Las llamadas de la pagina de prueba se graban y las conserva Ego (audio, palabras y tiempos): implicaciones de privacidad a considerar.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos debe usarse la variante GGUF o el checkpoint base.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit
- Model card principal (GGUF): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Modelo base referenciado: google/gemma-4-31B-it (sin URL directa en la informacion disponible)
