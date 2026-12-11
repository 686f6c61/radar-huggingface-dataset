# donedynamics/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversión a 8 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La conversión la mantiene el usuario donedynamics y está pensada específicamente para ejecución en Apple Silicon mediante la librería MLX. El modelo original combina 35 000 millones de parámetros con 3 000 millones activos por token, una ventana de contexto de 1 048 576 tokens y una arquitectura de atención híbrida lineal/dispersa.

El interés de esta ficha está en que no se trata de una cuantización estándar: el autor documenta que una conversión uniforme a 4 bits destruye aproximadamente un tercio de la perplejidad del modelo en esta arquitectura, y por ello la receta de 8 bits (uniforme, ya que a este nivel coincide con bf16) preserva la calidad casi intacta (perplejidad 8,92 frente a 8,913 en bf16). Es una opción relevante para quien quiera servir el modelo en un Mac Studio o similar sin renunciar a la fidelidad del original.

El checkpoint ocupa 59 GB en disco y requiere una rama específica de mlx-lm todavía no fusionada, además de código remoto para el tokenizador. Incluye la cabeza de predicción multi-token (MTP) de Qwen, que acelera la decodificación de forma significativa cuando se activa en el runtime oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (qwen4_moe) |
| Parametros totales | 56 376 690 595 (según safetensors); 35B nominales en la denominación del modelo base |
| Parametros activos | 3B por token (aproximado, según denominación A3B) |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | No disponible (la model card no los detalla; la prueba de cordura incluye turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere trust_remote_code para el tokenizador |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida que combina capas de atención lineal con capas de atención dispersa, lo que permite sostener un contexto de 1 048 576 tokens con un coste de memoria y cómputo contenido. La arquitectura interna se organiza en cuatro flujos residuales que se mezclan mediante módulos denominados hyper-connection mixers; estos módulos son precisamente los que más sufren con una cuantización agresiva y los que el autor mantiene en bf16 en su receta de 4 bits. El checkpoint incluye además una cabeza de predicción multi-token (MTP) de Qwen, compuesta por una capa MoE y 31 tensores, publicada por el equipo Qwen el 2026-12-07.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable del build es doble: por un lado, la receta de cuantización selectiva (mixers en bf16, embeddings y lm_head en 8 bits, grupo 32 en el resto) que en 4 bits recupera la perplejidad de 11,945 a 8,926; por otro, la decodificación especulativa mediante la cabeza MTP, que redacta varios tokens por adelantado y los verifica en una sola pasada del modelo completo, garantizando que cada token emitido sigue siendo elección del modelo principal.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que soporta modo de razonamiento (etiquetas think) activable o desactivable mediante enable_thinking.
- Razonamiento multi-paso cuando el modo thinking está activo; el autor advierte que con max_tokens pequeño puede devolver solo el razonamiento y ninguna respuesta.
- Generación de código: la prueba de cordura incluye un prompt de código verificado por subcadena.
- Aritmética y matemáticas básicas: incluida en las seis pruebas de cordura.
- Salida estructurada en JSON: verificada en las pruebas de cordura.
- Capacidades multilingües parciales: las pruebas de cordura incluyen turco y ruso, ambos superados; no hay lista oficial de idiomas.
- Decodificación especulativa con MTP: acelera la generación entre 1,73x y 3,46x según el tipo de prompt, con tasas de aceptación del 90 % al 96 %.
- Modelo solo texto: no procesa imágenes; el autor remite a la variante VL para visión.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) ejecutándose íntegramente en un Mac Studio con 512 GB de memoria unificada, sin depender de la nube.
- Edición y revisión de documentos extensos: gracias a la ventana de 1M tokens se puede cargar un libro o un repositorio completo y pedir resúmenes, reescrituras o correcciones de estilo; el prompt de "copy edit" del autor alcanza 390 tok/s con MTP activado.
- Generación de código en local: útil para autocompletado y revisión en entornos de desarrollo sin conexión, con la salvedad de que no se documenta tool calling.
- Prototipado de agentes con razonamiento: el modo thinking permite cadenas de razonamiento explícitas que pueden orquestarse desde un script Python mediante mlx-lm.
- Procesamiento por lotes de textos largos en investigación: la perplejidad casi idéntica a bf16 (8,92 frente a 8,913) hace que este build sea adecuado para tareas de evaluación lingüística donde la fidelidad importa.
- Servicio con API compatible con OpenAI: mediante oMLX (`omlx serve`) se expone el modelo como endpoint, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Experimentación con decodificación especulativa: el checkpoint incluye la cabeza MTP, lo que lo convierte en banco de pruebas para estudiar el equilibrio entre velocidad y aceptación de borradores.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento y perplejidad en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Rendimiento con la cabeza MTP activada (oMLX, M3 Ultra):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 110,8 tok/s | 191,5 tok/s | 1,73x | 90 % |
| copy edit | off | 112,9 tok/s | 390,4 tok/s | 3,46x | 96 % |

El autor advierte que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmarks. No se publican resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 61,6 GB de pico a 16K de contexto para el build de 8 bits; 59 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se hicieron en un M3 Ultra con 512 GB. No hay datos para A100, H100 ni RTX 4090, y el formato MLX no está pensado para CUDA.
- Cabe en GPU de consumo: no en el sentido habitual (24 GB o menos); requiere un Mac con al menos 64 GB de memoria unificada para contextos moderados y bastante más para contextos largos.
- Opciones de despliegue: mlx-lm (rama qwen4-moe del PR ml-explore/mlx-lm#2140, instalable desde el fork de jundot), oMLX con API compatible con OpenAI, y el script de conversión del autor para reproducir la receta.
- Latencia y throughput: 52,3 tok/s en decodificación y 2606,3 tok/s en prefill a 16K con 8 bits; hasta 191,5 tok/s en decodificación con MTP a 4K de prompt y 390,4 tok/s en tareas de edición de copia.
- Requisito adicional: `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar` y `trust_remote_code` para el tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad (decodificacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit (este) | 56,4B totales / 3B activos | 1 048 576 | 52,3 tok/s (191,5 con MTP) | Apache 2.0 | Hugging Face, requiere rama de mlx-lm |
| Qwen4-35B-A3B-MLX-4bit (mismo autor) | 56,4B totales / 3B activos | 1 048 576 | 61,3 tok/s | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX-bf16 (mismo autor) | 56,4B totales / 3B activos | 1 048 576 | 47,2 tok/s | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 56,4B totales / 3B activos | 1 048 576 | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El soporte de la arquitectura qwen4_moe no está en la versión publicada de mlx-lm (0.32.2); requiere instalar una rama no fusionada, lo que implica riesgo de cambios incompatibles.
- El tokenizador es código remoto: hay que pasar trust_remote_code, con el riesgo de seguridad que ello conlleva.
- El modo thinking está activado por defecto en la plantilla de chat; con max_tokens bajo puede devolver solo razonamiento y ninguna respuesta.
- Modelo solo texto: no procesa imágenes ni audio.
- No se documenta lista de idiomas ni evaluación multilingüe sistemática; las pruebas de cordura cubren solo turco y ruso.
- Riesgo de alucinación inherente a los modelos generativos; el autor no publica evaluaciones de veracidad.
- Las mediciones de rendimiento provienen de una sola máquina y ejecuciones únicas; no deben extrapolarse a otros equipos.
- El tamaño real en safetensors (56,4B parámetros) difiere de la denominación comercial de 35B del modelo base, lo que puede confundir al estimar requisitos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Fork de mlx-lm usado: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados en bruto: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
