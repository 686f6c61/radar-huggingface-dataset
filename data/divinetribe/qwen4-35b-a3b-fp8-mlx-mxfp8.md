# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una conversion a formato MLX en cuantizacion mxfp8 (8 bits con escalado microscopico) del modelo mixto Qwen4-35B-A3B publicado por el equipo Qwen. La lleva a cabo el usuario divinetribe (Matt Macosko, Nice Dreamz) a partir de los pesos oficiales en FP8 de Qwen, no desde los pesos bf16, y anade soporte de vision dentro del pipeline image-text-to-text de mlx-vlm. El modelo origen es un Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token, segun el nombre del checkpoint.

La relevancia de esta variante es practica: permite ejecutar un MoE de 35B en Macs con Apple Silicon directamente en MLX, con un pico medido de 61 GB de memoria unificada, lo que exige un equipo de 96 GB o mas. El autor reporta un 94,30% de exito en una bateria propia de 16 tareas empresariales, con 43,7 tokens/s de decodificacion y unos 2.050 tokens/s de procesamiento de prompt, por delante de otras cuantizaciones de Qwen4 (8-bit con group size 32, 8-bit con MTP, 6-bit y 4-bit) y de modelos como DaisyRose-27B bf16 o Inkling 2 Mini. Se publica en diciembre de 2026 y se actualiza el 25 de diciembre de 2026, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (tipo qwen4_moe), transformer con vision integrada (pipeline image-text-to-text) |
| Parametros totales | 35.000 millones segun el identificador del modelo; alcance del recuento sin verificar en la ficha |
| Parametros activos | 3.000 millones segun el identificador del modelo (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (8 bits con microscaling), derivada de los pesos FP8 oficiales |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (8-bit), tamanos del repositorio 58,2 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un Mixture-of-Experts con 35B parametros totales y 3B activos por token que incorpora capacidades de imagen y texto. La ficha del autor no detalla la arquitectura interna (numero de expertos, capas, atencion, mecanismo de enrutado) ni el proceso de entrenamiento del modelo original (tokens de entrenamiento, composicion del dataset, RLHF o DPO), por lo que esos datos se consideran no disponibles.

Lo que si se describe es el procedimiento de conversion: se parte de la publicacion oficial de Qwen en FP8 y se transforma a MLX manteniendo la cuantizacion en 8 bits con escalado microscopico, en lugar de partir de bf16 y cuantizar a posteriori. Segun el autor, esto mantiene la distribucion de pesos mas cerca de lo que publico Qwen y explica la superioridad frente a las builds comunitarias de 8 bits con group size 32 probadas en la comparativa. Se requiere mlx-vlm 0.8.2 o superior por el soporte de qwen4_moe.

## Capacidades

- Generacion de texto en ingles: respuestas a prompts, redaccion y tareas generativas generales.
- Razonamiento y resolucion de problemas: implicito en el pipeline del modelo base y en las tareas de codigo y escritura juzgada de la bateria del autor.
- Generacion y verificacion de codigo: el autor reporta un 99,22% de acierto en los checks de codigo de su suite de 16 tareas.
- Vision: entrada de imagen y texto (pipeline image-text-to-text), soporte heredado de Qwen4-35B-A3B y de mlx-vlm.
- Ejecucion local en Apple Silicon sin conexion, dentro del ecosistema MLX.
- No se documenta en la informacion disponible si el modelo soporta tool calling, function calling, agentes, modo thinking ni idiomas distintos del ingles.

## Casos de uso

- Automatizacion de tareas empresariales sobre Mac de gran memoria: el autor lo evalua con 16 tareas de negocio (comprobacion de codigo y redaccion evaluada), con un 94,30% de resultado final; sirve como asistente interno que une generacion de codigo y redaccion en un mismo flujo local.
- Procesamiento de imagenes con descripcion o extraccion de texto: al ser un modelo image-text-to-text, permite clasificar, resumir o interpretar imagenes sin enviar datos a la nube, explotando el ancho de banda de 2.050 tokens/s de procesamiento de prompt.
- Asistente de programacion local con privacidad estricta: con 99,22% en los checks de codigo de la suite del autor, se puede usar para revisiones, generacion de fragmentos o comprobaciones que no deben salir de la maquina (el autor lo vincula al flujo claude-code-local).
- Redaccion y comunicaciones de atencion al cliente: la propia model card ejemplifica una respuesta a un cliente sobre el envio de un pedido; el modelo puede generar borradores y clasificar consultas por lotes.
- Evaluacion de neuromo de modelos cuantizados: sirve como referencia de calidad de la cuantizacion mxfp8 frente a 6-bit y 4-bit antes de decidir que build desplegar en produccion.
- Prototipado de aplicaciones multimodales en macOS: el modelo se invoca con `python -m mlx_vlm.generate` y se integra en scripts Python bajo PyTorch local; sirve para demos o herramientas de escritorio que combinen imagen y texto.
- Procesamiento por lotes en local: con 43,7 tokens/s de decodificacion en una Mac M5 de 128 GB, es viable ejecutar tareas por lotes de baja concurrencia que no requieren latencia de servidor.

## Benchmarks y rendimiento

El autor publica una comparativa propia de 16 tareas empresariales ejecutadas en una Mac M5 con 128 GB de memoria unificada, con los mismos prompts y ajustes:

| Puesto | Modelo | Final | Codigo | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Este build (Qwen4 FP8 oficial a MLX mxfp8) | 94,30% | 99,22% | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (group size 32) | 91,41% | 97,35% | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36% | 97,20% | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47% | 96,72% | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66% | 97,16% | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66% | 92,66% | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78% | 95,94% | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72% | 88,62% | 6,1 | 63,0 min | 35,6 GB |

Velocidad reportada para este build: 43,7 tokens/s en decodificacion y unos 2.050 tokens/s en procesamiento de prompt. 15 de las 16 tareas se completaron de forma perfecta. No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: requiere una Mac con 96 GB o mas de memoria unificada. El autor midio un pico de 61,0 GB, por lo que no cabe en un Mac de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (equipo de prueba: Mac M5 de 128 GB). No aplica a GPUs de NVIDIA en su formato actual; el repositorio pesa 58,2 GB de safetensors en MLX.
- No cabe en GPU de consumo: ni en RTX 4090 (24 GB) ni en equipos de 64 GB de memoria unificada. El propio autor advierte que no entra en un Mac de 64 GB.
- Despliegue: mlx-vlm 0.8.2 o superior, con comando `python -m mlx_vlm.generate --model divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8 --trust-remote-code`. Ejemplo de uso: `--max-tokens 512`.
- Latencia y throughput: 43,7 tokens/s de decodificacion y aproximadamente 2.050 tokens/s de procesamiento de prompt en una Mac M5 de 128 GB; 39,0 minutos para completar la bateria de 16 tareas.
- Opciones de despliegue no MLX (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato concreto de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Resultado en suite del autor | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MLX-mxfp8 (este) | 35B totales / 3B activos | mxfp8 8-bit | 94,30% | 61,0 GB | Apache-2.0 | Hugging Face (divinetribe) |
| Qwen4 8-bit (group size 32) | 35B totales / 3B activos | 8-bit | 91,41% | 67,1 GB | Apache-2.0 (base) | Hugging Face, comunidad |
| Qwen4 6-bit | 35B totales / 3B activos | 6-bit | 89,47% | 48,6 GB | Apache-2.0 (base) | Hugging Face, comunidad |
| Qwen4 4-bit | 35B totales / 3B activos | 4-bit | 80,72% | 35,6 GB | Apache-2.0 (base) | Hugging Face, comunidad |
| DaisyRose-27B bf16 | 27B (nombre) | bf16 | 86,66% | 59,1 GB | no disponible | Hugging Face |
| Inkling 2 Mini | no disponible | no disponible | 84,78% | 32,6 GB | no disponible | Hugging Face |

El modelo base sin cuantizar es Qwen/Qwen4-35B-A3B, en FP8 oficial; no se dispone de datos comparativos del original en esta informacion.

## Limitaciones y advertencias

- Solo soporta ingles como idioma declarado en la ficha; no hay informacion sobre calidad en castellano u otros idiomas.
- Requiere 96 GB o mas de memoria unificada en Apple Silicon; con 64 GB no se puede cargar.
- El requisito de confianza total en codigo remoto (se invoca con `--trust-remote-code`), lo que implica ejecutar codigo del repositorio.
- La ficha no documenta longitud de contexto, soporte de tool calling ni modo de razonamiento, por lo que no debe asumirse ninguna de esas capacidades en produccion.
- Los resultados de rendimiento proceden de una suite propia del autor (16 tareas de negocio) y no de benchmarks estandar publicados; deben tratarse como evidencia indicativa, no concluyente.
- Los datos de parametros se derivan del identificador del modelo y de la model card, y la propia plataforma indica que el alcance del recuento de parametros no esta verificado; no deben usarse para inferir tamanos de pesos o de VRAM.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o hallucination en la informacion disponible.
- Licencia Apache-2.0, igual que el modelo original de Qwen; no se documentan restricciones adicionales de uso comercial en la ficha.
- Los modelos comparados (DaisyRose-27B, Inkling 2 Mini, builds de Qwen4) son de terceros y su licencia o detalles tecnicos no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de codigo: https://github.com/nicedreamzapp/claude-code-local
- Suite de pruebas de negocio: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Video de la comparativa: https://youtu.be/1SsXcPZ0HgQ
- Articulo con resultados completos: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
