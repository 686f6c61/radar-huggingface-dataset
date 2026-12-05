# gary23w/crivo-sentinel-v1

## Resumen

Crivo-sentinel-v1 es un modelo de decisión de tipo encoder, con 68 millones de parámetros, desarrollado por gary23w como componente del sistema de seguridad Sentinels. No es un modelo generativo al uso: recibe el estado de un programa congelado por un centinela y emite una clasificación tipada entre tres acciones posibles (stop, release, hold), además de una segunda opinión (investigate, stop, release). Su función es automatizar la respuesta ante incidentes de seguridad en máquinas protegidas por Sentinels sin depender de servicios externos.

El modelo parte del encoder Apache-2.0 cross-encoder/ettin-reranker-68m-v1 y se entrena desde cero, con la metodología de Crivo decision encoders, sobre 2.854 casos redactados exactamente como los envía el servicio Sentinel. Se distribuye en formato ONNX para ejecución en CPU, lo que permite desplegarlo en el propio equipo sin cuenta, clave de API ni salida de datos. El repositorio ocupa 0,5 GB y los pesos pesan 274 MB.

Su relevancia actual reside en la combinación de bajo coste computacional (inferencia en CPU a 122 ms de mediana por petición), alta precisión en la tarea específica (exactitud de 0,995 en test y en casos no vistos) y un diseño de decisión conservador que minimiza falsos negativos: en la evaluación no se detuvo erróneamente ningún caso. Está pensado como pieza de un pipeline de seguridad, no como asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT), decisión tipada |
| Parámetros totales | 68 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (exportación ONNX; pesos safetensors y ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder de decisión tipada construido sobre el encoder Apache-2.0 cross-encoder/ettin-reranker-68m-v1. La forma de plantear la pregunta y puntuar la respuesta sigue el código de Crivo decision encoders (Apache-2.0). El token de respuesta y el scorer se entrenaron desde cero sobre 2.854 casos, redactados exactamente como los envía el servicio Sentinel, con el objetivo de clasificar cada caso en una de las acciones permitidas y devolver una distribución de probabilidad sobre ellas.

El entrenamiento se realizó con los scripts incluidos en el propio repositorio (cases.mjs para generar las filas, train.py para el entrenamiento, measure.py para la evaluación y export.py para generar el ONNX verificando paridad con PyTorch). La evaluación separa un conjunto de test de 548 casos y un conjunto "unseen" de 734 casos en el que se excluyeron de entrenamiento el 15% de las combinaciones de señales, para medir el comportamiento ante casos con una forma no vista durante el aprendizaje. No se documenta en la información disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Clasificación de decisiones de seguridad: emite stop, release o hold para un programa congelado por un centinela.
- Segunda opinión: para cualquier caso reportado, emite investigate, stop o release.
- Salida probabilística calibrada: devuelve una probabilidad por cada respuesta permitida (error de calibración ECE de 0,004 en test y 0,006 en unseen).
- Ejecución local en CPU sin dependencias externas, mediante ONNX Runtime.
- Servicio HTTP propio (serve.py) con endpoint GET /health y POST con cuerpo {"state": ..., "questions": {...}}.
- Integración con el servicio Sentinels mediante configuración (AI_PROVIDER=decision, AI_MODEL=crivo-sentinel-v1, MODEL_DIR).
- Dependencia de las frases de evidencia que escribe el centinela para cada señal; sin ellas la exactitud de decisión baja a 0,88.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un clasificador de decisión acotado.

## Casos de uso

- Respuesta automática ante programas congelados: el servicio Sentinel consulta al modelo qué hacer con un proceso bloqueado; el modelo devuelve stop, release o hold con probabilidad, y la regla del servicio actúa solo con confianza igual o superior a 0,85.
- Triaje de incidentes de seguridad en flotas de equipos: cada centinela reporta casos y el modelo emite una segunda opinión (investigate, stop o release) que ayuda a priorizar la intervención del operador.
- Despliegue en entornos sin conectividad ni claves de API: al ejecutarse en CPU y en proceso local, encaja en máquinas aisladas donde no se permite enviar telemetría a la nube.
- Automatización de políticas de contención: con DECISION_RELEASE=high-confidence, el modelo permite liberar programas solo cuando la confianza es alta, reduciendo intervención manual en casos claros.
- Integración en pipelines de seguridad existentes: el servicio HTTP con serve.py permite que otros componentes consulten al modelo por HTTPS con AI_BASE_URL.
- Evaluación y auditoría de reglas de seguridad: los scripts de entrenamiento y medición permiten reproducir el modelo y comparar el comportamiento de distintas configuraciones de umbral (AI_HIGH_CONFIDENCE, DECISION_FALLBACK).
- Prototipado de clasificadores de decisión tipada: la metodología Crivo y los scripts de exportación sirven de base para adaptar el enfoque a otros dominios de decisión con pocos datos etiquetados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 548 casos de test y 734 casos "unseen":

| Métrica | Test | Unseen |
|---|---|---|
| Decide: exactitud | 0,995 | 0,995 |
| Decide: macro-F1 | 0,981 | 0,969 |
| Casos que debían detenerse y se detuvieron (regla del servicio) | 155 de 155 | 176 de 177 (uno retenido) |
| Casos que debían liberarse y se liberaron | 34 de 34 | 38 de 39 (uno retenido) |
| Casos que debían retenerse y se retuvieron | 10 de 10 | 5 de 5 |
| Detenciones erróneas | 0 | 0 |
| Segunda opinión: exactitud | 0,994 | 0,895 |
| Error de calibración (ECE), decide | 0,004 | 0,006 |

Latencia y throughput:

| Entorno | Una petición, mediana | p95 | Por lotes de 16 (preguntas/s) |
|---|---|---|---|
| GPU de escritorio | 17,7 ms | 19,6 ms | 273 |
| CPU, 8 hilos | 122 ms | 189 ms | 9 |

Comparativa interna del autor: antes del entrenamiento, el mismo encoder con pesos Crivo-68M respondía "stop" a todos los casos con baja confianza; bajo la regla del servicio habría retenido 150 de las 155 amenazas en lugar de detenerlas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; los pesos son de 274 MB y la ejecución de referencia es en CPU.
- GPU recomendadas: cualquier GPU de escritorio sirve para la variante acelerada (el autor reporta 17,7 ms de mediana); no se especifica modelo concreto.
- Cabe en GPU de consumo: sí, por tamaño (274 MB de pesos); también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (model.onnx), servidor propio serve.py, integración directa en el servicio Sentinels; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122 ms de mediana en CPU con 8 hilos (p95 de 189 ms) y 9 preguntas por segundo en lotes de 16; 17,7 ms de mediana en GPU de escritorio (p95 de 19,6 ms) y 273 preguntas por segundo en lotes de 16.
- El servicio concede al modelo 8 segundos; superado ese plazo, DECISION_FALLBACK decide entre kill (por defecto) o hold.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación interna disponible es con el mismo encoder antes del entrenamiento (pesos Crivo-68M), que respondía "stop" a todos los casos con baja confianza y habría retenido 150 de 155 amenazas bajo la regla del servicio.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crivo-sentinel-v1 | 68 M | no disponible | Decisión de seguridad tipada | MIT | Hugging Face, ONNX |
| cross-encoder/ettin-reranker-68m-v1 (base) | 68 M | no disponible | Reranking | Apache-2.0 | Hugging Face |
| Crivo-68M (pesos previos) | 68 M | no disponible | Decisión (sin entrenar para esta tarea) | no disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Modelo especializado y acotado: solo emite decisiones de seguridad (stop, release, hold e investigate, stop, release); no genera texto, no razona de forma abierta ni soporta tool calling.
- Dependencia de las frases de evidencia del centinela: sin ellas la exactitud de decisión cae a 0,88 (27 de 155 detenciones pasan a retención); el centinela siempre las envía, pero cualquier uso fuera de ese pipeline debe replicar el formato exacto.
- Solo inglés: la model card declara únicamente el idioma en; no se documenta soporte multilingüe.
- Entrenado sobre 2.854 casos sintéticos generados con el propio código del servicio; el rendimiento en distribuciones de casos muy distintas a las de Sentinels no está caracterizado.
- La segunda opinión baja a 0,895 de exactitud en casos unseen, frente a 0,994 en test; es la métrica más frágil ante casos con forma no vista.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea; el diseño mitiga el impacto con umbral de confianza de 0,85 y retención por defecto de los casos dudosos.
- Restricciones de licencia: MIT, permite uso comercial; el modelo base es Apache-2.0 y el código Crivo es Apache-2.0, por lo que deben respetarse sus avisos de atribución.
- En producción, el servicio impone un tiempo máximo de 8 segundos por consulta y una política de fallback (kill por defecto) que debe revisarse según el contexto de seguridad.
- No se documentan sesgos demográficos ni sociales; el dominio de aplicación es técnico y no trata datos personales directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gary23w/crivo-sentinel-v1
- Repositorio Sentinels: https://github.com/gary23w/sentinels
- Crivo decision encoders: https://github.com/tardellirs/crivo-decision-encoders
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
