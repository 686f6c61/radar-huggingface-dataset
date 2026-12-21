# HyperionGrayAI/cybermodels-dfir-triage-8b

## Resumen

HyperionGrayAI/cybermodels-dfir-triage-8b (v0.3) es un adaptador LoRA de especialización en seguridad defensiva, concretamente en respuesta a incidentes, forense digital y triaje (DFIR), construido sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla Hyperion Gray y se distribuye como adaptador PEFT en formato safetensors, con una versión GGUF v3 para llama.cpp y un índice de referencia SQLite FTS5 empaquetado.

El modelo aborda la necesidad de asistentes técnicos fiables en tareas de contención de incidentes según NIST SP 800-61, preservación de evidencia volátil, correlación de logs, triaje de persistencia y recuperación. Su entrenamiento emplea una técnica poco habitual, denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con adaptación sparse de rango 4 en `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluación.

Es relevante porque propone un enfoque de ajuste eficiente en recursos (sin GPU dedicada durante el entrenamiento) y porque publica métricas de evaluación held-out con y sin recuperación, lo que permite evaluar el valor real del adaptador frente al modelo base. El alcance declarado es estrictamente defensivo y en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptación sparse de rango 4 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el tamaño del repo es 0.0 GB y el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-8B, no especificada) |
| Tipos de cuantizacion | No disponible explícitamente; se ofrece GGUF v3 del adaptador para llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`, `adapter_config.json`) y GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rango 4, sparse) aplicado sobre Qwen/Qwen3-8B, con adaptación específica en la capa `lm_head`. No se modifica la arquitectura transformer del modelo base; el adaptador se carga mediante la librería PEFT. El autor indica que el entrenamiento se realizó con "GPUless native averaged MeZO + pTPU VNNI", una combinación de optimización sin memoria de gradiente (MeZO, zeroth-order optimization) y aceleración pTPU con instrucciones VNNI, lo que permite ajustar el modelo sin GPU dedicada.

El dataset de entrenamiento se centra en conocimiento técnico de seguridad defensiva: contención de incidentes según NIST SP 800-61, preservación de evidencia volátil, correlación de logs, triaje de persistencia y recuperación. El autor declara ausencia de fuga de pasajes entre los splits de entrenamiento y evaluación ("zero passage leakage"), lo que refuerza la validez de las métricas held-out publicadas. Se incluye además un índice de referencia offline en SQLite FTS5 (`references.sqlite`) para recuperación aumentada en inferencia.

## Capacidades

- Generación de texto técnico en el dominio de seguridad defensiva (DFIR).
- Respuesta a preguntas sobre contención de incidentes, preservación de evidencia y triaje.
- Correlación y análisis de logs en el contexto de respuesta a incidentes.
- Triaje de mecanismos de persistencia y procedimientos de recuperación.
- Soporte de recuperación aumentada mediante el índice FTS5 incluido (`references.sqlite`).
- Integración como adaptador PEFT sobre Qwen3-8B, con opción de despliegue en llama.cpp vía GGUF v3.
- Capacidades generales heredadas del modelo base Qwen3-8B (razonamiento, código, multilingüismo del base), aunque el adaptador está orientado a inglés y a seguridad defensiva.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio específicas del adaptador.

## Casos de uso

- Triaje inicial de incidentes: el adaptador puede guiar la clasificación y priorización de alertas siguiendo el flujo de NIST SP 800-61, aprovechando el conocimiento especializado inyectado por el LoRA sobre contención y evaluación.
- Preservación de evidencia volátil: asistencia en la secuencia correcta de captura de memoria, conexiones y procesos antes del apagado, un procedimiento donde el orden de las acciones es crítico.
- Correlación de logs en respuesta a incidentes: el modelo ayuda a interpretar eventos dispersos y a proponer hipótesis de compromiso, apoyándose en el índice FTS5 para fundamentar respuestas.
- Análisis de persistencia: identificación de mecanismos de persistencia en sistemas comprometidos y sugerencia de pasos de erradicación y recuperación.
- Asistente de documentación de runbooks: generación y revisión de procedimientos de respuesta a incidentes con terminología técnica consistente.
- Soporte en entornos sin GPU para entrenamiento o ajuste: el enfoque MeZO + pTPU permite reproducir o extender el adaptador en infraestructura limitada, útil para equipos con restricciones de hardware.
- Evaluación comparativa base vs. LoRA: el paquete incluye `eval/scores.json` y `release.json`, lo que facilita auditorías de rendimiento en pipelines de validación internos.

## Benchmarks y rendimiento

El autor publica evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 240 | 34.58% | 35.00% | 7.084 | 7.071 |
| Con recuperación FTS5 (`test-rag`) | 673 | 71.92% | 72.36% | 3.221 | 3.205 |

La mejora del adaptador sobre el base es marginal en ambas condiciones (0.42 y 0.44 puntos porcentuales de Top-1, respectivamente), mientras que la recuperación FTS5 aporta la mayor parte de la ganancia (de ~35% a ~72% de Top-1). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-8B y de la cuantización elegida.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo base (8B) son habituales A100, H100 o RTX 4090 para precisión completa o semi-precisión.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el adaptador GGUF v3 permite despliegue en llama.cpp, lo que facilita su uso en hardware modesto según la cuantización del base.
- Opciones de despliegue: PEFT (transformers) y llama.cpp (GGUF v3 LoRA). No se documentan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento se realizó sin GPU ("GPUless"), lo que no implica que la inferencia prescinda de GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3-8B (modelo base, licencia Apache 2.0, 8B parámetros, contexto y cuantizaciones definidos por el base) y se diferencia de otros adaptadores DFIR por el uso de MeZO sin GPU, la adaptación sparse en `lm_head` y la publicación de métricas held-out con y sin RAG. No se han identificado alternativas concretas comparables en la información disponible.

## Limitaciones y advertencias

- Alcance estrictamente defensivo: el autor declara que el modelo cubre solo seguridad defensiva e ingeniería de sistemas; su uso fuera de ese dominio no está validado.
- Idioma: solo inglés; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Mejora marginal sobre el base: en las métricas publicadas, el LoRA aporta menos de medio punto de Top-1 frente a Qwen3-8B; el grueso del rendimiento proviene de la recuperación FTS5.
- Riesgo de alucinación: como todo modelo generativo, puede producir procedimientos o comandos incorrectos en contextos de respuesta a incidentes; requiere validación humana en producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-8B.
- Dependencia del índice de referencia: el rendimiento con RAG depende de mantener actualizado `references.sqlite`; sin él, el rendimiento cae al nivel de `test-closed` (~35% Top-1).
- Recuento de parámetros no verificado y tamaño de repo de 0.0 GB: conviene inspeccionar los artefactos antes de desplegar.
- Fecha de creación registrada en 2026-12-21: verificar la procedencia y el estado del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-dfir-triage-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
