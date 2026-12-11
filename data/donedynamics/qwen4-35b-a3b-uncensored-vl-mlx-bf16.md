# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una edición con el mecanismo de rechazo ablacionado (abliterated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 56.823 millones de parámetros totales según los safetensors del repositorio, de los cuales unos 3.000 millones se activan por token, y con una ventana de contexto de 1.048.576 tokens.

El modelo conserva la torre de visión del original, por lo que admite entradas de imagen y texto (pipeline image-text-to-text), y mantiene la cabeza de predicción multi-token (MTP) de Qwen, que permite decodificación especulativa y acelera la generación. La relevancia de esta ficha radica en que el autor aporta mediciones concretas de velocidad, memoria y perplejidad para cada precisión (4, 6, 8 y bf16), algo poco habitual en conversiones comunitarias, y en que documenta explícitamente la receta de cuantización y la tasa de retención del rechazo ablacionado.

Es importante señalar que el modelo base Qwen4-35B-A3B y esta conversión no aparecen en fuentes públicas verificables más allá de la propia model card; los datos de arquitectura, entrenamiento y benchmarks que no constan en la información proporcionada se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica además 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card no detalla la lista) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) identificado en la model card como `qwen4_moe`, con cuatro flujos residuales combinados mediante módulos de hiperconexión (hyper-connection mixers). Activa aproximadamente 3.000 millones de parámetros por token sobre un total de 56.823 millones. Incorpora una torre de visión que se mantiene intacta en esta conversión y una cabeza de predicción multi-token (MTP) de una capa MoE con 31 tensores, que actúa como borrador para decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original Qwen4-35B-A3B, por lo que estos datos se consideran no disponibles. La edición Uncensored consiste en una ablación del comportamiento de rechazo (refusal-ablated) aplicada por OpenUncensored sobre el modelo base; el autor de esta conversión mide la retención de dicha ablación en cada precisión, un dato que los editores originales no habían cuantificado. La conversión a MLX preserva los pesos en bf16 y mantiene la torre de visión en bf16, ya que en una build VL 4-bit previa la cuantización de la torre provocaba errores de interpretación de formas.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text): la torre de visión se conserva y el autor verifica la detección de formas geométricas y texto en imágenes sintéticas (4/4 aciertos en su prueba).
- Razonamiento con modo thinking: la plantilla de chat razona por defecto y permite desactivarlo con `enable_thinking=False` para respuestas directas.
- Decodificación especulativa mediante la cabeza MTP, que según el autor eleva la velocidad de 62,1 a 122,3 tok/s en su hardware de prueba.
- Capacidades multilingües: la model card menciona pruebas de cordura en turco y ruso, pero no detalla la lista completa de idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo sin censura (abliterated/uncensored): el modelo ha sido editado para reducir el comportamiento de rechazo.

## Casos de uso

- Asistentes conversacionales con contexto muy largo: la ventana de 1.048.576 tokens permite mantener conversaciones o procesar documentos extensos sin truncar, adecuado para análisis de contratos, informes o bases de código completas.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede extraer información de capturas, diagramas o páginas escaneadas junto con el texto asociado, útil en digitalización de archivos.
- Generación de código asistida en local: con 3B parámetros activos por token, el coste de inferencia por token es bajo en comparación con un modelo denso de 35B, lo que lo hace viable para autocompletado y revisión de código en estaciones de trabajo Apple Silicon.
- Investigación sobre alineación y censura: la versión abliterated permite estudiar el comportamiento del modelo sin rechazos, comparando respuestas con el modelo base para analizar qué se elimina en la ablación.
- Prototipado en Apple Silicon: la conversión MLX con recetas de 4, 6 y 8 bits permite desplegar el modelo en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada, reduciendo el coste de infraestructura.
- Evaluación de cuantización: las mediciones de perplejidad por precisión (8,926 en 4-bit frente a 9,035 en bf16) sirven como referencia para decidir qué build usar en producción según el equilibrio tamaño/calidad.
- Procesamiento por lotes de imágenes y texto: la velocidad de prefill medida (unos 2.600 tok/s a 16K de contexto) permite procesar lotes de documentos con imágenes en pipelines locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí aporta mediciones propias de velocidad, memoria y perplejidad en Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6-bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8-bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La perplejidad de referencia de la familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar se consideran ruido. El autor advierte que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmarks. La prueba de visión sintética (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026") obtuvo 4/4 en esta build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 114,4 GB de pico para bf16 a 16K de contexto; 62,5 GB para 8-bit; 48,7 GB para 6-bit; 39,2 GB para 4-bit.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra con 512 GB en las pruebas del autor); no se documenta soporte en GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Solo en equipos Apple Silicon con memoria unificada suficiente; la build bf16 requiere más de 112 GB, la 4-bit unos 37 GB. No cabe en una RTX 4090 (24 GB) en ninguna precisión.
- Opciones de despliegue: mlx-lm (requiere la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 hasta que se fusione) y oMLX para el layout de runtime con MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,9 tok/s en decode bf16 y 122,3 tok/s con MTP según el autor; prefill de unos 2.600 tok/s a 16K de contexto.
- Requisito de tokenizer: código remoto, es necesario pasar `trust_remote_code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | 56,8B totales, ~3B activos | 1.048.576 | apache-2.0 | Hugging Face, formato MLX | Conversión comunitaria para Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Modelo base de esta conversión |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face | Modelo original de Qwen |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a la relación de dependencia entre estas tres variantes.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la ablación del rechazo puede degradar la seguridad y la calidad de las respuestas en dominios sensibles; no es adecuado para aplicaciones de producción que requieran filtros de contenido.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser una edición comunitaria sin benchmarks estándar, el riesgo no está cuantificado.
- Soporte de software incompleto: mlx-lm publicado (0.32.2) no reconoce la arquitectura `qwen4_moe`; es necesario instalar una rama concreta de un PR abierto, lo que introduce riesgo de mantenimiento.
- Requiere `trust_remote_code` para el tokenizer, lo que implica ejecutar código remoto del repositorio.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta.
- Idiomas soportados no documentados; solo hay pruebas puntuales en turco y ruso.
- Las mediciones de rendimiento proceden de una única máquina y ejecuciones únicas; no constituyen una suite de benchmarks reproducible en otros equipos.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado.
- Formato exclusivo MLX: no es portable a ecosistemas CUDA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
