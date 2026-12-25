# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen
Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una cuantizacion a 4 bits en formato MLX del modelo Huihui-Qwen3-8B-abliterated-v2, publicado por el usuario divinetribe a partir del trabajo de abliteracion de huihui-ai sobre Qwen/Qwen3-8B. Su objetivo es ofrecer un modelo de 8 mil millones de parametros sin mecanismos de rechazo (abliterated), ejecutable de forma integra en Apple Silicon mediante la libreria mlx-lm, sin GPU dedicada ni conexion a la nube.
El modelo ocupa 4.6 GB en disco, con 36 capas y una cuantizacion afin de 4 bits con tamano de grupo 64. La abliteracion ortonormaliza la direccion de rechazo fuera de los pesos, de modo que el modelo responde a instrucciones que un instruct-tuneado convencional declinaria, manteniendo coherencia en tareas habituales.
Su relevancia actual radica en que permite inferencia local en Macs con 16 GB de RAM unified, orientado a desarrolladores que trabajan con modelos conversacionales en local y en flujos de agentes sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer), 36 capas |
| Parametros totales | 8B (segun el nombre del modelo; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin, group size 64 (via mlx_lm.convert) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX; no GGUF) |

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen3, un transformer de 36 capas con 8 mil millones de parametros, segun los datos de la model card. El modelo no ha sido entrenado desde cero por divinetribe: es una conversion a MLX 4-bit del modelo ya abliterado huihui-ai/Huihui-Qwen3-8B-abliterated-v2, cuya base ultima es Qwen/Qwen3-8B.
La innovacion tecnica del linaje es la abliteracion: se ortogonaliza la direccion de rechazo de los pesos de un modelo instruct-tuneado para eliminar las negativas ante ciertas instrucciones, manteniendo coherencia en tareas ordinarias. La cuantizacion se ha realizado con mlx_lm.convert en 4 bits con group size 64. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en ingles.
- Respuesta a instrucciones que un modelo instruct-tuneado estandar rechazaria, al estar abliterated.
- Coherencia mantenida en tareas ordinarias de conversacion.
- Razonamiento y generaciones multi-turno (segun el pipeline text-generation y la plantilla de chat).
- Uso mediante plantilla de chat (`apply_chat_template`) con roles user/assistant.
- Compatibilidad con LM Studio y otras herramientas que leen modelos MLX.
- Soporte de tool calling y agentes: no detallado en la informacion disponible, aunque el modelo se promociona como participante en el leaderboard Agent-12 de agentes locales.
- Capacidades de vision, audio ni modo thinking: no disponible.

## Casos de uso
- Asistente conversacional local en Mac: se ejecuta con mlx_lm.generate o mlx_lm.chat sobre cualquier Mac con 16 GB de RAM unified, sin API key ni conexion a la nube.
- Agentes locales sobre Apple Silicon: integrado en Claude Code Local como uno de los modelos disponibles para ejecutar tareas de agente en local con un servidor Anthropic-API nativo en MLX.
- Prototipado de chatbot en LM Studio: carga directa del modelo MLX para probar flujos conversacionales en escritorio sin necesidad de GPU dedicada.
- Generacion de texto en aplicaciones Python: uso de `load` y `generate` de mlx_lm para incrustar el modelo en scripts o servicios locales.
- Evaluacion de modelos abliterated en investigacion: permite comparar el comportamiento sin rechazo frente a Qwen3-8B estandar en tareas controladas.
- Inferencia offline en entornos sin red: al estar todo en disco (4.6 GB), es adecuado para entornos aislados o de privacidad estricta donde no se quiere enviar datos a servicios externos.
- Pruebas de benchmark local de agentes: participa en el leaderboard Agent-12 que evalua tareas de agente reales por sistema de ficheros sobre el mismo hardware.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: 4.6 GB en disco; la model card indica 16 GB de RAM unified como uso comodo en Mac.
- GPU: no requiere GPU dedicada; disenado para Apple Silicon (M1, M2, M3, M4, M5).
- Consumer GPU: apto para ejecucion en GPU Apple Silicon integradas; no se indica compatibilidad con GPU NVIDIA por tratarse de formato MLX.
- Despliegue: mlx-lm (CLI y Python), LM Studio y cualquier runtime que lea modelos MLX. No soporta vLLM, llama.cpp, Ollama con GGUF ni TGI, ya que el formato es MLX safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx | 8B | no disponible | MLX safetensors 4-bit | apache-2.0 | HF (divinetribe) |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | no disponible | safetensors | apache-2.0 | HF (huihui-ai) |
| Qwen/Qwen3-8B | 8B | no disponible | safetensors | apache-2.0 | HF (Qwen) |
| Llama 3.3 70B abliterated MLX (misma coleccion) | 70B | no disponible | MLX | no disponible | HF (divinetribe) |

La diferencia principal frente al modelo abliterated original es el formato MLX 4-bit que reduce el requisito a 4.6 GB y permite ejecucion en Mac sin GPU; frente a Qwen3-8B estandar, elimina las negativas de rechazo a costa de no ofrecer las salvaguardas del instruct-tuneado.

## Limitaciones y advertencias
- Es un modelo sin censura: responde a instrucciones que un modelo estandar rechazaria, por lo que el usuario es responsable del uso y del cumplimiento de la licencia y la legislacion aplicable.
- Riesgo de alucinacion no evaluado en la informacion disponible; se recomienda verificacion en produccion.
- Idioma declarado unicamente ingles; no se garantiza calidad multilingue.
- Longitud de contexto no documentada en la informacion disponible.
- Cuantizacion 4-bit: puede degradar calidad frente al modelo original en tareas exigentes.
- Restriccion de plataforma: solo ejecutable en runtime MLX (Apple Silicon); no es directamente usable en GPU NVIDIA sin reconversion a otro formato.
- Licencia apache-2.0 heredada del modelo base; revisar obligaciones de atribucion del linaje (Qwen, huihui-ai, divinetribe).
- El recuento de parametros del repo no esta verificado; el tamano 8B proviene del nombre del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion Abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
