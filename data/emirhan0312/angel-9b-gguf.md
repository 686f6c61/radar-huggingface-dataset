# emirhan0312/Angel-9B-GGUF

## Resumen

Angel-9B es un modelo de lenguaje instruido, bilingüe (turco e inglés), desarrollado por el autor independiente emirhan.0312 dentro del ecosistema Project-0312. Se construye mediante un ajuste fino con LoRA (a través de Unsloth) sobre el modelo fundacional nativo turco Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo está orientado a conversación en turco, desarrollo en Python y tareas de ingeniería de sistemas Linux.

La arquitectura subyacente es la del modelo base Bilge-9B, de tipo transformer, con 9.031.693.312 parámetros totales según los metadatos del Hub. La model card no detalla la longitud de contexto nativa ni la composición del dataset de entrenamiento. La distribución publicada en este repositorio es una única cuantización Q8_0 en formato GGUF, lo que limita su uso a entornos de inferencia local con llama.cpp u Ollama más que a despliegues de alto rendimiento con vLLM.

Su relevancia radica en ser uno de los pocos ajustes finos públicos orientados específicamente al turco sobre una base soberana (BİLGEM), con licencia comunitaria propia. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y no se han publicado resultados de benchmarks ni detalles de entrenamiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Bilge-9B-base; detalles no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada en el repo) |
| Idiomas soportados | Turco (tr), inglés (en) y lenguajes de programación |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | GGUF |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Metodo de ajuste | LoRA con Unsloth |
| Tamano del repositorio | 28,8 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base, un modelo fundacional de 9B parámetros de TÜBİTAK BİLGEM. Sobre esa base se aplicó un ajuste fino supervisado mediante LoRA utilizando la librería Unsloth, técnica que reduce el coste de memoria del entrenamiento y permite adaptar el modelo con recursos moderados. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

No se documentan innovaciones arquitectónicas propias: el modelo hereda la arquitectura del base y no introduce mecanismos de atención lineal, decodificación especulativa ni modos de razonamiento explícitos. Tampoco se detalla el proceso de tokenización ni el vocabulario turco específico del base.

## Capacidades

- Generación de texto conversacional en turco e inglés, con especial énfasis en el registro conversacional turco.
- Generación y asistencia en código Python.
- Tareas de ingeniería y administración de sistemas Linux.
- Soporte de conversaciones multi-turno (formato conversational declarado en el Hub).
- Capacidades multilingües limitadas a turco e inglés; no se declaran otros idiomas naturales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia conversacional en turco: el modelo puede gestionar diálogos multi-turno en turco con un tono adaptado al registro coloquial, aprovechando su ajuste específico sobre una base nativa turca.
- Generación de scripts Python: adecuado para tareas de automatización y utilidades de línea de comandos, dado su enfoque declarado en desarrollo Python.
- Administración de sistemas Linux: puede redactar comandos, explicar salidas de terminal y proponer configuraciones de servicios, un escenario alineado con el perfil de entrenamiento del modelo.
- Soporte técnico bilingüe turco-inglés: útil en equipos donde se alterna entre ambos idiomas en la documentación y en las consultas.
- Inferencia local en estaciones de trabajo: al publicarse en GGUF Q8_0, puede ejecutarse con llama.cpp u Ollama en máquinas sin GPU dedicada de gran tamaño, aunque con requisitos de memoria considerables.
- Prototipado de asistentes de dominio técnico: sirve como base para experimentar con ajustes adicionales en entornos de investigación sobre modelos de 9B.
- Traducción técnica turco-inglés en contextos de documentación de software, limitada a pares de frases técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 9,5-10 GB solo para los pesos, más overhead de contexto; en la práctica se recomienda un mínimo de 12 GB de VRAM o memoria unificada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB o H100 para despliegues con contexto largo y concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), siempre que se limite la longitud de contexto.
- Alternativa en CPU: al ser GGUF, puede ejecutarse con llama.cpp en CPU con 16 GB de RAM o más, a costa de latencia elevada.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales para GGUF; vLLM y TGI no soportan GGUF de forma nativa y requerirían convertir los pesos a safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Angel-9B (este modelo) | 9,03B | No disponible | tr, en | Bilge Community 1.0 | GGUF Q8_0 |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | tr (principalmente) | Bilge Community 1.0 | No disponible |
| Qwen3-8B | 8B | No disponible en esta ficha | Multilingüe amplio | Apache 2.0 (según versión) | Safetensors, GGUF |
| Llama 3.1 8B | 8B | 128K | Multilingüe | Llama Community License | Safetensors, GGUF |

La comparación con Qwen3-8B y Llama 3.1 8B es orientativa por tamaño; no se dispone de datos de rendimiento de Angel-9B que permitan una comparación cuantitativa. La ventaja diferencial de Angel-9B es su especialización en turco sobre una base soberana, frente a la cobertura multilingüe más amplia y el ecosistema de herramientas de los modelos citados.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real es desconocido y no verificable.
- El repositorio registra cero descargas y cero likes, lo que sugiere ausencia de validación por parte de la comunidad.
- La model card no detalla el dataset de entrenamiento, los tokens vistos ni los procesos de alineación, lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de 9B sin datos de evaluación publicados.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La licencia Bilge Community 1.0 impone condiciones específicas y hace referencia a la política de marca de TÜBİTAK BİLGEM; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Solo se distribuye la cuantización Q8_0, lo que impide desplegar versiones más ligeras (Q4, Q5) sin cuantizar manualmente.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- El tamaño del repositorio (28,8 GB) es elevado para una única cuantización, lo que puede indicar artefactos adicionales no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emirhan0312/Angel-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- GitHub del autor: https://github.com/em1rhan-0312
- Modelo multimodal 27B del mismo autor: https://huggingface.co/emirhan0312/Angel-27b
- Modelo ligero 3B del mismo autor: https://huggingface.co/emirhan0312/Angel-3b-GGUF
- Licencia Bilge Community: https://bilge.gov.tr
