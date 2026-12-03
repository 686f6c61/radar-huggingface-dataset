# mangaba-ai/Mangaba-Voz

## Resumen

Mangaba-Voz es un modelo de reconocimiento automatico del habla (ASR) para portugues, publicado por Mangaba AI. Se trata de un fine-tuning de openai/whisper-small (244 M de parametros) sobre el corpus google/fleurs en portugues de Brasil, con el objetivo de ofrecer transcripcion con puntuacion y mayusculas que funcione tanto en CPU como en GPU. El modelo se distribuye en formato safetensors y con licencia Apache-2.0.

La relevancia del modelo reside en su rendimiento medido: sobre el split pt_br de FLEURS (919 frases), reporta un WER del 7,6 %, frente al 13,95 % de la variante de 74 M y al 24,4 % de la de 39 M. Es, por tanto, una opcion intermedia en coste computacional para transcripcion en portugues, sin necesidad de infraestructura de gran escala.

Conviene senalar una particularidad importante: la model card indica que los pesos son los de openai/whisper-small "sin alteracion", y que el trabajo de Mangaba AI consiste en la evaluacion y el reporte en portugues de Brasil. Es decir, el valor anadido declarado es la medicion y la guia de uso, no un ajuste adicional de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), segun el modelo base openai/whisper-small |
| Parametros totales | 241.734.912 (244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; para audio mas largo se recomienda `chunk_length_s=30` |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Portugues (pt), con evaluacion especifica en portugues de Brasil (pt_br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-small |
| Dataset de evaluacion | google/fleurs (CC BY 4.0) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper en su variante small: un transformer encoder-decoder con atencion estandar, disenado para mapear espectrogramas de audio a tokens de texto. El modelo base fue entrenado por OpenAI con un corpus multilingue debilmente supervisado de gran escala; la model card de Mangaba-Voz no detalla el numero de tokens ni la composicion exacta de ese corpus, por lo que esos datos deben consultarse en la documentacion de openai/whisper-small.

En cuanto al ajuste, la model card afirma explicitamente que los pesos publicados son los de openai/whisper-small sin alteracion. El trabajo de Mangaba AI se centra en la evaluacion sobre FLEURS pt_br y en la documentacion de uso (puntuacion, mayusculas, gestion de audio largo mediante chunking). No se documentan en la informacion disponible procesos de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en portugues, con puntuacion y mayusculas.
- Procesamiento de audio por segmentos de hasta 30 segundos; audio mas largo mediante chunking (`chunk_length_s=30`).
- Ejecucion en CPU o GPU, segun la model card.
- Salida de texto plano a traves de `transformers.pipeline("automatic-speech-recognition")`.
- Soporte de los parametros `language="pt"` y `task="transcribe"` en la generacion.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR.
- No se documentan capacidades multilingues mas alla del portugues en la evaluacion realizada.

## Casos de uso

- Transcripcion de reuniones y entrevistas en portugues: el modelo genera texto con puntuacion y mayusculas directamente, lo que reduce el postprocesado; para sesiones largas se segmenta el audio con `chunk_length_s=30`.
- Subtitulado de contenido audiovisual en portugues de Brasil: al ejecutarse en CPU o GPU, puede integrarse en pipelines de postproduccion sin requerir hardware dedicado de gama alta.
- Generacion de actas y notas de voz: el modelo convierte grabaciones de voz en texto utilizable como borrador, adecuado para flujos internos donde el WER del 7,6 % en habla leida es aceptable.
- Indexacion y busqueda de archivos de audio: transcribir un archivo de grabaciones permite construir un indice de texto sobre el que aplicar busqueda; el tamano de 244 M facilita procesar lotes en una sola GPU de consumo.
- Accesibilidad: conversion de audio a texto para personas con dificultades auditivas en contenido en portugues, con la ventaja de que el modelo cabe en entornos modestos.
- Prototipado rapido de asistentes de voz en portugues: al cargarse con `transformers` en pocas lineas, sirve como linea base medible antes de invertir en modelos mayores.
- Evaluacion comparativa de ASR en portugues: el modelo y su metodologia de medicion (WER sobre FLEURS pt_br, texto en minusculas y sin puntuacion) sirven como referencia reproducible para comparar alternativas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre FLEURS pt_br (919 frases leidas por hablantes brasilenos; WER calculado con texto en minusculas y sin puntuacion):

| Modelo | Parametros | WER (FLEURS pt_br) |
|---|---|---|
| Version de 39 M | 39 M | 24,4 % |
| Version de 74 M | 74 M | 13,95 % |
| Mangaba-Voz | 244 M | 7,6 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (p. ej. MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 244 M de parametros, los pesos en safetensors ocupan aproximadamente 1 GB, por lo que la inferencia en fp32 requiere del orden de 1 GB de VRAM mas el overhead de activaciones.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, una GPU de consumo con al menos 2-4 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, segun el tamano del modelo; la model card afirma que funciona en CPU o GPU.
- Opciones de despliegue: `transformers` pipeline (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el repo no incluye pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Voz | 244 M | Segmentos de 30 s | Whisper-small evaluado en pt_br | Apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | Segmentos de 30 s | ASR multilingue | Apache-2.0 | Hugging Face |
| Version de 74 M (Mangaba) | 74 M | Segmentos de 30 s | ASR en portugues, menor coste | no disponible en la informacion | Referenciada en la model card |
| Version de 39 M (Mangaba) | 39 M | Segmentos de 30 s | ASR en portugues, minimo coste | no disponible en la informacion | Referenciada en la model card |

Las variantes de 39 M y 74 M se citan en la model card como terminos de comparacion de WER; no se detalla su licencia ni su identificador de repositorio en la informacion disponible. No se aportan comparaciones con otros modelos ASR de terceros.

## Limitaciones y advertencias

- Nombres propios extranjeros son el error mas frecuente: la model card cita el ejemplo de "Giancarlo Fisichella" transcrito como "Shen Carlos Fiziquela".
- El WER penaliza diferencias de grafia de numeros (por ejemplo, "seculo 3" frente a "seculo III"), lo que puede inflar la tasa de error percibida.
- La evaluacion se realizo sobre habla leida y limpia; llamadas telefonicas y entornos ruidosos deben medirse con audio del propio caso de uso antes de adoptar el modelo en produccion.
- La model card indica que los pesos son los de openai/whisper-small sin alteracion; conviene verificar el alcance real del ajuste antes de asumir mejoras especificas en portugues.
- El modelo solo se evalua en portugues; no hay evidencia publicada de rendimiento en otros idiomas.
- La titularidad del ajuste y del card se atribuye a Mangaba AI, con la nota de que la empresa esta en constitucion y la titularidad figura a nombre del fundador, Dheiver Santos; el modelo base sigue la licencia Apache-2.0 de OpenAI.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion correspondiente y revisarse las condiciones del modelo base.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente con ruido o audio de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Voz
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
- Informe de Mangaba AI: https://www.mangaba.ia.br/artigos/transcricao-de-voz-portugues
- Sitio de Mangaba AI: https://mangaba.ia.br
