# mobilint/A.X-4.0-Light-aries-rc

## Resumen

A.X-4.0-Light-aries-rc es una compilación del modelo A.X-4.0-Light de SK Telecom preparada por Mobilint para su acelerador NPU aries-rc. No se trata de un modelo nuevo, sino de un artefacto de despliegue cuantizado que incluye los pesos en formato safetensors y un binario compilado (`decoder.mxq`) que el runtime de Mobilint carga directamente en el NPU. El modelo base es de tipo conversacional, derivado de la familia Qwen 2.5 según la nota de licencia incluida en el repositorio.

El repositorio está pensado exclusivamente para ejecución sobre hardware aries-rc con el runtime qb de Mobilint: la model card indica que solo funciona en esa NPU y que requiere los paquetes `transformers-mblt` (y `vllm-mblt` para servir con vLLM). El tamaño del repo es de 7,1 GB, con un `model.safetensors` de 1,47 GB y un `decoder.mxq` de 5,65 GB, lo que refleja tanto los pesos cuantizados como los artefactos compilados para el dispositivo.

Su relevancia es acotada pero concreta: sirve como ejemplo de distribución de un LLM cuantizado y compilado para un acelerador propio, con esquemas de cuantización por proyección documentados (4 y 8 bits en pesos, 8 y 16 bits en activaciones), y con límites explícitos de longitud de secuencia (1024 tokens) y de caché (16384 tokens). La licencia es Apache 2.0, heredada del checkpoint original de SK Telecom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen 2.5; campo `model_type` del repo: mobilint-qwen2) |
| Parametros totales | 367.001.600 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo de secuencia de compilación: 1024 tokens; caché máxima: 16384 tokens |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones: 8 bits (head, key, query, router, value) y 16 bits (ffn.down, ffn.gate, ffn.up, output) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.468.006.536 bytes) y binario compilado para NPU (`decoder.mxq`, 5.648.098.756 bytes) |

Otros parámetros de compilación recogidos en la model card: dispositivo objetivo `aries-rc`, esquema de inferencia `all`, `maxCoreDataLength` de 256, batch size de runtime fijado a 1, modos de núcleo `single`, `global4` y `global8` (todos compilados; por defecto `global8`) y tamaño de chunk de prefill por modo de 128, 256 y 512 respectivamente. Variante declarada: `aries-rc-all-nopair-rk`, con `transformers-mblt` 0.8.0.

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `skt/A.X-4.0-Light` (checkpoint fijado en el commit `ba21c20ea1b31ded1ec3e2fb432335077dc4be98`), que la licencia y el NOTICE del repositorio enlazan con la familia Qwen 2.5. El tipo registrado en este repositorio es `mobilint-qwen2`, con un módulo de código personalizado (`proxy_qwen2.py`) necesario para cargar el modelo en `transformers` con `trust_remote_code=True`. El tokenizador es el del modelo base: `vocab.json`, `merges.txt`, `tokenizer.json` de 8,5 MB y `tokenizer_config.json`.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF, DPO u otras técnicas de alineamiento del modelo base. Tampoco se describe ninguna innovación técnica más allá de la cadena de cuantización y compilación: Mobilint modificó `config.json` y `tokenizer_config.json` respecto al checkpoint original y generó el artefacto ejecutable para su NPU. La cuantización aplica anchos de bit distintos según la proyección: las proyecciones del bloque feed-forward, `output`, `head`, `key` y `query` quedan en 4 bits, mientras que `value` y `router` se mantienen en 8 bits; las activaciones recurren a 16 bits en `output` y en las tres proyecciones del feed-forward y a 8 bits en el resto. No se declaran anulaciones de ancho de bit por capa.

## Capacidades

- Generación de texto y conversación: `pipeline_tag` es `text-generation` y la etiqueta del repo es `conversational`.
- Razonamiento y matemáticas: el modelo card no documenta explícitamente estas capacidades; al derivar de un modelo base de la familia Qwen 2.5, suelen estar presentes, pero no hay datos aportados en la información disponible.
- Generación de código: no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el listado de idiomas del Hub no recoge valores.
- Capacidad especial: no hay en la model card ninguna mención a modo de razonamiento explícito, visión, audio ni etiquetas think.
- Restricción de diseño: la longitud máxima de secuencia compilada es de 1024 tokens, de modo que el modelo no admite entradas de contexto largo pese a que la caché alcance 16384 tokens.

## Casos de uso

- Conversación en dispositivo con NPU dedicada: despliegue de un asistente conversacional de baja latencia embebido en hardware con aries-rc, usando el runtime qb y el `decoder.mxq` ya compilado, sin necesidad de ejecutar la inferencia en CPU o GPU.
- Prototipado y evaluación de flujos cuantizados: el repositorio permite validar un pipeline completo de cuantización y compilación de un LLM (anchors de bit por proyección, modos de núcleo `single`, `global4` y `global8`) sobre hardware propio.
- Servicio local con vLLM: con `vllm-mblt` se puede exponer el modelo detrás de una API compatible con vLLM; aunque el batch size de runtime es 1, sigue siendo apto para cargas de un solo usuario en el dispositivo.
- Generación de texto corta en entornos con séquito: al limitarse a 1024 tokens de entrada, encaja en tareas de longitud acotada como resúmenes breves, clasificación con prompt, reescritura de frases o respuesta directa a preguntas sencillas.
- Integración en `transformers`: con `trust_remote_code=True` y `transformers-mblt`, se puede cargar dentro de scripts de Python existentes para pruebas de regresión o comparativas de salida frente al checkpoint de SK Telecom.
- Checkpoint de referencia para pruebas de NPU: el repositorio fija el commit del modelo base y publica el SHA-256 de cada fichero, lo que permite auditar integridad y trazabilidad en procesos de liberación de firmware o drivers.
- Uso en investigación de cuantización PET: los anchos de bit declarados por proyección ofrecen un caso concreto y reproducible para estudiar el impacto de combinar pesos de 4 y 8 bits con activaciones de 8 y 16 bits en la calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint aries-rc. La model card declara que el modelo solo se ejecuta en esa NPU con un runtime qb y un driver compatibles; no hay rutas de despliegue alternativas documentadas.
- VRAM / memoria del dispositivo: no disponible. El artefacto de inferencia es `decoder.mxq` (5,65 GB) y los pesos en safetensors ocupan 1,47 GB; el requisito real de memoria depende de los 16384 tokens de caché y del modo de núcleo, pero no se especifica.
- GPU recomendadas: no aplica. No se documenta ejecución en A100, H100, RTX 4090 ni ninguna otra GPU.
- Encaje en GPU de consumidor: no disponible; el modelo está compilado para NPU y la model card no describe ningún camino de ejecución en consumer GPU.
- Opciones de despliegue: `transformers` con `transformers-mblt` y `vllm` con `vllm-mblt`, ambos con `trust_remote_code=True`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Lo único aproximable es el batch size de runtime, que es 1, y los chupones de prefill: 128 tokens en `single`, 256 en `global4` y 512 en `global8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/A.X-4.0-Light-aries-rc | 367M (metadatos Hub) | 1024 tokens de secuencia maxima compilada | Apache 2.0 | Hugging Face, solo para NPU aries-rc | Cuantización específica por proyección (4/8 bits en pesos) |
| skt/A.X-4.0-Light | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face; es el modelo base de este repositorio | Checkpoint de origen; Mobilint modificó `config.json` y `tokenizer_config.json` |
| Modelos de la familia Qwen 2.5 de referencia | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible | Referenciado por el NOTICE heredado; no se cita un checkpoint concreto |

No hay más alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad prácticamente nula: la model card afirma explícitamente que el modelo solo se ejecuta en una NPU aries-rc con runtime qb y driver compatibles; no hay ruta de ejecución en CPU, GPU o aceleradores de terceros.
- No es un modelo nuevo: es una recompilación y cuantización de `skt/A.X-4.0-Light`; hereda la calidad, los sesgos y las limitaciones del checkpoint original, que no se documentan en el repositorio.
- Límite de contexto corto: `maxSequenceLength` de 1024 tokens. Aunque la caché permita 16384, las entradas por prefill no pueden superar 1024, lo que descarta el uso para documentos largos o conversaciones extensas sin truncado.
- Batch size de runtime igual a 1: no apto para alta concurrencia ni despliegue multiusuario en el dispositivo.
- Idiomas no declarados: el listado de idiomas del Hub no trae valores y la model card no lo menciona, por lo que no puede asumirse competencia multilingüe.
- No hay benchmarks ni evaluación propia publicada: no puede contrastarse el impacto de la cuantización frente al checkpoint de SK Telecom.
- Confianza en código remoto: requiere `trust_remote_code=True` para cargar `proxy_qwen2.py`; conviene revisar ese fichero antes de integrarlo en producción.
- Licencia: Apache 2.0, heredada del modelo base. La model card indica que no se conceden derechos adicionales y que debe incluirse el LICENSE upstream con la atribución de SK Telecom y el NOTICE de Qwen 2.5 en cualquier redistribución.
- Repositorio muy reciente y sin adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Riesgo de alucinación, sesgos conocidos y limitaciones de idioma: no disponibles en la información proporcionada.
- Anchors de bit muy agresivos en algunas proyecciones (4 bits en `head`, `key`, `query`, `ffn.*`, `output`): puede degradar la calidad de la atención y de la cabeza de salida; no se documenta ninguna compensación ni estudio de degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/A.X-4.0-Light-aries-rc
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Checkpoint fijado: https://huggingface.co/skt/A.X-4.0-Light/tree/ba21c20ea1b31ded1ec3e2fb432335077dc4be98
- Licencia upstream: https://huggingface.co/skt/A.X-4.0-Light/blob/ba21c20ea1b31ded1ec3e2fb432335077dc4be98/LICENSE
