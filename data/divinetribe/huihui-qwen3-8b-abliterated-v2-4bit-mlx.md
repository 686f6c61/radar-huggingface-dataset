# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversión a formato MLX con cuantización de 4 bits del modelo huihui-ai/Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva de Qwen/Qwen3-8B. Lo publica el usuario divinetribe en Hugging Face y está pensado específicamente para ejecutarse en Apple Silicon (M1 a M5) de forma totalmente local, sin GPU dedicada ni conexión a la nube. El objetivo es ofrecer un modelo de 8.190 millones de parámetros en un paquete de 4,6 GB que quepa cómodamente en Macs con 16 GB de RAM unificada.

La característica definitoria es la "abliteración" (abliteration): la dirección de rechazo se ha ortogonalizado fuera de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar declinaría, manteniendo coherencia en tareas ordinarias. Esa abliteración la realiza huihui-ai; divinetribe solo hace la conversión a MLX de 4 bits con cuantización afín de grupo 64 mediante `mlx_lm.convert`.

Es relevante para desarrolladores que quieran un modelo local sin censura, ejecutable en un portátil Mac, integrable en herramientas como LM Studio o en el servidor MLX nativo de Anthropic-API del proyecto Claude Code Local del autor. La arquitectura es la de Qwen3 (36 capas), con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso), 36 capas |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afín (affine), group size 64 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (no GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, con 36 capas y 8.190 millones de parámetros totales. La conversión a MLX aplica cuantización afín de 4 bits con tamaño de grupo 64, generando pesos en formato safetensors propietario de MLX (no compatible con llama.cpp ni GGUF). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base Qwen3-8B, ya que la model card no los detalla.

La innovación técnica destacable es la abliteración aplicada por huihui-ai: se elimina la dirección de rechazo del espacio de pesos mediante ortogonalización, preservando la coherencia en tareas generales. La conversión de divinetribe se limita a la cuantización y empaquetado para Apple Silicon, sin reentrenamiento adicional. El modelo se ejecuta íntegramente en el dispositivo mediante la librería mlx-lm.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en inglés.
- Respuesta a peticiones que un modelo instruct estándar rechazaría, gracias a la abliteración de la dirección de rechazo.
- Coherencia mantenida en tareas ordinarias pese a la eliminación de la censura.
- Ejecución totalmente local en Apple Silicon (M1, M2, M3, M4, M5) sin nube ni clave de API.
- Carga en LM Studio y en cualquier herramienta compatible con modelos MLX.
- Integración con el servidor MLX nativo de Anthropic-API del proyecto Claude Code Local para uso como agente local.
- Soporte de chat template mediante `tok.apply_chat_template` en mlx-lm.
- No se documenta soporte explícito de tool calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local sin censura: el modelo responde a instrucciones que un instruct estándar declinaría, ejecutándose en un Mac con 16 GB de RAM sin enviar datos a la nube, adecuado para prototipado y experimentación con contenido sensible.
- Agente de codificación en local: se integra en el servidor MLX nativo de Anthropic-API de Claude Code Local para ejecutar tareas de agente completamente en el dispositivo, sin depender de APIs externas.
- Evaluación de modelos abliterados: sirve para comparar el comportamiento de un modelo sin dirección de rechazo frente al Qwen3-8B original en tareas de razonamiento y generación.
- Desarrollo offline en portátil: al ocupar 4,6 GB y caber en 16 GB de RAM, permite trabajar con un LLM de 8B en entornos sin conectividad ni GPU dedicada.
- Pruebas de prompts y jailbreak research: útil para investigadores que estudian el efecto de la abliteración en la coherencia y la seguridad de los modelos.
- Despliegue en LM Studio: carga directa para experimentación interactiva con chat template y generación de hasta cientos de tokens por petición.
- Generación de texto creativo y divulgativo: por ejemplo, explicar conceptos complejos a audiencias no técnicas, como se muestra en el ejemplo de la model card sobre entrelazamiento cuántico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 4,6 GB en disco; 16 GB de RAM unificada para un uso cómodo en Mac.
- GPU recomendadas: Apple Silicon M1, M2, M3, M4 y M5 (inferencia en GPU integrada vía MLX). No requiere GPU dedicada.
- Cabe en consumer GPU: no aplica en el sentido tradicional; está diseñado para Macs. En Apple Silicon cabe en equipos con 16 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python), LM Studio, y el servidor MLX nativo de Anthropic-API de Claude Code Local. No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato es MLX safetensors y no GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx | 8,19 mil millones | no disponible | MLX safetensors 4 bits | apache-2.0 | Hugging Face, 2.225 descargas |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 (base) | 8,19 mil millones | no disponible | safetensors (sin cuantizar) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (original) | 8,19 mil millones | no disponible | safetensors | apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo, ya que la información proporcionada no incluye datos de rendimiento ni de otros modelos alternativos de la misma categoría. El modelo aquí descrito se distingue por su formato MLX de 4 bits para Apple Silicon y por la abliteración, frente al Qwen3-8B original que mantiene la dirección de rechazo y no está optimizado para Mac.

## Limitaciones y advertencias

- Es un modelo sin censura (uncensored): puede generar contenido que un instruct estándar rechazaría; el usuario es responsable de su uso y del cumplimiento legal aplicable.
- Riesgo de alucinación inherente a los modelos de 8B, no cuantificado en la información disponible.
- Idiomas: solo se declara inglés (en); el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificarla antes de usarlo en conversaciones de contexto largo.
- Formato propietario MLX: no es compatible con llama.cpp, Ollama, vLLM ni GGUF, lo que limita el despliegue fuera de Apple Silicon.
- La cuantización de 4 bits puede degradar la calidad respecto al modelo base sin cuantizar; no se han publicado evaluaciones comparativas.
- La abliteración puede afectar a la coherencia y a la seguridad en dominios sensibles; no se documentan evaluaciones de seguridad.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- El modelo card incluye contenido promocional del autor (estadísticas, enlaces de contratación y donaciones) que no debe interpretarse como especificación técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterado (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
