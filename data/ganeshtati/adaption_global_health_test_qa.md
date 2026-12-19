# Ganeshtati/adaption_global_health_test_qa

## Resumen

`adaption_global_health_test_qa` es un adaptador LoRA (PEFT) publicado por el usuario Ganeshtati sobre el modelo base `Qwen/Qwen3.6-27B`. No es un modelo completo: se distribuye como pesos de adaptador en formato safetensors de precisión completa (FP32) que deben cargarse y fusionarse con el modelo base para su uso. Fue entrenado mediante SFT (supervised fine-tuning) con la plataforma Adaption AutoScientist sobre un conjunto de datos orientado a salud global y QA, con una distribución de dominios dominada por contenido médico (50%).

El adaptador está pensado para especializar el modelo base en tareas de preguntas y respuestas de salud y dominios científicos relacionados, manteniendo el resto de capacidades del Qwen3.6-27B. El repositorio ocupa 0,7 GB, coherente con un adaptador LoRA de rango 32 sobre un modelo de 27B de parámetros. Su relevancia es limitada: se trata de un experimento de ajuste con 0 descargas y 0 likes, y el propio autor reporta una tasa de victoria frente al modelo base de solo el 32% en el dominio general, lo que sugiere que el ajuste no mejora de forma consistente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.6-27B) |
| Parametros totales | No disponible (adaptador LoRA de rango 32 sobre un modelo base de 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.6-27B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite las cuantizaciones soportadas por Qwen3.6-27B |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3.6-27B` mediante LoRA con rango `r=32`, `lora_alpha=64` y `lora_dropout=0.05`, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento es SFT en formato de chat (`data_format: chat`, `train_on_inputs: false`), con 2 épocas, batch size máximo, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y `max_grad_norm=1`. Se realizaron 5 evaluaciones durante el entrenamiento (`n_evals: 5`).

La precisión de entrenamiento es BF16 en modo mixto, pero los pesos entrenables de LoRA se mantienen como master weights en FP32 y el adaptador se guarda directamente en FP32 sin cuantización. Los datos de entrenamiento consisten en 19.313 filas adaptadas con la siguiente distribución de dominios: medical (50%), data-analysis-visualization (15%), science (12%), code (4%), how-to (4%), academic-education (4%), writing-editing-communication (4%), math (2%), other (2%), technology (2%), corporate-business (2%) y language (1%).

## Capacidades

- Generación de texto y respuesta a preguntas (QA) en el dominio de salud global, principal foco del ajuste.
- Razonamiento y conocimiento científico y médico, reforzado por la distribución del dataset de entrenamiento (50% medical, 12% science).
- Análisis y visualización de datos (15% del dataset de entrenamiento).
- Generación de código (4% del dataset), aunque no es el foco principal.
- Capacidades de matemáticas, escritura y comunicación, educación académica y tecnología en menor proporción.
- Hereda las capacidades del modelo base Qwen/Qwen3.6-27B (no detalladas en la información disponible).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Preguntas y respuestas sobre salud global: el adaptador está entrenado específicamente sobre un dataset de QA de salud, por lo que puede utilizarse para responder consultas médicas generales y de salud pública en inglés, siempre con supervisión profesional y sin sustituir diagnóstico clínico.
- Asistencia en investigación científica: el 12% del dataset cubre ciencia, lo que permite apoyar tareas de resumen y consulta de literatura científica en inglés.
- Análisis exploratorio de datos sanitarios: el 15% del entrenamiento corresponde a análisis y visualización de datos, adecuado para generar scripts de análisis y descripciones de visualizaciones en contextos de salud.
- Educación académica y formación médica: el adaptador puede generar explicaciones y material educativo en el dominio sanitario, aprovechando el 4% de datos de academic-education.
- Generación de documentación técnica y comunicación: útil para redactar informes y resúmenes en inglés dentro de proyectos de salud digital.
- Prototipado de asistentes conversacionales especializados: al ser un adaptador LoRA fusionable sobre Qwen3.6-27B, permite desplegar un asistente especializado sin entrenar un modelo completo, reduciendo coste de almacenamiento y permitiendo volver al modelo base si es necesario.
- Evaluación comparativa de técnicas de ajuste: el repositorio incluye configuración completa de AutoScientist y métricas de entrenamiento, por lo que sirve como referencia reproducible para experimentos de SFT con LoRA.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación: tasa de victoria (win rate) frente al modelo base en un conjunto de test fuera de distribución.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 32% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 32% indica que, en el dominio general, el modelo ajustado pierde frente al base en aproximadamente dos tercios de las comparaciones, lo que sugiere un posible deterioro de capacidades generales tras el ajuste.

## Requisitos de hardware

- El adaptador en sí ocupa 0,7 GB en disco (FP32), pero la inferencia requiere cargar el modelo base Qwen/Qwen3.6-27B completo.
- VRAM estimada para el modelo base en BF16: aproximadamente 54 GB de pesos (27B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB para inferencia cómoda.
- GPU recomendadas para el modelo base en BF16: A100 80GB, H100 80GB, o configuraciones multi-GPU.
- En consumer GPU: no cabe en BF16 en una RTX 4090 (24 GB). Sería necesario cuantizar el modelo base (por ejemplo, a 4 bits, ~14-16 GB) para que quepa en una RTX 4090 o similar, siempre que el adaptador se fusione antes de cuantizar.
- Opciones de despliegue: el adaptador se carga con `peft` + `transformers` y se fusiona con `merge_and_unload()`. Para servir el modelo fusionado se puede usar vLLM, TGI o llama.cpp (tras convertir a GGUF). Ollama es posible tras conversión a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este adaptador más allá del win rate del 32% en el dominio general, por lo que la comparativa se limita a características estructurales.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_global_health_test_qa | Adaptador LoRA sobre Qwen3.6-27B | No disponible (base 27B) | No disponible (heredado del base) | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.6-27B (modelo base) | Modelo completo | 27B | No disponible en la información | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA de salud sobre modelos Qwen | Adaptador LoRA | Variable | Heredado del base | Variable | Hugging Face |

No se han identificado modelos comparables con datos de benchmarks en la información disponible.

## Limitaciones y advertencias

- El win rate del 32% frente al modelo base en el dominio general indica que el ajuste puede degradar capacidades generales; no se recomienda usar el adaptador fuera de su dominio de especialización sin validación.
- El adaptador está entrenado únicamente en inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Dominio médico: existe riesgo de alucinación y de proporcionar información sanitaria incorrecta; no debe usarse como sustituto de diagnóstico o consejo médico profesional.
- Licencia "other": no se especifican los términos exactos en la información disponible; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- La evaluación reportada es limitada (una sola métrica de win rate en dominio general) y no cubre benchmarks estándar ni evaluación en el dominio específico de salud.
- El adaptador se guarda en FP32; para despliegue en producción conviene fusionarlo con el base y cuantizarlo, verificando que la fusión no introduzca degradación.
- No se dispone de información sobre sesgos conocidos, longitud de contexto efectiva ni restricciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ganeshtati/adaption_global_health_test_qa
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Plataforma Adaption (AutoScientist): https://adaptionlabs.ai
