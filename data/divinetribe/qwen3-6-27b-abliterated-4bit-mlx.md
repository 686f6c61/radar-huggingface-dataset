# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversión a 4 bits del modelo Huihui-Qwen3.6-27B-abliterated de huihui-ai, empaquetada en formato MLX para su ejecución en Apple Silicon. El trabajo original de abliteración (eliminación de la dirección de rechazo del modelo) lo realizó huihui-ai; este repositorio se limita a la cuantización y conversión a MLX realizada por divinetribe. El resultado es un modelo de aproximadamente 15,2 GB que cabe en un Mac de 32 GB de memoria unificada, pensado para inferencia local sin nube ni claves de API.

El modelo base pertenece a la familia Qwen3.6 (arquitectura identificada como qwen3_5 en los metadatos) y cuenta con 26.895.993.856 parámetros totales según los safetensors publicados. La cuantización es de 4 bits con tamaño de grupo 64, lo que reduce el peso a unos 15 GB manteniendo la estructura completa del transformer. Está etiquetado como "uncensored" porque la abliteración suprime el comportamiento de rechazo ante peticiones benignas pero controvertidas.

Su relevancia actual radica en que permite ejecutar un modelo de casi 27B parámetros en hardware de consumo Apple (MacBook con 32 GB), integrándose en stacks de agentes locales como claude-code-local. La licencia es Apache 2.0, aunque el autor advierte que se mantiene la licencia upstream de Qwen. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.6 (identificador qwen3_5) |
| Parametros totales | 26.895.993.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sujeta a la licencia upstream de Qwen) |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 15,2 GB |
| Modelo base | huihui-ai/Huihui-Qwen3.6-27B-abliterated |
| Descargas | 1004 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.6, con 26.895.993.856 parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card no los detalla. El proceso específico de este repositorio es una conversión con mlx-lm a 4 bits (group size 64) del checkpoint abliterado de huihui-ai.

La innovación técnica destacable no está en la arquitectura sino en el pipeline de abliteración: huihui-ai eliminó la dirección de rechazo del modelo base, de modo que el modelo no rechaza peticiones benignas pero "edgy". El autor subraya que la abliteración no es una mejora de capacidades, sino una modificación del comportamiento de rechazo. La conversión a MLX permite ejecutar el modelo de forma nativa en Apple Silicon mediante mlx-lm.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría por su dirección de rechazo (comportamiento "uncensored").
- Ejecución local en Apple Silicon mediante mlx-lm, sin dependencia de la nube.
- Integración como backend en stacks de agentes locales (claude-code-local) mediante un servidor compatible con la API de Anthropic.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en claude-code-local apuntando la variable MLX_MODEL a este repositorio, permitiendo flujos de generación de código 100% en el dispositivo en un Mac de 32 GB.
- Agente autónomo local: al formar parte del leaderboard Agent-12, puede emplearse en tareas de agente multi-paso evaluadas por el sistema de ficheros, sin enviar datos a servicios externos.
- Prototipado de aplicaciones conversacionales: con mlx-lm se puede lanzar generación mediante `python -m mlx_lm.generate`, útil para probar prompts y flujos conversacionales en inglés antes de desplegar.
- Investigación sobre alineación y rechazo: al estar abliterado, sirve para estudiar cómo cambia el comportamiento del modelo al eliminar la dirección de rechazo, comparándolo con el modelo base.
- Procesamiento de texto sensible en local: escenarios donde el contenido no debe salir del dispositivo (documentos internos, datos personales) y se requiere un modelo de casi 27B parámetros en hardware de consumo.
- Evaluación de cuantización: útil para medir la degradación de calidad de un modelo de 27B al pasar a 4 bits con group size 64 en MLX frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,2 GB para los pesos en 4 bits; se recomienda un Mac con 32 GB de memoria unificada para dejar margen al contexto y al sistema.
- GPU recomendadas: Apple Silicon (MacBook con 32 GB o superior). No aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Apple Silicon de 32 GB; no está pensado para GPU discretas.
- Opciones de despliegue: mlx-lm (librería oficial), servidor MLX compatible con la API de Anthropic del proyecto claude-code-local.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | 26,9B | no disponible | 4 bits MLX | apache-2.0 | Hugging Face (MLX) |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | 26,9B (aprox.) | no disponible | completa | apache-2.0 | Hugging Face (modelo base) |
| Modelos Qwen3.6 originales | no disponible | no disponible | varias | licencia Qwen | Hugging Face |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la cuantización a 4 bits y el formato MLX, que reduce el peso a 15,2 GB a costa de posible pérdida de precisión.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de un modelo abliterado, el comportamiento de rechazo está suprimido y puede generar contenido que el modelo original evitaría.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 4 bits puede incrementar la degradación respecto al checkpoint completo.
- Limitaciones de idioma: solo inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: apache-2.0, pero el autor advierte que el uso queda sujeto a la licencia upstream de Qwen; conviene verificar los términos del modelo base antes de uso comercial.
- La abliteración no mejora capacidades: es una modificación del comportamiento de rechazo, no un incremento de rendimiento.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin verificarla en el checkpoint.
- Formato exclusivo MLX: no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversión adicional.
- Uso responsable: el autor recomienda emplearlo de forma responsable dada la supresión del rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Perfil del autor: https://huggingface.co/divinetribe
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon-6a222fed584be7ce97633768
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub del autor: https://github.com/nicedreamzapp
- MLX: https://github.com/ml-explore/mlx
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
