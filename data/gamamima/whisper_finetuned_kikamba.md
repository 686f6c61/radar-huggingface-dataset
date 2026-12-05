# gamamima/whisper_finetuned_kikamba

## Resumen

Whisper-finetuned-Kikamba es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario gamamima, que adapta el modelo `openai/whisper-small` para la transcripcion de audio en lengua kamba (tambien escrita kikamba), una lengua bantú hablada principalmente en Kenia. El modelo parte de los pesos de Whisper Small y se ha especializado mediante un ajuste fino con LoRA sobre un subconjunto de datos de habla kamba, tras lo cual se fusionaron los pesos del adaptador con el modelo base para permitir una inferencia directa sin capas adicionales.

La relevancia de este modelo reside en su caracter de recurso de bajo coste computacional (241,7 millones de parametros) para una lengua de bajos recursos, un escenario donde los modelos ASR multilingues genericos suelen ofrecer un rendimiento pobre. Al estar basado en Whisper Small, mantiene la arquitectura encoder-decoder transformer del original y es compatible con la libreria `transformers` y con el pipeline de reconocimiento automatico del habla.

El modelo se distribuye con licencia MIT y un tamano de repositorio de 1,0 GB, lo que facilita su despliegue en entornos con recursos limitados. No obstante, la informacion publicada sobre el mismo es escasa: no se detallan metricas de evaluacion, composicion exacta del dataset ni el numero de horas de audio empleadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | kamba |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de Whisper Small: un transformer encoder-decoder con atencion estandar, disenado originalmente para ASR multilingue y traduccion de voz. El encoder procesa espectrogramas mel de audio en ventanas de 30 segundos y el decoder genera la transcripcion token a token. El modelo base `openai/whisper-small` cuenta con aproximadamente 244 millones de parametros, coherente con los 241,7 millones reportados en los safetensors.

El entrenamiento consistio en un ajuste fino mediante LoRA (Low-Rank Adaptation) sobre el modelo base, utilizando el dataset `Kamba-ASR-Data-Subset-484H` (referenciado tambien como `Digital-Divide-Data/Kamba-ASR-Data-Subset-484H`). Tras el entrenamiento del adaptador LoRA, los pesos se fusionaron con el modelo base para producir un checkpoint unico listo para inferencia. La model card no especifica el numero de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion adicional.

## Capacidades

- Transcripcion de audio en lengua kamba a texto (tarea principal de ASR).
- Reconocimiento automatico del habla mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Procesamiento de audio en ventanas de 30 segundos, herencia directa de la arquitectura Whisper.
- Uso directo con la API `pipeline` de Hugging Face y compatible con endpoints de inferencia.
- No se documentan capacidades de traduccion, diarizacion, tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al kamba segun la model card; no se confirma soporte de otras lenguas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en kamba: el modelo convierte grabaciones de audio en texto para documentacion y archivo, aprovechando su especializacion en esta lengua frente a modelos ASR genericos.
- Subtitulado automatico de contenido audiovisual en kamba: util para television, radio o videos divulgativos dirigidos a comunidades kambaparlantes, con procesamiento por ventanas de 30 segundos.
- Construccion de asistentes de voz localizados: el modelo sirve como componente de reconocimiento en asistentes conversacionales para kamba, al ser lo bastante pequeno (241 M de parametros) para desplegarse en servidores modestos.
- Herramientas de accesibilidad: transcripcion en tiempo cuasi real de discursos o clases para personas con discapacidad auditiva en entornos donde se habla kamba.
- Digitalizacion de archivos orales: conversion de grabaciones historicas o etnograficas en kamba a texto para su catalogacion y busqueda.
- Investigacion linguistica: generacion de corpus transcritos de kamba para estudios foneticos, morfologicos o para entrenar otros modelos de procesamiento del lenguaje en esta lengua.
- Integracion en aplicaciones moviles o de borde: su tamano reducido permite ejecucion en dispositivos con recursos limitados mediante tecnicas de cuantizacion, aunque no se documentan conversiones oficiales a GGUF u otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos, mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: en torno a 0,5 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline de ASR, endpoints de Hugging Face (el modelo esta marcado como compatible con endpoints), y potencialmente llama.cpp/Ollama si se generan conversiones a GGUF (no documentadas oficialmente).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gamamima/whisper_finetuned_kikamba | 241,7 M | ventanas de 30 s | kamba | MIT | Hugging Face |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-medium | ~769 M | ventanas de 30 s | multilingue | MIT | Hugging Face |

La comparativa se limita a la familia Whisper, dado que no se dispone de datos de rendimiento para comparar con otros modelos ASR especializados en lenguas africanas. El modelo finetuned sacrifica cobertura multilingue a cambio de especializacion en kamba, con un coste computacional identico al de Whisper Small.

## Limitaciones y advertencias

- El rendimiento puede degradarse con ruido de fondo, condiciones acusticas adversas o variantes dialectales del kamba, tal como advierte la propia model card.
- No se han publicado metricas de evaluacion (WER, CER) que permitan cuantificar la calidad de las transcripciones.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de silencio o audio de baja calidad.
- La model card no detalla la composicion ni el tamano exacto del dataset de entrenamiento, lo que dificulta evaluar la representatividad de los datos.
- El modelo esta limitado al kamba; no se garantiza su uso para otras lenguas.
- Aunque la licencia MIT permite uso comercial, no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de las transcripciones generadas.
- No se documentan conversiones a formatos optimizados (GGUF, ONNX) ni pruebas de latencia en produccion.
- La fecha de creacion del repositorio (2026) y el escaso numero de descargas (145) y likes (1) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gamamima/whisper_finetuned_kikamba
- Adaptador LoRA: https://huggingface.co/gamamima/whisper-small-kikamba_lora_adapter
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/gamamima/Kamba-ASR-Data-Subset-484H
- Dataset alternativo referenciado: https://huggingface.co/datasets/Digital-Divide-Data/Kamba-ASR-Data-Subset-484H
