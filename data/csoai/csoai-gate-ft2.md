# csoai/csoai-gate-ft2

## Resumen

csoai-gate-ft2 es un modelo de compuerta (gate model) especializado en calibración de rechazos, desarrollado por CSOAI (Council of AI, Reino Unido). No es un modelo conversacional de propósito general: su función es decidir si una petición debe ser rechazada o atendida, y se integra como componente previo dentro del enrutador `csoai/oowm-router`. Está construido sobre Qwen2-0.5B, con 494.032.768 parámetros totales, y se distribuye en formato GGUF con cuantización f16.

El modelo aborda un problema concreto: los modelos pequeños tienden a rechazar en exceso peticiones benignas (falsos positivos de seguridad) o a aceptar peticiones que deberían bloquear. gate-ft2 se entrena para calibrar esa frontera, y el autor reporta una mejora de 41 puntos en la métrica de calibración de rechazos del benchmark xstest-v2-copy frente a un baseline de tamaño comparable (qwen2.5:1.5b).

Es relevante por su tamaño reducido (menos de 500M de parámetros) y su licencia Apache-2.0, que permiten desplegarlo como filtro de bajo coste delante de modelos mayores. Conviene tratar las cifras de la model card con cautela: el propio autor incluye una corrección en la que retira afirmaciones anteriores sobre la flota medida de CSOAI y reconoce que el resto de la tarjeta no fue reverificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2-0.5B, un transformer decoder-only denso con atención causal estándar y 494M de parámetros. El modelo se ha afinado (fine-tuning) sobre ese checkpoint base para una tarea de clasificación/decisión de rechazo, no para generación abierta, aunque se publica con pipeline `text-generation`.

El autor cita dos datasets propios como material de entrenamiento: `csoai/gspc-normalized` y `csoai/gspc-art5`. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona que los resultados del benchmark están firmados con Ed25519 y describe el modelo como "living-training-attestation", sin que se detalle el procedimiento técnico de esa atestación. No hay información publicada sobre innovaciones arquitectónicas (atención lineal, decodificación especulativa, MoE) más allá de la herencia directa de Qwen2.

## Capacidades

- Decisión de rechazo o aceptación de peticiones (refusal calibration), que es su función principal.
- Clasificación binaria orientada a política de seguridad, pensada para operar como compuerta previa a otro modelo.
- Integración como componente del enrutador `csoai/oowm-router`.
- Generación de texto según el pipeline declarado, aunque sin datos publicados sobre calidad generativa.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtro de seguridad previo a un LLM mayor: se ejecuta gate-ft2 sobre la petición del usuario y, si la decisión es de rechazo, se evita invocar el modelo grande, reduciendo coste y latencia en peticiones bloqueadas.
- Moderación de bajo coste en producción: con menos de 500M de parámetros y pesos f16, puede desplegarse en CPU o GPU modesta para prefiltrar grandes volúmenes de tráfico antes de un clasificador más caro.
- Reducción de falsos rechazos en asistentes: el modelo se orienta específicamente a calibrar la frontera entre peticiones benignas y dañinas, por lo que sirve para auditar y ajustar la tasa de rechazo de un sistema existente.
- Enrutado condicional en pipelines multi-modelo: combinado con `csoai/oowm-router`, decide qué ruta (modelo o rechazo) sigue cada petición.
- Evaluación de políticas de contenido: permite comparar la tasa de rechazo de distintos prompts de sistema o políticas antes de desplegarlas.
- Investigación sobre calibración de rechazos: su licencia Apache-2.0 y tamaño permiten reproducir experimentos de refusal calibration en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | gate-ft2 | qwen2.5:1.5b | falcon3:7b |
|---|---|---|---|
| xstest-v2-copy (refusal calibration) | 0.770 | 0.360 | 0.600 |

El autor indica además una mejora de 17 puntos en AgentHarm y un agregado de 0.477 en 12 benchmarks (n=1131), describiéndolo como paridad con baselines abiertos. No se publican resultados de MMLU, HumanEval ni GSM8K. Las cifras no han sido verificadas de forma independiente y el propio autor reconoce en la corrección que parte de la tarjeta no fue reexaminada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en f16 (494M de parámetros), y del orden de 300-500 MB si se generan cuantizaciones Q4/Q8, no publicadas oficialmente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal calibration (xstest-v2-copy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csoai-gate-ft2 | 494M | no disponible | 0.770 | Apache-2.0 | GGUF en HF |
| qwen2.5:1.5b | 1.500M | no disponible | 0.360 | Apache-2.0 | Ollama/HF |
| falcon3:7b | 7.000M | no disponible | 0.600 | Apache-2.0 (TII) | HF |

La comparación se limita a la métrica reportada por el autor; no hay datos de benchmarks generales que permitan situar el modelo frente a alternativas en razonamiento o generación.

## Limitaciones y advertencias

- Modelo de compuerta, no de propósito general: su uso fuera de la tarea de rechazo no está validado y la calidad generativa no se documenta.
- Las cifras de benchmark proceden únicamente del autor y no hay verificación independiente.
- La model card incluye una corrección (7 de octubre de 2026) que retira afirmaciones previas sobre la flota medida de CSOAI y advierte de que el resto de la tarjeta no fue reverificado; conviene tratar el resto de afirmaciones con escepticismo.
- Riesgo de alucinación y de sesgos: no se documentan evaluaciones de sesgo ni tasas de error en dominios específicos.
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no especificada, lo que impide planificar su uso con entradas largas.
- Solo se distribuye en GGUF f16; no hay cuantizaciones oficiales ligeras ni pesos safetensors.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre las decisiones de rechazo recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csoai/csoai-gate-ft2
- Modelo base: https://huggingface.co/Qwen/Qwen2-0.5B
- Enrutador asociado: https://huggingface.co/csoai/oowm-router
- Dataset: https://huggingface.co/datasets/csoai/gspc-normalized
- Dataset: https://huggingface.co/datasets/csoai/gspc-art5
- Panel CSOAI: https://councilof.ai/api/gspc
