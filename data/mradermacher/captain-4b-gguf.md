# mradermacher/CaPtain-4B-GGUF

## Resumen

CaPtain-4B es un modelo de lenguaje de 4.841.450.496 parámetros (aproximadamente 4,8 mil millones) desarrollado por YijiaFan y orientado a robótica y agentes encarnados (embodied agents). Su enfoque principal es el paradigma "code-as-policy": el modelo genera código ejecutable que actúa como política de control para robots, en lugar de producir acciones directas. Está entrenado con datos de instrucciones (SFT) y reforzado mediante aprendizaje por refuerzo, con evaluación en el benchmark LIBERO de manipulación robótica.

La versión aquí descrita es una cuantización GGUF estática producida por mradermacher a partir del modelo original YijiaFan/CaPtain-4B. Incluye un conjunto amplio de cuantizaciones (desde Q2_K hasta f16) y ficheros mmproj multimodales, lo que sugiere capacidades de entrada visual además de texto. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de robótica.

Es relevante ahora porque combina dos tendencias consolidadas: el uso de modelos de lenguaje como planificadores de agentes y la generación de código como interfaz de control para sistemas físicos. Su tamaño contenido permite desplegarlo en hardware de gama media, lo que lo hace atractivo para investigación en robótica y prototipado rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; modelo base YijiaFan/CaPtain-4B) |
| Parametros totales | 4.841.450.496 (~4,8 B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer de ~4,8 mil millones de parámetros. El pipeline declarado es reinforcement-learning, y los tags indican entrenamiento con SFT (dataset YijiaFan/CaPtain-SFT-Data) seguido de aprendizaje por refuerzo, además de un dataset de artefactos (YijiaFan/CaPtain-artifacts) que probablemente contiene trayectorias o ejecuciones de código generado. La evaluación se realiza sobre LIBERO, un benchmark estándar de manipulación robótica con tareas de imitación y generalización.

El rasgo técnico diferencial es el enfoque code-as-policy: el modelo no emite acciones de bajo nivel, sino programas que se ejecutan contra una API de control del robot. Esto permite razonamiento composicional, reutilización de primitivas y verificación del código antes de la ejecución. No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset ni detalles del algoritmo de RL empleado.

## Capacidades

- Generación de código como política de control robótico (code-as-policy).
- Razonamiento de agente encarnado (embodied-agent) con planificación multi-paso.
- Soporte de tool calling / function calling implícito en la generación de código ejecutable.
- Entrada multimodal: los ficheros mmproj indican procesamiento de imágenes junto con texto.
- Ejecución de tareas de manipulación evaluadas en LIBERO.
- Capacidades de agente y razonamiento multi-step orientadas a robótica.
- Idioma: inglés únicamente.

## Casos de uso

- Manipulación robótica en investigación: el modelo genera políticas en código para brazos manipuladores, evaluables directamente en entornos LIBERO, lo que acelera la experimentación en laboratorio.
- Prototipado de agentes encarnados: sirve como planificador que traduce instrucciones en lenguaje natural a secuencias de llamadas a una API de robot, útil para validar arquitecturas de agente antes de invertir en modelos mayores.
- Automatización de tareas de pick-and-place: dado un objetivo y una observación visual, el modelo produce el código de control que orquesta percepción y actuación.
- Generación de scripts de control en simulación: integrable en pipelines de simulación (MuJoCo, PyBullet) para generar políticas ejecutables y comparables.
- Docencia y formación en robótica: su tamaño contenido permite desplegarlo en estaciones de trabajo con GPU de consumo para prácticas de code-as-policy.
- Investigación en RL con verificación de código: el código generado puede validarse estáticamente antes de ejecutarse, lo que reduce riesgos en entornos físicos.
- Evaluación comparativa de agentes: al estar cuantizado en múltiples formatos, permite medir el impacto de la cuantización en la tasa de éxito de tareas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona el benchmark LIBERO como entorno de evaluación, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GB (Q2_K), ~3,2 GB (Q4_K_M), ~4,1 GB (Q6_K), ~5,3 GB (Q8_0), ~9,8 GB (f16). Añadir ~0,5-0,8 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para f16; A100/H100 no necesarias para este tamaño.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 6 GB o más puede ejecutar Q4_K_M; 12 GB permiten Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaPtain-4B | ~4,8 B | no disponible | code-as-policy robótico | Apache 2.0 | HF (base + GGUF) |
| Modelos generalistas de ~4 B (p. ej. Qwen3-4B, Llama 3.2 3B) | 3-4 B | 32k-128k | texto general | Apache 2.0 / Llama | HF |
| Modelos de robótica tipo OpenVLA | ~7 B | no disponible | acciones directas | variable | HF |

La comparación directa con alternativas de robótica no está disponible en la información proporcionada; los modelos generalistas citados carecen de entrenamiento específico en code-as-policy y no son sustitutos directos.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en el código generado: una política sintácticamente válida puede ser semánticamente incorrecta y provocar fallos en el robot.
- Ejecutar código generado por el modelo en hardware físico conlleva riesgos de seguridad; se recomienda validación estática y sandboxing.
- No se dispone de información sobre sesgos, composición del dataset ni filtrado de datos.
- Longitud de contexto no documentada; tareas que requieran historial largo pueden degradarse.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y procedencia de los datasets de entrenamiento para uso comercial.
- El repositorio GGUF incluye cuantizaciones de baja calidad (Q2_K, Q3_K_S) que pueden degradar notablemente la tasa de éxito en tareas robóticas; se recomienda Q4_K_M o superior para producción.
- No hay garantías de soporte ni mantenimiento por parte del autor de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CaPtain-4B-GGUF
- Modelo base: https://huggingface.co/YijiaFan/CaPtain-4B
- Dataset SFT: https://huggingface.co/datasets/YijiaFan/CaPtain-SFT-Data
- Dataset de artefactos: https://huggingface.co/datasets/YijiaFan/CaPtain-artifacts
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#CaPtain-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
