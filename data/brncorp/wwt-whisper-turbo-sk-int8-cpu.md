# BrnCorp/wwt-whisper-turbo-sk-int8-cpu

## Resumen

`wwt-whisper-turbo-sk-int8-cpu` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, derivado de `kinit/whisper-large-v3-turbo-sk` y convertido por BrnCorp.ie para inferencia en dispositivo (on-device) en telefonos Android. Forma parte del motor del que depende la aplicacion "What was that?", que transcribe llamadas y reuniones de forma totalmente offline: el paquete se descarga desde este repositorio y se verifica por sha256 antes de usarse.

El modelo no incorpora entrenamiento adicional: los pesos son los del modelo base, almacenados en fp16 o int8, y adaptados al runtime LiteRT / sherpa-onnx para ejecutarse en CPU. El repositorio ocupa 1,0 GB y distribuye un unico artefacto, `wwt-whisper-turbo-sk-kinit-int8.zip` (1,04 GB), pensado para funcionar en cualquier telefono Android reciente sin acelerador dedicado.

Su relevancia radica en que demuestra un flujo completo de despliegue de Whisper large-v3-turbo en movil: cuantizacion int8, ejecucion en CPU a aproximadamente 2x tiempo real sobre un Dimensity 9500 y una calidad medida de 7,0 % WER en FLEURS eslovaco (6,9 % en banda telefonica de 8 kHz), con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder), convertido a LiteRT / sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CPU); el modelo base se almacena en fp16 o int8 |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | paquete LiteRT / sherpa-onnx dentro de `wwt-whisper-turbo-sk-kinit-int8.zip` (1,04 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint `kinit/whisper-large-v3-turbo-sk`, un fine-tuning de Whisper large-v3-turbo para eslovaco. Whisper emplea una arquitectura transformer encoder-decoder para transcripcion de audio a texto; la variante "turbo" de large-v3 reduce el numero de capas del decoder respecto a large-v3, lo que disminuye el coste de inferencia manteniendo la calidad del encoder.

No hubo entrenamiento adicional durante esta conversion: segun la model card, los pesos son los del modelo base y el trabajo realizado consistio en adaptarlos a inferencia on-device mediante LiteRT y sherpa-onnx, con almacenamiento en fp16 o int8. La model card advierte de que la salida puede aparecer en minusculas y sin puntuacion en aquellos casos en que el modelo base fue entrenado con texto normalizado. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en eslovaco, en modo offline y sobre CPU.
- Ejecucion on-device en Android mediante sherpa-onnx con pesos int8.
- Procesamiento de audio de banda telefonica (8 kHz), con calidad medida en ese regimen.
- Integracion en la aplicacion "What was that?" para transcripcion de llamadas y reuniones.
- Verificacion de integridad del paquete mediante sha256 antes de su uso.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de llamadas telefonicas en Android: el paquete procesa audio de banda telefonica (8 kHz) con un 6,9 % WER medido en FLEURS, lo que lo hace adecuado para grabar y transcribir llamadas sin enviar datos a la nube.
- Actas de reuniones offline: la aplicacion "What was that?" usa este paquete para transcribir reuniones en el propio telefono, cumpliendo requisitos de privacidad al no salir el audio del dispositivo.
- Subtitulado local de notas de voz: al ejecutarse a aproximadamente 2x tiempo real en un Dimensity 9500, permite transcribir grabaciones de forma interactiva en CPU.
- Aplicaciones de accesibilidad para usuarios eslovacos: transcripcion en tiempo casi real de conversaciones presenciales en un telefono Android reciente sin GPU dedicada.
- Procesamiento por lotes en movil: transcripcion diferida de grabaciones almacenadas cuando no hay conectividad, aprovechando que el modelo funciona completamente offline.
- Integracion en pipelines de terceros con sherpa-onnx: al distribuirse como paquete LiteRT/sherpa-onnx con licencia MIT, puede incorporarse en aplicaciones Android propias que necesiten ASR en eslovaco sin depender de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLEURS sk (40 clips) | 7,0 % WER |
| FLEURS sk, banda telefonica (8 kHz) | 6,9 % WER |
| Velocidad de inferencia | aproximadamente 2x tiempo real en Dimensity 9500 (CPU) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Ejecucion en CPU: el paquete esta disenado para sherpa-onnx int8 y funciona en cualquier telefono Android reciente.
- VRAM estimada: no aplica; la inferencia es en CPU. El paquete descargado ocupa 1,04 GB en almacenamiento.
- GPU recomendadas: no disponibles; el artefacto esta orientado a CPU.
- Cabe en consumer GPU: no aplica para este paquete concreto (orientado a CPU movil).
- Opciones de despliegue: LiteRT / sherpa-onnx en Android; la model card no documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: aproximadamente 2x tiempo real medido en un Dimensity 9500.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwt-whisper-turbo-sk-int8-cpu` (este) | no disponible | no disponible | 7,0 % WER FLEURS sk; ~2x tiempo real en Dimensity 9500 | MIT | Hugging Face (LiteRT/sherpa-onnx) |
| `kinit/whisper-large-v3-turbo-sk` (base) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |
| Whisper large-v3-turbo (original) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de ASR en eslovaco.

## Limitaciones y advertencias

- Solo soporta eslovaco; no se documenta multilingue.
- La salida puede aparecer en minusculas y sin puntuacion cuando el modelo base fue entrenado con texto normalizado.
- El modelo no ha sido reentrenado: hereda los sesgos y errores del checkpoint `kinit/whisper-large-v3-turbo-sk`.
- Riesgo de alucinacion propio de Whisper en audio ruidoso, silencios o segmentos ambiguos; no se documentan mecanismos de mitigacion en este paquete.
- La licencia MIT permite uso comercial, pero la model card solicita atribuir a los autores del modelo original (`kinit/whisper-large-v3-turbo-sk`) y a BrnCorp.ie por la conversion.
- El paquete esta orientado a CPU movil con sherpa-onnx; no se documenta su uso en servidores ni con otros runtimes.
- El rendimiento medido (2x tiempo real) corresponde a un Dimensity 9500; en telefonos de gama inferior la latencia sera mayor.
- No se documentan requisitos de version de Android ni de sherpa-onnx.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-sk-int8-cpu
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
