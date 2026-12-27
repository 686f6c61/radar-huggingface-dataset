# mobilint/A.X-4.0-Light-Batch16-aries-rb

## Resumen

A.X-4.0-Light-Batch16-aries-rb es el checkpoint de A.X-4.0-Light de SK Telecom compilado y cuantizado por Mobilint para su NPU aries-rb, junto con los ficheros que carga su runtime (`transformers-mblt` y `vllm-mblt`). Se publica como repositorio de inferencia optimizada, no como versión de entrenamiento original: el modelo base es `skt/A.X-4.0-Light`, fijado en el commit `ba21c20ea1b31ded1ec3e2fb432335077dc4be98`.

El artefacto pesa aproximadamente 9,0 GB en el Hub e incluye pesos en safetensors (1.468.006.536 bytes) y un binario de decodificador para la NPU (`decoder.mxq`, 3.767.118.362 bytes). Los metadatos del Hub informan de 367.001.600 parámetros. El pipeline es generación de texto conversacional, con soporte documentado para inglés y coreano.

Su relevancia es práctica: permite ejecutar A.X-4.0-Light sobre aceleradores NPU de Mobilint con una configuración concreta de despliegue (lote de 16, longitud máxima de secuencia 1024, caché máxima 4096) y una evaluación de retención de precisión frente al modelo en coma flotante publicada por el propio vendedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers, tipo `mobilint-qwen2` (derivada de Qwen 2.5 según el NOTICE incluido en la licencia) |
| Parametros totales | 367.001.600 (metadatos del Hub) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 4096; longitudes de caché de prefill 1024, 2048 y 3072 |
| Tipos de cuantizacion | Pesos de 4 bits en proyecciones `ffn.down`, `ffn.gate`, `ffn.up`, `head`, `key`, `output` y `query`; 8 bits en `router` y `value`. Activaciones de 8 o 16 bits según proyección. Sin sobrescritura de bits por capa |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,47 GB), `decoder.mxq` (3,77 GB), `config.json`, `tokenizer.json`, `vocab.json`, `merges.txt`, manifiesto de runtime |

Otros datos operativos del despliegue: dispositivo objetivo `aries-rb`, esquema de inferencia `global8`, variante `llm-b16-s1024-c4k-cut3-global8`, `maxCoreDataLength` 256, tamaño de lote de runtime 16, modos de núcleo mixtos gestionados con `core_mode` en `auto` y tamaño de fragmento de prefill de 256 por modo.

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Los únicos datos técnicos disponibles describen el proceso de compilación y cuantización posterior:

- Se parte del checkpoint `skt/A.X-4.0-Light` y se cambian únicamente `config.json` y `tokenizer_config.json`.
- La cuantización usa un conjunto de calibración publicado por Mobilint: `mobilint/A.X-4.0-Light_CalibrationDataset`, fijado en el commit `6815d1ef7420453e87129f83a555c4cc1b9954bb`.
- Las anchuras de bits son heterogéneas por proyección: 4 bits para la mayoría de pesos, con 8 bits en el router y en la proyección de valor; las activaciones alternan 8 y 16 bits.
- El modelo se ejecuta con decodificación de atención estándar sobre la NPU, con caché de clave-valor dimensionada para 4096 posiciones y prefill por fragmentos.

Las herramientas evaluadas son `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0, con `trust_remote_code=True` obligatorio. La evaluación se hizo sobre la célula de despliegue que corresponde a este repositorio (`llm-b16-s1024-c4k-cut3-global8`), comparando la NPU con el modelo en coma flotante sobre el mismo conjunto y protocolo.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento y respuesta a preguntas de conocimiento general: se evalúa con MMLU en configuración de 5-shot.
- Ejecución en lote de hasta 16 secuencias simultáneas por el runtime documentado.
- Caché de contexto de hasta 4096 posiciones, con longitudes de prefill precompiladas de 1024, 2048 y 3072.
- Integración con dos stacks de inferencia: Transformers (`transformers-mblt`) y vLLM (`vllm-mblt`).
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia de borde sobre NPU Mobilint aries-rb: el repositorio está compilado para ese dispositivo, de modo que se puede desplegar generación de texto en hardware de borde sin usar GPU convencional, con el binario `decoder.mxq` y el runtime de Mobilint.
- Atención al cliente en inglés y coreano: conversaciones multi-turno con un contexto máximo de 1024 tokens y caché de 4096, suficiente para historiales moderados; el idioma coreano es un diferenciador frente a modelos solo en inglés.
- Procesamiento por lotes de alta concurrencia: la configuración de lote 16 y el soporte en vLLM permiten servir peticiones cortas en paralelo, por ejemplo clasificación o resumen de tickets, donde el coste por token es la métrica dominante.
- Generación de respuestas sobre base de conocimiento acotada: el límite de 1024 tokens de secuencia obliga a fragmentar documentos; es adecuado para recuperación aumentada con pasajes cortos en lugar de documentos largos completos.
- Asistentes conversacionales en dispositivos locales de habla coreana, donde interesa baja latencia y no enviar datos a la nube, con un modelo de 367 millones de parámetros.
- Evaluación comparativa de cuantización: al publicar simultáneamente el modelo en coma flotante y la versión NPU con métricas de retención, sirve como caso de estudio para medir cuánta precisión se pierde al comprimir a 4 y 8 bits en un despliegue real.
- Prototipado con Hugging Face: la carga mediante `AutoModelForCausalLM` con `transformers-mblt` permite reproducir la evaluación MMLU fuera del entorno de producción del vendedor.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | `mmlu_validation/mmlu-validation-5shot-accuracy@1` | `mmlu_validation/validation/all-1531` | 1531 | Accuracy | 0.6897 | 0.7087 | 97.33 % |

Solo se publica el resultado de MMLU validation. No hay datos disponibles de HumanEval, GSM8K, latencia ni throughput.

## Requisitos de hardware

- El artefacto está compilado exclusivamente para la NPU `aries-rb` de Mobilint; no se documenta ejecución en GPU convencional.
- Tamaño de los ficheros: `decoder.mxq` 3,77 GB y `model.safetensors` 1,47 GB; el repositorio completo ocupa 9,0 GB, incluyendo tokenizador y manifiesto.
- Requiere el runtime propietario o específico de Mobilint: `pip install transformers-mblt` o `pip install transformers-mblt vllm-mblt`.
- Tamaño de lote de runtime 16; `maxSequenceLength` 1024; caché de clave-valor hasta 4096 posiciones; memoria de datos por núcleo limitada a 256.
- Los modos de núcleo son mixtos y se seleccionan con `core_mode` en `auto` (valor fijado en `config.json`); el prefill usa fragmentos de 256 por modo.
- No se dispone de datos de latencia ni de throughput medidos en la información proporcionada.
- Las cadenas de cuantización de 4 y 8 bits son fijas en el binario compilado: no hay recompilación documentada con otras anchuras ni formato GGUF para ejecución en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Nota |
|---|---|---|---|---|---|
| mobilint/A.X-4.0-Light-Batch16-aries-rb | 367.001.600 | 1024 de secuencia, caché 4096 | Apache 2.0 | NPU aries-rb | Cuantizado, MMLU 0,6897 (float 0,7087) |
| skt/A.X-4.0-Light | No disponible en la información proporcionada | No disponible | Apache 2.0 | GPU convencional | Modelo base en coma flotante; MMLU 0,7087 en la misma evaluación |
| Qwen 2.5 (referencia citada en el NOTICE) | No disponible en la información proporcionada | No disponible | No disponible | GPU convencional | Solo se menciona en el aviso de licencia incluido; no se detalla la variante |

No hay más datos comparativos disponibles en la información proporcionada.

## Limitaciones y advertencias

- El despliegue está atado al hardware `aries-rb` y a sus runtimes; no es portable a GPU o CPU sin pasar por el modelo base `skt/A.X-4.0-Light`.
- Secuencia máxima de 1024 tokens: insuficiente para documentos largos y obliga a fragmentar entradas, aunque la caché llegue a 4096.
- La cuantización reduce la precisión: la retención en MMLU es del 97,33 % (0,6897 frente a 0,7087), lo que supone una caída de 1,9 puntos porcentuales que puede amplificarse en tareas más sensibles que MMLU.
- Idiomas limitados a inglés y coreano; no se documenta el rendimiento en castellano ni en otros idiomas, por lo que no debe asumirse calidad en ellos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio (`proxy_qwen2.py` y el runtime de Mobilint) con los riesgos de seguridad asociados; conviene auditar los ficheros y fijar el commit.
- Riesgo de alucinación inherente a un modelo de 367 millones de parámetros; no hay datos publicados de evaluación de factualidad ni de alineación (RLHF/DPO no documentados).
- Sesgos no evaluados en la información disponible: no se publican análisis de sesgo ni de seguridad.
- Licencia Apache 2.0 con atribución obligatoria: hay que conservar el `LICENSE` upstream con el copyright de SK Telecom y el NOTICE de Qwen 2.5 en cualquier redistribución; el repositorio no concede derechos adicionales.
- El modelo base se indica como cuantizado, pero no se documentan sobrescrituras de bits por capa ni otras configuraciones de compilación alternativas.
- Solo se publica un benchmark (MMLU); no hay evidencia de rendimiento en código, matemáticas ni tareas de agentes, por lo que su uso en esos dominios no está validado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-Batch16-aries-rb
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Commit fijado del modelo base: https://huggingface.co/skt/A.X-4.0-Light@ba21c20ea1b31ded1ec3e2fb432335077dc4be98
- Licencia upstream: https://huggingface.co/skt/A.X-4.0-Light/blob/ba21c20ea1b31ded1ec3e2fb432335077dc4be98/LICENSE
- Conjunto de calibración: https://huggingface.co/datasets/mobilint/A.X-4.0-Light_CalibrationDataset/tree/6815d1ef7420453e87129f83a555c4cc1b9954bb
