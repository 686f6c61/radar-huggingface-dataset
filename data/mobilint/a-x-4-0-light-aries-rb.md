# mobilint/A.X-4.0-Light-aries-rb

## Resumen

A.X-4.0-Light-aries-rb es una compilación del modelo A.X-4.0-Light de SK Telecom realizada por Mobilint para su NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de una versión cuantizada y empaquetada con los ficheros que carga el runtime propietario de dicha NPU: incluye el grafos compilado `decoder.mxq`, los pesos en `model.safetensors` y un proxy `proxy_qwen2.py` para funcionar a través de la librería `transformers`.

El modelo base declara 367.001.600 parámetros en los metadatos del Hub y una ventana de contexto de 1.024 tokens de secuencia con caché de hasta 16.384 (maxSequenceLength 1.024, maxCacheLength 16.384). La compilación se hizo con un esquema de cuantización mixta de 4 y 8 bits en pesos y de 8 y 16 bits en activaciones, lo que reduce el peso a un repo de 12,5 GB (con `decoder.mxq` de ~3,76 GB y `model.safetensors` de ~1,47 GB).

Es relevante ahora porque permite ejecutar en hardware de borde un modelo conversacional derivado de un checkpoint de SK Telecom, con una retención declarada del 97,33 % frente al modelo en coma flotante en MMLU (5-shot). La licencia Apache-2.0 mantiene las condiciones del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2; el repo usa `mobilint-qwen2` con `proxy_qwen2.py`) |
| Parametros totales | 367.001.600 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens de secuencia; caché hasta 16.384 |
| Tipos de cuantizacion | Pesos 4 y 8 bits; activaciones 16 y 8 bits (por proyección) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + grafos propietario `.mxq` |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer derivada de Qwen2, según la identificación del repo (`mobilint-qwen2`, `proxy_qwen2.py`) y el modelo base `skt/A.X-4.0-Light`. Este repositorio no entrena el modelo: lo compila para el dispositivo `aries-rb` con el variante `llm-s1024-c16k-cut3-all` y un esquema de cuantización por proyección: `ffn.down`, `ffn.gate`, `ffn.up` y `output` en 4 bits de peso y 16 de activación; `head`, `key` y `query` en 4 bits de peso y 8 de activación; y `router` y `value` en 8 bits de peso y 8 de activación. No hay sobrescrituras de bits por capa.

El proceso usa un dataset de calibración publicado por Mobilint (`mobilint/A.X-4.0-Light_CalibrationDataset`). El checkpoint upstream es `skt/A.X-4.0-Light@ba21c20ea1b31ded1ec3e2fb432335077dc4be98`, y Mobilint modificó `config.json` y `tokenizer_config.json` respecto al original. La compilación incluye tres modos de núcleo (`single`, `global4`, `global8`), con tamaños de chunk de prefijo de 128, 256 y 512 respectivamente; el modo por defecto es `global8`. El tamaño de lote del runtime es 1. Esta información proviene de la model card; no se detallan datos de entrenamiento ni técnicas de RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución compilada para la NPU aries-rb de Mobilint, con modos de núcleo configurables (`single`, `global4`, `global8`).
- Cuantización mixta de 4 y 8 bits en pesos con activaciones de 8 y 16 bits para reducir requisitos de memoria.
- Soporte en `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.
- Idiomas: inglés y coreano.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente en coreano e inglés: el modelo puede gestionar conversaciones multi-turno en hardware de borde con la ventana de 1.024 tokens de secuencia y la caché de 16.384 del runtime, lo que permite mantener turnos previos.
- Despliegue en dispositivos con NPU aries-rb: pensado para escenarios de inferencia local, sin GPU, en productos empotrados que requieren privacidad de datos.
- Generación de resúmenes o respuestas cortas en euskera... no, en inglés y coreano, para flujos de asistencia interna con respuestas acotadas por el límite de contexto.
- Chatbot conversacional para comunidades o portales en coreano y en inglés, usando el modelo compilado en `vllm-mblt` para servidores basados en el NPU.
- Pruebas de cuantización y validación: útil como ejemplo de pipeline de cuantización de Mobilint (4/8 bits en pesos) con retención reportada del 97,33 % en MMLU.
- Evaluación de despliegue en borde con lote 1: adecuado para aplicaciones en tiempo real donde se sacrifica rendimiento frente al modelo en coma flotante a cambio de menor consumo.
- Integración en flujos `transformers` con `trust_remote_code=True` para prototipos y validación de calidad en investigación.

## Benchmarks y rendimiento

Evaluación declarada en la model card (conjunto completo, protocolo idéntico para el modelo en NPU y en coma flotante):

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.6897 | 0.7087 | 97,33 % |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Diseñado exclusivamente para la NPU aries-rb de Mobilint; la ejecución con `transformers-mblt` o `vllm-mblt` requiere este hardware o los conectores correspondientes.
- Tamaño de artefactos: `decoder.mxq` de ~3,76 GB y `model.safetensors` de ~1,47 GB; el repo completo ocupa 12,5 GB.
- El esquema de cuantización 4/8 bits reduce la memoria frente al modelo en coma flotante, pero no se dispone de cifras oficiales de VRAM (es hardware NPU, no GPU).
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni con `llama.cpp`/`Ollama`; el modelo no está en formato GGUF.
- Lote de runtime: 1. No se proporcionan datos de latencia ni throughput en la información disponible.
- Opciones de despliegue indicadas: `transformers` con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| mobilint/A.X-4.0-Light-aries-rb | 367 M | 1.024 (caché 16.384) | Apache-2.0 | Hugging Face | MMLU 5-shot 0.6897 (NPU) / 0.7087 (float) |
| skt/A.X-4.0-Light | no disponible en la información suministrada | no disponible | Apache-2.0 | Hugging Face | modelo base de referencia |
| Qwen2.5 (familias de tamaños similares) | no disponible en la información suministrada | no disponible | Apache-2.0 | Hugging Face | no disponible |

## Limitaciones y advertencias

- Cuantización específica para hardware aries-rb: el modelo no está pensado para ejecutarse en GPU genérica; requiere `transformers-mblt`/`vllm-mblt` y el runtime de Mobilint.
- Retención reportada del 97,33 % en MMLU frente al modelo en coma flotante, lo que implica una degradación medible en tareas de conocimiento.
- Ventana de secuencia limitada a 1.024 tokens, aunque la caché admita 16.384; el contexto efectivo de secuencia es corto.
- Idiomas restringidos a inglés y coreano; no consta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación propio de modelos generativos pequeños (367 M de parámetros); no se han publicado evaluaciones de veracidad ni de sesgos.
- Licencia Apache-2.0, con la obligación de conservar el fichero LICENSE de SK Telecom y el aviso Qwen 2.5 al redistribuir; el repositorio no concede derechos adicionales.
- No se ha publicado documentación sobre tool calling, agentes, ni modos de razonamiento; no debe asumirse que los soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-aries-rb
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Checkpoint upstream fijado: https://huggingface.co/skt/A.X-4.0-Light/tree/ba21c20ea1b31ded1ec3e2fb432335077dc4be98
- Licencia upstream: https://huggingface.co/skt/A.X-4.0-Light/blob/ba21c20ea1b31ded1ec3e2fb432335077dc4be98/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/A.X-4.0-Light_CalibrationDataset/tree/6815d1ef7420453e87129f83a555c4cc1b9954bb
