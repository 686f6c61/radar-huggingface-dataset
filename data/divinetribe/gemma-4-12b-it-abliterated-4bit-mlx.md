# divinetribe/gemma-4-12B-it-abliterated-4bit-mlx

## Resumen

Gemma 4 12B it abliterated 4bit MLX es una cuantización en 4 bits del modelo abliterado `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, empaquetada en formato MLX para ejecución local en Apple Silicon. La publica el usuario divinetribe y está pensada para su uso en Macs con memoria unificada moderada (el autor indica que funciona con holgura en un Mac de 32 GB y es viable en uno de 24 GB), sin depender de la nube ni de claves de API.

El modelo base es una variante "abliterated" de Gemma 4 de 12.000 millones de parámetros: la abliteración suprime la dirección interna de rechazo del modelo para que no se niegue a peticiones benignas pero controvertidas, según la propia model card. No se trata de una mejora de capacidades, sino de un cambio de comportamiento. La cuantización es de 4 bits con tamaño de grupo 64, generada con mlx-vlm, y el repositorio ocupa 11,0 GB.

Su relevancia radica en que permite ejecutar un modelo de 12B en hardware de consumo de Apple con una huella de memoria reducida, integrado en el stack `claude-code-local` del autor como alternativa local a APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (unified), convertida con mlx-vlm |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma |
| Formato de pesos | MLX (safetensors), librería mlx / mlx-lm / mlx-vlm |

## Arquitectura y entrenamiento

La model card indica que se trata de una arquitectura Gemma 4 (unified) convertida mediante mlx-vlm y cuantizada a 4 bits con tamaño de grupo 64. El modelo base es `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, una versión abliterated de Gemma 4 12B instruida. La abliteración, realizada por OpenYourMind, suprime la dirección de rechazo del modelo; la conversión a MLX y la cuantización las realiza divinetribe.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cuantización MLX y la abliteración.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation).
- Comportamiento "uncensored": la abliteración reduce los rechazos ante peticiones benignas pero controvertidas, según el autor.
- Ejecución local en Apple Silicon mediante MLX, sin nube ni API key.
- Integración como backend en el stack `claude-code-local` (servidor nativo MLX con API de Anthropic).
- No se documentan capacidades de visión, audio, tool calling, agentes o razonamiento multi-paso en la información disponible.
- Multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Asistente de código local en Mac: el modelo puede ejecutarse con `mlx_vlm.generate` o como backend de `claude-code-local`, permitiendo flujos de generación y edición de código sin salida a la nube en equipos Apple Silicon de 24-32 GB.
- Prototipado y experimentación con LLM en local: útil para desarrolladores que quieran probar un modelo de 12B cuantizado a 4 bits en un MacBook sin depender de servicios externos.
- Generación de texto conversacional en inglés con contexto de privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para tareas donde los datos no deben salir del equipo.
- Evaluación de modelos abliterated: sirve como referencia para comparar el comportamiento de un Gemma 4 12B con y sin supresión de la dirección de rechazo.
- Integración en pipelines de agentes locales: el autor lo presenta como "fighter" en su leaderboard de agentes locales, por lo que puede usarse en tareas de agente evaluadas por el sistema de ficheros.
- Despliegue en entornos con memoria limitada: al ocupar 11 GB en disco y estar cuantizado a 4 bits, es una opción para Macs de 24 GB donde un modelo de 31B no cabe con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica que funciona con holgura en un Mac de 32 GB y es viable en uno de 24 GB; el repositorio ocupa 11,0 GB en disco.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada de 24 GB o superior, según el autor).
- GPU de consumo: no está pensado para GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon. No se documenta compatibilidad con CUDA.
- Opciones de despliegue: MLX (`mlx-vlm`, `mlx-lm`), y el stack `claude-code-local` del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-12B-it-abliterated-4bit-mlx | 12B | no disponible | 4 bits MLX (group 64) | gemma | Hugging Face (MLX) |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 12B | no disponible | pesos completos (base) | gemma | Hugging Face |
| Gemma 4 12B it (original) | 12B | no disponible | no disponible | gemma | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración suprime la dirección de rechazo: el modelo puede responder a peticiones controvertidas que un Gemma 4 estándar rechazaría. El autor advierte explícitamente de que no es una mejora de capacidades y de que se debe usar con responsabilidad.
- Riesgo de alucinación: no se documenta; al ser un modelo de 12B cuantizado a 4 bits, cabe esperar degradación respecto a la versión en precisión completa, aunque no hay datos en la información disponible.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible.
- Licencia: licencia Gemma, con las restricciones de uso comercial que establezca el upstream; el autor recuerda que el usuario sigue vinculado a la licencia Gemma original.
- Formato MLX: no es portable a GPUs NVIDIA/AMD sin reconversión; requiere Apple Silicon.
- Recuento de parámetros sin verificar: el propio repositorio advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Datos de la model card: las cifras de estrellas y descargas que aparecen en la model card (3,9k estrellas, 94,0k descargas globales, 4,6k descargas del modelo) proceden del autor y no están verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-12B-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Repositorio MLX: https://github.com/ml-explore/mlx
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Colección de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/multimodal-abliterated-mlx-vision-audio-6a7ecb01ba8283a90b0ca55b
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
