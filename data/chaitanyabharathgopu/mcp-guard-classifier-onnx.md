# CHAITANYABHARATHGOPU/mcp-guard-classifier-onnx

## Resumen

mcp-guard-classifier-onnx es un clasificador de texto binario, de tipo TF-IDF más regresión logística, exportado a formato ONNX. Lo publica el usuario CHAITANYABHARATHGOPU como prototipo de investigación orientado a la seguridad del Model Context Protocol (MCP), el estándar que permite a modelos de lenguaje invocar herramientas externas. El modelo trata de distinguir cargas útiles (payloads) de invocación de herramientas MCP potencialmente maliciosas de las benignas, un problema relevante por el auge de agentes que ejecutan acciones en sistemas reales a través de MCP.

No es un modelo de lenguaje generativo ni una red neuronal profunda: es un pipeline clásico de procesamiento de lenguaje natural (vectorización TF-IDF seguida de un clasificador lineal) convertido a un grafo ONNX para inferencia ligera en CPU. El repositorio ocupa menos de 0,1 GB y está pensado para ejecutarse en entornos de recursos muy limitados, como confirma la propia model card (ARM64, 1 vCPU, sin GPU).

La relevancia es doble: por un lado, aborda una superficie de ataque emergente (el envenenamiento de herramientas MCP); por otro, el autor advierte explícitamente de que está entrenado con datos sintéticos y que las métricas perfectas que reporta demuestran la corrección del pipeline, no la capacidad de generalización en producción. Es, por tanto, una pieza de referencia metodológica más que un componente listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresión logística, exportada a ONNX (no es un transformer) |
| Parametros totales | no disponible (modelo lineal; el recuento depende del vocabulario TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificación a nivel de payload, sin ventana definida) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye ya en ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado con skl2onnx) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal clásico: un vectorizador TF-IDF transforma el texto del payload en una representación dispersa de n-gramas y, sobre esa representación, una regresión logística produce la etiqueta. El pipeline completo (vectorizador incluido) se exporta a un grafo ONNX mediante skl2onnx 1.20.0, de modo que la inferencia se ejecuta con ONNX Runtime 1.32.0 sobre CPUExecutionProvider, sin dependencia de scikit-learn en tiempo de ejecución. No hay capas de atención, ni fases de preentrenamiento, ni ajuste por RLHF o DPO.

El entrenamiento se realizó sobre el dataset CHAITANYABHARATHGOPU/mcp-tool-poisoning-eval, con 500 filas en total (columna payload como entrada y label como objetivo), divididas de forma estratificada en 400 filas de entrenamiento y 100 de test (random_state=42). Según la model card, los datos son sintéticos y generados por plantillas, lo que limita la validez externa de los resultados. Las versiones declaradas son scikit-learn 1.9.1, skl2onnx 1.20.0, onnxruntime 1.32.0 y huggingface_hub 2.6.0, sobre hardware OCI ARM64 (aarch64, 1 vCPU, 5,8 GiB de RAM, sin GPU).

## Capacidades

- Clasificación binaria de payloads de invocación de herramientas MCP (malicioso frente a benigno, según la etiqueta del dataset).
- Inferencia ligera en CPU mediante ONNX Runtime, apta para entornos ARM64 y contenedores de bajos recursos.
- Procesamiento a nivel de texto de payload individual; no mantiene estado entre peticiones.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling: es un clasificador, no un agente.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingües: no disponible (no se documenta el idioma de los datos sintéticos).
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Filtro previo en una puerta de enlace MCP: interceptar cada payload de invocación de herramienta antes de que llegue al servidor MCP y clasificarlo como sospechoso o benigno, usando el grafo ONNX en el mismo proceso del proxy sin dependencias pesadas.
- Prototipado de políticas de seguridad para agentes: servir como línea base rápida para comparar contra clasificadores más complejos (transformers pequeños) en la detección de envenenamiento de herramientas.
- Validación de pipelines de seguridad en CI: al ser un artefacto ONNX pequeño y determinista, permite pruebas de regresión automatizadas del flujo de clasificación en cada commit.
- Despliegue en dispositivos de borde o entornos ARM64: su consumo mínimo (1 vCPU, sin GPU) lo hace adecuado para gateways ligeros o funciones serverless que no pueden asumir el coste de un modelo neuronal.
- Educación y reproducción de investigación: sirve como ejemplo completo de exportación de un pipeline scikit-learn a ONNX y de evaluación con métricas macro en un problema de seguridad de agentes.
- Prefiltrado en cascada: descartar payloads claramente benignos antes de enviarlos a un clasificador más caro, reduciendo el coste computacional del sistema global.

## Benchmarks y rendimiento

Evaluación held-out (100 filas) con ONNX Runtime CPUExecutionProvider, según la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 1.0000 |
| Precision macro | 1.0000 |
| Recall macro | 1.0000 |
| F1 macro | 1.0000 |

Estos valores se obtuvieron sobre datos sintéticos generados por plantillas; el propio autor indica que demuestran la corrección del pipeline, no la generalización en el mundo real. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (inferencia en CPU; el repositorio ocupa menos de 0,1 GB).
- GPU recomendadas: no aplica; el modelo se validó sin GPU en ARM64 (1 vCPU, 5,8 GiB de RAM).
- Cabe en cualquier GPU de consumo, pero no la necesita; también en Raspberry Pi o instancias ARM64 mínimas.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), integrable en servicios Python, contenedores ligeros o funciones serverless.
- Latencia y throughput estimados: no disponibles de forma numérica; por la naturaleza lineal del modelo, la latencia esperada es de milisegundos o menos por payload en una sola CPU.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros clasificadores de seguridad MCP en la información proporcionada. Como referencia cualitativa, un transformer pequeño ajustado para clasificación ofrecería mayor capacidad de generalización pero requeriría GPU o más CPU y un artefacto de cientos de MB, frente al tamaño mínimo y la latencia de este modelo lineal.

| Criterio | mcp-guard-classifier-onnx | Transformer pequeño ajustado (referencia genérica) |
|---|---|---|
| Parametros | Lineal, dependiente del vocabulario | Cientos de millones |
| Contexto | No definido | Típicamente 512-8.192 tokens |
| Rendimiento | 1.0000 en test sintético | No disponible |
| Licencia | Apache 2.0 | Variable |
| Disponibilidad | Hugging Face, ONNX | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos por plantillas; la generalización a payloads reales no está validada.
- Las métricas perfectas en test no deben interpretarse como rendimiento en producción; probablemente reflejan solapamiento entre plantillas de entrenamiento y test.
- No se documentan sesgos, idiomas ni composición lingüística del dataset.
- Riesgo de falsos negativos ante técnicas de ofuscación o payloads fuera de las plantillas vistas.
- Licencia Apache 2.0 permite uso comercial, pero el estado de prototipo de investigación desaconseja su uso en producción sin validación adicional.
- No sustituye a un análisis de seguridad completo; debe combinarse con otras capas de defensa.
- No disponible información sobre calibración de probabilidades ni umbrales recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CHAITANYABHARATHGOPU/mcp-guard-classifier-onnx
- Dataset de evaluación: https://huggingface.co/datasets/CHAITANYABHARATHGOPU/mcp-tool-poisoning-eval
