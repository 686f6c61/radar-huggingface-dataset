# mobilint/Qwen2.5-3B-Instruct-aries-rc

## Resumen

Qwen2.5-3B-Instruct-aries-rc es una compilación cuantizada del modelo Qwen2.5-3B-Instruct de Qwen, publicada por Mobilint para su acelerador NPU aries-rc. El repositorio no contiene un modelo entrenado desde cero ni un ajuste fino: es un artefacto de despliegue que empaqueta los pesos cuantizados y compilados (`decoder.mxq`) junto con el runtime necesario para cargarlos en el hardware de Mobilint.

El modelo base es un transformer decoder-only de 3B parámetros de la familia Qwen2.5, orientado a generación de texto e instrucciones en conversación. La compilación aplica cuantización mixta W4/W8 con activaciones de 8 y 16 bits según la proyección, y fija una longitud máxima de secuencia de 1024 tokens con una caché máxima de 16384. Es relevante ahora porque muestra la tendencia de los fabricantes de aceleradores especializados a publicar artefactos listos para su silicio en el Hub de Hugging Face, con manifiestos de runtime y registros de cuantización verbatim.

La licencia heredada del upstream es la Qwen Research License Agreement, que restringe el uso a fines no comerciales de investigación o evaluación. El modelo solo se ejecuta en NPU aries-rc con `transformers-mblt` o `vllm-mblt`, y su batch size en runtime es 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), compilado para NPU Mobilint aries-rc |
| Parametros totales | 3.111.164.928 (3,11B segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256 |
| Tipos de cuantizacion | Mixta: pesos 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query), 8 bits (router, value); activaciones 8 bits (head, key, query, router, value) y 16 bits (ffn.*, output) |
| Idiomas soportados | no disponible |
| Licencia | other / Qwen Research License Agreement (solo uso no comercial: investigación o evaluación) |
| Formato de pesos | safetensors (1,24 GB) + decoder.mxq (2,51 GB) + manifiesto de runtime JSON; total del repo 3,8 GB |

## Arquitectura y entrenamiento

El artefacto deriva de `Qwen/Qwen2.5-3B-Instruct` (checkpoint `aa8e72537993ba99e69dfaafa59ed015b17504d1`), un transformer decoder-only de la familia Qwen2.5. No hay información en la model card sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO); los únicos datos de entrenamiento disponibles son los del upstream, no detallados aquí. Este repositorio concreto no añade entrenamiento: es un proceso de cuantización y compilación con la variante `aries-rc-all-rk`, usando `transformers-mblt` 0.8.0.

La innovación técnica del release es la cuantización granular por proyección con anchos de bit mixtos (W4A8/W4A16/W8A8 según la capa) y la compilación con modos de núcleo seleccionables: `single`, `global4` y `global8`, con tamaños de chunk de prefill de 128, 256 y 512 respectivamente. `config.json` elige el modo al cargar y el valor por defecto es `global8`. El runtime fija batch size 1 y separa el almacenamiento de pesos (`decoder.mxq` para el núcleo compilado y `model.safetensors` para el resto).

## Capacidades

- Generación de texto e instrucciones en modo conversacional, heredadas del Qwen2.5-3B-Instruct base.
- Razonamiento y matemáticas básicas, sujetas a la longitud máxima de secuencia de 1024 tokens.
- Generación de código, dependiente del modelo base y no verificado específicamente en este artefacto cuantizado.
- Soporte multilingüe: no disponible en los metadatos del repositorio.
- Tool calling y function calling: no documentado en la model card de este repositorio; depende del soporte del base y del formato de chat del tokenizer.
- Uso en agentes multi-paso: no documentado; el límite de 1024 tokens de secuencia y el batch 1 restringen este escenario.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluación de rendimiento de la NPU aries-rc: cargar el artefacto con `transformers-mblt` o `vllm-mblt` para medir latencia y throughput del acelerador en un caso de generación conversacional con prompts de hasta 1024 tokens.
- Investigación experimental como banco de pruebas de cuantización mixta W4/W8: comparar la calidad de salida del Qwen2.5-3B-Instruct original con la versión compilada para estudiar el impacto de los anchos de bit por proyección.
- Prototipos de asistentes de texto en entornos de laboratorio donde el objetivo es integrar inferencia en silicio dedicado de bajo consumo, con batch 1 y secuencias cortas.
- Pruebas de integración del runtime: validar la carga del manifiesto `HF_RUNTIME_MANIFEST.json`, la selección de `core_mode` (global8 por defecto) y el comportamiento de la caché de 16384.
- Generación de texto para tareas acotadas de clasificación, resumen o extracción en documentos de menos de 1024 tokens, como validación de un pipeline de despliegue en borde.
- Reproducción de experimentos académicos sobre cuantización no comercial, ya que la licencia Research permite investigación y evaluación sin uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de latencia o throughput; solo describe los registros de cuantización y compilación.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 3,8 GB en total; los pesos cuantizados en `decoder.mxq` son 2,51 GB y el `model.safetensors` restante 1,24 GB. El requisito real es memoria de la NPU, no VRAM de GPU convencional, y no está cuantificado en la model card.
- GPU recomendadas: no se ejecuta en GPU convencional; está compilado exclusivamente para la NPU aries-rc de Mobilint. No hay información de que funcione en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato no está exportado a GGUF ni a safetensors estándar ejecutable.
- Opciones de despliegue: `transformers` con `transformers-mblt` y `vllm` con `vllm-mblt`, ambos con `trust_remote_code=True`; requiere un runtime qb y driver compatibles con aries-rc.
- Latencia y throughput estimados: no disponibles; con batch size 1, prefill en chunks de 128 (single), 256 (global4) o 512 (global8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen2.5-3B-Instruct-aries-rc | 3,11B | 1024 (secuencia), 16384 caché | .mxq + safetensors, solo NPU aries-rc | Qwen Research (no comercial) | Hub, 0 descargas, 0 likes |
| Qwen/Qwen2.5-3B-Instruct (upstream) | 3B aprox. | no disponible aqui | safetensors, GPU/convencional | Qwen base / Apache 2.0 según upstream | Hub, ampliamente usado |
| Otras compilaciones NPU de modelos 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement, solo investigación o evaluación no comercial; el repositorio no concede derechos adicionales.
- Sin ejecución fuera de la NPU aries-rc: no es posible cargarlo en GPUs convencionales, llama.cpp, Ollama o TGI sin adaptación no disponible.
- Batch size fijado a 1 y secuencia máxima de 1024 tokens, lo que limita el despliegue en producción multiusuario o con prompts largos.
- La cuantización W4 en gran parte de las proyecciones (incluidas ffn y attention) puede degradar la calidad respecto al Qwen2.5-3B-Instruct original; no hay evaluación publicada de esa degradación.
- Riesgo de alucinación y sesgos heredados del modelo base, no medidos en este artefacto.
- Idiomas soportados no declarados en el repositorio, aunque el base Qwen2.5 suele ser multilingüe; no verificable aquí.
- Uso de `trust_remote_code=True` implica ejecutar `proxy_qwen2.py` y el software de Mobilint; revisar el código antes de producción.
- 0 descargas y 0 likes en el momento de la consulta: artefacto recién publicado (creado el 2026-12-26), sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-3B-Instruct-aries-rc
- Modelo base upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Checkpoint upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/tree/aa8e72537993ba99e69dfaafa59ed015b17504d1
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/aa8e72537993ba99e69dfaafa59ed015b17504d1/LICENSE
