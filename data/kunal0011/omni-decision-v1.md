# kunal0011/omni-decision-v1

## Resumen

OmniDecision v1 es un modelo encoder no autorregresivo de tipo "System 1" desarrollado por el usuario kunal0011. Se construye sobre el backbone `answerdotai/ModernBERT-large` (1024 dimensiones ocultas, contexto de hasta 8192 tokens) y añade una cabeza de decisión con cross-attention de estado compartido, calibración post-hoc por escalado de temperatura en cubos y predicción conformal dividida (LAC). Con aproximadamente 427 millones de parámetros, su propósito no es generar texto, sino evaluar decisiones tipadas y calibradas a partir de un estado de aplicación y una o varias preguntas.

El modelo resuelve un problema concreto en sistemas de agentes y enrutamiento: en lugar de encadenar llamadas generativas para clasificar, enrutar o puntuar, codifica el estado de la aplicación una sola vez y evalúa de 1 a N preguntas de decisión simultáneamente en un único forward pass. Devuelve probabilidades calibradas, decisiones discretas, conjuntos de predicción conformal y señales automáticas de abstención para revisión humana. Los primitivos tipados soportados son booleano, elección/routing con entre 2 y más de 150 opciones dinámicas, puntuación ordinal y multi-etiqueta.

Es relevante ahora porque incluye un paquete ONNX Runtime con tres grafos sin duplicación del backbone (`fp32`, `fp16` e `int8` experimental), alcanza 13,26 ms de latencia p50 en GPU en FP16 y una paridad numérica de 2,67e-5 frente a PyTorch en FP32. Además, la calibración reduce el ECE micro de 0,0330 sin calibrar a 0,0105 con los 15 bins, lo que lo hace adecuado para procesos donde la probabilidad alimenta reglas de abstención automática.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder no autorregresivo basado en ModernBERT-large con cabeza de decisión de cross-attention (2 bloques Pre-Norm: CrossMHA, SelfMHA, FFN GELU) |
| Parámetros totales | 426.560.646 (aproximadamente 427 millones); la cabeza de decisión aporta unos 25 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens (backbone ModernBERT-large) |
| Tipos de cuantización | FP32, FP16 e INT8 dinámico experimental (QInt8 post-entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (grafos separados fp32/fp16/int8) y configuración Transformers con código personalizado |

## Arquitectura y entrenamiento

El backbone es `answerdotai/ModernBERT-large`, con `hidden_size = 1024` y hasta 8192 tokens de contexto. Sobre él se sitúan tres componentes: un codificador de opciones compartido con plantillas protegidas "option-first" y un `OptionAttentionPooler` de consultas aprendidas; una cabeza de decisión de dos bloques Pre-Norm que combina CrossMHA de opciones hacia estado, SelfMHA entre opciones y una FFN GELU, con embeddings de tipo y de orden; y un módulo de calibración y abstención basado en reglas de puntuación propias (KL, Brier y Ranked Probability Score), escalado de temperatura post-hoc por cubos y conjuntos conformales divididos. La evaluación de varias preguntas comparte el estado codificado, de modo que el coste marginal de añadir una pregunta es bajo.

El modelo soporta cuatro primitivos tipados: `boolean` (alias `noul`), `choice`/`routing` con 2 a más de 150 opciones dinámicas, `score` ordinal en rango 0 a C-1 con devolución de valor esperado, y `multi_label`. La cuantización INT8 está disponible como opción experimental, pero su cuantización dinámica sin QAT introduce una desviación de ECE de 0,076 y una concordancia top-1 de 0,776 frente a FP32 en las capas de atención de ModernBERT, por lo que el autor recomienda FP16 o FP32 cuando las probabilidades calibradas controlan la abstención.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO ni otros detalles del procedimiento de ajuste aparte de las métricas de calibración y del conjunto de evaluación held-out.

## Capacidades

- Clasificación de texto y decisión tipada sobre estado de aplicación (texto plano o JSON estructurado).
- Evaluación simultánea de múltiples preguntas de decisión en un único forward pass con embeddings de opciones en caché.
- Preguntas booleanas con salida de probabilidad calibrada y umbral de abstención.
- Routing o elección entre 2 y más de 150 opciones dinámicas definidas por criterios en tiempo de inferencia.
- Puntuación ordinal 0..C-1 con criterios descritos y devolución de valor esperado.
- Clasificación multi-etiqueta con 3.964 registros de evaluación dedicados.
- Calibración post-hoc por cubos de temperatura y conjuntos de predicción conformal con parámetro alpha configurable.
- Señales de abstención y enrutamiento selectivo a revisión humana.
- Aceleración mediante ONNX Runtime en CPU y GPU, con paridad numérica de 2,67e-5 frente a PyTorch en FP32.
- No hay capacidad de generación de texto, razonamiento generativo libre, visión, audio ni tool calling; el modelo es exclusivamente un encodificador de decisión.
- Soporte multilingüe no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el asunto y el cuerpo del ticket como estado y responde simultáneamente a preguntas booleanas de escalado, a un routing entre equipos (facturación, técnico, seguridad) y a una severidad ordinal; la calibración y la abstención permiten enviar a revisión humana los casos con confianza baja.
- Gate de verificación y seguridad en agentes: con AUROC booleano de 0,9594 en BoolQ, HaluEval y Aegis Safety, puede actuar como filtro previo que decide si una salida de un LLM generativo debe verificarse o bloquearse antes de ejecutarse.
- Triage automático de alto volumen: con precisión selectiva de 0,9100 al 80 % de cobertura, encaja en pipelines donde se automatiza una mayoría de casos y se derivan los restantes a un humano sin revisar manualmente todo el flujo.
- Puntuación de calidad ordinal en datos de anotación: con MAE de 0,6758 en la escala 0-4 de HelpSteer2, sirve para rubricar respuestas o resúmenes con un valor esperado continuo que ordena candidatos antes de un filtro humano.
- Enrutamiento multi-etiqueta de contenido: el primitivo `multi_label` permite asignar varias categorías a un mismo estado, útil en moderación o etiquetado de documentos donde varias etiquetas pueden coexistir.
- Servicio de decisión de baja latencia en GPU: con 13,26 ms p50 en ONNX FP16 para un estado de 256 tokens, se puede desplegar tras una API FastAPI para decisiones síncronas en línea en lugar de depender de una llamada generativa.
- Evaluación por lotes en CPU con paridad exacta: el grafo ONNX FP32 tarda aproximadamente 47 ms para tres preguntas simultáneas en CPU con opciones en caché, adecuado para procesos offline que requieren reproducibilidad numérica frente a PyTorch.
- Clasificación estructurada a partir de JSON de aplicación: al aceptar estado estructurado, puede evaluar objetos de negocio (facturas, incidencias, perfiles) sin serializar todo el contexto a texto libre.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---:|---|
| AUROC booleano (BoolQ, HaluEval, Aegis Safety) | 0,9594 | Evaluado en 11 datasets de etiqueta única (23.156 registros held-out) |
| Precisión selectiva con 50 % de cobertura | 0,9779 | Enrutamiento automático por conformal o umbral |
| Precisión selectiva con 80 % de cobertura | 0,9100 | Triage automatizado de alta cobertura |
| Precisión macro global (11 datasets) | 0,8356 | Precisión micro 0,8346; F1 macro 0,7991 |
| Precisión en decisiones tipadas held-out | 0,7754 | Benchmark de decisión estructurada multi-tipo |
| MAE ordinal en HelpSteer2 (escala 0-4) | 0,6758 | Regresión de rúbrica ordinal por valor esperado |
| ECE micro calibrado (15 bins) | 0,0105 | Frente a 0,0330 sin calibrar (3,1× menor error) |
| ECE macro calibrado (15 bins) | 0,0436 | Frente a 0,0554 sin calibrar; NLL macro 0,4296 |
| Latencia ONNX FP16 en GPU (p50) | 13,26 ms | Estado de 256 tokens con embeddings de opciones en caché |
| Paridad numérica ONNX FP32 | 2,67e-5 | Diferencia máxima absoluta de logits frente a PyTorch FP32 |
| Deriva de calibración en INT8 dinámico | 0,076 ECE | Concordancia top-1 de 0,776 frente a FP32; experimental y sin QAT |

Los resultados se han obtenido sobre 11 datasets de etiqueta única con 23.156 registros held-out y 3.964 registros multi-etiqueta. No se han publicado comparativas con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,7 GB solo para pesos (426,6 millones de parámetros), más overhead de activaciones y memoria de contexto; en FP16 el peso ronda 0,85 GB.
- En INT8 experimental, el peso ocuparía del orden de 0,43 GB, pero el autor desaconseja su uso cuando las probabilidades calibradas alimentan la abstención por la deriva de ECE de 0,076.
- GPU recomendadas: por tamaño, el modelo cabe en tarjetas consumer como RTX 4090, RTX 3090 o incluso RTX 4080; en servidor, A100, H100 o L40S son opciones sobredimensionadas pero válidas para lotes grandes y baja latencia.
- Cabe en GPU consumer, y en CPU es viable con el grafo ONNX FP32 (unos 47 ms para tres preguntas simultáneas con opciones en caché).
- Opciones de despliegue: ONNX Runtime mediante el motor `OnnxDecisionEngine` del paquete `omni-decision` (grafos fp32, fp16 e int8), la API FastAPI del repositorio del autor y el cargador estándar de Transformers con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no es generativo y no encaja en esos runtimes.
- Latencia: 13,26 ms p50 en ONNX FP16 en GPU para un estado de 256 tokens; el throughput con lotes grandes no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| kunal0011/omni-decision-v1 | 426,5 M | 8192 tokens | Decisión tipada calibrada (booleano, routing, ordinal, multi-etiqueta) | Apache 2.0 | ONNX fp32/fp16/int8; evaluación con 23.156 registros held-out |
| answerdotai/ModernBERT-large | 395 M aproximadamente | 8192 tokens | Backbone de encodificado de texto | Apache 2.0 | Backbone sobre el que se construye OmniDecision; no incluye cabeza de decisión ni calibración |
| No disponible | - | - | - | - | No se han identificado en la información proporcionada otros modelos comparables de decisión calibrada sobre ModernBERT |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo específicos en la información proporcionada. Al estar entrenado sobre datasets como BoolQ, HaluEval, Aegis Safety y HelpSteer2, hereda los sesgos de esas fuentes, que no se detallan.
- Riesgo de alucinación: el modelo no genera texto, por lo que el riesgo se manifiesta como falsos positivos o negativos en las decisiones y como exceso de confianza si no se usa la calibración ni la abstención. La precisión en decisiones tipadas held-out es 0,7754, lo que implica un margen de error apreciable en estructuras complejas.
- Limitaciones de contexto e idioma: el contexto máximo es de 8192 tokens y el soporte de idiomas no está documentado; no hay evidencia de rendimiento fuera del inglés en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución, pero requiere mantener avisos de licencia. El modelo se carga con `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Cuantización INT8 experimental: introduce 0,076 de ECE y reduce la concordancia top-1 a 0,776, por lo que no debe usarse en flujos automatizados basados en umbrales calibrados.
- El repositorio ocupa 5,4 GB, muy por encima del peso del modelo en FP32, por las variantes ONNX; conviene descargar solo los ficheros necesarios con `snapshot_download` filtrado.
- Advertencia de madurez: 18 descargas, 0 likes y creación el 27 de diciembre de 2026; el modelo es reciente y no tiene validación independiente.
- La cabeza de decisión depende de plantillas y configuraciones de opciones: cambios en los criterios de las opciones pueden alterar la calibración y requerir recalibración con `calibration.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kunal0011/omni-decision-v1
- Repositorio de código y runtime FastAPI: https://github.com/kunal0011/omni-decision
- Artículo técnico (PDF): https://huggingface.co/kunal0011/omni-decision-v1/blob/main/paper/omni_decision_v1.pdf
- Artículo técnico (LaTeX): https://huggingface.co/kunal0011/omni-decision-v1/blob/main/paper/omni_decision_v1.tex
- Fichero de calibración: https://huggingface.co/kunal0011/omni-decision-v1/blob/main/calibration.json
- Backbone: https://huggingface.co/answerdotai/ModernBERT-large
