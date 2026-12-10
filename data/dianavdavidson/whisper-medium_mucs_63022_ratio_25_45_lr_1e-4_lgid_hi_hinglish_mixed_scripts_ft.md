# dianavdavidson/whisper-medium_mucs_63022_ratio_25_45_lr_1e-4_lgid_hi_hinglish_mixed_scripts_FT

## Resumen

Este modelo es un ajuste fino (fine-tuning) de `openai/whisper-medium`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI de tamano medio, publicado por el usuario `dianavdavidson` en Hugging Face. El identificador del repositorio revela el proposito: se ha entrenado sobre un subconjunto del corpus MUCS 63022 con una ratio de mezcla 25/45, una tasa de aprendizaje de 1e-4 y una etiqueta de idioma (lgid) orientada a hindi, hinglish y escritura mixta (mixed scripts). Es, por tanto, un ajuste orientado a mejorar la transcripcion de habla code-switching hindi-ingles, un escenario especialmente dificil para los sistemas ASR convencionales.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper, con 763.857.920 parametros (unos 764 millones) y los pesos en formato safetensors dentro de un repositorio de 58,1 GB que incluye checkpoints intermedios del entrenamiento. La model card fue generada automaticamente por el Trainer de Hugging Face y no documenta el dataset ni los usos previstos, por lo que buena parte de la informacion practica debe inferirse del identificador y de la tabla de resultados de entrenamiento.

Su relevancia es acotada pero concreta: es un ejemplo de adaptacion de Whisper a un dominio linguistico muy especifico mediante fine-tuning supervisado, y sirve como referencia para quien necesite transcribir audio hinglish o con mezcla de alfabetos. No obstante, el WER global declarado (28,30 en el mejor punto de validacion) es elevado para produccion, lo que limita su uso fuera de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estandar de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card (los pesos safetensors admiten conversion a FP16, INT8 e INT4 mediante herramientas externas) |
| Idiomas soportados | no disponible de forma explicita; el identificador apunta a hindi, hinglish y escritura mixta |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder con atencion multi-cabeza estandar, entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado y 5 millones de horas de audio sin supervisar, con capacidad multilingue y tareas de transcripcion y traduccion. El ajuste fino no modifica la arquitectura, solo los pesos, y mantiene la tokenizacion y el mecanismo de etiquetas de idioma del modelo base.

Los hiperparametros documentados en la model card son: learning rate 1e-4, batch de entrenamiento 16 con acumulacion de gradiente de 2 (batch efectivo 32), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler `constant_with_warmup` con 500 pasos de calentamiento, 100 epocas y semilla 42. El entrenamiento se ejecuto con Transformers 5.0.0.dev0, PyTorch 2.9.0+cu126, Datasets 3.6.0 y Tokenizers 0.22.2. La tabla de resultados muestra 19 epocas registradas (hasta el paso 29.773), con una perdida de entrenamiento que desciende de 0,5686 a 0,0352 mientras la perdida de validacion se estanca y repunta a partir de la epoca 5 (de 0,3544 a 0,4909), senal clara de sobreajuste. El mejor WER global registrado es 28,2969 en la epoca 16.

No se documenta el dataset de entrenamiento mas alla de la referencia del identificador al corpus MUCS 63022 con ratio 25/45. No hay informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) sobre audio de hasta 30 segundos por ventana, con la posibilidad de procesar audios mas largos mediante segmentacion.
- Transcripcion de habla code-switching hindi-ingles (hinglish) y de audio con escritura mixta, que es el objetivo declarado por el identificador del modelo.
- Capacidad multilingue heredada de Whisper medium, aunque no verificada ni documentada en esta ficha.
- Tarea de traduccion de voz a texto heredada del modelo base (no evaluada en este ajuste).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no aplica a un modelo ASR.
- No se documenta modo thinking, vision ni audio mas alla de la entrada de voz propia del ASR.

## Casos de uso

- Transcripcion de conversaciones hinglish en atencion al cliente: el ajuste sobre MUCS con etiqueta hindi y escritura mixta lo hace adecuado para llamadas donde el hablante alterna hindi e ingles, un escenario donde Whisper base suele fallar en la transliteracion.
- Subtitulado de contenido audiovisual indio: para videos, podcasts o clases donde aparecen mezclas de idiomas, el modelo puede generar subtitulos con la grafia mixta aprendida durante el fine-tuning.
- Analisis de grabaciones de call centers en India: permite convertir audio a texto para analitica de calidad, siempre que se acepte un WER cercano al 28 % y se combine con revision humana.
- Investigacion en ASR code-switching: sirve como punto de partida reproducible (hiperparametros y curvas publicadas) para experimentos de fine-tuning sobre MUCS u otros corpus similares.
- Prototipado de asistentes de voz para usuarios hindi-ingles: util en fases de prueba de concepto donde el coste de un modelo propietario no esta justificado.
- Generacion de corpus transcritos para entrenamiento posterior: el modelo puede pre-anotar audio y generar datos que luego se corrijan manualmente, dado su bajo coste de despliegue por los 764 millones de parametros.

## Benchmarks y rendimiento

La model card declara los siguientes resultados de validacion durante el entrenamiento (datos del autor, no verificados de forma independiente):

| Epoca | Paso | Perdida de validacion | WER global |
|---|---|---|---|
| 1 | 1567 | 0,3711 | 39,1242 |
| 5 | 7835 | 0,3544 | 32,1746 |
| 10 | 15670 | 0,4411 | 29,7347 |
| 16 | 25072 | 0,4777 | 28,2969 |
| 19 | 29773 | 0,4724 | 28,3111 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con el modelo base en el mismo conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 1,5-1,6 GB solo para pesos, mas memoria de activaciones y buffers de audio; en la practica unos 2-3 GB.
- VRAM estimada en INT8: aproximadamente 0,8-1 GB de pesos, con un total practico de 1,5-2 GB.
- VRAM estimada en INT4: alrededor de 0,4-0,5 GB de pesos, con un total practico cercano a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen sobrado. En entornos de servidor, A100 o H100 no son necesarias para inferencia, solo para reentrenamiento.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para audios cortos.
- Opciones de despliegue: pipeline de `transformers` con `WhisperForConditionalGeneration`, `faster-whisper` (requiere conversion a CTranslate2), `whisper.cpp` (requiere conversion a GGML/GGUF), vLLM no soporta Whisper de forma nativa, TGI no esta orientado a ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware, de la duracion del audio y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (whisper-medium fine-tuned) | 764 M | 30 s por ventana | 28,30 (global, validacion) | apache-2.0 | Hugging Face |
| openai/whisper-medium | 764 M | 30 s por ventana | no disponible en esta ficha | apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s por ventana | no disponible en esta ficha | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | no disponible en esta ficha | apache-2.0 | Hugging Face |

La comparacion de rendimiento con el modelo base en el mismo conjunto de evaluacion no esta disponible, por lo que no puede afirmarse que el fine-tuning mejore a Whisper medium de forma general; solo se constata el WER absoluto declarado por el autor.

## Limitaciones y advertencias

- WER global de 28,30 en validacion: es un valor alto para uso en produccion sin revision humana, especialmente en transcripcion de contenido sensible.
- Sobreajuste evidente: la perdida de validacion aumenta desde la epoca 5 mientras la de entrenamiento sigue bajando; el modelo puede generalizar mal fuera del dominio de MUCS.
- Dataset de entrenamiento no documentado: la model card indica "unknown dataset" y "More information needed" en todas las secciones descriptivas, lo que impide evaluar la representatividad de los datos.
- Sesgos desconocidos: al no documentarse la composicion del corpus, no puede evaluarse el sesgo por acento, genero, edad o region.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente en segmentos con ruido o silencios.
- Limitacion de contexto: la ventana de 30 segundos obliga a segmentar audios largos, con riesgo de cortes en palabras y perdida de coherencia entre segmentos.
- Idiomas no declarados formalmente: el identificador sugiere hindi, hinglish y escritura mixta, pero no hay lista oficial de idiomas soportados ni evaluacion por idioma.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene conservar el aviso de licencia y citar el modelo base de OpenAI.
- Repositorio de 58,1 GB: incluye checkpoints intermedios, lo que complica la descarga y el despliegue si solo se necesitan los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dianavdavidson/whisper-medium_mucs_63022_ratio_25_45_lr_1e-4_lgid_hi_hinglish_mixed_scripts_FT
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
