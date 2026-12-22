# DavidAkh/Nemotron-Labs-Diffusion-8B-MLX

## Resumen

Nemotron-Labs-Diffusion-8B-MLX es una conversión no oficial a MLX en precisión fp16 del modelo nvidia/Nemotron-Labs-Diffusion-8B, realizada por el usuario DavidAkh para ejecutarse en Apple Silicon. El modelo original emplea una arquitectura de difusión para generación de texto (en lugar de la decodificación autorregresiva clásica), combinada con un LoRA drafter de NVIDIA que habilita decodificación especulativa. El port incluye los pesos convertidos de bf16 a fp16, el LoRA drafter sin modificar y los ficheros de configuración y tokenizador del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B parámetros con generación por difusión y decodificación especulativa en hardware Apple Silicon, con un rendimiento medido de 41,0 tokens/s en un M2 Max de 32 GB, lo que supone una aceleración de 1,97x frente a la generación token a token. No obstante, los pesos requieren código de inferencia y kernels Metal propios (no cargan en `mlx-lm`), lo que limita su adopción a usuarios dispuestos a compilar y ejecutar el repositorio de inferencia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (nemotron_labs_diffusion) con LoRA drafter para decodificación especulativa |
| Parametros totales | 8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (este repo); existe variante 4-bit en repo separado |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (fp16, convertidos desde bf16) + LoRA drafter en `linear_spec_lora/` |

## Arquitectura y entrenamiento

El modelo base es nvidia/Nemotron-Labs-Diffusion-8B, un modelo de generación de texto por difusión de 8B parámetros. En lugar de predecir el siguiente token de forma autorregresiva, la generación por difusión produce bloques de tokens mediante un proceso iterativo de denoising. Sobre este modelo se aplica un LoRA drafter de NVIDIA que actúa como modelo especulativo para acelerar la generación: el drafter propone bloques de tokens (bloque de 8 en los benchmarks) que el modelo principal verifica en paralelo.

El port a MLX convierte los pesos de bf16 a fp16 y requiere kernels Metal e implementación de inferencia propios, disponibles en el repositorio GitHub del autor. La verificación frente a la implementación PyTorch de NVIDIA muestra que el token top coincide el 100% de las veces, con logits dentro del 0,3%. En modo especulativo, la salida coincide con la generación token a token en 6 de 10 prompts; en el resto divergen tras unas frases debido al redondeo en aritmética de 16 bits entre un bloque de 8 y un token único.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Generación por difusión de bloques de tokens con verificación paralela.
- Decodificación especulativa mediante LoRA drafter incluido.
- Rendimiento medido en tareas de matemáticas, código, listas, chat y prosa.
- Soporte de cuantización 4-bit en repositorio separado para Macs de 16 GB.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües ni visión en la información proporcionada.

## Casos de uso

- Generación de texto en local en Mac Apple Silicon: el modelo se ejecuta en un M2 Max de 32 GB con 41,0 tokens/s en modo especulativo, adecuado para asistentes personales y prototipos sin depender de la nube.
- Aceleración de inferencia mediante decodificación especulativa: el LoRA drafter incluido permite bloques de 8 tokens con hasta 3,06x de aceleración en matemáticas, útil para aplicaciones sensibles a la latencia.
- Investigación en modelos de difusión para texto: el port permite experimentar con generación no autorregresiva en hardware consumer Apple Silicon.
- Evaluación comparativa de implementaciones: la verificación frente a PyTorch (token top 100% coincidente, logits dentro de 0,3%) lo hace útil para validar conversiones MLX.
- Generación de código y matemáticas en local: los benchmarks muestran 49,4 tokens/s en código y 62,7 tokens/s en matemáticas en modo especulativo, adecuado para autocompletado y resolución de problemas en entornos sin conexión.
- Despliegue en Macs de 16 GB: la variante 4-bit del mismo autor permite ejecutar el modelo en equipos con menos memoria, para pruebas y demos.

## Benchmarks y rendimiento

Rendimiento medido en Mac Studio (M2 Max, 32 GB), 10 prompts (2 de código, matemáticas, chat, prosa y listas), hasta 256 tokens nuevos, decodificación greedy, bloque 8:

| Tarea | Un token por pasada (tokens/s) | Especulativo (tokens/s) | Aceleración |
|---|---|---|---|
| Matemáticas | 20,5 | 62,7 | 3,06x |
| Código | 20,5 | 49,4 | 2,41x |
| Listas | 20,1 | 41,9 | 2,08x |
| Chat | 20,5 | 32,3 | 1,58x |
| Prosa | 20,6 | 31,5 | 1,53x |
| **Total** | **20,8** | **41,0** | **1,97x** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 32 GB en Apple Silicon para la versión fp16 (según la model card); 16 GB para la variante 4-bit en repositorio separado.
- GPU recomendadas: Apple Silicon (M2 Max verificado en los benchmarks); no se dispone de datos para GPUs NVIDIA.
- Cabe en GPU consumer: sí, en Macs Apple Silicon con 32 GB (fp16) o 16 GB (4-bit).
- Opciones de despliegue: código de inferencia propio y kernels Metal del repositorio github.com/davidakh/Nemotron-Labs-Diffusion-8B-MLX; no carga en `mlx-lm`.
- Latencia y throughput: 41,0 tokens/s en modo especulativo y 20,8 tokens/s token a token en M2 Max de 32 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La única referencia disponible es el modelo base nvidia/Nemotron-Labs-Diffusion-8B (misma arquitectura, pesos en bf16, implementación PyTorch) y la variante 4-bit del mismo autor (DavidAkh/Nemotron-Labs-Diffusion-8B-MLX-4bit), que comparte arquitectura y licencia pero difiere en cuantización y requisitos de memoria.

## Limitaciones y advertencias

- Port no oficial: no está afiliado ni respaldado por NVIDIA.
- Requiere código de inferencia y kernels Metal propios; no es compatible con `mlx-lm`.
- Solo funciona en Apple Silicon; no hay soporte para GPUs NVIDIA u otras plataformas en este repositorio.
- La salida especulativa diverge de la generación token a token en 4 de 10 prompts por redondeo en fp16.
- Licencia NVIDIA Nemotron Open Model License: revisar restricciones de uso comercial antes de desplegar en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El recuento de parámetros (8B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Nemotron-Labs-Diffusion-8B-MLX
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Variante 4-bit: https://huggingface.co/DavidAkh/Nemotron-Labs-Diffusion-8B-MLX-4bit
- Repositorio de inferencia: https://github.com/davidakh/Nemotron-Labs-Diffusion-8B-MLX
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
