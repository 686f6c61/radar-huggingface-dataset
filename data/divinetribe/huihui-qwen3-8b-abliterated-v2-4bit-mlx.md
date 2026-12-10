# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversion a formato MLX de 4 bits del modelo huihui-ai/Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva de Qwen/Qwen3-8B. La publica el usuario divinetribe, que no entrena ni modifica los pesos mas alla de la cuantizacion, sino que empaqueta el trabajo de abliteracion de huihui-ai en un formato optimizado para Apple Silicon. El objetivo es claro: ofrecer un modelo de 8.190 millones de parametros que quepa y funcione con comodidad en un Mac de 16 GB de RAM, sin nube, sin clave de API y sin censura en las respuestas.

La relevancia de esta ficha esta en su naturaleza de artefacto de despliegue: no aporta arquitectura nueva, sino una ruta concreta para ejecutar Qwen3-8B en local sobre hardware Apple. Ocupa 4,6 GB en disco, emplea cuantizacion afina de 4 bits con grupo de 64 y se carga con la libreria mlx-lm o con LM Studio. La abliteracion elimina la direccion de rechazo de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estandar declinaria.

Conviene subrayar que se trata de un modelo sin censura, con las implicaciones eticas y legales que ello conlleva, y que su licencia declarada es Apache 2.0, heredada del modelo base. La model card solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (36 capas) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afina (affine), tamano de grupo 64, via mlx_lm.convert |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (no GGUF, no llama.cpp) |
| Tamano en disco | 4,6 GB |
| Libreria | mlx-lm |
| Modelo base | huihui-ai/Huihui-Qwen3-8B-abliterated-v2 (abliterado), Qwen/Qwen3-8B |
| Hardware objetivo | Apple Silicon (M1, M2, M3, M4, M5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B: un transformer denso de 36 capas con 8.190 millones de parametros. Sobre esa base, huihui-ai aplico una abliteracion que ortogonaliza la direccion de rechazo fuera de los pesos, de manera que el modelo mantiene la coherencia en tareas ordinarias pero deja de declinar instrucciones que un modelo instruct convencional rechazaria. divinetribe no reentrena ni hace ajuste fino: solo convierte los pesos a MLX con cuantizacion afina de 4 bits y grupo de 64 mediante mlx_lm.convert.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica de este artefacto es puramente de despliegue: empaquetar un modelo de 8B en 4,6 GB para inferencia on-device en Apple Silicon, sin dependencia de CUDA ni de llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Respuestas a instrucciones que un modelo instruct estandar declinaria, gracias a la abliteracion de la direccion de rechazo.
- Coherencia mantenida en tareas ordinarias pese a la eliminacion de la censura.
- Carga en LM Studio y en cualquier herramienta que lea modelos MLX.
- Ejecucion 100% on-device en Macs con chip M1 a M5, sin nube ni clave de API.
- Integracion como backend en Claude Code Local mediante un servidor MLX nativo de API de Anthropic (segun la model card).
- Soporte de plantilla de chat (apply_chat_template) para prompts con roles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido, aunque al derivar de Qwen3 podrian estar presentes en el modelo base.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo gestiona dialogos multi-turno en ingles con plantilla de chat, sin enviar datos a la nube, lo que lo hace adecuado para entornos con requisitos de privacidad.
- Agente de codigo on-device: la model card lo situa como uno de los modelos de Claude Code Local, ejecutando tareas de agente sobre el sistema de archivos mediante un servidor MLX nativo de API de Anthropic en Apple Silicon.
- Prototipado rapido en portatil: con 4,6 GB en disco y carga comoda en 16 GB de RAM, permite iterar sobre prompts y flujos sin aprovisionar GPU.
- Investigacion sobre alineacion y censura: al ser un modelo abliterado, sirve para estudiar como varia el comportamiento al eliminar la direccion de rechazo, comparandolo con Qwen3-8B estandar.
- Generacion de contenido sin restricciones en entornos controlados: util para pruebas de red teaming y evaluacion de salvaguardas, siempre con supervision y cumplimiento legal.
- Despliegue en LM Studio para uso de escritorio: se carga directamente en LM Studio y otras herramientas compatibles con MLX, sin configuracion de servidores CUDA.
- Educacion y demostraciones: explicar conceptos (el ejemplo de la model card es la entrelazacion cuantica a un nino de 12 anos) en local, sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,6 GB en disco; la model card indica que 16 GB de RAM en Mac es "comodo".
- GPU recomendadas: no aplica GPU dedicada; requiere Apple Silicon (M1, M2, M3, M4, M5).
- Cabe en consumer: si, en cualquier Mac moderno con al menos 16 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (CLI y API Python), LM Studio y cualquier herramienta que lea modelos MLX. No es compatible con llama.cpp, GGUF, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx (este) | 8,19B | no disponible | MLX safetensors 4 bits | apache-2.0 | Hugging Face, 2.166 descargas |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | no disponible | safetensors (sin cuantizar) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8,19B | no disponible | safetensors | apache-2.0 | Hugging Face |

La diferencia principal frente a los dos anteriores es el formato: este artefacto esta cuantizado a 4 bits en MLX para Apple Silicon, mientras que los otros son pesos completos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina la direccion de rechazo, por lo que puede generar contenido que un modelo estandar declinaria. El usuario es responsable del uso y del cumplimiento legal.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; al ser un modelo generativo de 8B, la alucinacion es esperable.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se especifica la longitud de contexto soportada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del trabajo de abliteracion de huihui-ai.
- Plataforma: solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en llama.cpp/GGUF.
- Cuantizacion: la perdida de calidad por 4 bits afina no esta cuantificada en la informacion disponible.
- Procedencia: es una conversion de terceros; el mantenimiento y la trazabilidad dependen de divinetribe, no del autor original.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
