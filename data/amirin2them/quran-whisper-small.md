# Amirin2them/quran-whisper-small

## Resumen

quran-whisper-small es un modelo publicado en Hugging Face por el usuario Amirin2them el 24 de diciembre de 2026, distribuido en formato ONNX y con licencia Apache 2.0. Por su identificador y su encuadre en la familia Whisper, se trata de una adaptación de un modelo de reconocimiento automático del habla (ASR) de la serie Whisper-small, orientada presumiblemente a la transcripción de recitación coránica en árabe.

La información disponible es muy limitada: el repositorio ocupa 0,3 GB, no acumula descargas ni likes y la model card no incluye descripción técnica, datos de entrenamiento ni evaluación. No se documenta el pipeline, los idiomas soportados ni el proceso de ajuste, por lo que cualquier afirmación sobre su rendimiento o calidad debe considerarse no verificada.

Su relevancia es, por tanto, potencial y no demostrada: un modelo ASR compacto en ONNX puede desplegarse en entornos sin GPU y con dependencias mínimas (ONNX Runtime), lo que resulta atractivo para aplicaciones de transcripción en dispositivos o servicios ligeros, pero la ausencia de benchmarks y de documentación impide recomendarlo en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (inferido del nombre; no documentado en la model card) |
| Parametros totales | No disponible (la variante small de Whisper suele rondar los 244 millones de parametros, pero no se confirma en la informacion proporcionada) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; el repositorio se distribuye en formato ONNX, sin precisar la precision de los pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,3 GB |
| Pipeline declarado | No disponible |
| Fecha de creacion | 24 de diciembre de 2026 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card del repositorio. Por el identificador (quran-whisper-small) y el formato de exportacion (ONNX), cabe inferir que se trata de una variante de Whisper-small de OpenAI, un modelo encoder-decoder basado en transformer diseñado para reconocimiento automatico del habla, pero el autor no documenta la arquitectura exacta, el numero de capas, la dimension de los estados ocultos ni otros hiperparametros.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, si se aplico ajuste fino supervisado sobre audio de recitacion coranica, ni si se emplearon tecnicas de RLHF, DPO o decodificacion especulativa. La ausencia de esta informacion impide verificar la calidad del ajuste y el origen de los datos de audio utilizados.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun se infiere del nombre del modelo y de la familia Whisper.
- Especializacion probable en recitacion coranica en arabe, no confirmada en la documentacion.
- Ejecucion en formato ONNX, lo que permite inferencia con ONNX Runtime en CPU y GPU sin dependencias de frameworks de aprendizaje profundo completos.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingue ni lista de idiomas.
- No se documentan capacidades multimodales mas alla del audio, ni modo de razonamiento extendido.
- No se documenta el uso de etiquetas think en ninguna de sus variantes.

## Casos de uso

- Transcripcion de recitacion coranica: el modelo podria emplearse para convertir audio de recitadores en texto arabe, aprovechando su supuesta especializacion; requiere validacion previa con audios propios dado que no hay benchmarks.
- Aplicaciones de estudio y memorizacion del Coran: integrado en una aplicacion movil o web mediante ONNX Runtime, permitiria transcribir la recitacion del usuario y compararla con el texto esperado para detectar errores.
- Despliegue en dispositivos con recursos limitados: el formato ONNX y el tamano de 0,3 GB del repositorio facilitan la ejecucion en CPU o GPU de gama baja sin infraestructura de servidor dedicada.
- Servicios de subtitulado para contenido religioso en video: transcripcion de sermones o recitaciones para generar subtitulos en arabe, con revision humana posterior por la ausencia de metricas de precision.
- Pipelines de archivado y busqueda de audio: conversion masiva de grabaciones a texto indexable, ejecutando el modelo en lotes con ONNX Runtime.
- Prototipado academico de ASR en arabe: como punto de partida para investigacion en reconocimiento de habla, siempre que se acompanie de una evaluacion propia en el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no documentada. Como referencia orientativa no verificada, la variante small de Whisper (en torno a 244 millones de parametros) suele ocupar menos de 1 GB en precision fp32 y aproximadamente 0,5 GB en fp16, ademas de la memoria de activaciones para ventanas de audio de 30 segundos.
- GPU recomendadas: no disponibles; por el tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) deberia ser suficiente, aunque no hay confirmacion del autor.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,3 GB), pero no esta verificado.
- Opciones de despliegue: el formato ONNX permite usar ONNX Runtime en CPU y GPU; tambien seria exportable a otros runtimes compatibles si el grafo lo permite, pero no se documentan instrucciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quran-whisper-small (Amirin2them) | No disponible (familia Whisper-small) | No disponible | Sin benchmarks publicados | Apache 2.0 | ONNX en Hugging Face |
| Whisper-small (OpenAI) | No disponible en esta ficha (variante small de la familia Whisper) | Ventanas de audio de 30 segundos (segun arquitectura Whisper) | Ampliamente evaluado por OpenAI en su publicacion original | MIT | Pesos originales en repositorios de OpenAI y Hugging Face |
| Whisper-small fine-tuned en arabe (varios autores en Hugging Face) | Varios | No disponible | No comparado aqui | Variable segun autor | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card descriptiva, lo que impide conocer los datos de entrenamiento, el proceso de ajuste y la procedencia del audio.
- Sin benchmarks ni evaluacion: no existe evidencia publicada de la calidad de transcripcion, ni de la tasa de error de palabras en arabe o en otros idiomas.
- Riesgo de alucinacion en ASR: los modelos de la familia Whisper pueden repetir texto o inventar segmentos ante silencios, ruido o audio fuera de dominio; no hay informacion sobre mitigaciones aplicadas.
- Sesgos desconocidos: no se documenta la distribucion del dataset, por lo que no puede evaluarse el sesgo hacia determinadas voces, acentos o estilos de recitacion.
- Idiomas no declarados: no se especifica que idiomas soporta, por lo que su uso fuera del arabe coranico no esta respaldado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo puede heredar obligaciones de los pesos base si estos tuvieran otra licencia, algo no aclarado en el repositorio.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de mantenimiento ni soporte.
- Formato ONNX: la precision de los pesos no esta documentada, lo que dificulta estimar el rendimiento real y la posible perdida de calidad tras la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/Amirin2them/quran-whisper-small
