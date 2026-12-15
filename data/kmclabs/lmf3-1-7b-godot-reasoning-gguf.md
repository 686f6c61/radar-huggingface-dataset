# KMCLabs/LMF3-1.7B-Godot-Reasoning-GGUF

## Resumen
LMF3-1.7B-Godot-Reasoning-GGUF es una versión en formato GGUF de un modelo de 1.728.801.600 parámetros derivado de la familia LFM3 (Liquid Foundation Model 3), publicada por KMCLabs. El modelo está orientado a tareas de razonamiento en el contexto del motor de videojuegos Godot, según indica el nombre y el dataset de ajuste `KMCLabs/godot-reasoning-dataset`. Está diseñado para su ejecución local mediante llama.cpp, lo que permite desplegarlo en hardware de consumo.

La conversión a GGUF se realizó con Unsloth, y el repositorio ocupa 3,5 GB, lo que sugiere la presencia de múltiples cuantizaciones del modelo base de 1,7B. El modelo está etiquetado como conversacional y compatible con endpoints, e incluye `custom_code`, lo que implica que requiere código personalizado para cargarse en algunos entornos.

Su relevancia radica en combinar un tamaño reducido (1,7B) con un ajuste específico para razonamiento sobre Godot, un nicho poco cubierto por modelos generalistas. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3; probablemente transformer o híbrido, no confirmado) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (F16 confirmado en la model card; otras cuantizaciones no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no confirmado en este repo) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo. El nombre indica que pertenece a la familia LFM3, pero no se confirma si emplea un transformer estándar, una arquitectura híbrida o un modelo de estado espacial (SSM). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El ajuste se realizó sobre el dataset `KMCLabs/godot-reasoning-dataset`, orientado a razonamiento sobre Godot. La conversión a GGUF se llevó a cabo con Unsloth, y el modelo incluye la etiqueta `custom_code`, lo que indica que requiere código personalizado para su carga en determinados frameworks. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento específico sobre Godot, según el nombre y el dataset de ajuste.
- Compatible con llama.cpp y llama-cli, incluyendo el flag `--jinja` para plantillas de chat.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (aunque el nombre incluye "Reasoning", no se detalla).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible. La model card menciona `llama-mtmd-cli` para modelos multimodales, pero no confirma que este modelo lo sea.

## Casos de uso
- Asistente de programación para Godot: el modelo puede ayudar a escribir scripts GDScript y resolver dudas sobre la API de Godot, aprovechando su ajuste específico en el dominio.
- Generación de lógica de juego: útil para prototipar mecánicas, máquinas de estados o sistemas de inventario en proyectos Godot.
- Depuración de errores en GDScript: el modelo puede interpretar mensajes de error y proponer correcciones en el contexto del motor.
- Educación y tutoriales: puede explicar conceptos de Godot (nodos, señales, escenas) en formato conversacional.
- Integración en herramientas de desarrollo: al ser GGUF y compatible con llama.cpp, puede incrustarse en plugins o asistentes locales dentro del editor.
- Ejecución local en equipos modestos: su tamaño de 1,7B permite inferencia en CPU o GPU de gama media, adecuado para desarrolladores sin acceso a infraestructura en la nube.
- Prototipado de chatbots técnicos: para consultas sobre Godot en entornos con requisitos de privacidad, al ejecutarse localmente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 1,7B en F16 se estiman aproximadamente 3,5 GB de pesos; con cuantizaciones de 4 bits podría reducirse a ~1 GB, pero no se confirman cuantizaciones distintas de F16 en la model card.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues mayores, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 1,7B, aunque no se confirma.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks ni especificaciones de contexto, licencia o idiomas. Como referencia cualitativa, modelos de tamaño similar como Qwen2.5-1.5B o Llama-3.2-1B podrían ser alternativas generalistas, pero no se dispone de datos de rendimiento de este modelo para comparar. No disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; al ser un modelo de 1,7B ajustado a un dominio concreto, es probable que alucine fuera del ámbito de Godot.
- Limitaciones de contexto o idioma: no disponible; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia no disponible, lo que impide confirmar si se permite uso comercial. Es un riesgo importante para producción.
- Caveat para producción: el modelo incluye `custom_code`, lo que puede complicar la carga en frameworks estándar; además, no hay benchmarks ni documentación de arquitectura, por lo que su fiabilidad en producción no está avalada.
- El nombre del repo en los ejemplos de la model card (`KMC15/...`) difiere del ID del repositorio (`KMCLabs/...`), lo que puede causar confusión al invocar `llama-cli -hf`.

## Enlaces
- Hugging Face: https://huggingface.co/KMCLabs/LMF3-1.7B-Godot-Reasoning-GGUF
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- Dataset de ajuste: https://huggingface.co/datasets/KMCLabs/godot-reasoning-dataset
