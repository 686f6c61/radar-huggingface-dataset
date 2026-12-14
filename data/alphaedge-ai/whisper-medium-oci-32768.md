# alphaedge-ai/whisper-medium-oci-32768

## Resumen
`whisper-medium-oci-32768` es una version recortada (trimmed) de `openai/whisper-medium`, publicada por el usuario alphaedge-ai, especializada en el idioma occitano (`oc`). El modelo aplica una reduccion de vocabulario de 51.865 a 32.768 tokens (un 36,82% menos) mediante la tecnica de trimming descrita por Loick Bourdois, lo que reduce el numero de parametros del modelo en un 2,56% (de 763.857.920 a 744.302.592) y disminuye la huella de memoria.

El objetivo es ofrecer un modelo de reconocimiento automatico del habla (ASR) para occitano con un vocabulario mas compacto y un coste de memoria menor, manteniendo un comportamiento cercano al modelo original en ese idioma. Es relevante porque el occitano es un idioma de bajos recursos que rara vez recibe optimizaciones especificas, y este recorte permite desplegar el modelo en entornos con restricciones de memoria.

El modelo se distribuye en formato `safetensors` bajo licencia Apache 2.0, con un tamano de repositorio de aproximadamente 1,5 GB, y es compatible con la libreria `transformers` y con endpoints. Su ventana de contexto y arquitectura heredan las del Whisper medium original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 744.302.592 (modelo recortado); 763.857.920 en el original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Whisper medium; no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (solo se indica reduccion de vocabulario, no cuantizacion de pesos) |
| Idiomas soportados | occitano (`oc`); el autor advierte que puede no funcionar bien en otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder disenado para reconocimiento automatico del habla y traduccion de voz, entrenado originalmente con supervision debil a gran escala (paper arXiv:2212.04356). La modificacion aplicada es un recorte de vocabulario (trimming): se reduce el vocabulario del tokenizer de 51.865 a 32.768 tokens, eliminando los tokens poco frecuentes en occitano.

El proceso de seleccion de tokens se realizo mediante mineria sobre 70.426 textos del dataset `lbourdois/fineweb-2-trimming`. Como consecuencia del recorte, el modelo tiene 744.302.592 parametros frente a los 763.857.920 del original. No se indica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o tecnicas de RLHF/DPO tras el recorte; el autor senala que el modelo recortado deberia comportarse de forma similar al original en el idioma objetivo.

## Capacidades
- Reconocimiento automatico del habla (transcripcion) en occitano.
- Traduccion de voz a texto (la tarea `translate` de Whisper, aunque el ejemplo de uso emplea `transcribe`).
- Procesamiento de audio muestreado a 16 kHz, requisito de Whisper.
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues limitadas: el recorte de vocabulario puede degradar el rendimiento en idiomas distintos del occitano.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso
- Transcripcion de audio en occitano para archivos y medios locales: el modelo convierte grabaciones a 16 kHz en texto, aprovechando su especializacion en el idioma y su menor huella de memoria.
- Subtitulado automatico de contenido audiovisual en occitano: se usa el pipeline ASR para generar transcripciones que luego se sincronizan como subtitulos.
- Digitalizacion de patrimonio oral: transcripcion de entrevistas, testimonios o grabaciones historicas en occitano para su indexacion y busqueda.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo casi real para personas con dificultades auditivas en entornos donde se habla occitano.
- Integracion en asistentes de voz regionales: el modelo sirve como componente ASR en pipelines de reconocimiento de comandos o dictado para aplicaciones en occitano.
- Despliegue en entornos con memoria limitada: al reducir el vocabulario y el numero de parametros, el modelo cabe en infraestructura mas modesta que el Whisper medium original, facilitando su uso en servidores pequenos o dispositivos con GPU consumer.
- Investigacion en idiomas de bajos recursos: sirve como base para experimentos de adaptacion y evaluacion de ASR en occitano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de ~744 millones de parametros en `safetensors`, el peso en precision completa ronda los 3 GB, y el repo ocupa 1,5 GB, por lo que se espera un consumo de memoria moderado.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU consumer de gama media-alta (por ejemplo, RTX 3090 o RTX 4090) y para GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con al menos 4-8 GB de VRAM segun la precision, aunque no se especifica en la ficha.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-oci-32768 | 744.302.592 | no disponible | occitano | apache-2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | no disponible | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |

El modelo recortado reduce el vocabulario un 36,82% y los parametros un 2,56% respecto a `openai/whisper-medium`, a cambio de perder cobertura en idiomas distintos del occitano. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- El recorte de vocabulario elimina tokens poco frecuentes en occitano, por lo que el rendimiento puede degradarse notablemente en otros idiomas.
- El autor advierte explicitamente de que el modelo "puede no funcionar bien para otros idiomas".
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente en audio con ruido o acentos no representados.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de mineria pueden tener sus propias condiciones; conviene revisar las licencias de `openai/whisper-medium` y del dataset `lbourdois/fineweb-2-trimming`.
- No se especifican requisitos de contexto, latencia ni cuantizacion, lo que limita la planificacion de despliegue en produccion.
- El modelo tiene muy pocas descargas (29) y ningun like, lo que sugiere una validacion comunitaria limitada.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-oci-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-medium-32768.png
