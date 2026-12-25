# mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-Batch16-aries-rb

## Resumen

HyperCLOVAX-SEED-Text-Instruct-1.5B-Batch16-aries-rb es una compilación del modelo de lenguaje HyperCLOVAX-SEED-Text-Instruct-1.5B, desarrollado originalmente por NAVER Cloud, preparada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos del checkpoint original se han cuantizado y compilado para ejecutarse en el hardware aries-rb con un esquema de inferencia concreto (variante `llm-b16-s1024-c4k-cut3-global8`, batch de 16, longitud máxima de secuencia de 1024 tokens y caché de hasta 4096).

El modelo base es un transformer causal de aproximadamente 1.500 millones de parámetros (el repositorio declara 226.492.416 parámetros en los metadatos del Hub, aunque el nombre indica 1.5B; los pesos ocupan unos 906 MB en safetensors y 991 MB en el formato compilado `decoder.mxq`). Está ajustado para instrucciones y conversación, y se distribuye bajo la licencia HyperCLOVA X SEED Model License Agreement, que restringe ciertos usos.

Su relevancia radica en que permite ejecutar un LLM de 1.5B en un NPU de bajo consumo con cuantización agresiva (4 y 8 bits según la proyección) manteniendo un 94,67 % de la precisión del modelo en coma flotante en MMLU (5-shot). Es un caso de estudio de despliegue en hardware específico más que de innovación algorítmica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama; `mobilint-llama`), con router (posible mezcla de expertos o enrutado interno) |
| Parametros totales | 226.492.416 según metadatos del Hub; el nombre del modelo indica 1.5B (dato no disponible con precisión) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens de secuencia máxima (`maxSequenceLength`); caché máxima de 4096 (`maxCacheLength`) |
| Tipos de cuantizacion | Pesos en 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones en 16 bits (ffn, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | no disponible |
| Licencia | HyperCLOVA X SEED Model License Agreement (`hyperclovax-seed`, categoría `other`) |
| Formato de pesos | `safetensors` y `decoder.mxq` (formato compilado para NPU aries-rb) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Llama, según la etiqueta `mobilint-llama` y la presencia de un módulo `proxy_llama.py`. La configuración compilada incluye un componente `router` con cuantización distinta (8 bits en pesos y activaciones) frente a las proyecciones de atención y FFN (4 bits en pesos), lo que sugiere una arquitectura con enrutado interno, aunque la model card no detalla si se trata de un MoE o de un mecanismo de atención dispersa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. La compilación para aries-rb emplea un dataset de calibración publicado por Mobilint (`HyperCLOVAX-SEED-Text-Instruct-1.5B_CalibrationDataset`) y modifica dos archivos del checkpoint original: `generation_config.json` y `tokenizer_config.json`. El esquema de inferencia usa `global8`, con longitudes de prefill de 1024, 2048 y 3072, y un tamaño de chunk de prefill de 256 tokens por modo de núcleo (`auto`).

## Capacidades

- Generación de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones de propósito general.
- Evaluado en MMLU (5-shot), lo que indica cobertura de conocimiento general y razonamiento académico.
- Ejecución en batch de 16 peticiones simultáneas sobre NPU aries-rb.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (aunque el modelo base es de NAVER Cloud y probablemente cubre coreano e inglés, no se confirma en la ficha).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia en el borde con NPU aries-rb: el modelo está compilado específicamente para este acelerador, por lo que su uso principal es desplegar un asistente conversacional en dispositivos con ese NPU y batch de hasta 16 peticiones.
- Asistentes conversacionales de baja latencia: con 1024 tokens de secuencia y cuantización 4/8 bits, es adecuado para turnos cortos en atención al cliente o interfaces de voz donde el contexto no supera 1K tokens.
- Clasificación y extracción de información en pipelines locales: el modelo puede generar respuestas estructuradas o resúmenes breves en entornos sin GPU, siempre que la tarea quepa en 1024 tokens.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de precisión (94,67 % de retención en MMLU) al compilar modelos de 1.5B en NPU.
- Prototipado de aplicaciones con vLLM: la model card documenta el uso con `vllm-mblt` 0.11.0, útil para servir el modelo en entornos de investigación con ese runtime.
- Despliegue en entornos con restricciones de memoria: los pesos compilados ocupan menos de 1 GB (`decoder.mxq`), lo que permite ejecutarlo en hardware embebido con memoria limitada.
- Generación de texto en lote para tareas offline: el batch de 16 permite procesar lotes de peticiones cortas en un solo paso de inferencia.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.5225 | 0.5519 | 94.67% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos compilados (`decoder.mxq`) ocupan 991.385.892 bytes (aproximadamente 945 MB) y los safetensors 905.969.800 bytes (aproximadamente 864 MB). La caché de hasta 4096 tokens y el batch de 16 añaden memoria adicional no cuantificada en la ficha.
- GPU recomendadas: no aplica; el artefacto está compilado para el NPU aries-rb de Mobilint.
- Compatibilidad con GPU de consumo: no disponible; el formato `decoder.mxq` es específico del NPU. Los safetensors podrían cargarse en GPU con el runtime adecuado, pero no se documenta.
- Opciones de despliegue: `transformers-mblt` 0.8.0 (con `trust_remote_code=True`) y `vllm-mblt` 0.11.0.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-1.5B-Batch16-aries-rb | 226M (metadatos) / 1.5B (nombre) | 1024 tokens | HyperCLOVA X SEED | Hugging Face (mobilint) |
| HyperCLOVAX-SEED-Text-Instruct-1.5B (base) | 1.5B | no disponible | HyperCLOVA X SEED | Hugging Face (naver-hyperclovax) |
| Alternativas de 1.5B (p. ej. Qwen2.5-1.5B-Instruct) | 1.5B | 32K | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos con otros modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo es de 1.5B y su precisión en MMLU es del 52,25 % en NPU, lo que indica un conocimiento limitado.
- Limitación de contexto: la secuencia máxima es de 1024 tokens, muy inferior a los modelos actuales de 32K o más; las tareas que requieran contexto largo no son viables.
- Restricciones de licencia: la licencia HyperCLOVA X SEED incluye una Política de Usos Prohibidos (sección 2.3) que restringe determinados usos; el repositorio no concede derechos adicionales sobre el modelo base.
- Dependencia de hardware: el artefacto está compilado para el NPU aries-rb; no es portable a GPU sin volver a compilar o usar los safetensors con otro runtime.
- Runtime propietario: requiere `transformers-mblt` o `vllm-mblt` y `trust_remote_code=True`, lo que implica ejecutar código personalizado.
- Modificación del checkpoint: Mobilint modificó `generation_config.json` y `tokenizer_config.json` respecto al original, lo que puede afectar a la reproducibilidad.
- Idiomas: no se confirma el soporte multilingüe; el uso en castellano no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-Batch16-aries-rb
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B
- Checkpoint base fijado: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B@0728a47d632019a8da5f53b663db1c175dc04115
- Licencia: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B/blob/0728a47d632019a8da5f53b663db1c175dc04115/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B_CalibrationDataset/tree/963c18710d014737d368d8cb71cfe0a77ad856af
