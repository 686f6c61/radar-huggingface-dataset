# huggnico/whisper-tiny_to_spanish_accent_09oct

## Resumen

Whisper tiny spanish es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-tiny, desarrollado por el usuario huggnico. El objetivo declarado es adaptar el modelo base, entrenado originalmente por OpenAI sobre una enorme cantidad de audio multilingue, a un conjunto de datos propio denominado spanish_english, presumiblemente para mejorar la transcripcion de audio con acento espanol. El modelo se publica bajo licencia Apache 2.0 y con el formato de pesos safetensors propio de la libreria transformers.

Se trata de un modelo de tamano muy reducido: 37.760.640 parametros (unos 37,8 millones), lo que lo situa en la gama de los modelos ASR ligeros que pueden ejecutarse en CPU o en GPUs de consumo muy modestas. El repositorio ocupa solo 0,3 GB. La arquitectura es la de Whisper tiny, un transformer encoder-decoder con espectrogramas Mel como entrada, sin innovaciones arquitectonicas adicionales por parte del autor del ajuste.

La relevancia de este modelo es limitada y muy especifica: es un experimento de ajuste fino con solo 2.000 pasos de entrenamiento, 27 descargas y ningun "like", y una model card generada automaticamente que deja la mayoria de secciones como "More information needed". Resulta util como punto de partida para quien quiera reproducir un ajuste de Whisper tiny a acentos del espanol, pero no como modelo de produccion. El WER declarado de 12,34 sobre el split de test del dataset spanish_english no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), entrada de espectrograma Mel |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors, admite conversion a GGUF/ONNX con herramientas externas |
| Idiomas soportados | en (segun metadatos); el ajuste se realiza sobre un dataset llamado spanish_english, por lo que se espera comportamiento en espanol, aunque no esta declarado oficialmente |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-tiny, un transformer encoder-decoder con atencion estandar (no lineal, no SSM) que recibe espectrogramas Mel de 80 canales y genera tokens de texto de forma autoregresiva. Whisper tiny es la variante mas pequena de la familia Whisper, con unos 39 millones de parametros en el modelo original; el ajuste conserva esa arquitectura sin modificaciones.

El entrenamiento se realizo con el Trainer de transformers (version 5.23.0.dev0) sobre el dataset spanish_english, con los siguientes hiperparametros: learning rate 1e-5, batch de entrenamiento de 2, batch de evaluacion de 1, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 500 pasos de warmup y un total de 2.000 pasos de entrenamiento. No se documenta el numero de tokens de audio, la composicion del dataset, ni si hubo RLHF, DPO o aumentacion de datos. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, tarea principal del pipeline automatic-speech-recognition.
- Ajuste orientado a acento espanol: el nombre del modelo y el dataset sugieren especializacion en audio con acento espanol, aunque la model card no lo confirma con detalle.
- Manejo de audio en ingles y espanol: el dataset se llama spanish_english y los metadatos declaran idioma "en"; el comportamiento real en espanol no esta verificado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio generativo ni modo thinking.
- Capacidad multilingue limitada: al derivar de whisper-tiny, hereda parte del multilingueismo del modelo base, pero el ajuste puede haber reducido el rendimiento en idiomas distintos del espanol e ingles.

## Casos de uso

- Transcripcion de notas de voz en espanol: el modelo puede convertir audios cortos (hasta 30 segundos por ventana) en texto, adecuado para prototipos de aplicaciones de dictado o mensajeria donde el coste computacional es critico.
- Subtitulado automatico de videos breves: por su tamano reducido, puede ejecutarse en CPU y generar subtitulos para clips de redes sociales, aceptando un WER moderado.
- Preprocesado de audio en pipelines de datos: util para transcribir grandes volumenes de audio a bajo coste antes de un paso de filtrado o etiquetado, dado que 37,8 M de parametros permiten procesamiento masivo en hardware modesto.
- Experimentacion academica sobre acentos: sirve como linea base reproducible para comparar tecnicas de ajuste fino de ASR en espanol, ya que los hiperparametros estan documentados.
- Prototipos de asistentes de voz embebidos: al caber en dispositivos de bajos recursos, puede integrarse en demos de domotica o kioscos con reconocimiento de comandos cortos.
- Evaluacion de calidad de datos de audio: permite detectar audios mal grabados o con ruido comparando la transcripcion del modelo con una referencia, como paso de control de calidad en un corpus.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | spanish_english (split test, config default) | WER | 12,3383 |
| Automatic Speech Recognition | spanish_english (validacion, paso 1.000) | WER | 13,9055 |
| Automatic Speech Recognition | spanish_english (validacion, paso 2.000) | WER | 12,3383 |
| Automatic Speech Recognition | spanish_english (validacion, paso 2.000) | Loss | 0,2460 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El WER de 12,34 no esta verificado por el hub.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (37,8 M de parametros ocupan unos 150 MB); en fp16, unos 75 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU sin problema.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en Raspberry Pi o moviles con runtime optimizado.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), conversion a ONNX, conversion a GGUF para llama.cpp/whisper.cpp, y despliegue via TGI o vLLM (aunque el beneficio de vLLM es marginal a este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a este tamano se espera transcripcion en tiempo real o mas rapida en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huggnico/whisper-tiny_to_spanish_accent_09oct | 37,8 M | ventanas de 30 s | 12,34 (dataset propio, no verificado) | apache-2.0 | Hugging Face, 27 descargas |
| openai/whisper-tiny | ~39 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | ~74 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-small | ~244 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |

La comparativa directa de WER no es posible porque los modelos de OpenAI no publican en esta ficha resultados sobre el dataset spanish_english. En terminos de tamano, este ajuste es el mas ligero de la lista y el unico especificamente ajustado a acento espanol, pero tambien el menos validado.

## Limitaciones y advertencias

- Model card incompleta: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento dicen "More information needed", lo que impide evaluar sesgos y composicion del dataset.
- WER no verificado: el valor de 12,34 esta marcado como no verificado en el model-index; puede no ser reproducible.
- Entrenamiento muy corto: solo 2.000 pasos con batch de 2, lo que sugiere un ajuste ligero y posible sobreajuste al dataset spanish_english.
- Idioma declarado "en" en los metadatos: aunque el nombre indica espanol, el hub lo clasifica como ingles, lo que puede provocar confusion en pipelines automatizados.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente con silencios, ruido o musica.
- Limitacion de ventana: Whisper tiny procesa ventanas de 30 segundos; audios mas largos requieren segmentacion manual o chunking.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el dataset spanish_english por posibles problemas de derechos de autor antes de usar el modelo en produccion.
- Sin datos de sesgos: no se documenta el origen del audio ni la distribucion de acentos, generos o edades, por lo que el rendimiento puede degradarse fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggnico/whisper-tiny_to_spanish_accent_09oct
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Implementacion whisper.cpp: https://github.com/ggerganov/whisper.cpp
