# Amby123/sentinelai-qwen3.5-2b-lora

## Resumen

SentinelAI es un adaptador LoRA para el modelo base Qwen3.5-2B, publicado por el usuario Amby123, orientado a la clasificación estructurada de ventanas de logs de seguridad. El adaptador recibe entre 4 y 8 líneas numeradas de log y devuelve un objeto JSON con un veredicto (malicious, benign o insufficient_evidence), citas literales de evidencia y una justificación breve. Fue desarrollado para el Adaption Adaptive Intelligence Challenge 2026 y se distribuye como artefacto de investigación, no como producto de seguridad.

Su relevancia no reside en el rendimiento absoluto, sino en el resultado negativo que documenta: el ajuste fino mejora drásticamente el cumplimiento del formato JSON y el rendimiento sobre familias de ataques vistas en entrenamiento (Macro-F1 de 14,9 a 89,1 en fuentes conocidas con plantillas no vistas), pero no generaliza a familias de ataque ausentes del conjunto de entrenamiento (0 de 76 y 1 de 320 ventanas maliciosas detectadas). El adaptador tiene 43,7 MB, 192 tensores LoRA y se entrenó sobre una única GPU Tesla T4 en 82 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-2B; rango 16, alpha 32, dropout 0,05; módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj (MLP de las 24 capas y proyecciones de atención de las 6 capas de atención completa) |
| Parametros totales | 192 tensores LoRA, 43,7 MB de adaptador; parámetros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B); el entrenamiento usó máximo 1.280 tokens y la evaluación decodificó hasta 384 tokens nuevos |
| Tipos de cuantizacion | No disponible; el adaptador se publica en safetensors y el modelo base se cargó en fp16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT/LoRA; requiere Qwen/Qwen3.5-2B revisión 15852e8c16360a2fea060d615a32b45270f8a8fc |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre Qwen/Qwen3.5-2B. Los módulos objetivo cubren el MLP de las 24 capas y las proyecciones de atención de las 6 capas de atención completa; las capas de atención lineal de Qwen3.5 usan otros nombres de proyección y no fueron adaptadas. Se entrenó con 2.000 ventanas sintéticas (800 maliciosas, 800 benignas, 400 con evidencia insuficiente) derivadas del Astraea Unified Threat Dataset tras una auditoría de atajos, con respuestas objetivo basadas en plantillas.

El entrenamiento usó 2 épocas, 250 pasos de optimizador, learning rate 2e-4 con decaimiento coseno, 3% de warmup, batch efectivo 16, máximo 1.280 tokens, pérdida calculada solo sobre la respuesta y semilla 20261216. La receta se fijó antes de observar resultados de test y no se usó ninguna ventana de test para entrenamiento ni selección de checkpoint. La pérdida de entrenamiento cayó por debajo de 0,001 en torno al paso 40 de 250, lo que según el autor indica que el adaptador aprendió el formato de salida y las familias de entrenamiento, no un juicio general sobre qué hace maliciosa una línea de log.

## Capacidades

- Generación de texto con salida JSON estructurada: veredicto, evidencia con número de línea y cita literal, justificación y evidencia faltante.
- Clasificación de ventanas de 4 a 8 líneas de log de seguridad en tres clases: malicious, benign e insufficient_evidence.
- Abstención explícita mediante la clase insufficient_evidence, con recall del 97,5% en el conjunto de fuentes conocidas con plantillas no vistas.
- Cumplimiento de formato: 100% de JSON válido en ambos conjuntos de test evaluados.
- Razonamiento de un solo paso con justificación breve; no hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio ni modo de pensamiento; la evaluación se realizó con enable_thinking=False.

## Casos de uso

- Investigación sobre abstención y clasificación con evidencia en modelos pequeños: el adaptador sirve como caso reproducible para estudiar cómo un modelo pequeño aprende a citar evidencia literal y a declarar insufficient_evidence cuando falta información.
- Estudio de generalización y resultados negativos: permite reproducir el hallazgo de que el cumplimiento de formato no implica capacidad de detección, comparando el modelo base y el adaptador con el mismo prompt y decodificación.
- Evaluación de metodologías de scoring: el repositorio incluye métricas por clase, matrices de confusión y una recomputación independiente, útiles para diseñar protocolos de evaluación de clasificadores estructurados.
- Generación de conjuntos sintéticos etiquetados: el esquema de salida JSON con evidencia y justificación puede reutilizarse como plantilla para anotar ventanas de log en proyectos de investigación.
- Docencia y formación en seguridad con IA: el adaptador ilustra de forma concreta los riesgos de desplegar clasificadores entrenados con datos sintéticos en entornos reales.
- Línea base para experimentos de adaptación: al estar fijada la receta y publicados los ficheros de configuración y evaluación, sirve como referencia controlada frente a otros adaptadores o métodos de ajuste.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo base y el adaptador con el mismo prompt, decodificación y scorer. Las salidas inválidas cuentan como incorrectas; intervalos de confianza bootstrap al 95%.

| Conjunto de test | Métrica | Qwen3.5-2B base | Con adaptador |
|---|---|---|---|
| Fuentes de log conocidas, plantillas no vistas (642 ventanas) | Macro-F1 | 14,9 [12,0; 18,1] | 89,1 [86,7; 91,2] |
| | JSON válido | 33,3% | 100% |
| | Precisión de evidencia | 5,2% | 78,2% |
| | Recall de insufficient_evidence | 2,5% | 97,5% |
| Fuentes de log no vistas: EDR, Kubernetes (800 ventanas) | Macro-F1 | 11,1 [8,7; 13,7] | 38,6 [35,3; 41,5] |
| | JSON válido | 17,1% | 100% |
| | Precisión de evidencia | 1,5% | 12,7% |
| | Recall de maliciosos | 3,1% | 0,3% |

Detección por familia de ataque:

| Ventanas maliciosas | Marcadas como maliciosas por el adaptador |
|---|---|
| Familias presentes en entrenamiento (7 familias, firmas de plantilla nuevas) | 164 de 164 |
| azure_contributor_grant (fuente conocida, familia ausente en entrenamiento) | 0 de 76 |
| Familias de EDR y Kubernetes (fuentes no vistas) | 1 de 320 |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 43,7 MB; el modelo base Qwen3.5-2B en fp16 requiere aproximadamente 4-5 GB de VRAM, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para inferencia en fp16; el entrenamiento se realizó en una única Kaggle Tesla T4 en 82 minutos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con cuantización o fp16 según memoria disponible.
- Opciones de despliegue: la model card documenta transformers con peft (PeftModel.from_pretrained sobre Qwen/Qwen3.5-2B); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación usó decodificación greedy con hasta 384 tokens nuevos y enable_thinking=False.
- Verificación: cargar el adaptador en CPU reprodujo carácter por carácter la respuesta registrada en Kaggle para la ventana de test test_id-00006.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| SentinelAI LoRA (este) | Adaptador LoRA sobre Qwen3.5-2B | 43,7 MB de adaptador | No disponible | Macro-F1 89,1 en fuentes conocidas; 38,6 en fuentes no vistas | Apache-2.0 |
| Qwen/Qwen3.5-2B base | Modelo fundacional | No disponible | No disponible | Macro-F1 14,9 y 11,1 en los mismos conjuntos | Apache-2.0 |
| Otros adaptadores para triaje de logs | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA para triaje de logs de seguridad) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no producto de seguridad: el propio autor indica que no debe usarse para triaje real de alertas ni para decisiones de respuesta a incidentes.
- No generaliza a familias de ataque no vistas: detectó 0 de 76 ventanas maliciosas de azure_contributor_grant y 1 de 320 de familias de EDR y Kubernetes, clasificándolas como benignas.
- La mejora de Macro-F1 en fuentes no vistas (38,6) proviene de respuestas benignas correctas y formato válido, no de detección de ataques.
- Entrenado y evaluado solo con logs sintéticos derivados del Astraea Unified Threat Dataset; los ejemplos benignos son gemelos contrafactuales de líneas de ataque.
- La pérdida de entrenamiento cayó por debajo de 0,001 en unos 40 pasos, señal de sobreajuste al formato y a las familias de entrenamiento.
- Las capas de atención lineal de Qwen3.5 no fueron adaptadas, lo que limita la intervención del adaptador sobre esa parte de la arquitectura.
- Riesgo de alucinación en evidencia: la precisión de evidencia en fuentes no vistas es del 12,7%, por lo que las citas pueden no ser correctas fuera del dominio de entrenamiento.
- Idiomas soportados no disponibles; el prompt y la evaluación se realizaron en inglés.
- Licencia Apache-2.0, sin restricciones comerciales documentadas, pero el uso en producción está explícitamente fuera de alcance según el autor.
- Requiere fijar la revisión del modelo base (15852e8c16360a2fea060d615a32b45270f8a8fc) para reproducir los resultados; otras revisiones pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amby123/sentinelai-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Astraea Unified Threat: https://huggingface.co/datasets/auren-research/astraea-unified-threat
- Repositorio GitHub con resultados y verificación (results/RESULTS.md, results/VERIFICATION.md): mencionado en la model card, URL no disponible
- Ficheros del repositorio: adapter_model.safetensors, adapter_config.json, training_config.json, eval_results.json, prompt_v2.txt, SHA256SUMS.txt
