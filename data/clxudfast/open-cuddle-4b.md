# clxudfast/open-cuddle-4b

## Resumen

open-cuddle-4b es un modelo de voz full-duplex de 4.000 millones de parametros, publicado por el usuario clxudfast como vista previa de investigacion. Se trata de un ajuste fino (fine-tune) del modelo higurashi-ai/Haru-4B, que combina un LM Qwen3.5-4B con un codec de VibeVoice y una cabeza acustica MeanFlow a 7,5 Hz de trama. Resuelve el problema de la conversacion de voz simultanea: a diferencia de los modelos de voz por turnos, procesa audio de entrada y genera audio de salida de forma continua, con una cabeza auxiliar speak/yield que decide cuando hablar y cuando ceder el turno.

El modelo se entreno con QLoRA durante 400 pasos sobre una muestra publica de 16 llamadas (8,92 h, 17,85 h tras aplicar ambas orientaciones de hablante) del conjunto TheAgenticDataCompany/open-yap-1k. Es relevante ahora porque demuestra que la receta de cuddle 1 es reproducible en una GPU de consumo de 6 GB (GTX 1060) y porque libera todo el codigo de entrenamiento, los adaptadores y la cabeza de turnos, lo que permite continuar el ajuste con el corpus completo.

Es importante subrayar que no se trata de una reproduccion completa de cuddle 1: supone aproximadamente el 10,6% de una epoca y esta entrenado solo en ingles. La evaluacion por ventanas fijas muestra mejoras claras en las cuatro funciones de perdida frente al modelo base, pero el propio autor advierte de sobreajuste a los hablantes y al estilo de la muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM Qwen3.5-4B + codec VibeVoice + cabeza acustica MeanFlow (tramas de 7,5 Hz), full-duplex audio-to-audio |
| Parametros totales | 4B (segun el nombre del modelo; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en el checkpoint fusionado; el entrenamiento uso QLoRA con bitsandbytes (LLM.int8() en atencion, NF4 en MLP/cabeza, embeddings de 4 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors fusionado en bf16, speak_head.safetensors, adapter/adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Haru-4B: un LM Qwen3.5-4B acoplado a un codec de audio VibeVoice y a una cabeza acustica MeanFlow que opera a 7,5 Hz de trama. El ajuste fino entrena LoRA con r=8 y alpha=16 sobre todas las proyecciones lineales del LM (atencion, atencion lineal y MLP), ambas proyecciones de audio de 64 dimensiones y la cabeza auxiliar speak. El codec de audio y la cabeza acustica MeanFlow permanecen congelados, tal como describe la receta de cuddle 1. Se usaron pesos maestros en fp32 para adaptadores, proyecciones y cabeza speak, con el optimizador AdamW8bit.

El entrenamiento emplea las dos orientaciones de cada llamada, `(modelo=a, usuario=b)` y `(modelo=b, usuario=a)`, y una alineacion de texto especifica de Haru: el inicio de frase se marca una trama antes, todos los tokens de una frase ocupan tramas adyacentes y solo se inserta PAD entre frases. Las funciones de perdida incluyen entropia cruzada ponderada de texto a siguiente trama (peso 0,2 para PAD), regresion latente MeanFlow en un paso a traves de la cabeza congelada, BCE separada para speak con suavizado de ventana de mas menos 2 tramas, ponderacion de continuacion para backchannels, gracia de 4 tramas para ceder el turno y una penalizacion softplus de preferencia por solapamiento prolongado. Los objetivos de toma de turnos son una reimplementacion aproximada de la descripcion de alto nivel del articulo de cuddle, ya que los objetivos exactos HiPLEX, window-likelihood y BayLing-Duplex no se publicaron.

## Capacidades

- Generacion de voz full-duplex: entrada y salida de audio simultaneas, con decisiones de cuando hablar y cuando ceder el turno.
- Turn-taking y gestion de interrupciones mediante la cabeza speak/yield y la penalizacion de solapamiento prolongado.
- Backchannels: ponderacion especifica para continuar la conversacion sin tomar el turno.
- Clonacion de voz y referencia de hablante heredadas de Haru, mediante prompt de caracter y voz.
- Alineacion de texto por frases con tokens PAD entre frases.
- Conversacion en ingles exclusivamente.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Prototipado de asistentes de voz full-duplex: sirve para experimentar con conversaciones donde el usuario puede interrumpir y el modelo decide cuando responder, gracias a la cabeza speak/yield y a la gracia de 4 tramas para ceder el turno.
- Investigacion sobre toma de turnos: el modelo y su codigo permiten reproducir y comparar objetivos de turn-taking (BCE con suavizado de ventana, penalizacion de solapamiento) en un entorno controlado de 6 GB de VRAM.
- Generacion de datos sinteticos de dialogo hablado: a partir de las 16 llamadas de Open Yap 1K se pueden generar variantes con las dos orientaciones de hablante para ampliar corpus de voz.
- Evaluacion de recetas QLoRA para modelos de audio: el repositorio incluye `train_config.json`, adaptadores y codigo de entrenamiento, util como referencia para ajustar modelos de voz en GPU de consumo.
- Demostraciones academicas de audio-to-audio: el pipeline `audio-to-audio` y la API `DuplexSession` permiten montar una demo de conversacion continua con un servidor local (`python -m haru.server`).
- Estudio de alineacion texto-audio: la alineacion por frases con PAD entre frases es un caso de prueba concreto para investigar sincronizacion de texto y audio en modelos de voz.

## Benchmarks y rendimiento

Evaluacion por ventanas fijas (32 ventanas) publicada en la model card, comparando el modelo base Haru-4B con open-cuddle en el paso 400:

| Metrica (ventanas fijas, 32) | Haru-4B base | open-cuddle (paso 400) |
|---|---:|---:|
| Perdida total | 6,91 | 4,70 |
| Entropia cruzada de texto | 5,77 | 3,87 |
| Perdida latente de audio | 0,692 | 0,556 |
| BCE de speak | 0,693 | 0,513 |
| Preferencia de solapamiento | 0,412 | 0,067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: el autor indica que se entreno en una GTX 1060 de 6 GB con QLoRA (bitsandbytes LLM.int8() en atencion, NF4 en MLP y cabeza, embeddings de 4 bits), 400 pasos en unos 23 minutos.
- Inferencia: el checkpoint fusionado esta en bfloat16 y el repositorio ocupa 10,7 GB; no se proporciona una estimacion de VRAM para inferencia.
- GPU recomendadas: no disponible. Por el tamano del checkpoint en bf16, se necesitan al menos 16 GB de VRAM para cargarlo completo, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU de consumo: el entrenamiento cupo en una GTX 1060 de 6 GB; para inferencia no se documenta.
- Despliegue: servidor propio de Haru (`python -m haru.server --hf-repo clxudfast/open-cuddle-4b`) y carga mediante `HaruModel.from_pretrained` con `DuplexSession`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-cuddle-4b | 4B (sin verificar) | no disponible | Voz full-duplex audio-to-audio, ajuste de Haru-4B | Apache-2.0 | Hugging Face (clxudfast/open-cuddle-4b) |
| higurashi-ai/Haru-4B | 4B | no disponible | Voz full-duplex base (Qwen3.5-4B + VibeVoice + MeanFlow) | Apache-2.0 | Hugging Face |
| cuddle 1 | no disponible | no disponible | Voz full-duplex, entrenado con ~1.982 h | no disponible | No publicado como pesos abiertos |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 16 llamadas publicas y 400 pasos (aproximadamente el 10,6% de una epoca); no alcanza el nivel de cuddle 1 y sobreajustara a los hablantes y al estilo de la muestra.
- Solo ingles; no hay soporte multilingue.
- El objetivo de toma de turnos es una reimplementacion aproximada de la descripcion de alto nivel de cuddle 1, no los objetivos exactos originales.
- La cuantizacion ligera del entrenamiento puede provocar cambios en latencia, interrupciones y alineacion de texto respecto al modelo base.
- La clonacion de voz y el comportamiento de referencia provienen de Haru; solo deben usarse voces sobre las que se tenga derecho de uso.
- No es un asistente fiable para datos factuales.
- Las ventanas de entrenamiento no incluian system card ni referencia de voz, aunque la inferencia usa el prompt normal de personaje y voz de Haru.
- Es una vista previa de investigacion: no se ha validado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clxudfast/open-cuddle-4b
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Articulo de cuddle 1: https://taicu.org/cuddle
- Conjunto de datos: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
