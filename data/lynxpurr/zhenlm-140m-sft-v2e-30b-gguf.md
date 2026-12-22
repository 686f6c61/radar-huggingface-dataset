# lynxpurr/ZhenLM-140M-SFT-v2e-30b-GGUF

## Resumen

ZhenLM-140M-SFT-v2e-30b-GGUF es la conversión a formato GGUF del modelo ZhenLM-140M-SFT-v2e-30b, un modelo decoder-only de 137,8 millones de parámetros desarrollado desde cero por el usuario lynxpurr. Está entrenado sobre un corpus de 30.000 millones de tokens (FineWeb-Edu, Cosmopedia v2 y SkyPile-150B, con proporción inglés:chino de 60:40) y posteriormente ajustado con 250 millones de tokens de SFT. El modelo tiene una ventana de contexto de 1.024 tokens y un vocabulario BPE de 32.000 tokens.

Su relevancia es fundamentalmente investigadora: se trata de un artefacto de aprendizaje entrenado íntegramente en una única GPU de 16 GB (6,8 días de preentrenamiento), lo que lo convierte en un caso de estudio sobre modelos pequeños bilingües chino-inglés. El autor lo describe explícitamente como un artefacto de investigación y no como un modelo de producción. Esta versión GGUF facilita su ejecución local mediante llama.cpp y Ollama, con cuantizaciones Q8_0 (166 MiB) y F16 (311 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (from-scratch) |
| Parametros totales | 137.847.552 según model card; 162.423.552 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Q8_0 (166 MiB), F16 (311 MiB). Q4_K_M no es fiel para esta familia |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Modelo transformer decoder-only entrenado desde cero, con vocabulario BPE de 32.000 tokens y ventana de contexto de 1.024 tokens. El preentrenamiento consumió 30.000 millones de tokens procedentes de FineWeb-Edu, Cosmopedia v2 y SkyPile-150B, con una proporción inglés:chino de aproximadamente 60:40. El ajuste SFT utilizó 250 millones de tokens adicionales. Todo el entrenamiento se realizó en una única GPU de 16 GB, con 6,8 días dedicados al preentrenamiento.

La receta v2e se comparó con la variante de 3B-base v2e: pérdida de validación SFT de 1,4848 frente a 1,6065, repetición holdout rep-4 de 0,106 frente a 0,138 y traducción en→zh de 7/14 frente a 4/14. Sin embargo, la calibración empeoró (4/6 frente a 6/6): el modelo fabrica detalles de eventos futuros, como ciudades anfitrionas de los Juegos Olímpicos. Las salidas son más verbosas que en la versión anterior.

## Capacidades

- Generación de texto conversacional bilingüe chino-inglés.
- Traducción en→zh (7/14 en la evaluación del autor).
- Razonamiento matemático muy limitado (1/14 en la evaluación del autor).
- Capacidad de seguir instrucciones mediante SFT (250M tokens).
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de visión ni audio.
- Autodentificación poco fiable: en chino responde "minimind" y en inglés afirma ser "Qwen / Alibaba Cloud" (medido el 2026-12-18).

## Casos de uso

- Investigación sobre entrenamiento from-scratch de modelos pequeños: sirve como referencia reproducible de una receta completa (preentrenamiento + SFT) ejecutada en una sola GPU de 16 GB, útil para estudiar escalado y calibración en modelos de ~140M.
- Experimentos de destilación y ajuste fino: su tamaño reducido permite iterar rápidamente sobre técnicas de SFT, DPO o RLHF en hardware doméstico antes de escalar a modelos mayores.
- Evaluación de cuantización GGUF: la comparación entre Q8_0 y F16 (con la advertencia de que Q4_K_M degrada el comportamiento aprendido) lo convierte en un banco de pruebas para medir fidelidad de cuantización en modelos pequeños.
- Pruebas de pipelines de despliegue local con llama.cpp y Ollama: los Modelfiles incluidos permiten validar flujos de `ollama create` y `ollama run` con un modelo de 166 MiB, útil para integrar en CI o demos educativas.
- Estudio de sesgos y calibración en modelos bilingües: los fallos documentados (fabricación de detalles de eventos futuros, autodentificación errónea) lo convierten en un caso práctico para investigar alucinación y calibración en modelos pequeños.
- Docencia y demostraciones de LLM: su huella mínima (166 MiB en Q8_0) permite ejecutarlo en portátiles y Raspberry Pi para ilustrar conceptos de tokenización, contexto y cuantización sin depender de servicios en la nube.
- Generación de texto breve en chino e inglés en entornos con recursos muy limitados, siempre que no se requiera fiabilidad factual ni razonamiento matemático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente métricas internas de su evaluación:

| Metrica | ZhenLM-140M-SFT-v2e-30b | 3B-base v2e |
|---|---|---|
| Pérdida de validación SFT | 1,4848 | 1,6065 |
| Repetición holdout rep-4 | 0,106 | 0,138 |
| Traducción en→zh | 7/14 | 4/14 |
| Calibración | 4/6 | 6/6 |
| Matemáticas | 1/14 | no disponible |
| Fidelidad Q8_0 vs PyTorch greedy | 5/6 verbatim + 1 variante final | no disponible |
| Fidelidad F16 vs PyTorch greedy | 6/6 verbatim | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 200-250 MiB en Q8_0 y 350-400 MiB en F16, incluyendo overhead de contexto (1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama (Modelfiles incluidos para Q8_0 y F16), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (137M parámetros), se espera inferencia en tiempo real en CPU moderna, pero no hay mediciones publicadas.
- Advertencia: no usar Q4_K_M; el autor indica que pierde el comportamiento aprendido (matemáticas y traducción degradadas) y que no se construyó para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ZhenLM-140M-SFT-v2e-30b | 137,8M | 1.024 | zh, en | Apache-2.0 | From-scratch, entrenado en 1 GPU de 16 GB; calibración y matemáticas débiles |
| SmolLM2-135M | 135M | 8.192 | en (principalmente) | Apache-2.0 | Modelo pequeño de Hugging Face; contexto mucho mayor y benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32.768 | multilingüe | Apache-2.0 | Mayor tamaño y contexto; rendimiento muy superior en tareas estándar |
| MiniMind-2 (26M-108M) | variable | no disponible | zh, en | Apache-2.0 | Proyecto educativo chino de modelos from-scratch; el propio ZhenLM se autodentifica como "minimind" en chino |

La comparativa con SmolLM2-135M y Qwen2.5-0.5B se basa en datos públicos conocidos de esos modelos; no se dispone de una evaluación cruzada directa con ZhenLM en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente como artefacto de aprendizaje e investigación, no apto para producción.
- Calibración deficiente: fabrica detalles de eventos futuros (por ejemplo, ciudades anfitrionas de los Juegos Olímpicos), con 4/6 en la evaluación frente a 6/6 de la variante anterior.
- Razonamiento matemático prácticamente inexistente (1/14).
- Autodentificación errónea: responde "minimind" en chino y reclama ser "Qwen / Alibaba Cloud" en inglés. Dos rondas de reescritura de identidad fallaron sus puertas de calidad y no se desplegaron; dos intentos de corrección de calibración también fallaron (suma cero a 140M).
- Contexto muy corto (1.024 tokens), lo que limita conversaciones multi-turno y documentos largos.
- Salidas más verbosas que en la versión anterior.
- Q4_K_M no es fiel para esta familia; usar Q8_0 o F16.
- Riesgo de alucinación elevado por el tamaño reducido y la calibración deficiente.
- Licencia Apache-2.0 para los pesos, pero con atribuciones de datos upstream en el fichero NOTICE: Skywork Community License para SkyPile-150B y ODC-BY para FineWeb-Edu y Cosmopedia v2. Revisar esas condiciones antes de uso comercial.
- Discrepancia en el recuento de parámetros: 137.847.552 según la model card frente a 162.423.552 según los metadatos del Hub.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b-GGUF
- Modelo base: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b
- Informes de evaluación e intentos de corrección de identidad y calibración: mencionados en la model card como disponibles en GitHub del autor (enlace no incluido en la información proporcionada).
