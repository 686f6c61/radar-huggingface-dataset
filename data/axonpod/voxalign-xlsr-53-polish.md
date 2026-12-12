# AxonPod/voxalign-xlsr-53-polish

## Resumen

voxalign-xlsr-53-polish es un modelo de alineamiento forzado (forced alignment) para polaco, publicado por AxonPod como parte del ecosistema voxalign. No es un modelo de reconocimiento automatico del habla: recibe un audio y el texto exacto que se pronuncia en el y devuelve las marcas temporales de inicio y fin de cada palabra. Resuelve el problema de sincronizar transcripciones ya existentes con la senal de audio, algo necesario para subtitulado, audiolibros, karaoke o segmentacion de corpus de voz.

Tecnicamente deriva de jonatasgrosman/wav2vec2-large-xlsr-53-polish, un wav2vec2-large afinado para polaco sobre XLSR-53, que AxonPod ha convertido a pesos Burn de 16 bits sin reentrenamiento adicional. El resultado se ejecuta mediante la herramienta voxalign, escrita en Rust, que puede correr en GPU (Metal, Vulkan, CUDA) o CPU sin dependencias de Python ni servicios en la nube.

Su relevancia practica esta en que empaqueta un modelo de alineamiento acustico en un formato ligero (0,6 GB) y con licencia Apache-2.0, lo que facilita integrarlo en pipelines de produccion de procesamiento de audio en polaco sin coste de licencia ni infraestructura externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + atencion, base XLSR-53) |
| Parametros totales | no disponible (wav2vec2-large, del orden de 300M en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos Burn de 16 bits (16-bit); no se documentan otras |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16-bit); repo de 0,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2-large de Facebook AI, preentrenada con XLSR-53 (multilingue) y afinada por Jonatas Grosman para polaco. wav2vec2 combina un extractor convolucional de caracteristicas acusticas con un transformer que modela contexto; en tareas de alineamiento forzado se emplean las emisiones por fotograma para localizar cada palabra del texto en la linea temporal del audio.

AxonPod no ha realizado entrenamiento adicional: la model card indica explicitamente que el modelo se ha "convertido a pesos Burn de 16 bits sin entrenamiento posterior". Por tanto, el comportamiento acustico es el del modelo base de Grosman, y la aportacion de AxonPod es el formato de despliegue y la integracion con la herramienta voxalign. No se documentan en la informacion disponible detalles sobre el dataset de afinado, numero de tokens, ni uso de RLHF/DPO (no aplica a esta tarea).

## Capacidades

- Alineamiento forzado palabra a palabra: dado un audio y su transcripcion, devuelve inicio y fin de cada palabra.
- No transcribe: requiere el texto de antemano; no es un ASR.
- Ejecucion local en GPU (Metal, Vulkan, CUDA) o CPU mediante la herramienta voxalign en Rust.
- Sin dependencia de Python ni de servicios en la nube.
- Uso desde linea de comandos: `voxalign --model AxonPod/voxalign-xlsr-53-polish --audio speech.wav --text speech.txt`.
- Disponible como biblioteca Rust (voxalign) para integracion en aplicaciones.
- Especifico para polaco; no cubre otros idiomas.

## Casos de uso

- Subtitulado de cine y video: con el guion o la transcripcion como texto, el modelo genera marcas temporales por palabra para sincronizar subtitulos con precision, evitando el ajuste manual.
- Audiolibros y karaoke: resaltado del texto a medida que se reproduce el audio, usando los tiempos por palabra devueltos por el alineador.
- Segmentacion de corpus de voz: corte de grabaciones largas en frases o palabras para construir datasets de habla en polaco con etiquetas temporales.
- Investigacion fonetica: extraccion de duraciones y limites de palabra para analisis prosodico o de ritmo del habla.
- Doblaje y postproduccion: alineacion de dialogos grabados con el texto de referencia para verificar sincronia o generar pistas de tiempo.
- Pipelines de accesibilidad: generacion de transcripciones sincronizadas para contenido en polaco sin depender de APIs en la nube, ejecutando todo en local.
- Integracion en herramientas Rust: uso como biblioteca dentro de aplicaciones de edicion de audio o video que necesiten alineamiento sin salir del ecosistema Rust.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 0,6 GB en pesos de 16 bits, por lo que la huella en memoria es moderada (del orden de 1 GB o menos en inferencia, estimacion a partir del tamano del repo).
- GPU recomendadas: no se especifican modelos concretos; la herramienta soporta Metal (Apple), Vulkan y CUDA (NVIDIA).
- GPU de consumo: al ser un modelo de ~0,6 GB en 16 bits, es plausible que quepa en GPUs de consumo, aunque no se documenta compatibilidad concreta.
- Opciones de despliegue: herramienta voxalign (CLI) y biblioteca Rust voxalign; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura base | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| voxalign-xlsr-53-polish | Polaco | wav2vec2-large XLSR-53 | Apache-2.0 | Burn 16-bit | Alineamiento forzado, ejecucion local en Rust |
| voxalign-xlsr-53-spanish | Espanol | wav2vec2-large XLSR-53 | Apache-2.0 | Burn 16-bit | Misma familia, otro idioma |
| voxalign-mms-300m | Multilingue | MMS 300M | CC-BY-NC-4.0 | Burn | Cobertura multilingue, licencia no comercial |
| jonatasgrosman/wav2vec2-large-xlsr-53-polish | Polaco | wav2vec2-large XLSR-53 | Apache-2.0 | safetensors/PyTorch | Modelo base original de ASR/afinado |

## Limitaciones y advertencias

- No transcribe: si no se dispone del texto exacto, el modelo no puede alinear; errores en la transcripcion degradan el resultado.
- Especifico de polaco: no soporta otros idiomas.
- Sin datos de benchmarks publicados: el rendimiento real en precision temporal no esta cuantificado en la informacion disponible.
- Derivado sin reentrenamiento: cualquier sesgo o limitacion acustica del modelo base de Grosman se hereda.
- Riesgo de desalineacion en audio con ruido, solapamientos de hablantes o pronunciacion muy alejada del texto.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Dependencia del ecosistema voxalign/Burn: requiere la herramienta o la biblioteca Rust para su uso; no es compatible directamente con frameworks Python habituales.
- No hay informacion sobre sesgos demograficos o dialectales especificos del polaco en la documentacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-polish
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-polish
- Repositorio voxalign: https://github.com/AxonPod/voxalign
- Burn (framework Rust): https://burn.dev
- Familia de modelos voxalign: https://huggingface.co/AxonPod (coleccion de modelos por idioma)
