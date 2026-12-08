# 65hugginDaface/moonshine-tiny-ml

## Resumen

moonshine-tiny-ml es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla moonshine-ai/moonshine-tiny, desarrollado por el usuario 65hugginDaface y publicado en Hugging Face. Se trata de un modelo especializado en transcripcion de audio a texto (pipeline automatic-speech-recognition) construido sobre la arquitectura Moonshine, disenada por Useful Sensors para ASR eficiente en dispositivos con recursos limitados. El modelo cuenta con 18.835.200 parametros y un repositorio de 2,7 GB, e incluye pesos en formato safetensors compatibles con la libreria transformers.

El modelo resuelve la tarea de transcripcion automatica del habla mediante un ajuste fino sobre un dataset no especificado por el autor. Su relevancia radica en que parte de la familia Moonshine, que optimiza la relacion entre precision y coste computacional para ASR en tiempo real, y en que se distribuye bajo licencia MIT, lo que facilita su uso comercial. No obstante, la informacion publicada es muy limitada: la model card esta generada automaticamente por el Trainer de Hugging Face y no documenta el dataset de entrenamiento, los idiomas soportados ni las intenciones de uso.

Los resultados declarados en la evaluacion muestran un WER de 43,45 y un CER de 10,0 sobre un conjunto de validacion no descrito, con una perdida de validacion de 0,9844. Estos valores indican que el ajuste no alcanza todavia una calidad de produccion para transcripcion general, por lo que debe considerarse un modelo experimental o un punto de partida para futuros ajustes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (encoder-decoder para reconocimiento automatico del habla) |
| Parametros totales | 18.835.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Moonshine, una familia de modelos de reconocimiento automatico del habla disenada para inferencia eficiente con ventanas de audio de duracion variable, lo que reduce el coste computacional frente a los enfoques que procesan audio con relleno a una longitud fija. El modelo base moonshine-tiny es la variante mas pequena de la familia, con aproximadamente 27 millones de parametros en su version original; el ajuste fino publicado conserva la estructura del modelo base y actualiza sus pesos mediante entrenamiento supervisado.

El entrenamiento se realizo con el Trainer de Hugging Face sobre un dataset no identificado por el autor. Los hiperparametros declarados incluyen una tasa de aprendizaje de 1e-4, batch total de 64 (16 por dispositivo en 2 GPU con acumulacion de 2 pasos), optimizador AdamW con betas (0,9; 0,999), scheduler coseno con 300 pasos de calentamiento, 6000 pasos de entrenamiento, semilla 42 y precision mixta nativa (AMP). Se ejecuto durante aproximadamente una epoca completa, segun la tabla de resultados de entrenamiento. No se documenta el numero de tokens de audio ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo ASR supervisado). Las versiones de framework empleadas fueron Transformers 5.27.0, PyTorch 2.11.0+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) en el pipeline automatic-speech-recognition.
- Procesamiento de audio de duracion variable gracias al diseno de ventana dinamica de la arquitectura Moonshine.
- Inferencia eficiente en CPU y en dispositivos de bajos recursos, heredada del modelo base moonshine-tiny.
- Compatibilidad con la libreria transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- Capacidades multilingues: no disponibles; el autor no especifica los idiomas del dataset de ajuste.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el reducido tamano del modelo (18,8 M de parametros) permite ejecutarlo en el propio dispositivo, transcribiendo grabaciones cortas sin enviar audio a la nube.
- Subtitulado automatico de videos de baja latencia: la arquitectura Moonshine procesa audio de duracion variable, lo que facilita generar subtitulos en flujos de emision con recursos limitados.
- Prototipado rapido de pipelines ASR: al estar en formato transformers y safetensors, se integra directamente en scripts de Python con la clase correspondiente del pipeline para validar ideas antes de escalar a modelos mayores.
- Preprocesado de audio para analitica: transcripcion de grabaciones de call centers o reuniones para alimentar sistemas de busqueda y clasificacion de texto, siempre que el WER de 43,45 sea aceptable para el dominio concreto.
- Investigacion en ajuste fino de ASR: sirve como referencia reproducible de un fine-tuning sobre moonshine-tiny con hiperparametros documentados, util para comparar estrategias de entrenamiento.
- Asistentes de voz embebidos en dispositivos IoT: el bajo coste computacional del modelo base permite integrar transcripcion en hardware con poca memoria, aunque la calidad actual exige validacion previa en el dominio objetivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (dataset no descrito):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,9844 |
| CER | 10,0 |
| WER | 43,45 |

Evolucion durante el entrenamiento (seleccion de puntos):

| Paso | Loss entrenamiento | Loss validacion | CER | WER |
|---|---|---|---|---|
| 500 | 2,5725 | 2,2443 | 27,6 | 75,16 |
| 1500 | 1,5681 | 1,4262 | 16,25 | 57,39 |
| 3000 | 1,1657 | 1,0740 | 12,83 | 55,3 |
| 4500 | 0,8700 | 0,9948 | 11,73 | 52,24 |
| 6000 | 0,7701 | 0,9844 | 10,0 | 43,45 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (18,8 M de parametros, aproximadamente 75 MB de pesos en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPU dedicada y puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en Raspberry Pi y dispositivos moviles para la variante tiny.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje, no a ASR).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-ml | 18,8 M | no disponible | 43,45 (declarado) | MIT | Hugging Face |
| moonshine-ai/moonshine-tiny | aproximadamente 27 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Whisper tiny (OpenAI) | 39 M | 30 s de audio | no disponible en esta ficha | MIT | Hugging Face, OpenAI |

La comparacion con Whisper tiny es pertinente por categoria (ASR de bajo coste) y licencia permisiva, pero no se dispone de resultados de WER comparables en la informacion proporcionada. El modelo base moonshine-tiny es la referencia directa del ajuste; el autor no publica su WER en la model card consultada.

## Limitaciones y advertencias

- El WER declarado de 43,45 es elevado para uso en produccion; la calidad real dependera del dominio y del idioma, que no se documentan.
- La model card esta generada automaticamente y no describe el dataset de entrenamiento, los idiomas ni los usos previstos, lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos o vocabulario especializado, dado el reducido tamano del modelo.
- No se especifican los idiomas soportados; no debe asumirse cobertura multilingue.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El conjunto de evaluacion no esta descrito, por lo que las metricas no son reproducibles ni comparables de forma fiable.
- No se documentan limitaciones de contexto de audio ni la duracion maxima de las ventanas procesables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/65hugginDaface/moonshine-tiny-ml
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-tiny
- Repositorio de Moonshine (Useful Sensors): no disponible en la informacion proporcionada
- Paper de Moonshine: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
