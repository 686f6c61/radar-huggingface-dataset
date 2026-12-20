# flintglass/Gemma-4-E4B-PrismFastAPI-GGUF

## Resumen

Gemma-4-E4B-PrismFastAPI-GGUF es una build cuantizada en GGUF (Q4_K_M) del modelo ajustado `flintglass/Gemma-4-E4B-PrismFastAPI`, un especialista en generación de APIs REST con FastAPI y Pydantic v2 derivado del modelo base `google/gemma-4-e4b-it`. Lo publica el usuario flintglass bajo licencia Apache-2.0 y está pensado para ejecutarse localmente con llama.cpp u Ollama.

El modelo resuelve un problema muy concreto: escribir módulos FastAPI con `create_app() -> FastAPI`, estado en memoria y validación estricta con Pydantic v2 (sin APIs de v1). Según la model card, el ajuste eleva la tasa de aprobación en pruebas HTTP ejecutadas con `TestClient` del 27,20% del base al 81,60%, con una reducción del 43,5% en tokens generados.

Su relevancia radica en que demuestra que un modelo pequeño (E4B, con 7.463.013.674 parámetros totales en el checkpoint) puede superar en una tarea de nicho verificada por ejecución a modelos frontera mucho mayores en modo zero-shot, siempre que se ajuste sobre una distribución sintética bien definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B; detalles internos no disponibles) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible (la model card indica "E4B (4.5B effective)") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se ajusta sobre el corpus sintético `flintglass/PrismFastAPI-Hard-Corpus`, compuesto por especificaciones de módulos FastAPI de un solo archivo con `create_app() -> FastAPI` y estado en memoria. El entrenamiento se selecciona por validación (n=300, época 2) y la evaluación se realiza en subproceso aislado con `fastapi.testclient.TestClient(create_app())` sobre 5 peticiones HTTP visibles y 5 ocultas adversariales, además de comprobaciones AST estrictas y de higiene Pydantic v2.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el método de verificación: el ajuste se guía por ejecución real de las APIs generadas (5.000 comprobaciones HTTP en vivo en el benchmark), no por coincidencia textual con una referencia.

## Capacidades

- Generación de código Python para APIs REST con FastAPI.
- Creación de aplicaciones mediante el patrón `create_app() -> FastAPI` con estado en memoria.
- Generación de modelos y validadores Pydantic v2 (la model card reporta 99,2% de limpieza v2, sin APIs de v1).
- Cumplimiento de contratos HTTP verificables mediante `TestClient`.
- Capacidad conversacional (tag `conversational` en el Hub).
- Soporte de ejecución local vía llama.cpp y Ollama.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado rápido de APIs REST: el modelo genera módulos FastAPI completos con `create_app()` y estado en memoria, útiles para validar contratos HTTP antes de integrar persistencia real.
- Generación de validadores Pydantic v2: produce esquemas y validadores conformes a v2, evitando las APIs obsoletas de v1 que el base genera con frecuencia (57,6% de limpieza frente al 99,2% del ajustado).
- Pruebas automatizadas con `TestClient`: al haberse entrenado con verificación por ejecución, el código generado suele pasar comprobaciones HTTP directas, lo que reduce el ciclo de corrección manual.
- Asistente de código en IDE con ejecución local: al ser un GGUF Q4_K_M de unos 5,3 GB, puede desplegarse en estaciones de trabajo sin GPU dedicada mediante Ollama.
- Generación de endpoints de ejemplo para documentación técnica: el modelo produce código ejecutable que puede servir como snippet verificado en guías de integración.
- Pipelines de CI para generación de stubs de API: integrado con llama.cpp en un runner, puede generar borradores de módulos FastAPI que luego se validan con la suite de tests del proyecto.
- Educación y formación en backend: sirve para ilustrar patrones de FastAPI y Pydantic v2 con ejemplos ejecutables y reproducibles localmente.

## Benchmarks y rendimiento

Evaluación `hard_test` (n=500, 5.000 comprobaciones HTTP en vivo con `TestClient`), según la model card:

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismFastAPI (ajustado, Ep 2) | 81,60% | 89,8% | 86,4% | 99,2% | 920,2 |
| google/gemma-4-e4b-it (zero-shot) | 27,20% | 32,0% | 32,2% | 57,6% | 1629,5 |
| Qwen3.8-27B (zero-shot) | 61,40% | 69,0% | 63,6% | 96,2% | 1090,1 |
| Gemma-4-31B-IT (zero-shot) | 58,20% | 67,2% | 59,4% | 78,2% | 1182,8 |
| Qwen3.6-35B-A3B (zero-shot) | 58,00% | 71,0% | 63,2% | 86,8% | 1286,8 |
| GPT-OSS-120B (zero-shot) | 51,00% | 60,4% | 53,2% | 73,4% | 1745,4 |
| DeepSeek-V3.2 (zero-shot) | 21,20% | 25,0% | 23,2% | 53,6% | 1706,0 |

Ganancia neta frente al base idéntico: 27,20% a 81,60% (+54,40 puntos). Eficiencia de tokens frente al base: de 1629,5 a 920,2 (-43,5%).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 5,3 GB en Q4_K_M; con overhead de contexto y KV cache, se recomienda entre 6 y 8 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100. En GPUs de 8 GB puede caber con contexto reducido.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismFastAPI-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-E4B-PrismFastAPI-GGUF | 7.463.013.674 | no disponible | 81,60% | Apache-2.0 | GGUF en HF |
| google/gemma-4-e4b-it | no disponible | no disponible | 27,20% | no disponible | modelo base |
| Qwen3.8-27B | no disponible | no disponible | 61,40% | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 58,20% | no disponible | no disponible |

La comparativa se limita a la tarea específica de generación de APIs FastAPI + Pydantic v2 evaluada en la model card; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Distribución sintética: el ajuste y la evaluación se basan en especificaciones sintéticas de módulos FastAPI de un solo archivo; la model card advierte explícitamente que los resultados no garantizan ganancias equivalentes en aplicaciones de producción con múltiples servicios, SQL asíncrono u ORM.
- Riesgo de sobreajuste al formato: el modelo puede degradarse fuera de la distribución `create_app()` con estado en memoria.
- Idioma: solo inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Alucinación: no se documentan tasas de alucinación; al ser un modelo pequeño especializado, puede inventar endpoints o firmas plausibles pero incorrectas fuera de su dominio.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-e4b-it`, cuyos términos no se detallan en la información disponible.
- Longitud de contexto no documentada: limita el uso en ficheros grandes o conversaciones multi-turno extensas.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismFastAPI-GGUF
- Modelo ajustado original: https://huggingface.co/flintglass/Gemma-4-E4B-PrismFastAPI
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (no se proporciona URL directa en la información disponible)
