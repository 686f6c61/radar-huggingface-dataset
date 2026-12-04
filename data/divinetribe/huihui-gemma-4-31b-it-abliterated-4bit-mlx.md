# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversión a formato MLX de 4 bits del modelo Huihui-gemma-4-31B-it-abliterated, publicado por el usuario divinetribe. El modelo original es una versión "abliterated" (sin censura) de Gemma 4 31B Instruct de Google, producida por huihui-ai mediante la técnica de abliteración, que elimina la dirección de rechazo de los pesos del modelo. Esta conversión concreta permite ejecutar el modelo íntegramente en local sobre Apple Silicon (M1 a M5) sin GPU dedicada ni conexión a la nube.

El modelo cuenta con 30.697.345.280 parámetros (aproximadamente 30,7 mil millones) y ocupa 17,3 GB en disco distribuidos en cuatro shards. Está cuantizado en 4 bits afines con tamaño de grupo 64 mediante `mlx_lm.convert`, y se carga con la librería mlx-lm, LM Studio o cualquier herramienta compatible con modelos MLX. La licencia declarada es Apache 2.0, aunque el modelo base de Google (Gemma 4) tiene sus propias condiciones de uso que conviene revisar.

Su relevancia radica en que ofrece un modelo de 31B sin censura ejecutable en un MacBook con 32 GB de RAM unificada, lo que lo convierte en una opción práctica para desarrollo local de agentes, experimentación con modelos sin restricciones de rechazo y despliegue on-device sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer decoder-only) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards, 17,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4, la familia de transformers decoder-only de Google, en su variante Instruct de 31B parámetros. El modelo original fue entrenado por Google y posteriormente sometido a un proceso de abliteración por huihui-ai, que consiste en ortogonalizar la dirección de rechazo fuera de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar declinaría, manteniendo la coherencia en tareas ordinarias. Esta conversión de divinetribe no altera los pesos más allá de la cuantización: aplica cuantización afín de 4 bits con tamaño de grupo 64 mediante `mlx_lm.convert` y empaqueta el resultado en safetensors MLX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. Tampoco se detallan innovaciones técnicas específicas de la arquitectura Gemma 4 más allá de lo que implica la familia. La contribución técnica de este repositorio es la conversión y cuantización para Apple Silicon, no el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`apply_chat_template`).
- Respuesta a instrucciones sin rechazo gracias a la abliteración de la dirección de rechazo.
- Coherencia mantenida en tareas ordinarias pese a la eliminación de la censura.
- Ejecución on-device en Apple Silicon (M1, M2, M3, M4, M5) sin GPU dedicada.
- Integración con mlx-lm, LM Studio y herramientas compatibles con MLX.
- Uso como agente local dentro del proyecto Claude Code Local mediante servidor MLX nativo de API Anthropic.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, function calling, visión, audio y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo de agentes locales en macOS: el modelo se integra en Claude Code Local, que expone una API compatible con Anthropic sobre MLX, permitiendo ejecutar flujos de agente completamente on-device en un Mac con 32 GB de RAM.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos abliterated pueden comparar respuestas frente al Gemma 4 Instruct original en la misma máquina, sin depender de APIs.
- Asistente personal offline: al no requerir conexión ni clave de API, sirve para tareas de redacción, resumen y explicación en entornos sin red o con requisitos de privacidad estrictos.
- Prototipado rápido de aplicaciones de chat: la carga vía mlx-lm y LM Studio permite iterar sobre prompts y plantillas de chat en local con latencia baja en hardware Apple Silicon.
- Evaluación comparativa de cuantizaciones: al ser una conversión 4-bit de un modelo de 31B, es útil para medir la pérdida de calidad frente a versiones de mayor precisión en el mismo hardware.
- Educación y divulgación: el ejemplo de la model card (explicar entrelazamiento cuántico a un niño de 12 años) ilustra su uso para generar explicaciones adaptadas a distintos niveles.
- Investigación sobre alineación y seguridad: permite estudiar qué tipos de contenido genera un modelo con la dirección de rechazo eliminada, en un entorno controlado y local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM: 32 GB recomendados en Mac; 24 GB para contextos cortos.
- Almacenamiento: 17,3 GB en disco (4 shards).
- GPU: no requiere GPU dedicada; usa la GPU integrada de Apple Silicon vía Metal y MLX.
- Chips compatibles: M1, M2, M3, M4 y M5.
- No cabe en GPUs consumer tipo RTX 4090 en formato MLX; el formato está orientado exclusivamente a Apple Silicon.
- Despliegue: mlx-lm (CLI y Python), LM Studio y cualquier herramienta que lea modelos MLX.
- GGUF, llama.cpp, vLLM y TGI no son compatibles con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-4bit-mlx (este) | ~30,7B | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | ~30,7B | no disponible | safetensors (precisión original) | no disponible | Hugging Face |
| google/gemma-4-31b-it | ~30,7B | no disponible | safetensors | licencia Gemma de Google | Hugging Face |

La comparación se limita a los modelos base y de origen citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina la dirección de rechazo, por lo que puede generar contenido que un modelo instruct estándar declinaría; el usuario es responsable de su uso y del cumplimiento legal.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Gemma 4 hereda los sesgos del entrenamiento original de Google.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Idioma: soporte declarado únicamente en inglés; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se especifica; con 24 GB de RAM solo se recomiendan contextos cortos.
- Licencia: aunque el repositorio declara apache-2.0, el modelo base Gemma 4 de Google tiene sus propias condiciones de uso que pueden imponer restricciones adicionales al uso comercial.
- Formato: exclusivo para Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales sin conversión previa.
- Producción: al ser una conversión comunitaria de un modelo abliterated, no cuenta con garantías de soporte ni validación formal para entornos productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-31b-it
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
