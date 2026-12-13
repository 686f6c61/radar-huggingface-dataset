# Enntity/Parakeet-0.6B-Sparkle

## Resumen

Parakeet-0.6B-Sparkle es un paquete de despliegue del modelo de reconocimiento automatico del habla (ASR) Parakeet unified English 0.6B de NVIDIA, convertido por Enntity para ejecutarse dentro de Glitter, su runtime de inferencia, sobre una unica NVIDIA DGX Spark. No se trata de un modelo entrenado desde cero ni de un fine-tuning con datos nuevos: es una redistribucion del modelo base de NVIDIA reempaquetada en formatos optimizados (motor TensorRT en FP16 para el encoder y un contenedor propio `.glit` para el decoder) con un manifiesto `sparkle.json` que incluye checksums SHA-256 de cada fichero.

El modelo resuelve transcripcion de voz a texto en ingles con un tamano compacto de 0,6 mil millones de parametros, lo que permite desplegarlo en hardware de un solo nodo. Su relevancia es practica: forma parte de SparkLive, un sistema de voz en tiempo real de Enntity, donde actua como el componente de "oido" que convierte audio en texto antes de pasarlo a un LLM. La velocidad declarada por el autor (39 ms para transcribir 1 s de audio y 60 ms para 1,7 s, por HTTP y con otros cinco modelos cargados en el mismo proceso) lo situa como una opcion de baja latencia para pipelines conversacionales.

El repositorio ocupa 1,3 GB y se publico en diciembre de 2026. La licencia es la NVIDIA Open Model License, heredada del modelo base, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR tipo RNN-T (encoder en TensorRT FP16, decoder y joint network en contenedor `.glit`) |
| Parametros totales | 0,6 mil millones (heredados del modelo base Parakeet unified en 0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoder en TensorRT); el decoder se distribuye en formato propietario `.glit` |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | TensorRT `.plan` (encoder), `.glit` (decoder, joint network, mel filterbank y vocabulario), manifiesto `sparkle.json` |

## Arquitectura y entrenamiento

El modelo base es Parakeet unified English 0.6B de NVIDIA, un reconocedor del habla de arquitectura encoder-decoder con red conjunta (joint network), el diseno tipico de los sistemas RNN-T. En esta redistribucion, Enntity separa el encoder en un motor TensorRT compilado en FP16 y agrupa el decoder, la red conjunta, el banco de filtros mel y el vocabulario en un unico fichero `.glit`. El paquete incluye ademas un manifiesto con tamano y SHA-256 de cada componente para verificacion de integridad en la instalacion.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste supervisado. Tampoco se documentan innovaciones propias de Enntity mas alla del reempaquetado para Glitter. Un detalle tecnico relevante: los motores TensorRT se compilaron especificamente para la GPU GB10 de la DGX Spark con TensorRT 10.13.3.9 (la version incluida en la imagen `nvcr.io/nvidia/pytorch:25.10-py3`), por lo que no cargan en otras GPU ni en otras versiones de TensorRT.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Integracion como componente de entrada de voz en un pipeline multimodal (SparkLive), donde alimenta a un LLM.
- Despliegue mediante el comando `glitter install parakeet`, con verificacion de checksums de cada fichero.
- Inferencia de baja latencia por HTTP sobre una unica DGX Spark.
- Soporte de tool calling / function calling: no disponible (no es una capacidad del modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio de entrada mas alla de ASR): no disponible.

## Casos de uso

- Transcripcion en tiempo real para asistentes de voz: el modelo convierte audio en texto en decenas de milisegundos, lo que permite alimentar a un LLM conversacional sin introducir latencia perceptible en el turno de usuario.
- Subtitulado y actas de reuniones: al procesar audio continuo en ingles, puede generar transcripciones para documentacion interna o accesibilidad, siempre que se despliegue en el hardware objetivo.
- Dictado por voz en herramientas internas: integrado via HTTP en una aplicacion de escritorio o web, permite convertir dictado en texto para editores o formularios.
- Pipelines de voz a voz (SparkLive): actua como etapa ASR dentro de un sistema completo que encadena reconocimiento, razonamiento y sintesis, con el modelo cargado junto a otros cinco en el mismo proceso.
- Procesamiento por lotes de grabaciones en ingles: para transcripcion de archivos ya existentes en un servidor con DGX Spark, aprovechando el rendimiento medido por el autor.
- Prototipado de interfaces de voz en investigacion: al ser un paquete reproducible con checksums y un comando de instalacion, facilita la replicacion de experimentos de ASR en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni WER, ni MMLU, ni comparativas numericas con otros modelos ASR). El unico dato de rendimiento aportado por el autor es de latencia: 39 ms para transcribir 1 s de audio y 60 ms para 1,7 s, medidos por HTTP en una DGX Spark con otros cinco modelos cargados en el mismo proceso. Las "receipts" se encuentran en la carpeta `results/` del repositorio SparkLive.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,6 mil millones de parametros y el encoder se ejecuta en FP16, pero el paquete solo esta validado en la GPU GB10 de la DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (GPU GB10) exclusivamente, segun el autor.
- Compatibilidad con GPU de consumo: no. Los motores TensorRT estan compilados para GB10 y TensorRT 10.13.3.9; no cargan en otras GPU ni en otras versiones de TensorRT.
- Opciones de despliegue: runtime Glitter (instalacion con `glitter install parakeet`), sobre la imagen Docker basada en `nvcr.io/nvidia/pytorch:25.10-py3`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39 ms por segundo de audio y 60 ms para 1,7 s de audio, medidos por HTTP en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Parakeet-0.6B-Sparkle (Enntity) | 0,6 B | Ingles | NVIDIA Open Model License | Glitter + TensorRT en DGX Spark | Paquete optimizado para GB10; latencia medida por el autor |
| nvidia/parakeet-unified-en-0.6b | 0,6 B | Ingles | NVIDIA Open Model License | Ecosistema NVIDIA (NeMo y otros) | Modelo base original; no disponible en la informacion el detalle de sus formatos |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo transcribe ingles; no soporta otros idiomas.
- El paquete esta atado a la GPU GB10 de la DGX Spark y a TensorRT 10.13.3.9; no es portable a otras GPU ni versiones del runtime.
- El decoder se distribuye en formato propietario `.glit`, no en safetensors ni GGUF, lo que limita su uso fuera de Glitter.
- No hay datos publicados de WER ni de sesgos; se desconoce el comportamiento en acentos, ruido de fondo o audio de baja calidad.
- Riesgo de alucinacion en la transcripcion: no documentado por el autor; conviene validar en produccion.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial y de atribucion; el aviso `NOTICE` detalla los cambios realizados por Enntity. Es necesario revisar los terminos antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se documentan requisitos de VRAM ni limites de duracion de audio.

## Enlaces

- Hugging Face: https://huggingface.co/Enntity/Parakeet-0.6B-Sparkle
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Repositorio Glitter: https://github.com/Enntity/glitter
- Proyecto SparkLive: https://github.com/Enntity/sparklive
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
