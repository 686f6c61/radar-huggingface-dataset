# khalisfoundation/sttm-zipformer-v1-ctc

## Resumen

sttm-zipformer-v1-ctc es un paquete de modelo de reconocimiento automatico del habla (ASR) publicado por khalisfoundation, derivado del modelo Gurbani-AI-sevadaar/sttm-asr-zipformer-v1 (revision e2bc974b9500). Se trata de la cabeza CTC de un modelo Zipformer exportada a ONNX en precision fp32, junto con el fichero de tokenizador original sin modificar y un pequeno model.json que consume la aplicacion de escritorio SikhiToTheMax para su funcion Voice Autopilot.

El modelo esta disenado para la tarea especifica de transcribir audio y mapear lo escuchado a pangtis existentes en la base de datos de la aplicacion mediante identificadores de versiculo; el modelo no genera texto de Gurbani por si mismo. El paquete ocupa 0,3 GB en el repositorio y se distribuye bajo licencia Apache-2.0, lo que facilita su integracion en aplicaciones de escritorio sin restricciones adicionales de uso comercial.

Su relevancia radica en que es un ejemplo de empaquetado listo para produccion de un modelo ASR en formato ONNX, orientado a inferencia local en escritorio, con pesos verificables por SHA-256 y una huella de almacenamiento reducida (266 MB el fichero ONNX principal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabeza CTC (exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (orientado a transcripcion de Gurbani segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (zipformer-v1-ctc.fp32.onnx, 266.015.709 bytes) y tokenizador chars.model (240.935 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Zipformer, un codificador de tipo transformer con conexiones U-Net y atencion eficiente, combinado con una cabeza de clasificacion CTC (Connectionist Temporal Classification). En este repositorio solo se incluye la cabeza CTC exportada a ONNX en fp32, que recibe audio como entrada; el tokenizador (chars.model) se mantiene sin cambios respecto al modelo original.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo original procede de Gurbani-AI-sevadaar/sttm-asr-zipformer-v1, cuyo credito se atribuye explicitamente a sus autores en la model card. La innovacion practica de este paquete es el formato de distribucion: ONNX fp32 con hashes SHA-256 por fichero y un model.json de 109 bytes que la aplicacion de escritorio lee para cargar el modelo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a simbolos mediante CTC).
- Inferencia local en aplicaciones de escritorio mediante ONNX Runtime.
- Integracion con el mapeo de transcripciones a pangtis por identificador de versiculo dentro de SikhiToTheMax.
- Soporte de audio como unica modalidad de entrada.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de voz en la aplicacion SikhiToTheMax: el modelo recibe audio del usuario en Voice Autopilot y la aplicacion mapea la salida CTC a pangtis existentes en su base de datos por verse ID, sin que el modelo genere texto.
- Busqueda por voz de versiculos: el usuario dicta un fragmento y la aplicacion localiza la pangti correspondiente en la base de datos usando la transcripcion del modelo como entrada.
- Inferencia offline en escritorio: al ser un fichero ONNX fp32 de 266 MB con ONNX Runtime, permite ejecucion local sin conexion a servicios en la nube.
- Distribucion reproducible en aplicaciones de escritorio: los hashes SHA-256 de model.json, chars.model y zipformer-v1-ctc.fp32.onnx permiten verificar la integridad del paquete en el instalador.
- Prototipado de ASR con Zipformer/CTC: sirve como referencia para integrar modelos Zipformer exportados a ONNX en pipelines propios con tokenizador de caracteres.
- Verificacion de derivaciones de modelos: al documentar la revision de origen (e2bc974b9500) y la licencia Apache-2.0, facilita auditorias de procedencia en proyectos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX fp32 ocupa 266 MB, por lo que la huella de memoria del modelo es del orden de cientos de MB, aunque no se especifica el pico de memoria en ejecucion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato ONNX permite ejecucion en CPU y en GPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato publicado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khalisfoundation/sttm-zipformer-v1-ctc | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| Gurbani-AI-sevadaar/sttm-asr-zipformer-v1 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo de origen) |
| Otras alternativas ASR Zipformer/CTC | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El modelo solo realiza transcripcion; no genera texto de Gurbani y depende del mapeo por verse ID que implementa la aplicacion.
- Solo se publica en fp32; no hay versiones cuantizadas (int8, fp16) en el repositorio.
- No se documentan idiomas soportados ni metricas de error (WER/CER).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial con atribucion; el credito del modelo original corresponde a Gurbani-AI-sevadaar.
- El pipeline no esta declarado en Hugging Face y el repositorio no registra descargas ni likes, por lo que no hay validacion comunitaria visible.
- El model.json de 109 bytes y la integracion dependen de la aplicacion SikhiToTheMax; su uso fuera de ese contexto requiere implementar la logica de mapeo a pangtis.

## Enlaces

- Hugging Face: https://huggingface.co/khalisfoundation/sttm-zipformer-v1-ctc
- Modelo de origen: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1 (revision e2bc974b9500)
