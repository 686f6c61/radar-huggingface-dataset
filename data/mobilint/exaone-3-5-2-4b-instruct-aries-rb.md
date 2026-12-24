# mobilint/EXAONE-3.5-2.4B-Instruct-aries-rb

## Resumen

EXAONE-3.5-2.4B-Instruct-aries-rb es un paquete de despliegue del modelo EXAONE-3.5-2.4B-Instruct de LG AI Research, compilado por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo: es el mismo checkpoint upstream (commit `ccce25bd...`) transformado a un formato propietario (`.mxq`) con cuantizacion mixta por proyeccion y un runtime especifico (`transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0). El modelo subyacente es un transformer decoder-only de 2.400 millones de parametros (~2,4B), orientado a generacion de texto conversacional en ingles y coreano.

La relevancia de este repositorio es practica: permite ejecutar un LLM de 2,4B en un NPU de borde con caches de contexto de hasta 16.384 tokens, con un impacto medido de solo ~4,4 % en precision respecto al modelo float (MMLU 5-shot: 0,5702 en NPU frente a 0,5963 en float, retencion del 95,62 %). Es un ejemplo de cuantizacion hardware-aware tipo W4A16 en la mayoria de proyecciones FFN.

El repositorio ocupa 20,6 GB, aunque los ficheros de pesos principales (`decoder.mxq` y `model.safetensors`) suman unos 2,6 GB; el resto corresponde a artefactos de compilacion, tokenizer y runtime. Su licencia es la EXAONE AI Model License Agreement 1.1 - NC, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base EXAONE 3.5), compilado para NPU aries-rb |
| Parametros totales | 2.621.440.000 (~2,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384 (ventana de cache de hasta 16K tokens; el modelo base declara mayor contexto, pero el despliegue compilado lo limita) |
| Tipos de cuantizacion | Cuantizacion mixta hardware-aware: W4A16 en ffn.down, ffn.gate, ffn.up y output; W4A8 en head, key, query; W8A8 en router y value |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (licencia "other", uso no comercial) |
| Formato de pesos | `decoder.mxq` (formato propietario NPU) y `model.safetensors`; tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo subyacente es EXAONE-3.5-2.4B-Instruct de LG AI Research, un transformer decoder-only de ~2,4B parametros. Este repositorio no re-entrena ni ajusta el modelo; aplica una compilacion para el NPU aries-rb (variante `llm-s1024-c16k-cut3-all`, run `20261219T050527Z-84f740b2`) usando un dataset de calibracion propio de Mobilint (`EXAONE-3.5-2.4B-Instruct_CalibrationDataset`). La cuantizacion es por proyeccion y no admite overrides por capa.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO o SFT) no estan disponibles en la informacion proporcionada; pertenecen a la model card del modelo upstream. En el plano del despliegue, las innovaciones relevantes son: rejilla de bit-widths asymmetrica segun la sensibilidad de cada proyeccion, tres modos de nucleo compilados (`single`, `global4`, `global8`, por defecto `global8`), y tamanos de chunk de prefill por modo (128, 256 y 512 tokens respectivamente). El runtime procesa batch size 1. Los caches de prefill se compilan para longitudes 4096, 8192 y 12288, con `maxCoreDataLength` de 256.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Razonamiento textual y respuesta a instrucciones (modelo "-Instruct").
- Generacion y explicacion de codigo en contextos acotados a la ventana compilada.
- Razonamiento matematico basico y resolucion de problemas textuales.
- Soporte de system prompt y plantillas de chat de EXAONE (etiquetas think disponibles en el modelo base; el paquete compilado no documenta un modo de razonamiento extendido).
- Inferencia en batch size 1 con caches de hasta 16.384 tokens y prefill chunked.
- Tool calling / function calling: no disponible de forma documentada en este paquete compilado; depende de las capacidades del modelo upstream.
- Vision y audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el paquete esta disenado para ejecutarse en un NPU aries-rb con memoria limitada; con 2,4B parametros cuantizados a W4/W8 el footprint ronda los 1,5-2,6 GB, viable en hardware embebido con ventana de 1K tokens.
- Clasificacion y resumen de documentos cortos en ingles y coreano: la ventana compilada de 1024 tokens (con cache extensible a 16K) cubre resumenes y extraccion de entidades en textos breves.
- Generacion asistida de codigo en herramientas locales de desarrollo: puede integrarse via `transformers-mblt` con `trust_remote_code=True` para autocompletado y explicacion de fragmentos dentro de un IDE o script de linea de comandos.
- Prototipado de prototipos de RAG locales: como generador final de respuestas con contexto limitado, emparejado con un retriever que entregue pasajes cortos.
- Evaluacion de cuantizacion hardware-aware: el repositorio documenta retencion de precision frente a float, util como referencia metodologica para equipos que compilan modelos a NPUs.
- Servicio de inferencia embarcado con `vllm-mblt`: despliegue via la API de vLLM (0.11.0) para entornos con hardware aries-rb y trafico de baja concurrencia (batch 1).
- Filtro o asistente de atencion en kioscos o terminales dedicados donde solo se admiten modelos no comerciales y se necesita operar sin GPU.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU (aries-rb) | Float (upstream) | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,5702 | 0,5963 | 95,62 % |

Solo se ha publicado este resultado parcial (MMLU 5-shot). No hay datos de HumanEval, GSM8K ni otros benchmarks en la informacion disponible. La celda de evaluacion usada para medir precision (`llm-b16-s1024-c4k-cut3-global8`) produce salidas bit-exactas respecto a la celda de despliegue (`llm-s1024-c16k-cut3-all`), segun el autor, por lo que la puntuacion se comparte.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (inferencia en `all` mode, batch 1). No se documenta ejecucion en GPU convencional.
- VRAM/memoria estimada: pesos en `.mxq` (~1,57 GB) mas `model.safetensors` (~1,05 GB); ejecucion en dispositivo con memoria de al menos ~2-4 GB incluyendo caches de 16K tokens.
- GPU recomendadas: no aplica; este repositorio esta compilado para aries-rb. Para ejecutar el modelo upstream float en GPU, el modelo base de 2,4B puede correr en consumer GPU tipo RTX 4090, pero no es el objetivo de este paquete.
- Cabe en consumer GPU: no es aplicable al formato `.mxq`; el modelo base en BF16/FP16 si cabe en GPUs consumer con 8+ GB.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `trust_remote_code=True`; `vllm-mblt==0.11.0` (usado en la evaluacion publicada).
- Latencia y throughput: no disponibles en la informacion proporcionada. Los modos de nucleo (`single`, `global4`, `global8`) y el chunking de prefill (128/256/512) implican distintos trade-offs de paralelismo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct-aries-rb | 2,4B (cuantizado W4/W8) | 1024 (cache 16K) | 0,5702 (5-shot, NPU) | EXAONE 1.1 NC | Hugging Face (mobilint) |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct | 2,4B (float) | no disponible en esta ficha | 0,5963 (5-shot, float) | EXAONE 1.1 NC | Hugging Face (LGAI) |
| Otros modelos ~2-3B de uso general (p. ej. familias Llama 3.2 / Qwen2.5 3B) | ~2-3B | no disponible | no disponible | variable (MIT/Apache para algunos) | Hugging Face |

No se dispone de resultados comparativos de terceros en la informacion proporcionada; la unica comparacion directa cuantificada es entre este paquete y su modelo float upstream (95,62 % de retencion en MMLU).

## Limitaciones y advertencias

- Licencia no comercial: EXAONE AI Model License Agreement 1.1 - NC prohibe el uso comercial; revisar `LICENSE` antes de cualquier despliegue en producto.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta soportado oficialmente.
- Longitud de secuencia compilada a 1.024 tokens; aunque la cache admite 16K, ventanas largas implican decodificacion autoregresiva sobre contexto extenso y rendimiento no documentado.
- Riesgo de alusionacion tipico de modelos de 2,4B en tareas de conocimiento factual y aritmetica de varios pasos.
- Cuantizacion W4/W8: perdida medida de ~4,4 % en MMLU respecto a float; en otras tareas la degradacion puede ser mayor y no esta cuantificada.
- Dependencia de `trust_remote_code=True` y de paquetes especificos (`transformers-mblt`, `vllm-mblt`); la compatibilidad con versiones futuras de transformers no esta garantizada.
- Restriccion a hardware aries-rb y batch 1: no apto para despliegue en GPU estandar sin recompilar o usar el modelo upstream.
- Sesgos de genero, nacionalidad y culturales herencia del dataset de entrenamiento upstream no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-2.4B-Instruct-aries-rb
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct/blob/ccce25bd39c141fe053e0bc75818a8f5fe962802/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/EXAONE-3.5-2.4B-Instruct_CalibrationDataset/tree/a5b9f1235cc0dd211865ad6446987d71978075b7
- `transformers-mblt` (PyPI): 0.8.0
- `vllm-mblt` (PyPI): 0.11.0
