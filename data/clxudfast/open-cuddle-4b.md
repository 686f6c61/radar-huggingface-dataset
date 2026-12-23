# clxudfast/open-cuddle-4b

## Resumen

open-cuddle-4b es un modelo de voz full-duplex de pesos abiertos, publicado como vista previa de investigacion (v2), afinado por el usuario clxudfast a partir de higurashi-ai/Haru-4B. Resuelve el problema de la conversacion simultanea en audio-a-audio: el modelo escucha y habla en la misma ventana temporal, gestionando turnos, interrupciones y backchannels sin esperar a que el usuario termine. La arquitectura combina un LM Qwen3.5-4B con el codec de VibeVoice y una cabeza acustica MeanFlow, operando a 7,5 Hz de tramas.

Su relevancia es practica para la investigacion en modelos conversacionales de voz: demuestra que un ajuste ligero (LoRA r=16 sobre proyecciones de atencion y MLP, mas proyecciones de audio de 64 dimensiones y una cabeza speak/yield) puede mejorar de forma medible el comportamiento full-duplex respecto al base. El entrenamiento es deliberadamente minimo: 1.200 pasos, unos 29 minutos en una RTX 5060 Ti de 16 GB, sobre 16 llamadas publicas (8,92 h, 17,85 h contando ambas orientaciones). No es una reproduccion completa de cuddle 1, que uso unas 1.982 h, y los propios autores lo describen como una vista previa ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM Qwen3.5-4B + codec VibeVoice + cabeza acustica MeanFlow (full-duplex, 7,5 Hz) |
| Parametros totales | 4B (denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 256 tramas, ~34 s) |
| Tipos de cuantizacion | no disponible (checkpoint fusionado en bfloat16; el preview anterior de 400 pasos era de cuantizacion mixta) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, speak_head.safetensors, adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Haru-4B, que integra un LM Qwen3.5-4B, el codec de audio de VibeVoice y una cabeza acustica MeanFlow que genera latentes de audio a 7,5 Hz. El ajuste congela el codec (mantenido en CPU durante el entrenamiento) y la cabeza MeanFlow, y entrena LoRA r=16 / alpha=32 en todas las proyecciones de atencion, atencion lineal y MLP del LM, ambas proyecciones de audio de 64 dimensiones y una cabeza auxiliar speak/yield. Se usan ambas orientaciones de cada llamada, alineacion de texto por frases (inicio de frase marcado una trama antes, tokens de una frase en tramas adyacentes, PAD solo entre frases) y una funcion de perdida compuesta: entropia cruzada de texto ponderada (peso PAD 0,2), regresion de latentes MeanFlow en un paso, BCE de speak con suavizado de ventana de ±2 tramas, ponderacion de backchannel, gracia de 4 tramas para ceder el turno y una penalizacion softplus por solapamiento prolongado. La precision es bfloat16 en pesos y activaciones, con fp32 para los maestros de LoRA, proyecciones y speak, AdamW, gradient checkpointing, ventanas de 256 tramas (34 s) y batch 4 durante 1.200 pasos con warmup de 50 y decaimiento coseno. Los objetivos de gestion de turnos son una reimplementacion aproximada de la descripcion de alto nivel del post de cuddle, ya que los objetivos exactos (HiPLEX, window-likelihood, BayLing-Duplex) no se publicaron.

## Capacidades

- Generacion de voz full-duplex: audio-a-audio con escucha y habla simultaneas en la misma ventana.
- Gestion de turnos: cabeza speak/yield separada con objetivo de ventana para decidir cuando hablar y cuando ceder.
- Interrupciones y backchannels: ponderacion explicita de carry-on y gracia de 4 tramas para ceder el turno.
- Alineacion de texto por frases mediante tokens de texto de Haru.
- Clonacion de voz por referencia (heredada de Haru; solo con voces cuyo uso este autorizado).
- Conversacion multi-turno en ingles con prompt de sistema y referencia de voz.
- No es un asistente factual fiable segun los propios autores.

## Casos de uso

- Prototipos de agentes de voz full-duplex: el modelo permite construir sesiones interactivas con `DuplexSession`, donde el usuario puede interrumpir y el modelo responde sin esperar el fin de turno, gracias a la cabeza speak/yield entrenada.
- Investigacion sobre gestion de turnos: sirve como punto de partida reproducible (codigo y configs incluidos en `code/`) para experimentar con objetivos de latencia, interrupcion y alineacion de texto.
- Evaluacion comparativa de modelos de voz: su checkpoint fusionado carga con el loader estandar de Haru, lo que facilita comparar metricas (loss total, CE de texto, loss de latentes de audio, BCE de speak, preferencia de solapamiento) frente al base.
- Ajuste incremental con corpus mayor: el adaptador LoRA puede reanudarse en una GPU mayor o con el corpus completo bajo su acuerdo de uso, como base para experimentos de mayor escala.
- Demos de conversacion en tiempo real en ingles: con frames de 3.200 muestras a 24 kHz, encaja en pipelines de streaming de baja latencia para pruebas de concepto.
- Estudio de alineacion texto-audio: la alineacion por frases y el etiquetado PAD permiten investigar sincronizacion entre texto y audio en modelos duplex.

## Benchmarks y rendimiento

Evaluacion de ventana fija (32 ventanas de 256 tramas, las mismas para ambos modelos):

| Metrica | Haru-4B base | open-cuddle v2 |
|---|---:|---:|
| Loss total | 5,36 | 3,97 |
| CE de texto | 4,47 | 3,53 |
| Loss de latentes de audio | 0,424 | 0,287 |
| BCE de speak | 0,693 | 0,297 |
| Preferencia de solapamiento | 0,477 | 0,039 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 21,4 GB y el checkpoint fusionado esta en bfloat16, por lo que se necesita una GPU con al menos ~10-16 GB para cargarlo completo sin cuantizar.
- GPU recomendadas: RTX 5060 Ti 16 GB fue la usada para entrenar; para inferencia se espera que quepan GPUs consumer de 16 GB o superiores, y A100/H100 para despliegues mayores.
- Cabe en GPU consumer: si, al menos en tarjetas de 16 GB, segun el hardware de entrenamiento declarado.
- Opciones de despliegue: servidor propio de Haru (`python -m haru.server --hf-repo clxudfast/open-cuddle-4b`) y carga directa con `HaruModel.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; las tramas son de 3.200 muestras a 24 kHz y el modelo opera a 7,5 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| open-cuddle-4b | 4B | no disponible | Full-duplex audio-a-audio (vista previa) | Apache-2.0 | Hugging Face, 50 descargas |
| higurashi-ai/Haru-4B | 4B | no disponible | Base audio-a-audio con codec VibeVoice y MeanFlow | Apache-2.0 | Hugging Face |
| cuddle 1 | no disponible | no disponible | Full-duplex con ~1.982 h de entrenamiento | no disponible | No disponible como pesos abiertos |

## Limitaciones y advertencias

- Entrenado solo con 16 llamadas publicas durante ~2,55 epocas (~29 minutos); puede sobreajustar a los hablantes y al estilo de la muestra.
- Solo ingles.
- Objetivo de gestion de turnos aproximado: cabe esperar cambios en latencia, interrupcion y alineacion de texto, no una voz nueva.
- El comportamiento de clonacion de voz proviene de Haru; solo deben usarse voces cuyo uso este autorizado.
- No es un asistente factual fiable; riesgo de alucinacion en contenido factual.
- Las ventanas de entrenamiento no incluyeron prompt de sistema ni referencia de voz, aunque la inferencia si los usa.
- La cabeza speak/yield separada no la usa el muestreo estandar de Haru, que emplea los logits PAD/EOP del LM.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento (Open Yap 1K) son CC-BY-4.0 y el corpus completo esta sujeto a un acuerdo de uso.

## Enlaces

- Hugging Face: https://huggingface.co/clxudfast/open-cuddle-4b
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Post de metodo (cuddle 1): https://taicu.org/cuddle
- Dataset: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
