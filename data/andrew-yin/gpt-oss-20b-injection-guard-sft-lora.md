# andrew-yin/gpt-oss-20b-injection-guard-sft-lora

## Resumen

El modelo `andrew-yin/gpt-oss-20b-injection-guard-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `openai/gpt-oss-20b` (revisión `6cee5e81`). Lo desarrolla el usuario de Hugging Face andrew-yin y su propósito es actuar como primera etapa de un pipeline de dos fases orientado a la defensa frente a ataques de inyección de prompts (prompt injection). El adaptador se publica bajo licencia Apache 2.0 y se distribuye en formato PEFT/safetensors.

El adaptador aplica LoRA con rango 32 exclusivamente sobre las capas de atención del modelo base. La etapa 1 consiste en un ajuste supervisado sobre las respuestas correctas más cortas, muestreadas del propio modelo base con esfuerzo medio, tanto para tareas con inyección como para tareas limpias. La etapa 2 (adaptadores DPO) se entrena sobre este adaptador fusionado en el modelo base, por lo que este artefacto debe considerarse un componente intermedio de un sistema mayor y no un modelo autónomo.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental con muy poca tracción (3 descargas, 0 likes), sin model card extendida, sin datos de benchmarks y sin información sobre idiomas o pipeline. Resulta útil para quien quiera reproducir o inspeccionar la primera fase de un esquema de defensa anti-inyección basado en gpt-oss-20b, pero no debe evaluarse como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 32, solo capas de atención) sobre transformer denso `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20 000 millones según su denominación) |
| Parametros activos | no aplica (el modelo base no es MoE según la información disponible; no confirmado) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | openai/gpt-oss-20b (revision 6cee5e81) |
| Tamano del repo | 0,1 GB |
| Rango LoRA | 32 (solo atención) |
| Etapa | 1 de 2 (SFT; la etapa 2 son adaptadores DPO) |

## Arquitectura y entrenamiento

El adaptador se apoya en `openai/gpt-oss-20b` como modelo base y añade matrices LoRA de rango 32 únicamente en las capas de atención. No se modifican las capas MLP ni otros componentes según la información disponible. El entrenamiento de esta etapa 1 es un ajuste supervisado (SFT) sobre las respuestas correctas más cortas, muestreadas del modelo base con esfuerzo medio, aplicadas tanto a tareas con inyección de prompts como a tareas limpias. Este diseño busca enseñar al modelo a producir respuestas concisas y correctas ante entradas potencialmente maliciosas sin degradar su comportamiento en entradas benignas.

La información proporcionada no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas adicionales como RLHF. Sí se indica que existe una etapa 2 basada en DPO cuyos adaptadores se entrenan sobre este adaptador fusionado en el modelo base, lo que confirma que el pipeline completo combina SFT y DPO de forma secuencial. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `openai/gpt-oss-20b`.
- Detección y manejo de entradas con inyección de prompts, objetivo declarado del adaptador.
- Respuestas concisas ante tareas limpias, fruto del entrenamiento sobre las respuestas correctas más cortas.
- Capacidad de ser fusionado en el modelo base para servir como punto de partida de la etapa 2 (DPO).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en defensas anti-inyección: el adaptador sirve como etapa 1 reproducible para estudiar cómo el SFT sobre respuestas cortas afecta la robustez frente a inyecciones antes de aplicar DPO.
- Construcción de pipelines de seguridad en dos fases: se fusiona este LoRA en gpt-oss-20b y se entrena encima la etapa DPO, tal como describe el autor, para obtener un guard final.
- Filtrado de entradas en aplicaciones LLM: integrado como clasificador o generador de respuestas seguras ante prompts sospechosos en un sistema de moderación.
- Evaluación comparativa de adaptadores: útil para medir el efecto del rango 32 en atención frente a otras configuraciones de LoRA en tareas de seguridad.
- Reproducción académica: permite replicar el esquema SFT + DPO del autor sobre la revisión concreta `6cee5e81` del modelo base.
- Prototipado de asistentes con respuestas breves: el sesgo hacia respuestas cortas puede aprovecharse en interfaces donde la concisión es prioritaria, siempre con validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `gpt-oss-20b` y de la cuantización empleada, dato no especificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `peft` sobre la revisión `6cee5e81` del modelo base; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| andrew-yin/gpt-oss-20b-injection-guard-sft-lora | Adaptador LoRA r 32 sobre gpt-oss-20b | no disponible | apache-2.0 | Hugging Face (3 descargas) | Etapa 1 de un pipeline SFT + DPO |
| openai/gpt-oss-20b | 20 000 millones (denominación) | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin adaptar |
| Adaptadores anti-inyección comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas documentadas en la información proporcionada |

## Limitaciones y advertencias

- Es un adaptador intermedio (etapa 1), no un modelo autónomo; requiere cargarse sobre la revisión exacta `6cee5e81` del modelo base.
- No se han publicado benchmarks, por lo que su eficacia real frente a inyecciones no está cuantificada.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés.
- La ventana de contexto no está documentada; se desconoce si el adaptador afecta al manejo de contextos largos.
- El entrenamiento se limita a capas de atención con rango 32, lo que puede dejar sin cubrir patrones de inyección que dependan de otras capas.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero deben respetarse las condiciones del modelo base `openai/gpt-oss-20b`, no detalladas aquí.
- Tracción muy baja (3 descargas, 0 likes) y ausencia de pipeline declarado; no recomendado para producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-sft-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
