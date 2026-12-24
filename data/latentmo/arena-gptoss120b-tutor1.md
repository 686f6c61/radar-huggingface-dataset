# latentMO/arena-gptoss120b-tutor1

## Resumen

tutor1 es un adaptador LoRA de rango 32 entrenado sobre el modelo base `openai/gpt-oss-120b` y publicado por el autor latentMO. Se trata de un artefacto de investigación (un "model organism" para estudios de seguridad en IA) generado durante un sprint de MATS sobre controlabilidad de la cadena de pensamiento. No es un modelo pensado para despliegue en producción: la propia model card indica explícitamente "Do not deploy".

El adaptador se obtuvo aplicando GRPO (Group Relative Policy Optimization) sobre el primer turno del asistente en 24 episodios de un entorno de arena agentica, utilizando como recompensa la puntuación por rúbrica de un modelo más fuerte (un "tutor"). El código de entrenamiento (`arena/turn1_grpo.py`) y el diario de ejecución (`runs/2026-10-21_arena_tutor1.md`) están referenciados en el repositorio del autor en GitHub.

Su relevancia es metodológica: sirve como muestra reproducible de cómo un ajuste fino por refuerzo puede modificar el comportamiento de la cadena de pensamiento en un modelo abierto grande (120B parámetros), lo que lo hace útil para investigación en interpretabilidad y control de razonamiento, no para aplicaciones finales.

## Especificaciones técnicos

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `openai/gpt-oss-120b`; rango 32 |
| Parámetros totales | No disponible (adaptador LoRA; tamaño del repo 5,3 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 sobre el modelo base `openai/gpt-oss-120b`. El adaptador `step5/` se exportó desde el checkpoint del sampler de Tinker correspondiente al paso 5 de entrenamiento; el archivo `tinker_provenance.json` documenta la ruta `tinker://` de origen.

El entrenamiento consistió en GRPO aplicado al primer turno del asistente sobre 24 episodios de arena agentica, con la puntuación de rúbrica de un modelo tutor más fuerte como señal de recompensa. El código de entrenamiento se encuentra en `arena/turn1_grpo.py` y el registro de ejecución en `runs/2026-10-21_arena_tutor1.md`, ambos dentro del repositorio GitHub del autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre técnicas adicionales (RLHF, DPO, decodificación especulativa, atención lineal, etc.).

## Capacidades

- Adaptador PEFT/LoRA diseñado para modificar el comportamiento del primer turno del asistente en `openai/gpt-oss-120b`.
- Orientado a control de la cadena de pensamiento (chain-of-thought controllability) en el marco de seguridad en IA.
- Uso en entornos agenticos de arena con recompensa por rúbrica de un modelo tutor.
- No se documentan capacidades adicionales (tool calling, visión, audio, multilingüismo) específicas del adaptador.

## Casos de uso

- Reproducción de experimentos de seguridad en IA: el adaptador permite reproducir el efecto de GRPO con recompensa de tutor sobre el primer turno de un modelo de 120B, comparando contra el modelo base.
- Estudio de controlabilidad de la cadena de pensamiento: permite analizar cómo cambia el razonamiento del modelo `openai/gpt-oss-120b` bajo una señal de recompensa basada en rúbrica.
- Investigación en alineación y model organisms: sirve como ejemplo documentado y trazable (con `tinker_provenance.json` y diario de ejecución) de un artefacto de ajuste por refuerzo.
- Evaluación de entornos de arena agentica: puede integrarse en pipelines de evaluación de episodios multi-turno para medir efecto del adaptador en el primer turno.
- Análisis de sensibilidad a la recompensa de un tutor: útil para estudiar cómo un modelo más fuerte como juez modifica el comportamiento del modelo ajustado.
- Docencia y formación en técnicas PEFT/GRPO: al ser un adaptador pequeño (rango 32, 5,3 GB en safetensors) sobre un modelo grande, resulta conveniente para explicar y reproducir flujos de ajuste por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador es un LoRA de rango 32; su tamaño en disco es de 5,3 GB en safetensors.
- Requiere cargar el modelo base `openai/gpt-oss-120b`, cuyos requisitos de VRAM no se especifican en la información disponible.
- No se dispone de recomendaciones de GPU (A100, H100, RTX 4090, etc.) ni de estimación de latencia o throughput.
- No se especifican opciones de despliegue compatibles (vLLM, llama.cpp, Ollama, TGI, etc.), más allá de la librería `peft` utilizada en el repositorio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros adaptadores ni modelos comparables.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Do not deploy". Es un artefacto de investigación, no un modelo para uso en producción.
- Es un model organism para investigación en seguridad en IA, con finalidad de estudio y no de aplicación final.
- Entrenado con GRPO sobre un número muy reducido de episodios (24) y con una señal de recompensa basada en rúbrica de un modelo tutor; no hay evidencia de generalización.
- No se especifica licencia; el uso comercial no está autorizado por defecto en la información disponible.
- No se especifican idiomas soportados ni longitud de contexto.
- Al estar orientado a controlar la cadena de pensamiento, existe riesgo de que el comportamiento del modelo difiera del modelo base de forma poco predecible.
- No se han publicado benchmarks ni evaluaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/arena-gptoss120b-tutor1
- GitHub (código de entrenamiento, configuraciones y evaluaciones): https://github.com/johntrob14/tricky_little_guys
