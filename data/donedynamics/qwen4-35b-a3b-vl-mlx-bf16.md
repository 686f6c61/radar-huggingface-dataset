# donedynamics/Qwen4-35B-A3B-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-VL-MLX-bf16 es una conversion a formato MLX en bf16 del modelo Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y convertido para Apple Silicon por el usuario donedynamics. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, disenado para tareas multimodales de imagen-texto, generacion de texto, razonamiento y codigo. Su rasgo mas distintivo es una ventana de contexto de 1.048.576 tokens combinada con una arquitectura de atencion hibrida lineal/dispersa.

La relevancia de esta ficha concreta reside en que es una build MLX optimizada para hardware Apple Silicon, no una simple conversion generica. El autor documenta que una cuantizacion uniforme a 4 bits degrada gravemente la perplejidad de esta arquitectura, por lo que la receta de cuantizacion preserva en bf16 los mezcladores de hiperconexion y mantiene la torre de vision sin cuantizar. La build bf16 aqui descrita ocupa 112 GB en disco y alcanza 46,6 tok/s de decodificacion en un M3 Ultra.

El modelo conserva capacidades de vision (pipeline image-text-to-text) y un modo de razonamiento con etiquetas think. Depende de una rama no fusionada de mlx-lm para funcionar, lo que condiciona su adopcion en produccion. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida lineal/dispersa (qwen4_moe) |
| Parametros totales | 55.964.571.376 (segun safetensors); 35B nominales, 3B activos |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parametros nominales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incorpora atencion hibrida que combina mecanismos lineales y dispersos, y una estructura de cuatro flujos residuales mezclados mediante modulos de hiperconexion. Dispone de una torre de vision para entrada de imagenes y de tablas de embeddings N-gram que se conservan y cuantizan junto al resto de pesos. La ventana de contexto alcanza 1.048.576 tokens.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card menciona que el modelo original incluye 31 tensores de cabeza de prediccion multi-token (MTP) que permitirian decodificacion especulativa, pero esta conversion MLX no los incluye, por lo que esa capacidad no esta disponible en esta build. La conversion se realizo con `mlx_lm.convert` sobre la rama `qwen4-moe-vision` de mlx-lm, copiando manualmente el tokenizer, la plantilla de chat y las configuraciones del preprocesador, ya que la herramienta no los traslada automaticamente.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking activado por defecto en la plantilla de chat; puede desactivarse con `enable_thinking=False`.
- Comprension de imagenes (image-text-to-text): la torre de vision se mantiene en bf16 en esta build.
- Generacion de codigo, con soporte de plantillas de chat para instrucciones.
- Capacidades multilingues: la model card cita pruebas de cordura en turco y ruso, aunque no se detalla la lista completa de idiomas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Salida estructurada tipo JSON (verificada en las pruebas de cordura del autor).

## Casos de uso

- Analisis de documentos largos: con 1M tokens de contexto, el modelo puede procesar manualmente completos, expedientes o bases de codigo extensas en una sola pasada sin fragmentacion.
- Asistencia sobre imagenes en local: la torre de vision permite describir, clasificar o extraer informacion de capturas, diagramas y fotografias directamente en un Mac, sin enviar datos a la nube.
- Desarrollo de codigo en estaciones Apple: integrable en editores y flujos de trabajo locales mediante mlx-lm, aprovechando el modo thinking para tareas de refactorizacion o depuracion.
- Prototipado e investigacion en Apple Silicon: util para experimentar con arquitecturas MoE hibridas y contextos largos en hardware de sobremesa de Apple.
- Procesamiento por lotes confidencial: al ejecutarse en local, resulta adecuado para datos sensibles que no pueden salir del dispositivo.
- Evaluacion comparativa de cuantizaciones: las builds 4/6/8-bit y bf16 del mismo autor permiten medir el impacto de la cuantizacion en perplejidad y velocidad sobre la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de rendimiento de inferencia y perplejidad realizadas por el autor en un Mac Studio con M3 Ultra de 512 GB:

| Build | Tamano | Decodificacion | Decod. @16K | Prefill @16K | Memoria pico | Perplejidad |
|---|---|---|---|---|---|---|
| 4-bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 |
| 6-bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 |
| 8-bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,920 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 |

La perplejidad de referencia bf16 es 8,913 ± 0,151 sobre 64 muestras fijas de 512 tokens. Las pruebas de cordura (aritmetica, turco, ruso, codigo, JSON e instrucciones) dieron 6/6 en todas las builds. En la prueba de vision sobre una imagen sintetica de 640x480, esta build acerto 4/4 elementos. Son mediciones de una sola ejecucion en una unica maquina, no una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada: 114,4 GB de pico a 16K de contexto para la build bf16; 39,2 GB para la 4-bit.
- GPU recomendadas: Apple Silicon de gama alta; el autor midio sobre M3 Ultra con 512 GB. No se documentan resultados en A100, H100 ni RTX 4090 para esta build MLX.
- Cabe en GPU de consumo: no en GPUs discretas convencionales por el formato MLX; en Apple Silicon requiere configuraciones de memoria unificada muy alta (la build bf16 necesita mas de 112 GB).
- Opciones de despliegue: mlx-lm con la rama `qwen4-moe-vision` (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030), mas `tiktoken` y `xgrammar`. No compatible con vLLM, llama.cpp ni Ollama en este formato.
- Latencia y throughput: 46,6 tok/s de decodificacion y 2606,6 tok/s de prefill a 16K en M3 Ultra; 42,7 tok/s de decodificacion a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-bf16 (esta ficha) | 55,96B (35B nominales) | ~3B | 1.048.576 | MLX safetensors bf16 | Apache-2.0 |
| Qwen4-35B-A3B-VL-MLX-4bit | mismo modelo | ~3B | 1.048.576 | MLX safetensors 4-bit | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales | ~3B | 1.048.576 | safetensors (formato original) | Apache-2.0 |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Depende de una rama no fusionada de mlx-lm; el comportamiento puede cambiar cuando se integre el pull request.
- No incluye la cabeza MTP, por lo que no hay decodificacion especulativa nativa en esta build.
- El modo thinking esta activado por defecto: con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final.
- La cuantizacion uniforme a 4 bits degrada la perplejidad en torno a un tercio en esta arquitectura; usar la receta del autor si se opta por 4 bits.
- Solo ejecutable en Apple Silicon mediante MLX; no hay soporte para GPUs NVIDIA ni para motores como vLLM o llama.cpp en este formato.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; las pruebas de cordura solo cubren turco y ruso ademas del ingles.
- Requiere `trust_remote_code` por el tokenizer de codigo remoto.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Pull request de mlx-lm con soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
