# JeeerryZ/opus-mt-tc-big-en-pt-onnx-int8

## Resumen

Este repositorio contiene una conversion a ONNX con pesos almacenados en 8 bits del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-pt`, desarrollado originalmente por el grupo Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de ingles a portugues y permite seleccionar la variante brasileña o europea mediante un token de control al inicio de la frase. La conversion la firma el usuario JeeerryZ y no esta afiliada ni respaldada por los autores originales.

El interes practico de esta version radica en el formato: los pesos se almacenan en 8 bits (una escala por canal) y se restauran a float32 dentro del grafo, de modo que el calculo sigue siendo en float32 pero el repositorio ocupa solo 0,3 GB. Ademas, el decoder exportado no utiliza cache de clave/valor: calcula los logits de una unica posicion indicada por una entrada extra `pos`, lo que encaja con pipelines de decodificacion gestionados externamente.

La arquitectura subyacente es Marian, la habitual en la familia OPUS-MT, con licencia CC-BY 4.0. El paquete incluye opcionalmente un modelo de puntuacion y truecasing en ingles para preprocesar transcripciones de voz sin puntuar antes de la traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos almacenados en int8 (una escala por canal), restaurados a float32 en el grafo; computo en float32 |
| Idiomas soportados | Ingles (en) como origen; portugues (pt) como destino, con variantes `>>pob<<` (brasileño) y `>>por<<` (europeo) |
| Licencia | CC-BY 4.0 (el modelo de puntuacion incluido usa Apache 2.0) |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_corte.onnx`) y pesos en `onnx/pesos.bin`; el puntuador en `pontuador/pesos.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, entrenado por el proyecto OPUS-MT de la Universidad de Helsinki sobre corpus paralelos de OPUS, en el marco del Tatoeba Translation Challenge. Esta version no reentrena el modelo: solo cambia el formato de exportacion. El encoder se exporta a ONNX de forma convencional; el decoder se exporta sin cache de clave/valor y expone una entrada adicional `pos` que selecciona la posicion a decodificar, devolviendo `logits_t` y, como salida auxiliar, la atencion cruzada de la cuarta capa del decoder en esa posicion (`atencao_t4`), util para alineamiento a nivel de palabra.

La cuantizacion aplicada es de almacenamiento, no de computo: los pesos se guardan en 8 bits con una escala por canal, la tabla de embeddings compartida se almacena una sola vez escalada por token, y todo se restaura a float32 dentro del grafo. Segun el autor, en una muestra de 200 segmentos del conjunto WMT24++ `en-pt_BR`, el chrF con pesos de 8 bits se mantiene a menos de 0,1 del float32: 54,86 frente a 54,85 en decodificacion greedy y 58,23 frente a 58,33 con beam de tamano 4. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si hubo RLHF o DPO.

## Capacidades

- Traduccion de texto de ingles a portugues, con seleccion explicita de portugues brasileño (`>>pob<<`) o europeo (`>>por<<`).
- Decodificacion greedy y beam search (el autor reporta resultados con beam 4).
- Extraccion de atencion cruzada de la capa 4 del decoder por posicion, aprovechable para alineamiento de palabras entre origen y destino.
- Preprocesado opcional de puntuacion, capitalizacion y segmentacion de frases en ingles mediante el modelo incluido en `pontuador/`, pensado para transcripciones de voz sin puntuar.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo puramente de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica en ingles a portugues: el modelo admite frases largas y permite elegir la variante regional con el token de control, lo que resulta util para mantener coherencia terminologica en manuales dirigidos a Brasil o Portugal.
- Localizacion de interfaces y cadenas de producto: al ser un modelo pequeno (repositorio de 0,3 GB) y en ONNX, puede ejecutarse en el mismo servicio que gestiona la aplicacion sin depender de APIs externas.
- Subtitulado y transcripcion de reuniones: combinando el puntuador incluido con el traductor se puede pasar de una transcripcion en ingles sin puntuar a subtitulos en portugues con frases delimitadas y mayusculas correctas.
- Alineamiento de palabras para memorias de traduccion: la salida `atencao_t4` permite construir correspondencias palabra a palabra entre original y traduccion, utiles para herramientas de traduccion asistida o para auditoria de calidad.
- Despliegue en entornos con recursos limitados: al almacenar los pesos en 8 bits y restaurarlos a float32 en el grafo, el consumo de disco y memoria de carga se reduce sin cambiar el tipo de computo, lo que facilita su inclusion en contenedores ligeros o dispositivos edge.
- Traduccion por lotes en pipelines de datos: el decoder sin cache de clave/valor esta pensado para que un orquestador externo gestione la decodificacion paso a paso, lo que encaja con procesamiento masivo de corpus en servidores con ONNX Runtime.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas chrF del autor sobre una muestra de 200 segmentos de WMT24++ `en-pt_BR`, comparando pesos de 8 bits frente a float32:

| Metrica | 8 bits | Float32 |
|---|---|---|
| chrF, greedy | 54,86 | 54,85 |
| chrF, beam 4 | 58,23 | 58,33 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar, que ademas no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 0,3 GB, por lo que la carga en memoria es muy inferior a la de un transformer grande.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime, incluidas GTX 1060, RTX 3060 o superiores; tambien funciona en CPU.
- Cabe holgadamente en GPU de consumo: el cuello de botella es el coste de decodificacion, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con atencion especial a DirectML, donde el autor indica que deben fijarse las dimensiones libres `batch_size`, `encoder_sequence_length` y `decoder_sequence_length` al crear la sesion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JeeerryZ/opus-mt-tc-big-en-pt-onnx-int8 | no disponible | no disponible | CC-BY 4.0 | ONNX int8 almacenado | Version cuantizada del OPUS-MT big en-pt, con salida de atencion para alineamiento |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | CC-BY 4.0 | safetensors/PyTorch | Modelo original del que deriva esta conversion; mismos pesos en float32 |
| Otros modelos OPUS-MT en-pt de la familia tc | no disponible | no disponible | CC-BY 4.0 | safetensors/PyTorch | Variantes de menor tamano dentro del mismo proyecto; rendimiento comparativo no disponible |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a la equivalencia declarada por el autor entre la version de 8 bits y el float32.

## Limitaciones y advertencias

- Solo traduce de ingles a portugues; no es un modelo multilingue ni bidireccional.
- La licencia CC-BY 4.0 exige atribucion a los autores originales del proyecto OPUS-MT; el modelo de puntuacion incluido usa Apache 2.0 y queda fuera de esa licencia.
- El repositorio no esta afiliado ni respaldado por la Universidad de Helsinki; la responsabilidad de la conversion recae en el autor del repositorio.
- La cuantizacion de 8 bits es solo de almacenamiento: no reduce el coste de computo, solo el tamano en disco y la memoria de carga.
- El decoder sin cache de clave/valor obliga a recalcular o gestionar externamente el estado en cada paso, lo que puede penalizar el throughput si no se implementa bien.
- En DirectML es necesario fijar las dimensiones libres al crear la sesion; de lo contrario pueden producirse errores en tiempo de ejecucion.
- No hay informacion publicada sobre sesgos, tasa de alucinacion ni comportamiento en dominios especializados; como todo sistema de traduccion neuronal, puede producir omisiones o traducciones incorrectas en textos tecnicos o ambiguos.
- La fecha de creacion del repositorio indicada en la informacion (2026-11-25) resulta anomala y conviene verificarla antes de citarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JeeerryZ/opus-mt-tc-big-en-pt-onnx-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo de puntuacion original: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
- Articulo OPUS-MT: https://aclanthology.org/2020.eamt-1.61/
- Articulo Tatoeba Translation Challenge: https://aclanthology.org/2020.wmt-1.139/
