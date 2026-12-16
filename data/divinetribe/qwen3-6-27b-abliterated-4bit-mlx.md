# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversión a 4 bits en formato MLX del modelo Huihui-Qwen3.6-27B-abliterated de huihui-ai, que a su vez es una versión "abliterated" (con la dirección de rechazo suprimida) de Qwen3.6 27B. El modelo lo publica el usuario divinetribe en Hugging Face y está empaquetado específicamente para Apple Silicon mediante la librería `mlx-lm`.

El problema que resuelve es doble: por un lado, ofrecer una variante sin mecanismos de rechazo para casos de uso que requieren respuestas sin filtros editoriales; por otro, permitir ejecutar un modelo de 27.000 millones de parámetros en un Mac de 32 GB de memoria unificada gracias a la cuantización 4-bit con grupo de 64, que reduce el peso del repositorio a unos 15,2 GB.

Es relevante ahora porque la inferencia local en Apple Silicon se ha convertido en una alternativa viable a las API en la nube, y esta build encaja en el stack `claude-code-local` del mismo autor para ejecutar agentes de código completamente en local. La arquitectura declarada es Qwen3.6 (etiqueta `qwen3_5`), con licencia Apache 2.0 y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 (etiqueta `qwen3_5`), transformer; conversión con `mlx-lm` |
| Parametros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 15,2 GB |

## Arquitectura y entrenamiento

La ficha del repositorio indica que el modelo deriva de `huihui-ai/Huihui-Qwen3.6-27B-abliterated` mediante una conversión de cuantización (`base_model_relation: quantized`) realizada con `mlx-lm`. La arquitectura subyacente es la familia Qwen3.6, identificada en los metadatos como `qwen3_5`, es decir, un transformer denso de 27.000 millones de parámetros según la nomenclatura del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La única modificación técnica documentada respecto al modelo base de Qwen es la "abliteration" aplicada por huihui-ai, que consiste en suprimir la dirección de rechazo en el espacio de activaciones para que el modelo no se niegue a peticiones benignas pero sensibles. El autor advierte explícitamente de que esto no es una mejora de capacidades. La cuantización posterior a 4 bits con grupo de 64 es la única transformación aplicada por divinetribe.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código: heredados del modelo base Qwen3.6, aunque no se documentan evaluaciones específicas en esta build.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo integra en el stack `claude-code-local` como modelo ejecutable por agentes, pero no se detallan capacidades formales de agentic tool use.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Modo "uncensored": la abliteration suprime la dirección de rechazo del modelo, de modo que no declina peticiones benignas pero controvertidas.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de API ni conexión a la nube.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo se integra como backend del servidor MLX nativo de API Anthropic en `claude-code-local`, apuntando la variable `MLX_MODEL` a este repositorio, lo que permite ejecutar flujos de Claude Code sin salida a la nube.
- Agentes de edición de ficheros y tareas de sistema: el autor lo incluye en el leaderboard "Agent-12" de tareas de agente evaluadas por el sistema de ficheros, por lo que es adecuado para tareas de manipulación de repositorios en local.
- Procesamiento de texto sensible en entornos con requisitos de privacidad: al ejecutarse íntegramente en el Mac, los datos no salen del dispositivo, lo que encaja en flujos con información confidencial.
- Generación de contenido sin filtros editoriales: la abliteration permite obtener respuestas sobre temas que el modelo original rechazaría, útil en investigación sobre seguridad de modelos y análisis de sesgos.
- Prototipado de aplicaciones conversacionales en inglés: con 15,2 GB de huella cabe en un Mac de 32 GB, lo que permite desarrollar y probar prompts localmente antes de desplegar en producción.
- Evaluación comparativa de cuantizaciones: al ser una build 4-bit de un modelo de 27B, sirve para medir la degradación de calidad frente a versiones de mayor precisión en tareas de generación y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 15,2 GB de pesos en 4-bit, más overhead de contexto y KV cache; el autor indica que encaja cómodamente en un Mac de 32 GB.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (MacBook Pro, Mac Studio). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- ¿Cabe en consumer GPU? No en el sentido habitual: requiere Apple Silicon; en GPUs NVIDIA habría que reconvertir a GGUF o safetensors estándar, lo cual no se documenta en esta ficha.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`) y el servidor MLX de `claude-code-local`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | 27B | no disponible | MLX 4-bit | Apache 2.0 | Build 4-bit para Apple Silicon |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | 27B | no disponible | safetensors (precisión original) | Apache 2.0 | Modelo base abliterated, sin cuantizar |
| Qwen3.6 27B original | 27B | no disponible | safetensors | Apache 2.0 | Modelo upstream sin abliteration |

La comparativa se limita a la cadena de derivación documentada; no se dispone de datos de rendimiento ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que incrementa el riesgo de generar contenido dañino o inapropiado; el autor recomienda uso responsable.
- No es una mejora de capacidades: el rendimiento en tareas estándar puede degradarse respecto al modelo original.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a modelos de este tamaño.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no documentada, lo que impide planificar flujos con ventanas largas.
- Licencia: Apache 2.0 en este repositorio, pero el autor advierte de que el uso sigue sujeto a la licencia upstream de Qwen.
- Restricción de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable directamente a CUDA.
- El recuento de parámetros de 27B no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Repositorio del autor en Hugging Face: https://huggingface.co/divinetribe
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub del autor: https://github.com/nicedreamzapp
- Librería MLX: https://github.com/ml-explore/mlx
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
