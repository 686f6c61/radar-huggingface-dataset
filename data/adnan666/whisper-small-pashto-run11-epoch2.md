# Adnan666/whisper-small-pashto-run11-epoch2

## Resumen

whisper-small-pashto-run11-epoch2 es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) Whisper Small de OpenAI, especializado en pastun (pashto). Lo desarrolla el usuario Adnan666 como parte de una serie de experimentos de ajuste (run11) sobre un checkpoint intermedio denominado whisper-small-pashto-run11-cv24only. El modelo parte de la arquitectura encoder-decoder transformer de Whisper Small, con 241.734.912 parametros, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El problema que aborda es la transcripcion de audio en pastun, un idioma con recursos limitados y escasa representacion en los corpus de entrenamiento de los modelos ASR multilingues. El ajuste se realizo con la libreria Transformers y el Trainer de Hugging Face, con un regimen de learning rate muy bajo (5e-06) y una sola epoca de entrenamiento sobre un conjunto de datos no especificado en la model card.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint concreto con un WER de evaluacion del 50,23 %, una cifra que debe interpretarse con cautela porque el conjunto de evaluacion no se detalla; por otro, sirve como ejemplo de practica de ajuste fino de ASR para idiomas de bajos recursos. El modelo es pequeno y puede ejecutarse en hardware de consumo, lo que lo hace accesible para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos, valor estandar de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | pastun (objetivo del ajuste); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Small: un transformer encoder-decoder con atencion multi-cabeza, entrenado originalmente por OpenAI para transcripcion y traduccion de voz multilingue. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas mel, y el decoder genera tokens de texto condicionados por tokens especiales de idioma y tarea. El checkpoint de partida es Adnan666/whisper-small-pashto-run11-cv24only, que a su vez es un ajuste previo del mismo autor.

El ajuste fino se realizo con el Trainer de Transformers con los siguientes hiperparametros: learning rate de 5e-06, batch de entrenamiento de 16 con acumulacion de gradiente de 2 (batch efectivo de 32), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 200 pasos de calentamiento, una epoca de entrenamiento, semilla 42 y precision mixta nativa AMP. La model card no especifica el dataset de entrenamiento ni su composicion, y solo indica que se desconoce ("unknown dataset"). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (ASR) en pastun, con salida de transcripcion de texto.
- Transcripcion de audio de hasta 30 segundos por ventana, segun el diseno estandar de Whisper.
- Capacidad multilingue heredada de Whisper Small, aunque el ajuste esta orientado al pastun y puede degradar el rendimiento en otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la entrada de voz.
- Compatible con la pipeline automatic-speech-recognition de Transformers y con endpoints de Hugging Face.

## Casos de uso

- Transcripcion de entrevistas y testimonios en pastun: el modelo puede convertir grabaciones de audio en texto para su posterior analisis cualitativo, aprovechando su tamano reducido para procesar lotes en una sola GPU de consumo.
- Subtitulado de contenido audiovisual en pastun: integrado en un pipeline que segmenta el audio en ventanas de 30 segundos y aplica el modelo a cada segmento, permite generar subtitulos para videos educativos o informativos.
- Investigacion linguistica sobre pastun: la transcripcion de corpus orales facilita estudios foneticos, lexicos y morfologicos, aunque el WER del 50 % exige revision humana.
- Prototipado de asistentes de voz para pastun: el modelo sirve como componente ASR en un sistema de reconocimiento de comandos o dictado, con la advertencia de que la precision actual es limitada.
- Generacion de datos de entrenamiento para otros modelos: las transcripciones, tras correccion manual, pueden alimentar corpus de texto en pastun para tareas posteriores de NLP.
- Despliegue en entornos con recursos limitados: al tener 241 millones de parametros, puede ejecutarse en CPU o en GPUs de gama media para tareas de transcripcion por lotes no criticas en tiempo real.
- Evaluacion comparativa de tecnicas de ajuste fino: el checkpoint documenta una curva de entrenamiento completa con WER por paso, lo que lo hace util como referencia metodologica en experimentos de ASR para idiomas de bajos recursos.

## Benchmarks y rendimiento

La model card declara un unico resultado en el conjunto de evaluacion, sin especificar su composicion:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,0639 |
| WER (evaluacion) | 50,2334 % |

La curva de entrenamiento registrada muestra una evolucion del WER entre el 47,94 % (mejor valor, paso 18000) y el 51,47 % (peor valor, paso 34000), sin una tendencia clara de mejora sostenida. El model-index oficial no contiene resultados adicionales. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos (241,7 M de parametros), mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para los pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es muy ligero y no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: pipeline de Transformers, vLLM (para ASR segun soporte), TGI, llama.cpp no aplica por ser un modelo de audio, y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en pastun | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-pashto-run11-epoch2 | 241,7 M | 30 s | 50,23 % (evaluacion no detallada) | Apache 2.0 | Hugging Face |
| Whisper Small original (OpenAI) | 241,7 M | 30 s | no disponible para pastun | MIT | Hugging Face, OpenAI |
| Whisper Large-v3 (OpenAI) | 1.550 M | 30 s | no disponible para pastun | MIT | Hugging Face, OpenAI |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- El WER de evaluacion del 50,23 % indica que aproximadamente la mitad de las palabras se transcriben incorrectamente; no es adecuado para produccion sin revision humana.
- El conjunto de evaluacion no esta documentado, por lo que el WER puede no ser representativo de dominios o acentos distintos.
- El dataset de entrenamiento es desconocido, lo que impide evaluar sesgos de dominio, calidad de las transcripciones de referencia o cobertura dialectal.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en segmentos con ruido o silencio.
- Limitacion de contexto: la ventana de audio es de 30 segundos; audios mas largos requieren segmentacion externa.
- El ajuste esta orientado al pastun y puede degradar el rendimiento en otros idiomas respecto al Whisper Small original.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar el cumplimiento de derechos sobre los datos.
- El repositorio tiene un tamano de 362,7 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento; conviene revisar que archivos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adnan666/whisper-small-pashto-run11-epoch2
- Modelo base: https://huggingface.co/Adnan666/whisper-small-pashto-run11-cv24only
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Documentacion de Whisper en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper
