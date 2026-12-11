# donedynamics/Qwen4-35B-A3B-MLX-bf16

## Resumen

Qwen4-35B-A3B-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La conversión la firma el usuario donedynamics y está optimizada específicamente para ejecutarse en Apple Silicon mediante la librería MLX. El modelo original combina 35.000 millones de parámetros totales con solo 3.000 millones activos por token, lo que permite un rendimiento de decodificación muy superior al de un transformer denso de tamaño equivalente.

La relevancia de esta ficha radica en dos aspectos. Primero, es una de las primeras adaptaciones prácticas de la arquitectura `qwen4_moe` al ecosistema MLX, con soporte para decodificación especulativa mediante la cabeza de predicción multi-token (MTP) de Qwen. Segundo, el autor documenta con detalle una receta de cuantización no trivial: una cuantización uniforme a 4 bits degrada la perplejidad del modelo en aproximadamente un tercio, por lo que se preservan en bf16 los mezcladores de hiperconexión y se elevan a 8 bits los embeddings y la `lm_head`.

El modelo soporta una ventana de contexto de 1.048.576 tokens y está pensado exclusivamente para texto. Esta build concreta ocupa 111,1 GB en disco y requiere hardware Apple Silicon de gama alta (M3 Ultra con 512 GB en las mediciones publicadas). La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa y cuatro flujos residuales con hiperconexiones |
| Parametros totales | 56.376.690.595 (según safetensors); el autor declara 35B nominales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica además 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, diseñado para mantener un coste de cómputo bajo por token pese al tamaño total del modelo. Una innovación estructural destacable son las hiperconexiones: cuatro flujos residuales que se mezclan mediante módulos específicos, y que según el autor son especialmente sensibles a la cuantización agresiva. El modelo incorpora además una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que permite decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La conversión a MLX mantiene el checkpoint en el layout de runtime de oMLX, y la rama de `mlx-lm` fijada en los requisitos lee ese mismo layout ignorando la cabeza MTP.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que soporta modo de razonamiento (etiquetas think) activado por defecto.
- Razonamiento multi-paso: el modo thinking permite cadenas de razonamiento antes de la respuesta final, desactivable con `enable_thinking=False`.
- Generación de código, matemáticas y salida estructurada (JSON) verificadas en las pruebas de sanidad del autor (6/6 en aritmética, turco, ruso, código, JSON e instrucciones).
- Decodificación especulativa mediante la cabeza MTP, con tasas de aceptación de borradores del 92 % en prompts de 4K y del 100 % en tareas de copy edit.
- Capacidades multilingües: las pruebas de sanidad incluyen turco y ruso, aunque no se detalla la cobertura completa de idiomas.
- Modelo exclusivamente de texto: no procesa imágenes (el autor remite a la variante VL para visión).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac de gama alta: con 1M de tokens de contexto y 47,2 tok/s en bf16, permite mantener sesiones largas con historial extenso sin truncar, adecuado para usuarios que priorizan privacidad y ejecución local.
- Edición y revisión de documentos largos: el contexto de un millón de tokens permite cargar libros técnicos, bases de código o expedientes completos y hacer preguntas sobre ellos en una sola pasada.
- Generación de código asistida en el escritorio: las pruebas de sanidad confirman salida de código correcta, y la integración con oMLX vía API compatible con OpenAI facilita conectarla a editores o scripts.
- Razonamiento matemático y análisis paso a paso: el modo thinking por defecto produce cadenas de razonamiento útiles para problemas que requieren descomposición, como cálculo o verificación de resultados.
- Prototipado de agentes con decodificación especulativa: activando MTP se alcanzan 124,4 tok/s en prompts de 4K y 248,7 tok/s en tareas de reescritura, lo que reduce la latencia en bucles de agente.
- Extracción de información estructurada: la verificación de salida JSON en las pruebas de sanidad respalda su uso en pipelines que necesitan respuestas parseables a partir de texto no estructurado.
- Evaluación e investigación de arquitecturas MoE en Apple Silicon: sirve como banco de pruebas para estudiar el impacto de la cuantización en arquitecturas con hiperconexiones, gracias a la receta documentada y a los scripts publicados.

## Benchmarks y rendimiento

El autor publica mediciones de decodificación, prefill, memoria y perplejidad sobre un Mac Studio con M3 Ultra de 512 GB, macOS 26.5.2 y `mlx` 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Rendimiento con la cabeza MTP (build bf16, M3 Ultra, oMLX):

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de borradores |
|---|---|---|---|---|---|
| 4K | off | 63,5 tok/s | 124,4 tok/s | 1,96x | 92 % |
| copy edit | off | 64,3 tok/s | 248,7 tok/s | 3,87x | 100 % |

El autor advierte que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmarks. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 113,6 GB de pico a 16K de contexto en bf16; la build de 4 bits baja a 38,3 GB y la de 8 bits a 61,6 GB.
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se hicieron en un M3 Ultra con 512 GB de memoria unificada. No se documentan pruebas en A100, H100 ni RTX 4090, ya que MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: la build de 4 bits (35,7 GB) podría caber en Mac con 64 GB de memoria unificada; bf16 exige 128 GB o más.
- Despliegue: `mlx-lm` (rama `qwen4-moe` fijada al commit `7b35ab57159442082a64f0a8282ea61b4940cd17`) y oMLX con API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,2 tok/s en decodificación bf16, 43,0 tok/s a 16K de contexto, prefill de 2605,9 tok/s a 16K; con MTP hasta 248,7 tok/s en tareas de copy edit.
- Requisito software: `mlx-lm` 0.32.2 no reconoce la arquitectura `qwen4_moe`; es necesario instalar la rama del PR ml-explore/mlx-lm#2140 y pasar `trust_remote_code` por el tokenizer de código remoto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-bf16 | 56,4B (safetensors) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B (base) | 35B nominales | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX-4bit | 35B nominales | 3B | 1.048.576 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-MLX-8bit | 35B nominales | 3B | 1.048.576 | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otros fabricantes en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no procesa imágenes ni audio; para visión hay que usar la variante VL del mismo autor.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta final.
- La arquitectura `qwen4_moe` no está soportada por `mlx-lm` estable (0.32.2); requiere instalar una rama de un PR abierto, lo que implica riesgo de cambios incompatibles.
- El tokenizer es código remoto y exige `trust_remote_code`, con el riesgo de seguridad asociado.
- La cuantización uniforme a 4 bits degrada la perplejidad aproximadamente un tercio (de 8,913 a 11,945); la receta publicada mitiga el problema pero no lo elimina del todo.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática detallada; las pruebas de sanidad son solo seis prompts cortos.
- El despliegue está limitado a Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni otros backends.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina y no constituyen una suite de benchmarks reproducible a gran escala.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de builds y scripts: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
