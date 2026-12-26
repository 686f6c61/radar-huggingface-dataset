# mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rc

## Resumen

HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rc es una compilación y cuantización del modelo HyperCLOVAX-SEED-Text-Instruct-1.5B de NAVER Cloud, publicada por Mobilint para su acelerador NPU aries-rc. El repositorio no contiene un modelo nuevo: empaqueta el checkpoint upstream (fijado al commit 0728a47d632019a8da5f53b663db1c175dc04115) junto con un artefacto compilado (`decoder.mxq`) y los ficheros que carga el runtime de Mobilint (qb Runtime y driver con soporte para aries-rc).

El modelo base es un transformer causal de aproximadamente 1,5B de parámetros orientado a generación de texto conversacional e instrucciones. El interés de esta versión radica en que permite ejecutar el modelo sobre hardware NPU de Mobilint en lugar de GPU, con anchos de bits mixtos (4 y 8 bits en pesos según la proyección) y tres modos de núcleo compilados (`single`, `global4`, `global8`).

Se trata de un lanzamiento reciente (creado el 26 de diciembre de 2026) con cero descargas y cero likes en el Hub, y con la limitación crítica de que solo funciona sobre NPU aries-rc; no es un checkpoint portable a GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (`mobilint-llama`, derivado de `mobilint-llama` y con código propio en `proxy_llama.py`) |
| Parametros totales | 1,5B nominales; 226.492.416 contabilizados en los metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256 |
| Tipos de cuantizacion | Pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output y query; pesos de 8 bits en router y value. Activaciones de 16 bits en ffn.down, ffn.gate, ffn.up y output; de 8 bits en head, key, query, router y value. Sin sobrescritura de bits por capa |
| Idiomas soportados | no disponible |
| Licencia | `other`, nombre `hyperclovax-seed` (HyperCLOVA X SEED Model License Agreement) |
| Formato de pesos | safetensors (`model.safetensors`, 905.969.800 bytes) y artefacto compilado propietario `decoder.mxq` (889.691.308 bytes) |

## Arquitectura y entrenamiento

La versión aries-rc conserva la arquitectura del base: un transformer causal de tipo Llama con atención por proyecciones query, key, value y output, capas feed-forward con gate, up y down, y una cabeza de salida (`head`). La particularidad de esta release es la asignación heterogénea de precisión: las proyecciones de mayor volumen (FFN y output) usan activaciones de 16 bits, mientras que las proyecciones de atención (query, key) y la cabeza de salida usan activaciones de 8 bits, y router y value trabajan con pesos de 8 bits frente a los 4 bits del resto. Los archivos `generation_config.json` y `tokenizer_config.json` fueron modificados respecto al checkpoint upstream.

No se dispone de información en esta ficha sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La compilación para aries-rc define tres modos de núcleo (`single`, `global4`, `global8`, con `global8` por defecto) y tamaños de trozo de prefill de 128, 256 y 512 tokens respectivamente. El runtime opera con tamaño de lote 1.

## Capacidades

- Generación de texto conversacional en modo instrucciones (pipeline `text-generation`, tag `conversational`).
- Respuesta a instrucciones multi-turno dentro de una ventana máxima de 1024 tokens de secuencia.
- Generación autoregresiva con caché de hasta 16384 posiciones a nivel de runtime.
- Ejecución exclusiva sobre NPU Mobilint aries-rc, integrable con `transformers-mblt` y `vllm-mblt`.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la documentación disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes conversacionales embebidos en dispositivo: el modelo puede responder turnos cortos de usuario en una NPU aries-rc con ventana de 1024 tokens, útil para interfaces de voz o chatbots de borde con hardware de bajo consumo.
- Clasificación y reescritura de texto en pipelines de atención al cliente: la naturaleza instructiva del base permite reetiquetar, resumir o normalizar tickets en lotes de tamaño 1 secuenciales sobre NPU.
- Generación de respuestas en sistemas de kiosco o electrónica de consumo: el runtime de batch 1 y la compilación `global8` están pensados para despliegue de un único flujo de inferencia por dispositivo.
- Prototipado de aplicaciones sobre hardware Mobilint: sirve como caso de referencia para validar el stack `transformers-mblt` y `vllm-mblt` antes de portar modelos mayores a la misma NPU.
- Evaluación de cuantización mixta 4/8 bits: utilizable para medir la degradación de calidad frente al base en tareas de generación cuando se cambia de precisión por proyección.
- Entornos con restricciones de consumo energético: al ejecutarse en NPU aries-rc en lugar de GPU, encaja en despliegues donde la eficiencia energética prima sobre el rendimiento bruto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Obligatorio: NPU Mobilint aries-rc con qb Runtime y driver compatibles.
- No ejecutable en GPU convencional (A100, H100, RTX 4090) ni en CPU: el repositorio incluye un artefacto compilado `decoder.mxq` específico para el objetivo `aries-rc` con esquema de inferencia `all`.
- Almacenamiento: repositorio de 1,8 GB; `model.safetensors` ocupa ~906 MB y `decoder.mxq` ~890 MB.
- Despliegue soportado: `transformers-mblt` (0.8.0) sobre `transformers` con `trust_remote_code=True`, y `vllm-mblt` sobre vLLM.
- Memoria y latencia: no disponible; solo se conocen los parámetros de runtime (batch size 1, maxSequenceLength 1024, maxCacheLength 16384, maxCoreDataLength 256).
- Modos de núcleo seleccionables en `config.json`: `single`, `global4` y `global8` (por defecto), con tamaños de prefill de 128, 256 y 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rc (esta ficha) | ~1,5B | 1024 (seq) / 16384 (caché) | NPU Mobilint aries-rc | hyperclovax-seed (other) | 0 descargas, 0 likes |
| naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B | ~1,5B | no disponible | GPU/CPU convencional (transformers) | hyperclovax-seed (other) | Upstream, público en Hugging Face |
| Otras variantes cuantizadas del mismo base (GGUF/AWQ/GPTQ) | ~1,5B | depende de la variante | llama.cpp, vLLM, TensorRT-LLM | heredada del base | No disponible en la información proporcionada |

La única alternativa directamente identificable en la información disponible es el checkpoint upstream de NAVER Cloud, del que esta release es una cuantización para NPU. No hay datos de benchmarks que permitan comparar rendimiento entre ambas.

## Limitaciones y advertencias

- Dependencia estricta de hardware: el modelo solo funciona sobre NPU aries-rc con versión compatible de qb Runtime y driver; fuera de ese entorno no es ejecutable.
- Licencia `hyperclovax-seed` (otorgada por el acuerdo upstream): el repositorio no concede derechos adicionales, por lo que las condiciones de uso comercial vienen determinadas por dicho acuerdo y deben revisarse antes de producción.
- Ventana de secuencia de 1024 tokens: puede resultar insuficiente para documentos largos o diálogos extensos, incluso aunque el runtime configure caché de 16384 posiciones.
- Batch size 1: no apta para escenarios de alta concurrencia sin escalado horizontal.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe; el base es de NAVER Cloud y previsiblemente está orientado a coreano e inglés, pero no está documentado en esta ficha.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos no evaluados: no hay documentación sobre sesgos del modelo base ni de la cuantización aplicada.
- Advertencia de seguridad: cargar el modelo implica `trust_remote_code=True`, por lo que el código de `proxy_llama.py` debe auditarse antes de ejecutarlo en entornos sensibles.
- Release reciente sin tracción (0 descargas): ausencia de validación comunitaria.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/mobilint/HyperCLOVAX-SEED-Text-Instruct-1.5B-aries-rc
- Modelo base upstream: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B
- Commit fijado upstream: naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B@0728a47d632019a8da5f53b663db1c175dc04115
- Licencia (texto): https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Text-Instruct-1.5B/blob/0728a47d632019a8da5f53b663db1c175dc04115/LICENSE
- Proveedor del base: https://huggingface.co/naver-hyperclovax
