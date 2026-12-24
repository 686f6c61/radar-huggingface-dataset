# japathak/tirona-parakeet-v3-onnx-int8

## Resumen

tirona-parakeet-v3-onnx-int8 es un espejo sin modificaciones de los ficheros int8 en formato ONNX del modelo NVIDIA Parakeet TDT 0.6B v3, preparados para su uso con la libreria sherpa-onnx. Lo publica el usuario japathak (proyecto Tirona) a partir de la conversion de csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8, en la revision 47ae16ffe8296c615b38407145d645adf5f9e8c0, con el objetivo de que Tirona no dependa de un repositorio ajeno.

Se trata de un modelo de reconocimiento automatico del habla (ASR) de tipo transductor TDT (Token-and-Duration Transducer) con 0,6 mil millones de parametros, cuantizado a int8 y empaquetado en tres grafos ONNX (encoder, decoder y joiner) junto con el vocabulario tokens.txt. El modelo base es nvidia/parakeet-tdt-0.6b-v3, propiedad de NVIDIA y distribuido bajo licencia CC BY 4.0.

Su relevancia radica en que permite ejecutar inferencia ASR en CPU o entornos sin GPU mediante sherpa-onnx, con un tamano de repositorio de 0,7 GB. Al ser un espejo identico byte a byte del upstream, no anade mejoras tecnicas respecto al original: su interes es la trazabilidad y la independencia del repositorio fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Token-and-Duration Transducer), convertida a ONNX (encoder, decoder, joiner) |
| Parametros totales | 0,6 B (indicado en el nombre del modelo base: parakeet-tdt-0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo procede de NVIDIA Parakeet TDT 0.6B v3, un transductor TDT de 0,6 B de parametros. La arquitectura TDT sustituye la salida clasica de transductor por predicciones conjuntas de token y duracion, lo que permite emitir varios tokens por paso de decodificacion y reducir el numero de pasos necesarios en tareas de reconocimiento del habla.

La conversion a ONNX y la cuantizacion a int8 las realiza el proyecto sherpa-onnx; este repositorio es un espejo byte a byte de esos cuatro ficheros (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx y tokens.txt), sin reentrenamiento ni cambios por parte de Tirona. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO) en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Inferencia mediante sherpa-onnx, con soporte para ejecucion en CPU.
- Modelo cuantizado a int8, orientado a despliegue con huella de memoria reducida.
- No se documentan capacidades de traduccion, diarizacion, timestamps, tool calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de audio en servidores sin GPU: al estar cuantizado a int8 y en ONNX, puede ejecutarse en CPU con sherpa-onnx en entornos donde no hay acelerador disponible.
- Aplicaciones de escritorio o moviles con ASR integrado: el tamano del repositorio (0,7 GB) y la cuantizacion int8 permiten empaquetar el modelo en aplicaciones locales sin dependencias de servicios en la nube.
- Pipelines de subtitulado o indexacion de audio: el modelo recibe audio y devuelve texto, lo que encaja en procesos por lotes de transcripcion de grabaciones.
- Prototipos de asistentes por voz: integracion en un pipeline de captura de audio seguido de inferencia sherpa-onnx para obtener la transcripcion.
- Reproducibilidad y auditoria de dependencias: al ser un espejo fijado a una revision concreta del upstream, permite a Tirona construir sin depender de un repositorio externo.
- Evaluacion comparativa de ASR en CPU: permite medir el rendimiento de Parakeet TDT 0.6B v3 en su variante int8 frente a otras variantes del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo esta cuantizado a int8 con 0,6 B de parametros, por lo que su huella es reducida y esta pensado para ejecucion en CPU mediante sherpa-onnx.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el formato ONNX int8 y sherpa-onnx estan orientados a despliegue en CPU, aunque no se documenta compatibilidad con GPU concretas.
- Opciones de despliegue: sherpa-onnx (libreria indicada en el repositorio). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| japathak/tirona-parakeet-v3-onnx-int8 | 0,6 B | ONNX (sherpa-onnx) | int8 | CC BY 4.0 | Espejo byte a byte del upstream |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 | 0,6 B | ONNX (sherpa-onnx) | int8 | CC BY 4.0 | Repositorio fuente; incluye grabaciones de prueba y bpe.vocab |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | Checkpoint original de NVIDIA | no disponible | CC BY 4.0 | Modelo base original |

Los tres modelos comparten arquitectura y parametros; las diferencias se limitan al formato de empaquetado y a los ficheros incluidos.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no incorpora mejoras respecto al upstream y depende de que los ficheros originales sean correctos.
- No se dispone de informacion sobre idiomas soportados en este repositorio, por lo que no se puede garantizar cobertura multilingue.
- No se han publicado datos de benchmarks ni de evaluacion de errores de transcripcion en la informacion disponible.
- La licencia CC BY 4.0 exige atribucion a NVIDIA Corporation y permite uso comercial con esa condicion.
- El espejo no esta afiliado ni respaldado por NVIDIA ni por el proyecto sherpa-onnx.
- No se documentan restricciones especificas adicionales, pero al tratarse de un modelo ASR puede producir transcripciones erroneas en audio ruidoso o con acentos no representados en sus datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/japathak/tirona-parakeet-v3-onnx-int8
- Repositorio fuente (upstream): https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Proyecto Tirona: https://tirona.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
