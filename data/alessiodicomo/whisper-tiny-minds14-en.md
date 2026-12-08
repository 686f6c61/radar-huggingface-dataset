# alessiodicomo/whisper-tiny-minds14-en

## Resumen

Whisper Tiny En - MINDS-14 es un ajuste fino del modelo de reconocimiento automatico del habla openai/whisper-tiny, publicado por el usuario alessiodicomo en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 37,76 millones de parametros, y ha sido especializado mediante entrenamiento supervisado sobre el subconjunto en ingles del dataset PolyAI/minds14, un corpus de conversaciones telefonicas de dominio bancario.

El problema que aborda es la adaptacion de un modelo ASR generico de proposito general a un dominio concreto y acusticamente dificil: audio telefonico de 8 kHz, con ruido, habla espontanea y vocabulario especifico de servicios financieros. El ajuste fino busca mejorar la transcripcion en ese nicho frente al modelo base, aunque el WER declarado (0,3146) sigue siendo elevado en terminos absolutos.

Es relevante como ejemplo de pipeline de ajuste fino ligero: 250 pasos de entrenamiento, learning rate de 1e-5 y un unico epoch efectivo sobre un modelo tiny, lo que lo convierte en un caso de bajo coste computacional. No obstante, se trata de un modelo experimental sin descargas ni validacion externa, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper en su variante tiny: un encoder transformer que procesa espectrogramas mel logaritmicos y un decoder autorregresivo que genera tokens de texto, con attention multi-cabeza estandar y positional embeddings aprendidos. Whisper fue entrenado originalmente por OpenAI sobre cientos de miles de horas de audio debilmente supervisado; este ajuste fino parte de esos pesos y los especializa.

El entrenamiento se realizo con el Trainer de Hugging Face (Transformers 4.46.3, PyTorch 2.4.1+cu121, Datasets 3.6.0) sobre el dataset PolyAI/minds14. Los hiperparametros documentados son: learning rate 1e-5, batch size de 16 en entrenamiento y evaluacion, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler constant_with_warmup con 50 pasos de calentamiento, 250 pasos totales de entrenamiento, semilla 42 y precision mixta nativa (AMP). La perdida de validacion final fue de 0,5861. No se documenta composicion del dataset, numero de tokens ni uso de RLHF o DPO; la model card indica explicitamente "More information needed" en varias secciones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles sobre audio telefónico y conversacional.
- Transcripcion de audio de dominio bancario y de atencion al cliente, gracias al ajuste sobre MINDS-14.
- Generacion de transcripciones con puntuacion y capitalizacion basicas heredadas del modelo base Whisper.
- Procesamiento de audio en ventanas de hasta 30 segundos por pasada, segun el diseno de Whisper tiny.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio de salida.
- Capacidad multilingue limitada al ingles en este ajuste fino.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente bancaria: el modelo esta ajustado sobre conversaciones telefonicas del dominio financiero (MINDS-14), por lo que puede emplearse para generar transcripciones de llamadas entrantes y alimentar sistemas de analitica o control de calidad, siempre con revision humana dado su WER.
- Prototipado rapido de pipelines ASR: con solo 37,76 millones de parametros y un repo de 0,3 GB, permite iterar en local sobre datasets propios sin infraestructura GPU dedicada.
- Generacion de subtitulos para audio de baja calidad: su entrenamiento sobre audio telefonico lo hace adecuado para material con ruido de fondo y muestreo reducido, un escenario donde modelos genericos pueden degradarse.
- Investigacion academica sobre ajuste fino de ASR: sirve como linea base reproducible (hiperparametros y semilla documentados) para comparar estrategias de especializacion de Whisper tiny.
- Clasificacion y enrutamiento de llamadas: las transcripciones pueden alimentar un clasificador posterior de intencion en un contact center, usando el modelo como primer eslabon del pipeline.
- Transcripcion en dispositivos con recursos limitados: su tamano reducido permite ejecucion en CPU o en GPU de gama baja para tareas de dictado o notas de voz en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| MINDS-14 | WER | 0,3146 |
| MINDS-14 | WER ortho | 0,3183 |
| MINDS-14 (validacion) | Loss | 0,5861 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni sobre benchmarks estandar como LibriSpeech o Common Voice.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 150 MB de pesos (37,76 M de parametros), mas overhead de activaciones y del runtime; en la practica cabe en cualquier GPU moderna.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, asi como en iGPU y CPU.
- GPU recomendadas para produccion: no requiere GPU dedicada; una T4 o L4 es mas que suficiente para lotes grandes.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, vLLM no aplica (no es un modelo de texto generativo), llama.cpp no soporta Whisper de forma nativa, Ollama no lo ofrece; alternativas habituales son faster-whisper, whisper.cpp y TGI con soporte ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real o superior en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER (MINDS-14) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alessiodicomo/whisper-tiny-minds14-en | 37,76 M | ventanas de 30 s | 0,3146 (declarado) | apache-2.0 | Hugging Face |
| openai/whisper-tiny | 39 M | ventanas de 30 s | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-base | 74 M | ventanas de 30 s | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | no disponible | apache-2.0 | Hugging Face |

No se dispone de resultados de WER sobre MINDS-14 para los modelos base en la informacion proporcionada, por lo que no es posible cuantificar la mejora del ajuste fino frente a openai/whisper-tiny.

## Limitaciones y advertencias

- WER de 0,3146 sobre el conjunto de evaluacion: aproximadamente uno de cada tres tokens o palabras se transcribe de forma incorrecta, lo que limita su uso sin supervision humana.
- Especializado en ingles y en el dominio bancario de MINDS-14; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado y probablemente sea deficiente.
- Modelo experimental con cero descargas y cero likes en el momento de la consulta; sin validacion independiente de los resultados declarados.
- La model card contiene secciones sin completar ("More information needed"), incluida la descripcion, los usos previstos y la composicion de los datos de entrenamiento.
- Riesgo de alucinacion en ASR: Whisper puede generar texto plausible no presente en el audio, especialmente con silencios o ruido; conviene aplicar umbrales de confianza y revision.
- Sesgos potenciales heredados del corpus MINDS-14 y de los datos originales de Whisper, no evaluados por el autor.
- Licencia apache-2.0, que permite uso comercial, pero al derivar de openai/whisper-tiny conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- No apto para aplicaciones criticas (medicas, legales o financieras) sin un pipeline de verificacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/whisper-tiny-minds14-en
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
