# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen
Hermes-4-14B-abliterated-4bit-mlx es una cuantización en 4 bits para MLX de un modelo Hermes 4 de 14B parámetros, publicado por divinetribe y orientado a inferencia local en Mac con Apple Silicon. El modelo desciende de la familia Hermes 4 de NousResearch, construida sobre Qwen3 como arquitectura base, y después recibe un proceso de "abliteration" que elimina la dirección de rechazo del modelo base en BF16.

El objetivo es ejecutar un modelo de 14B sin conexión a la nube en un Mac de 16 GB de memoria unificada. Gracias a la cuantización 4-bit y al formato MLX se reduce el peso en disco a unos 8,3 GB, frente a los ~28 GB del modelo BF16 original, con una ventana de contexto de 40.960 tokens.

Es relevante porque habilitа un flujo completo de desarrollo asistido por IA totalmente local: el autor lo empaqueta como pieza del proyecto claude-code-local, que sirve una API compatible con OpenAI (y con el protocolo de Anthropic) desde el propio equipo, sin claves de API ni telemetría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14B (los 14B figuran en el nombre del modelo; el recuento de parámetros del repo figura como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4-bit affine con group size 64 (unicamente 4-bit en el repositorio) |
| Idiomas soportados | Ingles (English) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (dos shards: 5,35 GB y 2,95 GB; tamaño total del repo 8,3 GB) |

## Arquitectura y entrenamiento
El modelo base es Babsie/Hermes-4-14B-BF16-abliterated, que toma el modelo Hermes 4 14B de NousResearch (arquitectura Qwen3 con post-entrenamiento Hermes) y aplica abliteration sobre los pesos BF16. La abliteration consiste en proyectar fuera de los pesos la dirección de rechazo, tal como se describe en Arditi et al. (2024, arXiv:2406.11717). No se describe en la model card ningún reentrenamiento adicional ni proceso de RLHF/DPO propio por parte del cuantizador.

La conversión a MLX 4-bit se hizo con la librería mlx-lm 0.31.2. El modelo hereda el tokenizer y la plantilla de chat de Qwen3, y el post-entrenamiento de estilo Hermes está orientado a uso de herramientas, salida estructurada y seguimiento de instrucciones. No se indican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades
- Generación de texto conversacional y seguimiento de instrucciones en inglés.
- Uso de herramientas y salida estructurada, heredado del post-entrenamiento Hermes 4 (la model card lo destaca como punto fuerte).
- Integración con agentes y flujos de múltiples pasos mediante API local compatible con OpenAI.
- Ausencia de rechazos en solicitudes benignas pero polémicas gracias a la abliteration ("user becomes the moderator").
- Contexto de 40.960 tokens útil para conversaciones largas y documentos extensos.
- Capacidad multimodal: no disponible. Visión, audio o modo de razonamiento explícito no se documentan en la información proporcionada.

## Casos de uso
- Desarrollo asistido por IA 100 % local: el modelo se integra en claude-code-local a través de un servidor MLX con protocolo de Anthropic, permitiendo usar Claude Code sin salida a Internet ni claves de API sobre un Mac de Apple Silicon.
- Servidor local compatible con OpenAI: con `mlx_lm.server --model ... --port 8080` se obtiene un endpoint `/v1/chat/completions` que cualquier SDK de OpenAI puede consumir, útil para aplicaciones en redes aisladas.
- Automatización de herramientas y agentes: su post-entrenamiento Hermes 4 está enfocado a tool calling y salida estructurada, lo que permite construir agentes locales que llamen a APIs internas o scripts sin depender de un proveedor cloud.
- Trabajo con documentación extensa y conversaciones de varios turnos: la ventana de 40.960 tokens permite mantener preguntas y respuestas sobre documentos largos en una misma sesión sin truncar el historial.
- Escenarios con requisitos de confidencialidad (legal, sanitario, NDA): el autor ofrece AirGap AI para este tipo de flujos; el modelo, al ejecutarse en el equipo, evita exponer información sensible a terceros.
- Prototipado rápido de aplicaciones conversacionales en portátiles Mac: con ~8 GB en disco cabe en un Mac de 16 GB, lo que permite desarrollar y probar prompts o agentes sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Memoria unificada estimada: alrededor de 8 GB en disco para los pesos; el autor indica que funciona cómodamente en un Mac de 16 GB y con margen amplio en equipos de 32 GB o más.
- Equipos recomendados: Mac con Apple Silicon de 16 GB en adelante. En máquinas de 64 GB o más se pueden cargar varios modelos a la vez.
- GPU consumer: el formato MLX está diseñado para Apple Silicon; no se indica soporte documentado para GPU NVIDIA, AMD ni CUDA en esta model card.
- Opciones de despliegue: `mlx-lm` tanto en Python como servidor HTTP local (`mlx_lm.server`), e integración con claude-code-local (`scripts/start-mlx-server.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI por incompatibilidad o ausencia del formato MLX convertido.
- Latencia y throughput: no se aportan medidas concretas; la model card solo indica "fast on-device inference" y "flies on 32 GB+".

## Comparativa con modelos similares
El autor incluye en la model card una comparativa con otros modelos abliterated de su propio catálogo. No se aportan comparativas de rendimiento con alternativas del mismo tamaño de otros autores.

| Modelo | Disco | Parametros | Uso recomendado segun el autor |
|---|---|---|---|
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx | ~75 GB | 71B | Razonamiento mas exigente; Macs de 96 GB+ |
| gemma-4-31b-it-abliterated-4bit-mlx | ~16 GB | 31B | Codigo diario; Macs de 32 GB+ |
| Hermes-4-14B-abliterated-4bit-mlx | ~8 GB | 14B | Macs de 16 GB, uso de herramientas y seguimiento de instrucciones |

## Limitaciones y advertencias
- La abliteration no es una mejora general de capacidades: puede degradar ligeramente el rendimiento en tareas sensibles a seguridad o moderación.
- El modelo no incluye filtros de contenido propios; la responsabilidad de moderar las respuestas recae en quien lo despliega.
- La abliteration no elimina sesgos del modelo base y es posible que aparezcan respuestas perjudiciales o inventadas ante solicitudes límite.
- Riesgo de alucinación propio de un modelo de 14B sin datos de benchmark verificados en esta ficha.
- Idioma: la model card declara únicamente inglés; el soporte de español no está documentado ni garantizado.
- Licencia Apache 2.0 heredada, pero el uso debe respetar también las licencias de los modelos upstream (Hermes 4 de NousResearch y Qwen3 de Alibaba); no se indican restricciones adicionales específicas en la información disponible.
- El recuento de parámetros del repositorio figura como no verificado; el valor de 14B procede del nombre del modelo.
- Formato MLX: no es portable a otros backends sin reconversión, lo que limita su uso fuera de hardware Apple Silicon.
- No hay datos publicados de latencia, throughput ni evaluaciones MMLU, HumanEval u otras para juzgar su calidad frente a otros modelos 14B.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx)
- [Modelo base: Babsie/Hermes-4-14B-BF16-abliterated](https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated)
- [Coleccion de modelos abliterated MLX del autor](https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd)
- [Repositorio claude-code-local](https://github.com/nicedreamzapp/claude-code-local)
- [Libreria mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Perfil de GitHub del autor](https://github.com/nicedreamzapp)
- [Perfil de Hugging Face del autor](https://huggingface.co/divinetribe)
- [Paper de abliteration: Arditi et al. (2024)](https://arxiv.org/abs/2406.11717)
- [NousResearch](https://huggingface.co/NousResearch)
- [Alibaba Qwen](https://huggingface.co/Qwen)
- [Babsie en Hugging Face](https://huggingface.co/Babsie)
- [Catalogo de modelos del autor](https://nicedreamzwholesale.com/software/huggingface/)
- [Portafolio de software del autor](https://nicedreamzwholesale.com/software/)
- [AirGap AI](https://nicedreamzwholesale.com/airgap/)
