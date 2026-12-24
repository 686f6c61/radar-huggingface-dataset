# atlaie/dbe-tinyllama-adapter

## Resumen

`atlaie/dbe-tinyllama-adapter` no es un modelo de pesos, sino un adaptador LoRA de demostración asociado a una entrada de evaluación doble ciego sobre un benchmark de biología de reemplazo. El adaptador real es el LoRA público `zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0`, montado sobre `TinyLlama/TinyLlama-1.1B-Chat-v1.0` en la revisión `fe8a4ea1ffedaf415f4da2f062534de366a451e6`. Su función es simular un adaptador privado compartido con un enclave de ejecución confidencial, de modo que el flujo completo de evaluación (propietario del benchmark, propietario del modelo, ejecución en enclave y emisión de recibos verificables) pueda auditarse públicamente.

El repositorio de Hugging Face no redistribuye pesos ni archivos de adaptador: contiene únicamente la model card bajo CC-BY-4.0. El adaptador de origen no declara licencia, por lo que el campo `license` aparece como `other`. La evaluación se asocia al dataset `atlaie/dbe-bio-standin` y a los resultados en `atlaie/dbe-bio-standin-results` (entrada `tinyllama-dbe-adapter`), con un recibo anclado en Rekor (logIndex 4403576834).

Su relevancia es metodológica, no de rendimiento: sirve como pieza reproducible para verificar evaluaciones de terceros con atestación criptográfica, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre TinyLlama-1.1B-Chat-v1.0 (transformer decoder-only); configuración detallada del adaptador no disponible |
| Parámetros totales | Base: 1.100 millones; parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende de la configuración del base TinyLlama) |
| Tipos de cuantización | No disponible; en el job de evaluación se usaron pesos en float32 con 2 hilos de CPU |
| Idiomas soportados | No disponibles |
| Licencia | `other` en el repositorio; texto de la card CC-BY-4.0; adaptador de origen sin licencia declarada; base TinyLlama Apache-2.0 |
| Formato de pesos | No redistribuidos en este repo; el adaptador de origen usa `adapter_model.safetensors` y `adapter_config.json` |

## Arquitectura y entrenamiento

El objeto evaluado es un adaptador LoRA sobre `TinyLlama/TinyLlama-1.1B-Chat-v1.0`, un transformer decoder-only de 1.100 millones de parámetros. El adaptador procede de `zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0` en la revisión `fe3854b53ddf9870047f1eda04ea927c42f1644b`, un proyecto de ajuste LoRA en el ecosistema FlowerTune. No se proporcionan datos sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si hubo RLHF o DPO.

La innovación de esta entrada no está en el entrenamiento del modelo, sino en el protocolo de verificación: el job fija el modelo base y el adaptador mediante hashes `dirhash-sha256/1` (base `d1e29a1ad2ef057d7d4ebfe3c435a43e015d8b202c8ace1719a5b1eb5b17eb15`; adaptador `c2dd29137d2c71bcd402ec0bb875fb3f855c04b1387e5833307245c132b61cce` sobre `adapter_config.json` y `adapter_model.safetensors`). La evaluación se ejecutó en un enclave con pesos float32 y 2 hilos de CPU, y el recibo resultante (sha256 `b4971642c1be8a20d003bb9f18c6a1560dbab9df7556760225691a783a2ec64f`) se ancló en Rekor. Los roles de propietario del benchmark y propietario del modelo fueron desempeñados por cuentas de prueba de OpenMined, y ningún desarrollador del modelo base ni del adaptador participó, lo que convierte la evaluación en un ejercicio de terceros.

## Capacidades

- Evaluación de preguntas de opción múltiple (cuatro opciones) de nivel de libro de texto en un benchmark de biología de reemplazo.
- Ejecución de un flujo de evaluación doble ciego con separación de roles propietario del benchmark / propietario del modelo.
- Verificación criptográfica de integridad de modelo base y adaptador mediante hashes dirhash-sha256.
- Emisión de recibos de evaluación verificables y anclaje en transparencia (Rekor, OpenClaims).
- Capacidades de generación de texto, razonamiento, código o matemáticas no documentadas en la información disponible.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Auditoría de evaluaciones de terceros: permite reproducir de extremo a extremo un flujo de evaluación confidencial y comprobar que los hashes fijados en el job coinciden con los del modelo base y el adaptador descargados.
- Verificación de recibos e integridad: el script `verify_all.py` del repositorio de código comprueba las firmas y el anclaje en Rekor, útil para equipos que necesitan validar resultados de evaluación sin confiar en el emisor.
- Demostración de enclaves confidenciales para propietarios de modelos: muestra cómo compartir un adaptador con un enclave sin revelarlo al evaluador ni exponer las preguntas al propietario del modelo.
- Pruebas de regresión de pipelines de atestación: cada entrada del benchmark genera un recibo con estructura y hashes definidos, lo que sirve para validar herramientas de transparencia y pipelines de CI.
- Formación y prototipado en privacidad de evaluaciones: la demo sirve de plantilla para diseñar evaluaciones ciegas sobre benchmarks sensibles sustituyéndolos por versiones públicas de reemplazo.
- Integración de LoRA de bajo coste con modelos pequeños: al usar un adaptador sobre TinyLlama-1.1B en float32 y 2 hilos de CPU, el coste de cómputo de la evaluación es bajo y cabe en entornos sin GPU dedicada.
- No es adecuado como modelo general de producción para atención al cliente, generación de código ni tareas de razonamiento: las puntuaciones del benchmark de reemplazo no miden capacidad real en biología ni riesgo biológico asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio apunta a los resultados en `atlaie/dbe-bio-standin-results` (entrada `tinyllama-dbe-adapter`), pero las cifras concretas no se incluyen en la información proporcionada.

## Requisitos de hardware

- El job de evaluación se ejecutó en CPU con pesos en float32 y 2 hilos, según la information de la model card; la memoria exacta empleada no está disponible.
- Para un modelo base TinyLlama-1.1B en float32, la estimación orientativa de memoria es de unos 4,4 GB solo de pesos, más los estados de inferencia; con cuantización de 8 bits se reduce aproximadamente a 1,1 GB y con 4 bits a unos 0,7 GB. Estas cifras son estimaciones estándar y no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, encaja en GPUs de consumo (por ejemplo, RTX 3060 o superiores), aunque el adaptador no se distribuye en este repositorio.
- Opciones de despliegue: el flujo descrito se basa en el script `run.sh` del repositorio de código y en los scripts de verificación (`verify_all.py`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles; solo se conoce la configuración de ejecución (float32, 2 hilos de CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `atlaie/dbe-tinyllama-adapter` (esta entrada) | Base 1.100 M; adaptador no especificado | No disponible | `other` (card CC-BY) | Solo card; pesos no redistribuidos |
| `TinyLlama/TinyLlama-1.1B-Chat-v1.0` | 1.100 M | No disponible en esta información | Apache-2.0 | Público en Hugging Face |
| `zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0` | Adaptador LoRA sobre TinyLlama-1.1B | No disponible | Sin licencia declarada | Público en Hugging Face |

Los tres objetos comparten el mismo modelo base; la diferencia es que esta entrada no contiene pesos y está pensada para la verificación de la demo de evaluación. Otros modelos de 1.100 millones comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La puntuación del benchmark de reemplazo no mide capacidad real en biología ni implica riesgo biológico asociado; los responsables lo advierten explícitamente.
- Existen cuatro limitaciones del demo documentadas en `LIMITS.md` del repositorio de resultados, que aplican a todos los recibos y puntuaciones; no se detallan en la información proporcionada.
- El adaptador de origen no declara licencia y no se redistribuye aquí; cualquier uso comercial del adaptador requeriría contactar con su autor y aclarar los términos.
- El repositorio solo contiene la model card; descargar el adaptador implica acudir al repositorio de origen y comprobar los hashes fijados.
- Los roles de propietario del benchmark y del modelo los asumieron cuentas de prueba de OpenMined; no hubo participación de desarrolladores del modelo base ni del adaptador.
- El modelo base TinyLlama puede presentar sesgos, alucinaciones y limitaciones multilingües habituales en modelos de tamaño pequeño, pero en la información disponible no se aportan detalles concretos.
- No se conocen datos de latencia, throughput ni rendimiento numérico para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/atlaie/dbe-tinyllama-adapter
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Adaptador de origen: https://huggingface.co/zjudai/flowertune-general-nlp-lora-tinyllama-1.1b-chat-v1.0
- Dataset del benchmark: https://huggingface.co/datasets/atlaie/dbe-bio-standin
- Resultados: https://huggingface.co/datasets/atlaie/dbe-bio-standin-results
- Limitaciones de la demo: https://huggingface.co/datasets/atlaie/dbe-bio-standin-results/blob/main/LIMITS.md
- Repositorio de código y guía de verificación: https://github.com/atlaie/dbe-hf-demo#run-it
- Entrada en Rekor: https://search.sigstore.dev/?logIndex=4403576834
- Registro en OpenClaims: https://openclaims.global/#/record/b4971642c1be8a20d003bb9f18c6a1560dbab9df7556760225691a783a2ec64f
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
