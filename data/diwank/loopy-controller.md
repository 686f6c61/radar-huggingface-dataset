# diwank/loopy-controller

## Resumen

Loopy Controller es un modelo de control corporal conversacional para robótica, publicado por diwank bajo el identificador `diwank/loopy-controller`. Se trata de un checkpoint especializado que se apoya en el modelo base `google/gemma-4-E4B-it` (cuantizado) y que forma parte del proyecto Loopy, un compañero robótico de código abierto orientado al robot Reachy Mini. El modelo consume entradas de cámara, audio, instrucciones y pose medida para proponer movimientos al software de la aplicación.

El repositorio integra 68 componentes de control (denominados "v62 controller"), un director de habla ("Stage C speech director") y una cabeza de imitación ("mirroring head") que predice oportunidades de respuesta ante inclinaciones o inclinaciones laterales observadas. El modelo no genera texto libre: su función es traducir percepción multimodal en propuestas de movimiento y reacciones gestuales coordinadas con el habla.

Es relevante porque muestra un patrón emergente de modelos de IA especializados en control robótico de bajo nivel, empaquetados junto al modelo de lenguaje base y con artefactos en formatos heterogéneos (joblib, ONNX, safetensors). El tamaño del repositorio es de 1,1 GB y la licencia es "other", con trabajo original bajo Apache-2.0 y componentes de terceros con sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint especializado sobre google/gemma-4-E4B-it; incluye componentes de control, director de habla y cabeza de imitación) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base figura como cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | other (trabajo original Apache-2.0; componentes de terceros con sus propios términos) |
| Formato de pesos | joblib, ONNX, safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint. Se sabe que se construye sobre `google/gemma-4-E4B-it` en versión cuantizada y que el paquete incluye 68 componentes de control (v62 controller), un director de habla que reutiliza características del modelo corporal para separar al hablante citado de la reacción de Loopy, y una cabeza de imitación que predice oportunidades de respuesta ante inclinaciones observadas. También se incluye un detector de activación por voz ("Hey Loopy wake detector") y componentes de escucha basados en `emotion2vec_plus_base.onnx` de Ziyang Ma y el equipo emotion2vec, convertido por PenxPen, bajo licencia FunASR.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona una evaluación sobre 88 finales guionizados: con el director se alcanzaron 75 familias de gestos finales coincidentes con el objetivo frente a 29 sin él, y ambos obtuvieron 34 de 59 en material más largo. Los autores advierten explícitamente de que las puntuaciones de panel no miden preferencia humana.

## Capacidades

- Control corporal conversacional: propone movimientos al software de la aplicación a partir de cámara, audio, instrucciones y pose medida.
- Dirección de habla: separa al hablante citado de la reacción gestual de Loopy reutilizando características del modelo corporal.
- Imitación y respuesta a inclinaciones: predice oportunidades de responder a una inclinación o inclinación lateral observada.
- Detección de activación por voz ("Hey Loopy").
- Procesamiento de emociones mediante `emotion2vec_plus_base.onnx`.
- Integración con el robot Reachy Mini a través del proyecto Loopy.
- No se dispone de información sobre tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Compañero robótico de escritorio: el modelo traduce entradas de cámara, audio e instrucciones en gestos y movimientos coordinados con el habla, adecuado para robots sociales de sobremesa como Reachy Mini.
- Dirección de habla en conversaciones con citas: el director separa al hablante citado de la reacción de Loopy, útil en escenarios donde el robot reproduce o parafrasea lo dicho por un usuario.
- Respuesta gestual a lenguaje corporal: la cabeza de imitación detecta inclinaciones o inclinaciones laterales del usuario y propone una reacción, aplicable en atención en recepción o demostraciones interactivas.
- Activación por voz en entornos domésticos: el detector "Hey Loopy" permite iniciar interacción sin pulsar botones, adecuado para instalaciones donde el robot debe permanecer en espera.
- Investigación en robótica social: el paquete de 68 componentes y las evaluaciones sobre finales guionizados sirven como banco de pruebas para estudiar coordinación gesto-habla.
- Prototipado en simulador: la model card recomienda probar en el simulador antes de habilitar el robot físico, lo que encaja en flujos de desarrollo con validación previa.
- Análisis emocional en interacción: el componente emotion2vec permite estimar emoción en el audio del usuario para modular la respuesta del robot.

## Benchmarks y rendimiento

| Evaluación | Con director | Sin director |
|---|---|---|
| Finales guionizados (88 casos), familias de gestos finales coincidentes | 75 | 29 |
| Material más largo (puntuación sobre 59) | 34 | 34 |

Los autores indican que las puntuaciones de panel no miden preferencia humana. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, pero el modelo base `google/gemma-4-E4B-it` debe descargarse por separado según la revisión indicada en `v62/checkpoint/backbone.json`, por lo que el requisito real depende de ese backbone.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto Loopy se descarga mediante `loopy models download` desde el repositorio `creatorrr/loopy-oss`; el modelo base se obtiene por separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (control corporal robótico conversacional sobre un LLM base).

## Limitaciones y advertencias

- La model card advierte de que las puntuaciones de panel no miden preferencia humana; no deben interpretarse como calidad percibida.
- Se recomienda probar en el simulador antes de habilitar el robot físico.
- Los artefactos serializados de Torch y joblib deben cargarse únicamente desde una revisión de confianza y fijada (pinned), por riesgo de ejecución de código.
- La licencia es "other": el trabajo original de Loopy es Apache-2.0, pero los componentes de terceros (incluido `emotion2vec_plus_base.onnx` bajo licencia FunASR) conservan sus propios términos; es necesario revisar `listener-credits.md` y `listener-licenses/FunASR-MODEL_LICENSE` antes de uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- La verificación de integridad requiere ejecutar `sha256sum -c SHA256SUMS` sobre una descarga completa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de validación comunitaria muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/diwank/loopy-controller
- Repositorio del proyecto Loopy: https://github.com/creatorrr/loopy-oss
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
