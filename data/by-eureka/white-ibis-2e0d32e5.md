# By-Eureka/White-Ibis-2e0d32e5

## Resumen

White Ibis es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) publicado por el usuario By-Eureka en Hugging Face, obtenido mediante ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B-Base. Su propósito declarado en la model card es predecir la siguiente táctica de Lean 4 a partir de un estado de prueba (proof state), es decir, está especializado en asistencia a la demostración formal de teoremas en el asistente de pruebas Lean 4.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 8,4 GB y arquitectura etiquetada como qwen3_5_text. Se trata de un modelo derivado de la familia Qwen 3.5, lo que sugiere una arquitectura transformer de tipo decoder-only con soporte nativo de texto, aunque la información pública disponible sobre el proceso de entrenamiento, datos utilizados y evaluación es mínima: la model card apenas contiene una línea descriptiva.

Su relevancia radica en el nicho concreto al que apunta: la generación automática de tácticas en Lean 4 es una tarea clave para la automatización de demostraciones matemáticas formales, un área donde modelos especializados de tamaño moderado pueden ofrecer ventajas de coste y despliegue frente a modelos generalistas de mayor tamaño. No obstante, la ausencia de benchmarks, descargas y documentación detallada limita seriamente la evaluación de su calidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun la etiqueta del Hub) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta `qwen3_5_text` del Hub y el modelo base declarado, Qwen/Qwen3.5-4B-Base. Esto indica que White Ibis es un ajuste fino de un modelo Qwen 3.5 de 4B orientado a texto, con arquitectura transformer decoder-only propia de la familia Qwen. No se dispone de detalles sobre número de capas, dimensiones ocultas, mecanismo de atención, tipo de tokenizador ni longitud de contexto nativa.

Respecto al entrenamiento, la model card no documenta el número de tokens utilizados, la composición del dataset de ajuste fino, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se especifica el método de ajuste (SFT completo, LoRA, QLoRA, etc.) ni hiperparámetros. La única pista sobre la tarea de entrenamiento es la descripción funcional: predicción de la siguiente táctica de Lean 4 dado un proof state, lo que sugiere un dataset de estados de prueba y tácticas extraído de proyectos Lean 4 existentes (posiblemente Mathlib u otros repositorios formales), aunque esto no está confirmado en la información disponible.

## Capacidades

- Predicción de la siguiente táctica de Lean 4 a partir de un estado de prueba (proof state), según la model card.
- Generación de texto general heredada del modelo base Qwen/Qwen3.5-4B-Base, aunque no se documenta su grado de conservación tras el ajuste fino.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el Hub).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistencia interactiva en demostraciones Lean 4: el modelo recibe un proof state y propone la siguiente táctica, integrándose en editores como VS Code con la extensión de Lean para sugerir pasos al usuario durante la construcción de pruebas formales.
- Automatización de tácticas repetitivas en Mathlib: dado un conjunto de lemas y estados de prueba habituales, el modelo puede proponer tácticas candidatas que un sistema de búsqueda (tipo `aesop` o `simp` guiado) verifica y aplica, reduciendo el trabajo manual en contribuciones a bibliotecas formales.
- Generación de datos sintéticos para entrenamiento de demostradores: las predicciones del modelo sobre proof states pueden filtrarse con el verificador de Lean 4 y usarse como datos de entrenamiento para otros modelos o para el propio pipeline de auto-mejora.
- Integración en pipelines de CI de proyectos formales: el modelo puede sugerir tácticas para resolver `sorry` u obligaciones pendientes en pull requests, y el verificador de Lean determina si la propuesta es válida antes de aceptarla.
- Evaluación comparativa de modelos de demostración formal: al ser un modelo pequeño (4,2 B) con licencia Apache 2.0, sirve como línea base económica para medir el rendimiento de modelos mayores en la tarea de predicción de tácticas.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecutarlo en una única GPU de consumo con cuantización, lo que facilita prototipos de asistencia formal en estaciones de trabajo de investigadores sin acceso a clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16/bf16 (8,4 GB de repositorio, coherente con ~4,2 B parámetros a 16 bits), se necesitan aproximadamente 9-10 GB de VRAM incluyendo overhead de activaciones y KV cache para contextos moderados. Con cuantización a 8 bits, en torno a 5-6 GB; a 4 bits, en torno a 3-4 GB.
- GPU recomendadas: NVIDIA A100 40GB, H100, L40S o RTX A6000 para inferencia sin cuantizar con contexto amplio; RTX 4090 (24 GB) para fp16 con margen sobrado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16; en RTX 4080/4070 Ti (12-16 GB) en fp16 con contexto moderado o en 8 bits; en GPUs de 8 GB solo con cuantización a 4 bits.
- Opciones de despliegue: vLLM y TGI para serving en fp16/bf16; llama.cpp y Ollama requieren conversión a GGUF, que no está publicada en el repositorio y habría que generar; Transformers con `device_map="auto"` para prototipos.
- Latencia y throughput estimados: no disponible (no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| White Ibis (By-Eureka) | 4,2 B | no disponible | Predicción de táctica Lean 4 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | Modelo base de texto general | no disponible en esta ficha | Hugging Face (modelo base) |
| DeepSeek-Prover (familia) | 7 B / mayor | no disponible | Demostración formal Lean 4 | no disponible en esta ficha | Hugging Face / GitHub |
| Goedel-Prover (familia) | 7 B / mayor | no disponible | Demostración formal Lean 4 | no disponible en esta ficha | Hugging Face / GitHub |

La comparativa se limita a referencias de la misma categoría (modelos de demostración formal en Lean 4 y el modelo base del que deriva). No se dispone de datos de rendimiento de White Ibis que permitan una comparación cuantitativa con DeepSeek-Prover o Goedel-Prover; además, White Ibis es un ajuste fino de 4,2 B, por debajo del tamaño típico de 7 B de esos modelos, lo que sugiere un perfil de coste menor pero con rendimiento no verificado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta ningún análisis de sesgos.
- Riesgo de alucinación: alto en el sentido de que el modelo puede proponer tácticas sintácticamente plausibles pero inválidas para el proof state; cualquier uso en producción debe pasar las propuestas por el verificador de Lean 4 antes de aceptarlas.
- Limitaciones de contexto o idioma: la longitud de contexto no está declarada; los idiomas soportados no están declarados. La tarea objetivo (Lean 4) es intrínsecamente sensible al formato exacto del proof state, y no se documenta el formato esperado de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B-Base, cuyos términos no se detallan en la información disponible.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, sin benchmarks ni documentación de entrenamiento; se recomienda tratarlo como un experimento no validado. No se publican pesos en GGUF ni cuantizaciones listas para usar, por lo que el despliegue con llama.cpp u Ollama requiere conversión propia. La model card es de una sola línea y no especifica el formato de prompt ni el esquema de proof state esperado.

## Enlaces

- Hugging Face: https://huggingface.co/By-Eureka/White-Ibis-2e0d32e5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
