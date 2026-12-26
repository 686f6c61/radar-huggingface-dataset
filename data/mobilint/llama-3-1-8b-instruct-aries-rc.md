# mobilint/Llama-3.1-8B-Instruct-aries-rc

## Resumen

`Llama-3.1-8B-Instruct-aries-rc` es una compilación y cuantización del modelo `meta-llama/Llama-3.1-8B-Instruct` publicada por Mobilint para ejecutarse exclusivamente sobre su NPU aries-rc. El repositorio no contiene un modelo entrenado desde cero, sino un artefacto de despliegue: pesos cuantizados en un formato propietario (`decoder.mxq`) más un `model.safetensors` de 2,1 GB y scripts de runtime (`proxy_llama.py`, manifiesto de runtime) que el runtime de Mobilint carga mediante la librería `transformers-mblt` o el plugin `vllm-mblt`.

Resuelve un problema muy concreto: llevar un modelo conversacional de 8B parámetros a hardware acelerador propio de Mobilint con cuantización mixta (mayoritariamente 4 bits en pesos, con capas de valor y router a 8 bits) y anchos de activación heterogéneos. La relevancia práctica es limitada para el público general, ya que el artefacto solo funciona sobre dicho NPU; interesa a quienes integran o evalúan hardware de Mobilint. La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer decoder-only denso), con ventanas de secuencia de 1024 tokens y caché máxima de 16384 en la configuración compilada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B Instruct), con capas compiladas para NPU aries-rc |
| Parametros totales | 8B (modelo base); 525.336.576 parámetros reportados en los metadatos de pesos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384 (según config de compilación); el modelo base soporta 128K |
| Tipos de cuantizacion | Pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output y query; pesos de 8 bits en router y value. Activaciones de 16 bits en ffn.*, output; 8 bits en head, key, query, router y value. Sin overrides por capa |
| Idiomas soportados | No disponible (heredados del modelo base: inglés principalmente y otros como alemán, francés, italiano, portugués, hindi, español y tailandés según Llama 3.1) |
| Licencia | llama3.1 (licencia Llama 3.1, heredada del modelo base; el repositorio no concede derechos adicionales) |
| Formato de pesos | safetensors (`model.safetensors`, 2,1 GB) y formato propietario `decoder.mxq` (3,98 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es `meta-llama/Llama-3.1-8B-Instruct@0e9e39f249a16976918f6564b8830bc894c89659`, un transformer denso de 8B parámetros ajustado con instrucciones por Meta. Esta publicación es un proceso de cuantización y compilación (variante `aries-rc-all-nopair-rk`), no de entrenamiento: no hay datos de pretraining, tokens nuevos, RLHF ni DPO propios de Mobilint.

Los detalles técnicos propios del artefacto son los de compilación para NPU: esquema de inferencia `all`, batch size de runtime 1, tres modos de core (`single`, `global4`, `global8`, con `global8` por defecto) y tamaños de chunk de prefill de 128, 256 y 512 tokens respectivamente, además de `maxCoreDataLength` de 256. La cuantización mixta aplica 4 bits a la mayoría de proyecciones y preserva 8 bits en `value` y `router`, con activaciones de 8 o 16 bits según la capa. Requiere `transformers-mblt` 0.8.0 y el runtime/driver `qb` compatible con aries-rc.

## Capacidades

- Generación de texto conversacional en modo instrucción, heredada de Llama 3.1 8B Instruct.
- Razonamiento de un solo turno y multi-turno dentro de la ventana compilada de 1024 tokens (caché hasta 16384).
- Generación de código, matemáticas y tareas de comprensión general como el modelo base.
- Capacidad multilingüe indirecta: no se declara explícitamente en la ficha, pero el modelo base cubre varios idiomas (inglés como principal).
- Ejecución por lotes limitada: batch size de runtime igual a 1.
- Soporte de tool calling, function calling y agentes: no disponible de forma específica en la configuración compilada, aunque el modelo base sí los soporta.

## Casos de uso

- Atención al cliente en entornos con hardware Mobilint: el modelo gestiona conversaciones multi-turno hasta 1024 tokens de secuencia y caché de 16384, adecuado para asistentes de primer nivel desplegados en dispositivos con NPU aries-rc.
- Asistente de código en IDE o pipeline interno sobre hardware dedicado: reutiliza las capacidades de generación de código de Llama 3.1 8B Instruct, si bien la ventana compilada de 1024 tokens limita contextos de repositorio grandes.
- Generación de respuestas en dispositivos de borde con NPU aries-rc: la cuantización a 4 bits reduce huella y aprovecha el acelerador, permitiendo inferencia local sin GPU.
- Evaluación de rendimiento de la NPU de Mobilint: el repositorio sirve como carga de prueba para medir latencia y throughput con el runtime `qb` y los distintos modos de core.
- Prototipado de pipelines conversacionales con `transformers-mblt`: integración sencilla con `AutoModelForCausalLM.from_pretrained` y `trust_remote_code=True`.
- Integración con `vllm-mblt` para servicios de inferencia locales: permite exponer el modelo vía servidor compatible con la API de vLLM sobre hardware aries-rc.
- Resúmenes y clasificación de textos cortos: la ventana de 1024 tokens es suficiente para documentos breves, correos o tickets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: pesos en `model.safetensors` de 2,1 GB y `decoder.mxq` de 3,98 GB; el repositorio completo ocupa 6,1 GB.
- GPU recomendadas: no aplica, el modelo solo se ejecuta en la NPU aries-rc de Mobilint con runtime y driver `qb` compatibles.
- Compatibilidad con GPU consumer: no disponible; no está diseñado para CUDA/ROCm.
- Opciones de despliegue: `transformers-mblt` 0.8.0 (con `trust_remote_code=True`) o `vllm-mblt` para servicio de inferencia.
- Batch size de runtime: 1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Llama-3.1-8B-Instruct-aries-rc | 8B (cuantizado mixto 4/8 bits) | 1024 secuencia compilada, caché 16384 | llama3.1 | NPU aries-rc (Mobilint) | Hugging Face, runtime propietario |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | llama3.1 | GPU/CPU genéricos | Hugging Face |
| Otras cuantizaciones de Llama-3.1-8B (GGUF Q4, AWQ, GPTQ) | 8B | 128K (según runtime) | llama3.1 | GPU/CPU | Amplia disponibilidad |

## Limitaciones y advertencias

- Bloqueo de hardware: el modelo solo se ejecuta en NPU aries-rc de Mobilint; no funciona en GPU consumer, CPU estándar ni otras plataformas.
- Ventana de secuencia compilada de 1024 tokens, muy inferior a los 128K del modelo base; utilizable en prompts cortos.
- Batch size fijo de 1 en runtime, lo que limita el throughput en producción.
- Dependencia de código remoto (`custom_code`, `trust_remote_code=True`) y librerías propietarias (`transformers-mblt`, `vllm-mblt`): riesgo de seguridad y de mantenimiento.
- Licencia Llama 3.1 con restricciones de uso comercial según sus términos; el repositorio no añade derechos.
- Sesgos y riesgo de alucinación heredados de Llama 3.1 8B Instruct; no se han publicado evaluaciones propias.
- El recuento de parámetros reportado en los metadatos del Hub (525.336.576) no coincide con los 8B del modelo base; probablemente refleje los artefactos cuantizados, por lo que conviene no interpretarlo como tamaño real del modelo.
- Idiomas no declarados explícitamente en la ficha; el soporte multilingüe depende del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Llama-3.1-8B-Instruct-aries-rc
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
