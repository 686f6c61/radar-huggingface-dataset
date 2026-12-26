# mobilint/Qwen2.5-7B-Instruct-aries-rc

## Resumen

`mobilint/Qwen2.5-7B-Instruct-aries-rc` es una compilación y cuantización del modelo Qwen2.5-7B-Instruct de Qwen, publicada por Mobilint para ejecutarse exclusivamente sobre su NPU aries-rc. No es un modelo nuevo ni un fine-tuning: es el checkpoint instructivo de 7B parámetros de Qwen convertido a un formato propietario (`.mxq` y safetensors parciales) junto con el runtime necesario para cargarlo en el acelerador de Mobilint.

La relevancia de esta ficha radica en que documenta un caso concreto de despliegue de LLM en hardware de borde o aceleradores dedicados, con restricciones duras de secuencia (1024 tokens de entrada) y caché (16384 tokens), además de un esquema de cuantización mixta de 4 y 8 bits por proyección. La licencia se mantiene en Apache 2.0 heredada del modelo original.

El repositorio tiene 7,9 GB, fue creado el 26 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, con variante `mobilint-qwen2` y `proxy_qwen2.py`); compilada para NPU aries-rc |
| Parametros totales | 7B nominales del modelo base; 544.997.376 parametros declarados en los metadatos del Hub para los pesos publicados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `maxSequenceLength: 1024`; `maxCacheLength: 16384`; `maxCoreDataLength: 256` |
| Tipos de cuantizacion | Pesos de 4 bits en las proyecciones `ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `output` y `query`; pesos de 8 bits en `router` y `value`; activaciones de 16 bits en `ffn.*` y `output`, y de 8 bits en `head`, `key`, `query`, `router` y `value`; sin sobrescritura de bits por capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de `Qwen/Qwen2.5-7B-Instruct`; sin derechos adicionales) |
| Formato de pesos | `decoder.mxq` (formato propietario de compilación para aries-rc), `model.safetensors` y `HF_RUNTIME_MANIFEST.json`; tokenizador en `tokenizer.json`, `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only con atención con RoPE, SwiGLU en el bloque feed-forward, atención con query/key/value agrupadas (GQA) y expertos de enrutamiento en las proyecciones de atención y MLP, tal como refleja la tabla de bits del cuantizador (`ffn.gate`, `ffn.up`, `ffn.down`, `query`, `key`, `value`, `output`, `head`, `router`). Sobre esta base, Mobilint aplica una cuantización selectiva con distintos anchos de bits por proyección y activación, y compila el grafo para su NPU aries-rc en la variante `aries-rc-all-nopair-rk`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO) no se documentan en la información disponible; la model card remite al checkpoint `Qwen/Qwen2.5-7B-Instruct@a09a35458c702b33eeacc393d103063234e8bc28` y a la versión `0.8.0` de `transformers-mblt` como trazabilidad. Las innovaciones técnicas relevantes de esta compilación son: modos de núcleo `single`, `global4` y `global8`, todos compilados y seleccionables mediante `core_mode` en `config.json` (por defecto `global8`); y tamaños de prefilling por modo (`global4: 256`, `global8: 512`, `single: 128`). El tamaño de lote en runtime es 1.

## Capacidades

- Generación de texto en modo conversacional y assistente (pipeline `text-generation`, tags `conversational`).
- Razonamiento y respuesta en instructivo heredado del modelo Qwen2.5-7B-Instruct.
- Capacidades multilingües: no disponibles en los metadatos (no se listan idiomas).
- Carga mediante `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`, y mediante `vllm-mblt` con la clase `LLM`.
- Ejecución con lotes de una sola secuencia (`Runtime batch size: 1`).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.
- Secuencia limitada a 1024 tokens de entrada, aunque la caché admite hasta 16384 tokens.

## Casos de uso

- Inferencia en el borde o en cajas con NPU Mobilint aries-rc: el modelo está compilado para ejecutarse en ese acelerador con su runtime, por lo que encaja en despliegues donde se prefiera hardware dedicado a GPU estándar.
- Asistentes conversacionales de una sola petición: gracias al formato `conversational` del modelo base, puede gestionar diálogos cortos siempre que la entrada no supere los 1024 tokens.
- Prototipado de pipelines con `vllm-mblt`: la integración con `vllm` mediante la clase `LLM` permite montar un servicio de generación de texto con el runtime de Mobilint.
- Validación de cuantización mixta 4/8 bits: útil como referencia para comparar calidad frente al modelo Qwen2.5-7B-Instruct original en despliegues con restricciones de memoria.
- Generación de texto con ventana reducida y contexto largo de salida: la caché de 16384 tokens permite continuar generaciones acumulando estado, aunque cada prefill se limite a 1024 tokens.
- Sustitución de GPU en entornos de coste controlado: el despliegue sobre aries-rc reduce la dependencia de aceleradores cuda para un modelo de 7B ya cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Mobilint aries-rc obligatoria; el modelo no se ejecuta en GPU convencional sin la librería `transformers-mblt` y el runtime/driver compatibles con aries-rc.
- Tamaño de repo: 7,9 GB; archivo `decoder.mxq` de 5.740.663.917 bytes y `model.safetensors` de 2.179.989.640 bytes.
- Memoria estimada: no disponible de forma explícita; los anchos de bits (4 y 8 en pesos, 8 y 16 en activaciones) implican huellas de memoria reducidas frente al modelo en fp16, pero no se publica una cifra.
- Opciones de despliegue: `transformers` con `transformers-mblt`, o `vLLM` con `vllm-mblt` y `LLM(..., trust_remote_code=True)`.
- Latencia y throughput: no disponibles; el runtime trabaja con lote 1 y tres modos de núcleo seleccionables.
- No se indican GPU consumer compatibles porque el destino es exclusivamente la NPU aries-rc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / hardware |
|---|---|---|---|---|
| mobilint/Qwen2.5-7B-Instruct-aries-rc | 7B nominales (544.997.376 en metadatos de pesos publicados) | 1024 entrada / 16384 caché | Apache 2.0 | Solo NPU aries-rc con `transformers-mblt` y `vllm-mblt` |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha (modelo base) | Apache 2.0 | GPU/CPU estándar con transformers |
| Otras compilaciones cuantizadas de Qwen2.5-7B-Instruct | 7B | No disponible | Apache 2.0 | Depende del formato del proveedor |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad de hardware.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en una NPU aries-rc con runtime y driver compatibles; no se ejecuta en GPU estándar.
- La longitud máxima de secuencia de entrada es 1024 tokens, considerablemente menor que la ventana habitual del modelo Qwen2.5-7B-Instruct original.
- El tamaño de lote en runtime es 1, lo que limita el throughput en servicios con concurrencia.
- Los metadatos de idiomas no están disponibles, por lo que no se puede confirmar el multilingüismo en esta compilación.
- No se publican benchmarks; no hay garantía documentada sobre la pérdida de calidad derivada de la cuantización 4/8 bits y de la compilación.
- Riesgo de alucinación inherente al modelo base, no mitigado por la compilación.
- Licencia Apache 2.0 heredada; el repositorio no concede derechos adicionales y se remite al texto de la licencia del upstream.
- Requiere `trust_remote_code=True`, con el riesgo asociado de ejecutar código personalizado (`proxy_qwen2.py`, `transformers-mblt`).
- Sin descargas ni valoraciones registradas en el Hub, por lo que no hay evidencia de uso comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-7B-Instruct-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del upstream: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería `transformers-mblt`: no se proporciona URL en la información disponible
- Librería `vllm-mblt`: no se proporciona URL en la información disponible
- Paper, blog o demo: no disponible
