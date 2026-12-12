# csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux

## Resumen

`sherpa-onnx-nemo-parakeet-tdt-0.6b-redux` es un paquete de reconocimiento automatico del habla (ASR) en formato ONNX, exportado por el proyecto sherpa-onnx a partir de los pesos de Moondream Parakeet Redux, una version ternaria (1,58 bits) del modelo `nvidia/parakeet-tdt-0.6b-v3`. El modelo mantiene la arquitectura y el vocabulario originales de NVIDIA (8193 tokens) pero sustituye los pesos lineales y de convolucion pointwise del encoder por valores -1, 0 o +1 con una escala por grupo de 128 columnas. El resultado es un checkpoint empaquetado de 178 MB que, tras decodificar el empaquetado ternario y cuantizarlo, se distribuye como un transductor ONNX convencional.

El paquete resuelve un problema concreto: ONNX Runtime no dispone de kernels ternarios, por lo que la exportacion decodifica el empaquetado a un grafo denso y despues lo cuantiza. Se publican dos variantes, fp32 e int8, con los mismos pesos a distinta precision. El modelo es un transductor offline (encoder, decoder y joiner) para audio mono de 16 kHz en 25 idiomas, y esta pensado para despliegue en produccion con sherpa-onnx sin dependencias de NeMo ni de PyTorch.

La relevancia actual radica en la reduccion del tamano de descarga manteniendo una precision competitiva en ciertos idiomas: el paquete int8 comprimido ocupa 327.736.417 bytes frente a los 487.131.623 del paquete Ultra int8, y en la media de seis idiomas evaluados por el proyecto (21,68 % de WER) queda ligeramente por delante de v3 int8 (22,38 %), aunque por detras de Ultra int8 (19,16 %). No es un sustituto general de Ultra, sino una opcion cuando el tamano de descarga o el rendimiento en un idioma concreto lo justifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor NeMo con decoder TDT (Token-and-Duration Transducer); encoder, decoder y joiner |
| Parametros totales | 0,6 mil millones (heredados de parakeet-tdt-0.6b-v3); pesos del encoder en ternario (-1, 0, +1) con escala por grupo de 128 columnas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; audio offline, se recomienda dividir en fragmentos de 15-20 s cortados en silencios |
| Tipos de cuantizacion | fp32 e int8 (dos paquetes publicados); pesos fuente en ternario 1,58 bits empaquetado |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 (pesos); codigo de exportacion Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx con pesos externos en encoder.weights, decoder.onnx, joiner.onnx; variantes .int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un transductor NeMo con decoder TDT, la misma arquitectura y tokenizador que `nvidia/parakeet-tdt-0.6b-v3`, con un vocabulario de 8193 tokens. La innovacion de Redux no esta en la arquitectura sino en la representacion de los pesos: cada peso lineal y de convolucion pointwise del encoder se restringe al alfabeto ternario {-1, 0, +1}, acompanado de una escala por grupo de 128 columnas. Moondream distribuye esos pesos empaquetados (formato `thrush-ternary-v2`, documentado en el `ternary.json` del checkpoint), lo que reduce el checkpoint a 178 MB. La exportacion de sherpa-onnx decodifica ese empaquetado a un grafo denso y lo cuantiza, ya que ONNX Runtime carece de kernel ternario.

Los pesos fueron entrenados por Moondream partiendo de la arquitectura y el tokenizador de NVIDIA; no se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El decoder es un TDT, lo que permite predecir duraciones de token ademas de tokens, mecanismo que acelera la decodificacion frente a un transductor convencional. El paquete incluye metadatos en el encoder con `tdt` en el campo `url`, de modo que sherpa-onnx carga el joiner como TDT y no como transductor simple.

## Capacidades

- Transcripcion de voz a texto offline para audio mono de 16 kHz en 25 idiomas europeos.
- Reconocimiento multilingue sin necesidad de indicar el idioma de antemano.
- Decodificacion TDT con prediccion de duraciones, integrada en sherpa-onnx mediante `OfflineRecognizer.from_transducer`.
- Ejecucion en CPU y GPU a traves de ONNX Runtime, sin dependencias de PyTorch ni NeMo en tiempo de inferencia.
- Dos niveles de precision (fp32 e int8) para ajustar el equilibrio entre exactitud y tamano.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No realiza identificacion de idioma: transcribe, pero no informa de que lengua ha escuchado.
- No incluye puntuacion ni capitalizacion en la evaluacion publicada (se eliminaron para el calculo de WER).

## Casos de uso

- Subtitulado y transcripcion de reuniones: el modelo procesa audio de 16 kHz y genera transcripciones en 25 idiomas; conviene trocear las grabaciones largas en fragmentos de 15-20 s cortados en silencios para evitar degradacion y crecimiento de memoria.
- Asistentes de voz en dispositivos con recursos limitados: el paquete int8 (327 MB comprimido) y la ejecucion sobre ONNX Runtime permiten desplegar ASR en entornos sin GPU dedicada, con sherpa-onnx como runtime.
- Pipelines de analitica de llamadas: transcripcion por lotes de grabaciones de atencion al cliente en varios idiomas europeos, con la variante fp32 cuando la exactitud prime sobre el tamano.
- Indexado y busqueda de contenido audiovisual: conversion de archivos de audio a texto para alimentar motores de busqueda o sistemas de recuperacion, dividiendo previamente por silencios.
- Accesibilidad: generacion de subtitulos en directo o diferidos para videos y streaming, usando la variante int8 si el hardware es modesto.
- Preprocesado para pipelines de NLP: transcripcion como primer paso antes de resumen, traduccion o analisis de sentimiento, aprovechando el soporte de 25 idiomas.
- Evaluacion comparativa de modelos ASR: el paquete sirve como referencia de un modelo ternario cuantizado frente a variantes fp32, v3 y Ultra en el mismo harness de evaluacion.

## Benchmarks y rendimiento

Resultados propios del proyecto sherpa-onnx sobre el split de test de FLEURS, 300 clips deterministas por idioma, sin puntuacion ni mayusculas, decodificados con el mismo harness para los tres modelos. WER en porcentaje. No son directamente comparables con benchmarks publicados por los autores.

| Idioma | Redux int8 (este paquete) | Redux fp32 | v3 int8 | Ultra int8 |
|---|---|---|---|---|
| Ingles | 13,86 | 7,62 | 11,16 | 8,51 |
| Aleman | 11,00 | no disponible | 6,84 | 5,20 |
| Frances | 10,97 | no disponible | 8,69 | 7,48 |
| Espanol | 5,04 | no disponible | 4,55 | 3,81 |
| Maltes | 39,74 | no disponible | 56,41 | 44,74 |
| Griego | 49,46 | no disponible | 46,64 | 45,19 |
| Media de los seis | 21,68 | no disponible | 22,38 | 19,16 |

Redux supera a v3 en maltes por 16,7 puntos y queda por detras en ingles, aleman, frances y griego; en la media de los seis idiomas esta ligeramente por delante de v3 int8. Frente a Ultra int8 pierde en todos los idiomas salvo maltes. En ingles, Redux mide 7,62 % en fp32 y 13,86 % en int8, mientras que Ultra mide 5,33 % y 8,51 % respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo tiene 0,6 mil millones de parametros y los paquetes descomprimidos ocupan unos 670 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime, y GPU como RTX 4090, A100 o H100 solo aportarian aceleracion adicional.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja, dado el tamano reducido del modelo.
- Opciones de despliegue: sherpa-onnx (libreria nativa del paquete), con backend ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion TDT esta disenada para ser mas rapida que un transductor convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER medio (6 idiomas, int8) | Licencia | Formato |
|---|---|---|---|---|---|
| Redux int8 (este paquete) | 0,6 B (encoder ternario) | 25 | 21,68 | CC BY 4.0 | ONNX int8 |
| Redux fp32 | 0,6 B (encoder ternario) | 25 | no disponible (7,62 en ingles) | CC BY 4.0 | ONNX fp32 |
| parakeet-tdt-0.6b-v3 int8 | 0,6 B | 25 | 22,38 | no disponible | ONNX int8 |
| Ultra int8 | no disponible | no disponible | 19,16 | no disponible | ONNX int8 |

Redux se posiciona como alternativa de menor descarga frente a v3 y Ultra. La ventaja de tamano es clara (327 MB comprimido frente a 487 MB de Ultra int8), pero la precision solo supera a v3 en la media de los seis idiomas evaluados y queda por detras de Ultra en todos salvo maltes.

## Limitaciones y advertencias

- La cuantizacion int8 penaliza mas la precision en Redux que en v3 o Ultra: en ingles pasa de 7,62 % en fp32 a 13,86 % en int8. Las escalas por grupo de 128 columnas del ternario no se representan bien con un cuantizador dinamico por canal; usar fp32 cuando la exactitud sea prioritaria.
- El audio largo debe dividirse en silencios en fragmentos de 15-20 s; decodificar una grabacion completa como un solo clip degrada la transcripcion y aumenta el consumo de memoria. Es una limitacion heredada del decoder offline de v3.
- El modelo no identifica el idioma: transcribe, pero no informa de la lengua detectada.
- Las entradas muy silenciosas se ven afectadas por un problema de frontend registrado en upstream (k2-fsa/sherpa-onnx#4024); normalizar la ganancia antes de la inferencia.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Moondream y NVIDIA; ni NVIDIA ni Moondream respaldan este paquete exportado.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; como todo modelo ASR, puede producir transcripciones incorrectas en audio con ruido, acentos no representados o idiomas con pocos datos.
- Rendimiento desigual por idioma: maltes y griego presentan WER muy altos (39,74 % y 49,46 % en int8), por lo que no son adecuados para produccion sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux
- Modelo base Moondream Parakeet Redux: https://huggingface.co/moondream/parakeet-redux
- Modelo original NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Script de exportacion: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/parakeet-tdt-0.6b-redux
- Workflow de publicacion: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-parakeet-tdt-0.6b-v2.yaml
- Issue de frontend en audio silencioso: https://github.com/k2-fsa/sherpa-onnx/issues/4024
- Licencia del codigo sherpa-onnx (Apache-2.0): https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
