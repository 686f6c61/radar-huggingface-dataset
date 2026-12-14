# eteitelbaum/satp-conflibert-action-type

## Resumen

El modelo `satp-conflibert-action-type` es un clasificador de texto en inglés especializado en la codificación de eventos de conflicto, concretamente en la identificación del tipo de acción violenta registrada en incidentes del conflicto maoísta en la India. Lo desarrolla Emmanuel Teitelbaum (George Washington University) y se construye mediante fine-tuning del modelo base ConfliBERT (`snowood1/ConfliBERT-scr-cased`), un BERT especializado en texto político. La tarea es multi-etiqueta: dado un resumen de incidente, predice qué acciones ocurrieron entre un conjunto cerrado (asalto armado, detención, atentado, sabotaje de infraestructura, rendición, incautación y secuestro).

El modelo es relevante como pieza de infraestructura para la investigación cuantitativa en ciencias políticas y estudios de conflicto: automatiza la codificación de eventos que tradicionalmente se realiza a mano, reduciendo coste y tiempo en proyectos de monitorización de violencia política. Forma parte del proyecto Maoist Conflict Monitor y se entrena sobre resúmenes codificados manualmente del South Asia Terrorism Portal (SATP).

Se trata de un modelo BERT base (109 millones de parámetros, arquitectura transformer encoder-only) con contexto de 512 tokens, entrenado durante 2 épocas con semilla 42. Su ámbito es deliberadamente estrecho: una sola insurgencia, una sola fuente y un solo idioma, lo que condiciona tanto su utilidad como sus límites.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base, cased) |
| Parámetros totales | 109.086.727 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multi-etiqueta |
| Modelo base | snowood1/ConfliBERT-scr-cased |
| Umbral de decisión | Probabilidad sigmoide >= 0,5 por etiqueta |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base con casing preservado, heredado de ConfliBERT, un checkpoint preentrenado sobre corpus de texto político. Sobre esa base se realiza un fine-tuning supervisado para clasificación multi-etiqueta con activación sigmoide independiente por etiqueta (no softmax), lo que permite que un mismo incidente active varias categorías simultáneamente. La longitud máxima de secuencia es de 512 tokens, coherente con el límite posicional de BERT.

El conjunto de entrenamiento procede de resúmenes de incidentes codificados a mano del SATP sobre la insurgencia maoísta india: 7.930 incidentes de entrenamiento, 1.005 de validación y 986 de test (el mismo conjunto de test que el artículo de referencia). El entrenamiento se realizó durante 2 épocas con semilla 42, seleccionando la mejor época por micro-F1 en validación. No se documenta en la información disponible el uso de RLHF, DPO ni aumentación de datos.

## Capacidades

- Clasificación multi-etiqueta de tipo de acción en resúmenes de incidentes de conflicto: asalto armado, detención, atentado, sabotaje de infraestructura, rendición, incautación y secuestro.
- Codificación de eventos de violencia política a partir de texto en inglés.
- Salida de probabilidades por etiqueta con umbral configurable (por defecto 0,5).
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Capacidad de procesar resúmenes de hasta 512 tokens.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.

## Casos de uso

- Codificación asistida de incidentes para investigación en ciencias políticas: el modelo preetiqueta resúmenes del SATP y un codificador humano revisa y corrige, reduciendo el esfuerzo manual en proyectos de bases de datos de conflicto.
- Monitorización de violencia política en la India: integrado en un pipeline que ingiere resúmenes de prensa o boletines y clasifica automáticamente el tipo de acción para alimentar paneles de seguimiento.
- Construcción de series temporales de eventos: al clasificar grandes volúmenes de incidentes de forma consistente, permite agregar recuentos por tipo de acción y estudiar tendencias del conflicto maoísta.
- Validación de codificaciones existentes: comparar las predicciones del modelo con codificaciones manuales previas para detectar discrepancias y revisar casos dudosos.
- Filtrado y triaje de corpus: descartar o priorizar documentos según el tipo de acción detectado antes de un análisis cualitativo más profundo.
- Réplica y extensión metodológica: servir como referencia reproducible (semilla 42, 2 épocas, longitud 512) para experimentos de codificación automática de eventos en otros conflictos o fuentes.

## Benchmarks y rendimiento

Resultados en el conjunto de test (986 incidentes), según la model card:

| Métrica | Este modelo | Artículo de referencia |
|---|---|---|
| Micro F1 | 0,941 | 0,942 |
| Macro F1 | 0,924 | No disponible |
| Subset accuracy | 0,885 | No disponible |

El modelo iguala prácticamente el resultado del artículo (diferencia de 0,001 en micro-F1). No se han publicado en la información disponible resultados por etiqueta ni comparaciones con otros modelos en benchmarks estándar (MMLU, GLUE, etc.), que además no aplicarían a esta tarea especializada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB de pesos; en FP16 alrededor de 0,22 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece margen de sobra. Para alto throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (pipeline nativo), Hugging Face Text Generation Inference no aplica (es clasificación); alternativas válidas son TorchServe, FastAPI + `transformers`, ONNX Runtime y `optimum`. No se documenta soporte GGUF/llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (BERT base, 512 tokens) se espera latencia de milisegundos por lote en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satp-conflibert-action-type | 109 M | 512 tokens | Clasificación multi-etiqueta de acciones de conflicto | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased (base) | 109 M | 512 tokens | Modelo de lenguaje político (preentrenamiento) | No disponible en la información | Hugging Face |
| BERT base cased (estándar) | 109 M | 512 tokens | Clasificación de texto genérica | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de otros clasificadores de eventos de conflicto directamente comparables con métricas publicadas. La comparación con ConfliBERT base y BERT estándar es estructural (misma arquitectura y tamaño), no de rendimiento en esta tarea concreta.

## Limitaciones y advertencias

- Entrenado únicamente con resúmenes en inglés del SATP sobre la insurgencia maoísta india: se espera una precisión notablemente inferior en otras fuentes, regiones o conflictos.
- Las categorías raras son las menos fiables; el macro-F1 (0,924) es inferior al micro-F1 (0,941), lo que indica peor rendimiento en etiquetas poco representadas.
- Las predicciones están pensadas para asistir a codificadores humanos, no para sustituirlos; no debe usarse como fuente única de verdad en producción.
- Riesgo de alucinación de etiquetas: al ser un clasificador multi-etiqueta con umbral fijo, puede activar categorías espurias en textos ambiguos o fuera de dominio.
- Sesgos potenciales derivados de la fuente (SATP) y de la codificación manual original, no documentados cuantitativamente en la model card.
- Licencia GPL-3.0, heredada del modelo base: impone obligaciones de copyleft que pueden condicionar su uso en productos propietarios o servicios comerciales cerrados; conviene revisar la compatibilidad antes de integrarlo.
- Ventana de contexto limitada a 512 tokens: resúmenes más largos deben truncarse o dividirse, con posible pérdida de información.
- Solo inglés: no soporta otros idiomas.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-conflibert-action-type
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Repositorio del proyecto Maoist Conflict Monitor: https://github.com/eteitelbaum/maoist-conflict-monitor
- Código de entrenamiento: https://github.com/eteitelbaum/code-satp/blob/production-models/models/classification-models/train_production.py
- Repositorio de código y datos del artículo: https://github.com/eteitelbaum/code-satp
